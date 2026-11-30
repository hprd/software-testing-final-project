import java.nio.file.*;
import java.util.*;
import java.util.stream.Collectors;
import com.google.gson.GsonBuilder;
import com.github.javaparser.*;
import com.github.javaparser.ast.*;
import com.github.javaparser.ast.body.*;
import com.github.javaparser.ast.expr.*;
import com.github.javaparser.resolution.declarations.*;
import com.github.javaparser.symbolsolver.JavaSymbolSolver;
import com.github.javaparser.symbolsolver.resolution.typesolvers.*;
import spoon.Launcher;
import spoon.reflect.CtModel;
import spoon.reflect.code.*;
import spoon.reflect.declaration.*;
import spoon.reflect.reference.*;
import spoon.reflect.visitor.filter.TypeFilter;

/** Controlled extraction probe, not a general context collector or call-graph analysis. */
public class ContextProbe {
    static Path root;
    static boolean noClasspath;
    static Map<String,Object> obj(Object... pairs) {
        Map<String,Object> m = new LinkedHashMap<>();
        for (int i=0;i<pairs.length;i+=2) m.put((String)pairs[i],pairs[i+1]); return m;
    }
    static String error(Throwable e) { return e.getClass().getSimpleName()+": "+e.getMessage(); }
    static Map<String,Object> jpSource(Node n) {
        try {
            Path file=n.findCompilationUnit().flatMap(CompilationUnit::getStorage).get().getPath();
            Range r=n.getRange().get(); List<String> lines=Files.readAllLines(file);
            return obj("file",root.relativize(file).toString(),"start_line",r.begin.line,"end_line",r.end.line,
                "text",String.join("\n",lines.subList(r.begin.line-1,r.end.line)));
        } catch(Exception e) { return obj("error",error(e)); }
    }
    static Map<String,Object> spSource(CtElement n) {
        try {
            var p=n.getPosition(); Path file=p.getFile().toPath(); String text=Files.readString(file);
            return obj("file",root.relativize(file).toString(),"start_line",1+text.substring(0,p.getSourceStart()).chars().filter(c->c=='\n').count(),"end_line",1+text.substring(0,p.getSourceEnd()+1).chars().filter(c->c=='\n').count(),
                "text",text.substring(p.getSourceStart(),p.getSourceEnd()+1));
        } catch(Exception e) { return obj("error",error(e)); }
    }
    static String jpKey(Node n) {
        Map<String,Object> p=jpSource(n); return p.get("file")+":"+p.get("start_line");
    }
    static String spKey(CtElement n) {
        Map<String,Object> p=spSource(n); return p.get("file")+":"+p.get("start_line");
    }
    static List<Map<String,Object>> jpDeclarations(List<CompilationUnit> units,String file,String name) {
        List<Map<String,Object>> out=new ArrayList<>();
        for (CompilationUnit cu:units) if(cu.getStorage().get().getPath().endsWith(file))
            for(MethodDeclaration m:cu.findAll(MethodDeclaration.class)) if(m.getNameAsString().equals(name)) {
                Map<String,Object> row=obj("declaration",m.getDeclarationAsString(),"source",jpSource(m));
                row.put("javadoc",m.getJavadocComment().map(ContextProbe::jpSource).orElse(null)); out.add(row);
            }
        return out;
    }
    static Map<String,Object> jpTraverse(MethodDeclaration start) {
        List<Map<String,Object>> nodes=new ArrayList<>(); Set<String> seen=new HashSet<>();
        ArrayDeque<Node> queue=new ArrayDeque<>(); ArrayDeque<Integer> depths=new ArrayDeque<>(); queue.add(start);depths.add(0);
        while(!queue.isEmpty() && nodes.size()<40) {
            Node n=queue.remove();int depth=depths.remove(); if(!seen.add(jpKey(n)))continue;
            List<Map<String,Object>> calls=new ArrayList<>(),fields=new ArrayList<>();
            List<Expression> expressions=new ArrayList<>();expressions.addAll(n.findAll(MethodCallExpr.class));expressions.addAll(n.findAll(ObjectCreationExpr.class));
            for(Expression c:expressions) {
                Map<String,Object> edge=obj("expression",c.toString());
                try {
                    ResolvedMethodLikeDeclaration d=c instanceof MethodCallExpr ? ((MethodCallExpr)c).resolve():((ObjectCreationExpr)c).resolve();
                    edge.put("target",d.getQualifiedSignature());
                    Optional<? extends Node> ast=d.toAst();
                    if(ast.isPresent() && ast.get().getRange().isPresent() && ast.get().findCompilationUnit().flatMap(CompilationUnit::getStorage).isPresent()) {
                        edge.put("source",jpSource(ast.get())); edge.put("resolution","source");
                        edge.put("has_body",ast.get() instanceof ConstructorDeclaration || (ast.get() instanceof MethodDeclaration && ((MethodDeclaration)ast.get()).getBody().isPresent()));
                        if(depth<2 && ast.get() instanceof CallableDeclaration) {queue.add(ast.get());depths.add(depth+1);}
                    } else edge.put("resolution","declaration_only");
                } catch(Exception | StackOverflowError e) {edge.put("resolution","unresolved");edge.put("error",error(e));}
                calls.add(edge);
            }
            List<Expression> refs=new ArrayList<>();refs.addAll(n.findAll(NameExpr.class));refs.addAll(n.findAll(FieldAccessExpr.class));
            for(Expression r:refs) try {
                ResolvedValueDeclaration d=r instanceof NameExpr?((NameExpr)r).resolve():((FieldAccessExpr)r).resolve();
                if(d.isField()) fields.add(obj("expression",r.toString(),"target",d.asField().declaringType().getQualifiedName()+"."+d.getName(),
                    "source",d.toAst().map(ContextProbe::jpSource).orElse(null)));
            } catch(Exception | StackOverflowError e) { fields.add(obj("expression",r.toString(),"resolution","unresolved","error",error(e))); }
            nodes.add(obj("depth",depth,"source",jpSource(n),"calls",calls,"fields",fields));
        }
        return obj("methods",nodes,"queued_after_node_cap",queue.size());
    }
    static Map<String,Object> javaParser() throws Exception {
        ParserConfiguration cfg=new ParserConfiguration().setLanguageLevel(ParserConfiguration.LanguageLevel.JAVA_11);
        CombinedTypeSolver solver=new CombinedTypeSolver(new JavaParserTypeSolver(root,cfg),new ReflectionTypeSolver());
        cfg.setSymbolResolver(new JavaSymbolSolver(solver)); JavaParser parser=new JavaParser(cfg);
        List<CompilationUnit> units=new ArrayList<>();List<Object> problems=new ArrayList<>();
        try(var paths=Files.walk(root)) {for(Path p:paths.filter(x->x.toString().endsWith(".java")).sorted().collect(Collectors.toList())) {
            ParseResult<CompilationUnit> parsed=parser.parse(p);if(!parsed.isSuccessful())problems.add(obj("file",p.toString(),"problems",parsed.getProblems().toString()));
            parsed.getResult().ifPresent(units::add);
        }}
        List<Object> runs=new ArrayList<>();
        for(String[] target:new String[][]{{"Hashtable.java","keys"},{"ReferencePipeline.java","findFirst"}})
            for(CompilationUnit u:units)if(u.getStorage().get().getPath().endsWith(target[0]))
                for(MethodDeclaration m:u.findAll(MethodDeclaration.class))if(m.getNameAsString().equals(target[1]) && m.getParameters().isEmpty())
                    runs.add(obj("target",target[0]+"#"+target[1],"javadoc",m.getJavadocComment().map(ContextProbe::jpSource).orElse(null),"class_javadoc",m.findAncestor(ClassOrInterfaceDeclaration.class).flatMap(x->x.getJavadocComment()).map(ContextProbe::jpSource).orElse(null),"result",jpTraverse(m)));
        List<Object> probes=new ArrayList<>();
        for(String[] lookup:new String[][]{{"Stream.java","findFirst"},{"ReferencePipeline.java","unordered"},{"FindOps.java","evaluateParallel"},{"FindOps.java","doLeaf"},{"FindOps.java","onCompletion"},{"FindOps.java","evaluateSequential"},{"FindOps.java","accept"},{"FindOps.java","cancellationRequested"},{"AbstractPipeline.java","isOrdered"},{"StreamOpFlag.java","isKnown"},{"Hashtable.java","hasMoreElements"},{"Hashtable.java","nextElement"}})
            probes.add(obj("lookup",Arrays.asList(lookup),"matches",jpDeclarations(units,lookup[0],lookup[1])));
        return obj("tool","JavaParser 3.28.2 + SymbolSolver","configuration","Java 11 syntax; selected source root first, runtime reflection fallback; depth 2, cap 40 methods per root","parse_problems",problems,"roots",runs,"explicit_supplementary_lookups",probes);
    }
    static List<Object> spDocs(CtElement element) {
        List<Object> docs=new ArrayList<>();
        for(CtComment c:element.getComments())if(c.getCommentType()==CtComment.CommentType.JAVADOC)docs.add(spSource(c));
        return docs;
    }
    static Map<String,Object> spTraverse(CtMethod<?> start) {
        List<Map<String,Object>> nodes=new ArrayList<>();Set<String> seen=new HashSet<>();
        ArrayDeque<CtExecutable<?>> queue=new ArrayDeque<>();ArrayDeque<Integer> depths=new ArrayDeque<>();queue.add(start);depths.add(0);
        while(!queue.isEmpty() && nodes.size()<40) {
            CtExecutable<?> n=queue.remove();int depth=depths.remove();if(!seen.add(spKey(n)))continue;
            List<Map<String,Object>> calls=new ArrayList<>(),fields=new ArrayList<>();
            for(CtAbstractInvocation<?> c:n.getElements(new TypeFilter<CtAbstractInvocation<?>>(CtAbstractInvocation.class))) {
                Map<String,Object> edge=obj("expression",c.toString());
                try {
                    CtExecutableReference<?> ref=c.getExecutable();edge.put("target",ref.getDeclaringType()+"#"+ref.getSignature());
                    CtExecutable<?> d=ref.getDeclaration();
                    if(d!=null && d.getPosition().isValidPosition()) {
                        edge.put("resolution","source");edge.put("source",spSource(d));edge.put("has_body",d.getBody()!=null);
                        if(depth<2){queue.add(d);depths.add(depth+1);}
                    } else edge.put("resolution","declaration_only");
                } catch(Exception | StackOverflowError e) {edge.put("resolution","unresolved");edge.put("error",error(e));}
                calls.add(edge);
            }
            for(CtFieldAccess<?> r:n.getElements(new TypeFilter<CtFieldAccess<?>>(CtFieldAccess.class))) try {
                CtFieldReference<?> ref=r.getVariable();CtField<?> d=ref.getDeclaration();
                fields.add(obj("expression",r.toString(),"target",ref.toString(),"source",d!=null&&d.getPosition().isValidPosition()?spSource(d):null));
            } catch(Exception | StackOverflowError e) {fields.add(obj("expression",r.toString(),"resolution","unresolved","error",error(e)));}
            nodes.add(obj("depth",depth,"source",spSource(n),"calls",calls,"fields",fields));
        }
        return obj("methods",nodes,"queued_after_node_cap",queue.size());
    }
    static Map<String,Object> spoon() {
        Launcher l=new Launcher();l.getEnvironment().setComplianceLevel(11);l.getEnvironment().setNoClasspath(noClasspath);l.addInputResource(root.toString());
        CtModel model=l.buildModel();
        List<Object> runs=new ArrayList<>();
        List<Object> diagnostics=new ArrayList<>();
        for(var problem:((spoon.support.compiler.jdt.JDTBasedSpoonCompiler)l.getModelBuilder()).getProblems())
            diagnostics.add(obj("message",problem.getMessage(),"error",problem.isError(),"line",problem.getSourceLineNumber(),"file",new String(problem.getOriginatingFileName())));
        List<CtMethod<?>> methods=model.getElements(new TypeFilter<CtMethod<?>>(CtMethod.class));
        for(String[] target:new String[][]{{"java.util.Hashtable","keys"},{"java.util.stream.ReferencePipeline","findFirst"}})
            for(CtMethod<?> m:methods)if(m.getDeclaringType().getQualifiedName().equals(target[0])&&m.getSimpleName().equals(target[1])&&m.getParameters().isEmpty())
                runs.add(obj("target",target[0]+"#"+target[1],"javadoc",spDocs(m),"class_javadoc",spDocs(m.getDeclaringType()),"result",spTraverse(m)));
        List<Object> probes=new ArrayList<>();
        for(String[] lookup:new String[][]{{"Stream.java","findFirst"},{"ReferencePipeline.java","unordered"},{"FindOps.java","evaluateParallel"},{"FindOps.java","doLeaf"},{"FindOps.java","onCompletion"},{"FindOps.java","evaluateSequential"},{"FindOps.java","accept"},{"FindOps.java","cancellationRequested"},{"AbstractPipeline.java","isOrdered"},{"StreamOpFlag.java","isKnown"},{"Hashtable.java","hasMoreElements"},{"Hashtable.java","nextElement"}}) {
            List<Object> matches=new ArrayList<>();
            for(CtMethod<?> m:methods)if(m.getPosition().getFile().getName().equals(lookup[0])&&m.getSimpleName().equals(lookup[1])) {
                List<Object> docs=new ArrayList<>();for(CtComment c:m.getComments())if(c.getCommentType()==CtComment.CommentType.JAVADOC)docs.add(spSource(c));
                matches.add(obj("declaration",m.getDeclaringType().getQualifiedName()+"#"+m.getSignature(),"source",spSource(m),"javadoc",docs));
            }
            probes.add(obj("lookup",Arrays.asList(lookup),"matches",matches));
        }
        return obj("tool","Spoon 10.4.2","configuration","Java 11 compliance; noClasspath="+noClasspath+"; runtime JDK classpath; same selected source root; depth 2, cap 40 methods per root","diagnostics",diagnostics,"roots",runs,"explicit_supplementary_lookups",probes);
    }
    public static void main(String[] args)throws Exception {
        noClasspath=args[0].equals("spoon-noclasspath");root=Path.of(args[1]).toAbsolutePath().normalize();long begin=System.nanoTime();Map<String,Object> result;
        try {result=args[0].equals("javaparser")?javaParser():spoon();}
        catch(Throwable e) {e.printStackTrace();result=obj("tool",args[0],"fatal_error",error(e));}
        result.put("runtime",System.getProperty("java.runtime.version"));result.put("elapsed_ms",(System.nanoTime()-begin)/1000000);
        Files.writeString(Path.of(args[2]),new GsonBuilder().setPrettyPrinting().disableHtmlEscaping().serializeNulls().create().toJson(result)+"\n");
        if(result.containsKey("fatal_error"))System.exit(1);
    }
}
