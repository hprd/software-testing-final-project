import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.security.MessageDigest;
import java.util.*;
import com.google.gson.*;
import com.github.javaparser.*;
import com.github.javaparser.ast.*;
import com.github.javaparser.ast.body.*;
import com.github.javaparser.ast.expr.*;
import com.github.javaparser.resolution.declarations.*;
import com.github.javaparser.symbolsolver.JavaSymbolSolver;
import com.github.javaparser.symbolsolver.resolution.typesolvers.*;

/** Bounded source-backed extraction. No model calls, semantic approval or dispatch closure. */
public class ApiContext {
    static Map<String,Object> object(Object... pairs) {
        Map<String,Object> result=new LinkedHashMap<>();
        for(int i=0;i<pairs.length;i+=2)result.put((String)pairs[i],pairs[i+1]);return result;
    }
    static String hash(String text)throws Exception {
        byte[] bytes=MessageDigest.getInstance("SHA-256").digest(text.getBytes(StandardCharsets.UTF_8));
        StringBuilder out=new StringBuilder();for(byte b:bytes)out.append(String.format("%02x",b));return out.toString();
    }
    final List<Path> roots=new ArrayList<>();
    final List<Map<String,Object>> documentation=new ArrayList<>(),implementation=new ArrayList<>(),edges=new ArrayList<>(),gaps=new ArrayList<>();
    final Set<String> gapKeys=new HashSet<>(),included=new HashSet<>(),visited=new HashSet<>();
    final Map<Path,CompilationUnit> units=new HashMap<>();
    final ArrayDeque<Work> pending=new ArrayDeque<>();
    final JavaParser parser;final boolean returnPathOnly;final int maxDepth,maxNodes,maxChars;int chars=0,nodes=0,parseHits=0,parseMisses=0;
    static class Work {Node node;int depth;Work(Node n,int d){node=n;depth=d;}}
    ApiContext(JsonObject config)throws Exception {
        returnPathOnly=config.has("return_path_only")&&config.get("return_path_only").getAsBoolean();
        maxDepth=config.get("max_depth").getAsInt();maxNodes=config.get("max_nodes").getAsInt();maxChars=config.get("max_chars").getAsInt();
        ParserConfiguration cfg=new ParserConfiguration().setLanguageLevel(ParserConfiguration.LanguageLevel.JAVA_11);
        CombinedTypeSolver solver=new CombinedTypeSolver();
        for(JsonElement item:config.getAsJsonArray("source_roots")) {
            Path root=Path.of(item.getAsString()).toAbsolutePath().normalize();roots.add(root);solver.add(new JavaParserTypeSolver(root,cfg));
        }
        List<java.net.URL> binaries=new ArrayList<>();
        for(JsonElement item:config.getAsJsonArray("classpath")) {
            Path path=Path.of(item.getAsString());if(item.getAsString().endsWith(".jar"))solver.add(new JarTypeSolver(path));
            binaries.add(path.toUri().toURL());
        }
        solver.add(new ReflectionTypeSolver());
        if(!binaries.isEmpty())solver.add(new ClassLoaderTypeSolver(new java.net.URLClassLoader(binaries.toArray(new java.net.URL[0]),ClassLoader.getSystemClassLoader())));
        cfg.setSymbolResolver(new JavaSymbolSolver(solver));parser=new JavaParser(cfg);
    }
    void gap(String kind,String symbol,String reason) {
        if(gapKeys.add(kind+":"+symbol))gaps.add(object("kind",kind,"symbol",symbol,"reason",reason));
    }
    String location(Node n) {
        return n.findCompilationUnit().flatMap(CompilationUnit::getStorage).map(s->s.getPath().toString()).orElse("unknown")+":"+n.getRange().map(r->r.begin.toString()).orElse("unknown");
    }
    String excerpt(Node n,String kind,String symbol,String reason)throws Exception {
        Optional<CompilationUnit.Storage> storage=n.findCompilationUnit().flatMap(CompilationUnit::getStorage);
        if(storage.isEmpty()||n.getRange().isEmpty()){gap("source_position_missing",symbol,reason);return null;}
        Path path=storage.get().getPath().toAbsolutePath().normalize();Path origin=null;
        for(Path r:roots)if(path.startsWith(r)){origin=r;break;}
        if(origin==null){gap("source_outside_configured_roots",symbol,path.toString());return null;}
        Range range=n.getRange().get();List<String> lines=Files.readAllLines(path);
        String text=String.join("\n",lines.subList(range.begin.line-1,range.end.line));
        String id=hash(roots.indexOf(origin)+":"+origin.relativize(path)+":"+range+":"+kind+":"+hash(text)).substring(0,24);
        if(included.contains(id))return id;
        if(chars+text.length()>maxChars){gap("character_budget",symbol,"Excerpt excluded; no silent truncation");return null;}
        chars+=text.length();included.add(id);
        Map<String,Object> row=object("id",id,"kind",kind,"symbol",symbol,"reason",reason,"source_root",origin.toString(),
            "source_root_index",roots.indexOf(origin),"file",origin.relativize(path).toString(),"start_line",range.begin.line,"end_line",range.end.line,"sha256",hash(text),"text",text);
        (kind.equals("javadoc")?documentation:implementation).add(row);return id;
    }
    void docs(Node n,String symbol)throws Exception {
        if(n instanceof com.github.javaparser.ast.nodeTypes.NodeWithJavadoc) {
            var owner=(com.github.javaparser.ast.nodeTypes.NodeWithJavadoc<?>)n;
            if(owner.getJavadocComment().isPresent())excerpt(owner.getJavadocComment().get(),"javadoc",symbol,"Declaration contract");
            else if(n instanceof MethodDeclaration)gap("method_javadoc_absent",symbol,"Inherited/linked contracts may still apply");
        }
        Optional<ClassOrInterfaceDeclaration> cls=n.findAncestor(ClassOrInterfaceDeclaration.class);
        if(cls.isPresent()) {
            var c=cls.get();String className=c.getFullyQualifiedName().orElse(c.getNameAsString());
            if(c.getJavadocComment().isPresent())excerpt(c.getJavadocComment().get(),"javadoc",className,"Enclosing class/interface contract");
        }
    }
    CompilationUnit parse(Path file)throws Exception {
        if(units.containsKey(file)){parseHits++;return units.get(file);}
        parseMisses++;
        ParseResult<CompilationUnit> result=parser.parse(file);
        if(!result.isSuccessful()){gap("parse_error",file.toString(),result.getProblems().toString());return null;}
        units.put(file,result.getResult().get());return result.getResult().get();
    }
    MethodDeclaration find(JsonObject target)throws Exception {
        String owner=target.get("owner").getAsString(),name=target.get("method_name").getAsString();
        List<String> params=new ArrayList<>();for(JsonElement p:target.getAsJsonArray("parameter_types"))params.add(p.getAsString());
        List<MethodDeclaration> candidates=new ArrayList<>();Set<Path> checked=new HashSet<>();
        for(Path root:roots) {
            String possible=owner;
            while(possible.contains(".")) {
                Path file=root.resolve(possible.replace('.','/')+".java");possible=possible.substring(0,possible.lastIndexOf('.'));
                if(!Files.isRegularFile(file)||!checked.add(file))continue;
                CompilationUnit unit=parse(file);if(unit==null)continue;
                for(MethodDeclaration method:unit.findAll(MethodDeclaration.class)) {
                    if(!method.getNameAsString().equals(name)||method.getParameters().size()!=params.size())continue;
                    try {
                        ResolvedMethodDeclaration resolved=method.resolve();List<String> found=new ArrayList<>();
                        for(int i=0;i<resolved.getNumberOfParams();i++)found.add(resolved.getParam(i).getType().erasure().describe());
                        if(resolved.declaringType().getQualifiedName().equals(owner)&&found.equals(params))candidates.add(method);
                    }catch(Exception|StackOverflowError e){gap("signature_resolution",owner+"."+name,e.toString());}
                }
            }
        }
        if(candidates.size()!=1){gap("missing_or_ambiguous_declaration",owner+"."+name,"Expected one source match; found "+candidates.size());return null;}
        return candidates.get(0);
    }
    void reference(Node from,ResolvedMethodLikeDeclaration resolved,int depth)throws Exception {
        String symbol=resolved.getQualifiedSignature();Optional<? extends Node> ast=resolved.toAst();
        if(ast.isEmpty()||ast.get().getRange().isEmpty()) {
            gap("declaration_without_source",symbol,"Binary/native or source lookup unavailable");edges.add(object("from",location(from),"target",symbol,"status","no_source"));return;
        }
        edges.add(object("from",location(from),"target",symbol,"status","source_resolved"));
        if(depth>=maxDepth){gap("depth_budget",symbol,"Source target not expanded");return;}
        pending.add(new Work(ast.get(),depth+1));
    }
    void inspect(Node node,int depth)throws Exception {
        for(MethodCallExpr call:node.findAll(MethodCallExpr.class))try {
            var resolved=call.resolve();
            if(returnPathOnly&&depth==0&&call.findAncestor(com.github.javaparser.ast.stmt.ReturnStmt.class).isEmpty()) {
                edges.add(object("from",location(node),"target",resolved.getQualifiedSignature(),"status","deferred_root_nonreturn"));
                gap("root_nonreturn_dependency_deferred",resolved.getQualifiedSignature(),"Full entry point retained; dependency body deferred under original-execution-plus-return-interception scope");
            }else reference(node,resolved,depth);
        }
            catch(Exception|StackOverflowError e){gap("unresolved_call",call.toString(),e.toString());}
        for(ObjectCreationExpr call:node.findAll(ObjectCreationExpr.class))try {reference(node,call.resolve(),depth);}
            catch(Exception|StackOverflowError e){gap("unresolved_constructor",call.toString(),e.toString());}
        List<Expression> values=new ArrayList<>();values.addAll(node.findAll(NameExpr.class));values.addAll(node.findAll(FieldAccessExpr.class));
        for(Expression value:values)try {
            if(returnPathOnly&&depth==0&&value.findAncestor(com.github.javaparser.ast.stmt.ReturnStmt.class).isEmpty())continue;
            ResolvedValueDeclaration resolved=value instanceof NameExpr?((NameExpr)value).resolve():((FieldAccessExpr)value).resolve();
            if(!resolved.isField())continue;
            Optional<? extends Node> ast=resolved.toAst();String symbol=resolved.asField().declaringType().getQualifiedName()+"."+resolved.getName();
            if(ast.isPresent()) {
                Node field=ast.get();if(field instanceof VariableDeclarator)field=field.findAncestor(FieldDeclaration.class).orElse(null);
                if(field==null)continue;
                edges.add(object("from",location(node),"target",symbol,"status","field_source"));
                if(depth<maxDepth)pending.add(new Work(field,depth+1));else gap("depth_budget",symbol,"Field source/initializer not expanded");
            }else gap("field_without_source",symbol,"Source declaration unavailable");
        }catch(Exception|StackOverflowError e){/* Name expressions include type qualifiers; do not call these missing field guarantees. */}
        if(!node.findAll(MethodReferenceExpr.class).isEmpty())gap("method_references_not_expanded",location(node),"Callback implementation requires additional selection");
    }
    Map<String,Object> extract(JsonObject target)throws Exception {
        String symbol=target.get("owner").getAsString()+"."+target.get("signature").getAsString();
        if(target.get("method_name").getAsString().equals("<init>"))gap("constructor_target_not_supported",symbol,"First milestone selects methods");
        else {MethodDeclaration entry=find(target);if(entry!=null)pending.add(new Work(entry,0));}
        while(!pending.isEmpty()) {
            Work work=pending.remove();Node n=work.node;String key=location(n);
            if(!visited.add(key))continue;
            if(nodes>=maxNodes){gap("node_budget",key,"Node excluded; pending nodes remain unexpanded");continue;}nodes++;
            String name=n instanceof CallableDeclaration?((CallableDeclaration<?>)n).getDeclarationAsString():key;
            String id=excerpt(n,n instanceof FieldDeclaration?"field":"method",name,"Selected entry or dependency at depth "+work.depth);
            if(id==null)continue;docs(n,name);
            if(n instanceof MethodDeclaration) {
                MethodDeclaration m=(MethodDeclaration)n;
                if(m.isNative())gap("native_boundary",name,"Java source declares a native method; native implementation not collected");
                else if(m.getBody().isEmpty())gap("abstract_declaration",name,"Concrete runtime implementation not established");
            }
            inspect(n,work.depth);
        }
        gap("contract_closure_unverified",symbol,"Linked/inherited/interface contracts are not automatically expanded");
        gap("runtime_dispatch_unverified",symbol,"Static resolution does not establish every receiver/provider implementation");
        gap("returned_object_behavior_unverified",symbol,"Returned-object and callback methods are not automatically selected");
        gap("field_resolution_best_effort",symbol,"Only source-resolvable field references collected; declarations and initializers may be incomplete");
        return object("schema_version",1,"api",new Gson().fromJson(target,Map.class),"status",implementation.isEmpty()?"context_unavailable":"extracted_with_gaps",
            "documentation",documentation,"implementation",implementation,"dependency_edges",edges,"gaps",gaps,
            "budget",object("max_depth",maxDepth,"max_nodes",maxNodes,"max_chars",maxChars,"nodes",nodes,"included_chars",chars),
            "selection_policy",returnPathOnly?"root_return_path":"all_direct_dependencies","llm_requests",0,"approved_for_generation",false);
    }
    public static void main(String[] args)throws Exception {
        JsonObject config=JsonParser.parseString(Files.readString(Path.of(args[0]))).getAsJsonObject();String stage=config.has("stage")?config.get("stage").getAsString():"implementation";
        ApiContext extractor=stage.equals("documentation")?new ApiDocumentation(config):new ApiContext(config);
        Map<String,Object> result=extractor.extract(config.getAsJsonObject("target"));
        result.put("stage",stage);result.put("parse_cache",object("hits",extractor.parseHits,"misses",extractor.parseMisses));
        Files.writeString(Path.of(args[1]),new GsonBuilder().setPrettyPrinting().disableHtmlEscaping().serializeNulls().create().toJson(result)+"\n");
    }
}
