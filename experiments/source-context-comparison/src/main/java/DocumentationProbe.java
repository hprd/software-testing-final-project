import java.nio.file.*;
import java.util.*;
import java.util.stream.Collectors;
import com.google.gson.*;
import com.github.javaparser.*;
import com.github.javaparser.ast.*;
import com.github.javaparser.ast.body.*;
import com.github.javaparser.symbolsolver.JavaSymbolSolver;
import com.github.javaparser.symbolsolver.resolution.typesolvers.*;
import spoon.Launcher;
import spoon.reflect.declaration.*;
import spoon.reflect.visitor.filter.TypeFilter;

/** Source-backed documentation probe for the original six unavailable groups. */
public class DocumentationProbe {
    static String erase(String s) {
        String old;
        do {old=s;s=s.replaceAll("<[^<>]*>","");}while(!s.equals(old));
        return s.replace("...","[]").replace(" ","");
    }
    public static void main(String[] args)throws Exception {
        String tool=args[0];Path root=Path.of(args[1]).toAbsolutePath();ContextProbe.root=root;
        JsonArray targets=JsonParser.parseString(Files.readString(Path.of(args[2]))).getAsJsonArray();
        String[] classpath=Files.readString(Path.of(args[3])).strip().split(java.io.File.pathSeparator);
        Map<String,List<Map<String,Object>>> matches=new LinkedHashMap<>();List<Object> diagnostics=new ArrayList<>();
        for(JsonElement item:targets) {JsonObject t=item.getAsJsonObject();matches.put(erase(t.get("owner").getAsString()+"."+t.get("signature").getAsString()),new ArrayList<>());}
        if(tool.equals("javaparser")) {
            ParserConfiguration cfg=new ParserConfiguration().setLanguageLevel(ParserConfiguration.LanguageLevel.JAVA_11);
            CombinedTypeSolver solver=new CombinedTypeSolver(new JavaParserTypeSolver(root,cfg));
            for(String path:classpath)if(path.endsWith(".jar"))solver.add(new JarTypeSolver(path));
            solver.add(new ReflectionTypeSolver());cfg.setSymbolResolver(new JavaSymbolSolver(solver));JavaParser parser=new JavaParser(cfg);
            try(var paths=Files.walk(root)) {
                for(Path p:paths.filter(x->x.toString().endsWith(".java")).sorted().collect(Collectors.toList())) {
                    var parsed=parser.parse(p);for(var problem:parsed.getProblems())diagnostics.add(problem.toString());
                    if(parsed.getResult().isEmpty())continue;
                    for(MethodDeclaration m:parsed.getResult().get().findAll(MethodDeclaration.class)) {
                        // Only resolve names in the six-group queue, not unrelated helper declarations.
                        boolean wanted=false;for(String key:matches.keySet())if(key.contains("."+m.getNameAsString()+"("))wanted=true;
                        if(!wanted)continue;
                        try {
                            String signature=m.resolve().getQualifiedSignature();String key=erase(signature);
                            if(matches.containsKey(key))matches.get(key).add(ContextProbe.obj("resolved_signature",signature,"source",ContextProbe.jpSource(m),
                                "javadoc",m.getJavadocComment().map(ContextProbe::jpSource).orElse(null),
                                "class_javadoc",m.findAncestor(ClassOrInterfaceDeclaration.class).flatMap(x->x.getJavadocComment()).map(ContextProbe::jpSource).orElse(null)));
                        }catch(Exception e){diagnostics.add(ContextProbe.obj("method",m.getDeclarationAsString(),"error",ContextProbe.error(e)));}
                    }
                }
            }
        }else{
            Launcher l=new Launcher();l.getEnvironment().setComplianceLevel(11);l.getEnvironment().setNoClasspath(false);
            l.getEnvironment().setSourceClasspath(classpath);l.addInputResource(root.toString());var model=l.buildModel();
            for(var problem:((spoon.support.compiler.jdt.JDTBasedSpoonCompiler)l.getModelBuilder()).getProblems())
                diagnostics.add(ContextProbe.obj("message",problem.getMessage(),"is_error",problem.isError()));
            for(CtMethod<?> m:model.getElements(new TypeFilter<CtMethod<?>>(CtMethod.class))) {
                String signature=m.getDeclaringType().getQualifiedName()+"."+m.getSignature();String key=erase(signature);
                if(matches.containsKey(key))matches.get(key).add(ContextProbe.obj("resolved_signature",signature,"source",ContextProbe.spSource(m),"javadoc",ContextProbe.spDocs(m),"class_javadoc",ContextProbe.spDocs(m.getDeclaringType())));
            }
        }
        List<Object> results=new ArrayList<>();
        for(JsonElement item:targets) {
            JsonObject t=item.getAsJsonObject();String key=erase(t.get("owner").getAsString()+"."+t.get("signature").getAsString());
            var selected=matches.get(key);boolean documented=selected.size()==1&&selected.get(0).get("javadoc")!=null;
            if(documented&&selected.get(0).get("javadoc") instanceof List)documented=!((List<?>)selected.get(0).get("javadoc")).isEmpty();
            results.add(ContextProbe.obj("api_id",t.get("id").getAsString(),"owner",t.get("owner").getAsString(),"signature",t.get("signature").getAsString(),"match_count",selected.size(),"status",documented?"documentation_extracted":"missing_or_ambiguous","matches",selected));
        }
        var result=ContextProbe.obj("tool",tool,"runtime",System.getProperty("java.runtime.version"),"diagnostics",diagnostics,"results",results,
            "limitations",Arrays.asList("Versioned source files supplied explicitly; no automatic source discovery", "Direct method/class Javadoc only; linked/inherited closure and helper context not established", "Generic type arguments erased for matching these six targets; no claim of general overload resolution"));
        Files.writeString(Path.of(args[4]),new GsonBuilder().setPrettyPrinting().disableHtmlEscaping().serializeNulls().create().toJson(result)+"\n");
    }
}
