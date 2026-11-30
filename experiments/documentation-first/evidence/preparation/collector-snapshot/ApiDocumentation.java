import java.nio.file.*;
import java.util.*;
import java.util.regex.*;
import com.google.gson.*;
import com.github.javaparser.ast.*;
import com.github.javaparser.ast.body.*;
import com.github.javaparser.ast.comments.JavadocComment;
import com.github.javaparser.resolution.MethodUsage;

/** Documentation graph collection without implementation traversal or body excerpts. */
public class ApiDocumentation extends ApiContext {
    final List<Map<String,Object>> references=new ArrayList<>(),selections=new ArrayList<>();
    static class Scan {Node node;String text,role;int depth;Scan(Node n,String t,int d,String r){node=n;text=t;depth=d;role=r;}}
    final ArrayDeque<Scan> scans=new ArrayDeque<>();
    final Set<String> docVisited=new HashSet<>();int inheritedMatches=0;
    ApiDocumentation(JsonObject config)throws Exception {super(config);}
    String name(Node node) {
        if(node instanceof MethodDeclaration)try{return ((MethodDeclaration)node).resolve().getQualifiedSignature();}catch(Exception e){}
        if(node instanceof ClassOrInterfaceDeclaration)return ((ClassOrInterfaceDeclaration)node).getFullyQualifiedName().orElse("unknown");
        return location(node);
    }
    Optional<JavadocComment> comment(Node node) {
        if(node instanceof com.github.javaparser.ast.nodeTypes.NodeWithJavadoc)
            return ((com.github.javaparser.ast.nodeTypes.NodeWithJavadoc<?>)node).getJavadocComment();
        return Optional.empty();
    }
    String referenceToken(String content) {
        content=content.replaceAll("\\n\\s*\\*\\s*"," ").strip();int depth=0;
        for(int i=0;i<content.length();i++){char c=content.charAt(i);if(c=='(')depth++;if(c==')')depth--;if(Character.isWhitespace(c)&&depth==0)return content.substring(0,i);}
        return content;
    }
    List<ClassOrInterfaceDeclaration> types(String target,Node context)throws Exception {
        LinkedHashSet<String> candidates=new LinkedHashSet<>();
        Optional<CompilationUnit> cu=context.findCompilationUnit();
        if(target.isEmpty())context.findAncestor(ClassOrInterfaceDeclaration.class).ifPresent(c->c.getFullyQualifiedName().ifPresent(candidates::add));
        else {
            candidates.add(target);
            if(cu.isPresent()) {
                cu.get().getPackageDeclaration().ifPresent(p->candidates.add(p.getNameAsString()+"."+target));
                for(var imp:cu.get().getImports())if(!imp.isStatic()) {
                    String value=imp.getNameAsString();
                    if(imp.isAsterisk())candidates.add(value+"."+target);
                    else if(value.endsWith("."+target))candidates.add(value);
                }
            }
            candidates.add("java.lang."+target);
        }
        List<ClassOrInterfaceDeclaration> found=new ArrayList<>();Set<String> seen=new HashSet<>();
        for(String candidate:candidates)for(Path root:roots) {
            String prefix=candidate;
            while(prefix.contains(".")) {
                Path file=root.resolve(prefix.replace('.','/')+".java");prefix=prefix.substring(0,prefix.lastIndexOf('.'));
                if(!Files.isRegularFile(file))continue;
                CompilationUnit unit=parse(file);if(unit==null)continue;
                for(ClassOrInterfaceDeclaration c:unit.findAll(ClassOrInterfaceDeclaration.class))
                    if(c.getFullyQualifiedName().orElse("").equals(candidate)&&seen.add(location(c)))found.add(c);
            }
        }
        return found;
    }
    List<Node> resolveReference(String ref,Node context)throws Exception {
        String[] split=ref.split("#",2);List<Node> out=new ArrayList<>();
        for(ClassOrInterfaceDeclaration type:types(split[0],context)) {
            if(split.length==1){out.add(type);continue;}
            String member=split[1],method=member.split("\\(",2)[0];
            String args=member.contains("(")?member.substring(member.indexOf('(')+1,member.lastIndexOf(')')).replace(" ",""):null;
            for(MethodDeclaration m:type.getMethodsByName(method)) {
                if(args==null){out.add(m);continue;}
                if(args.isEmpty()&&m.getParameters().isEmpty()){out.add(m);continue;}
                String[] params=args.split(",");if(params.length!=m.getParameters().size())continue;
                try {
                    var resolved=m.resolve();boolean same=true;
                    for(int i=0;i<params.length;i++) {
                        String actual=resolved.getParam(i).getType().erasure().describe();String expected=params[i].replace("...","[]");
                        // Resolve unqualified reference types in the documentation's context.
                        if(!actual.equals(expected)) {
                            List<ClassOrInterfaceDeclaration> ts=types(expected,context);
                            if(ts.size()!=1||!actual.equals(ts.get(0).getFullyQualifiedName().orElse("")))same=false;
                        }
                    }
                    if(same)out.add(m);
                }catch(Exception e){gap("reference_signature_unresolved",ref,e.toString());}
            }
            for(FieldDeclaration field:type.getFields())if(field.getVariables().stream().anyMatch(v->v.getNameAsString().equals(method)))out.add(field);
        }
        return out;
    }
    void scanReferences(Node context,String text,int depth,String role)throws Exception {
        Matcher inline=Pattern.compile("\\{@(?:link|linkplain)\\s+([^}]+)}").matcher(text);
        while(inline.find())follow(referenceToken(inline.group(1)),context,depth,role,false);
        Matcher see=Pattern.compile("(?m)^\\s*\\*?\\s*@see\\s+([^\\n]+)").matcher(text);
        while(see.find())follow(referenceToken(see.group(1)),context,depth,role,true);
        Matcher html=Pattern.compile("href\\s*=\\s*\"([^\"]+)\"").matcher(text);
        while(html.find())references.add(object("from",name(context),"reference",html.group(1),"kind","html_anchor","resolution","not_resolved","selection","excluded","reason","HTML/package section resolution not implemented"));
        if(text.contains("{@inheritDoc}"))selections.add(object("from",name(context),"kind","inheritDoc","selection","inheritance_search","reason","Collect original ancestor passages; do not synthesize quotations"));
    }
    void follow(String ref,Node context,int depth,String role,boolean navigation)throws Exception {
        Map<String,Object> edge=object("from",name(context),"reference",ref,"kind",navigation?"see_also":"inline_link");references.add(edge);
        // Resolve direct method references first. Type-wide navigation remains visible without crawling it.
        boolean select=!navigation&&!role.equals("declaring_type")&&!role.equals("linked_type");
        List<Node> matches;
        try {matches=resolveReference(ref,context);}catch(Exception|StackOverflowError e){matches=Collections.emptyList();edge.put("error",e.toString());}
        edge.put("resolution",matches.size()==1?"resolved":matches.isEmpty()?"unresolved":"ambiguous");edge.put("matches",matches.size());
        if(!select){edge.put("selection","excluded");edge.put("reason","Navigation/type-wide link; not recursively expanded by initial relevance policy");return;}
        if(matches.size()!=1){edge.put("selection","not_selected");gap("documentation_reference_unresolved",ref,"Missing/ambiguous documentation reference; relevance requires review");return;}
        if(depth>=maxDepth){edge.put("selection","budget_excluded");gap("documentation_depth_budget",ref,"Resolved reference not expanded");return;}
        edge.put("selection","selected");collect(matches.get(0),depth+1,matches.get(0) instanceof MethodDeclaration?"linked_method":"linked_type","Direct method-contract link");
    }
    void collect(Node node,int depth,String role,String reason)throws Exception {
        if(depth>maxDepth){gap("documentation_depth_budget",name(node),"Declaration outside reference-depth limit");return;}
        String key=location(node);if(!docVisited.add(key))return;
        if(nodes>=maxNodes){gap("documentation_node_budget",name(node),"Declaration not expanded");return;}nodes++;
        Optional<JavadocComment> doc=comment(node);
        if(doc.isEmpty()) {gap("documentation_comment_absent",name(node),"No direct comment; applicable inherited documentation may still exist");return;}
        String id=excerpt(doc.get(),"javadoc",name(node),reason);
        selections.add(object("symbol",name(node),"contract_role",role,"selection",id==null?"budget_excluded":"selected","excerpt_id",id,"reason",reason));
        if(id!=null){
            for(var part:documentation)if(id.equals(part.get("id")))part.put("contract_role",role);
            scans.add(new Scan(node,doc.get().toString(),depth,role));
        }
    }
    void ancestors(MethodDeclaration entry)throws Exception {
        var target=entry.resolve();List<String> targetParams=new ArrayList<>();
        for(int i=0;i<target.getNumberOfParams();i++)targetParams.add(target.getParam(i).getType().erasure().describe());
        if(entry.isStatic()||entry.isPrivate())return;
        try {
            for(var ancestor:target.declaringType().getAllAncestors()) {
                for(MethodUsage usage:ancestor.getDeclaredMethods()) {
                    if(!usage.getName().equals(target.getName())||usage.getNoParams()!=target.getNumberOfParams())continue;
                    var declaration=usage.getDeclaration();if(declaration.isStatic()||declaration.accessSpecifier()==com.github.javaparser.ast.AccessSpecifier.PRIVATE)continue;
                    for(var pair:ancestor.getTypeParametersMap())usage=usage.replaceTypeParameter(pair.a,pair.b);
                    List<String> params=new ArrayList<>();for(int i=0;i<usage.getNoParams();i++)params.add(usage.getParamType(i).erasure().describe());
                    if(!params.equals(targetParams))continue;
                    if(declaration.accessSpecifier()==com.github.javaparser.ast.AccessSpecifier.NONE&&!declaration.getPackageName().equals(target.getPackageName()))continue;
                    inheritedMatches++;Optional<MethodDeclaration> ast=declaration.toAst(MethodDeclaration.class);
                    references.add(object("from",target.getQualifiedSignature(),"reference",declaration.getQualifiedSignature(),"kind","inherited_contract","resolution",ast.isPresent()?"resolved":"no_source","selection",ast.isPresent()?"selected":"not_selected"));
                    if(ast.isPresent()) {
                        collect(ast.get(),1,"inherited_method","Applicable ancestor method; preserve original conditions/tags");
                        var type=ast.get().findAncestor(ClassOrInterfaceDeclaration.class);if(type.isPresent())collect(type.get(),1,"declaring_type","Ancestor type contract");
                    }else gap("inherited_source_unavailable",declaration.getQualifiedSignature(),"Ancestor declaration lacks source documentation");
                }
            }
        }catch(Exception|StackOverflowError e){gap("inheritance_resolution_incomplete",target.getQualifiedSignature(),e.toString());}
        if(comment(entry).map(c->c.getContent().contains("{@inheritDoc}")).orElse(false)&&inheritedMatches==0)gap("inheritDoc_unresolved",target.getQualifiedSignature(),"No applicable ancestor declaration resolved");
    }
    void returnProtocol(MethodDeclaration entry)throws Exception {
        try {
            var type=entry.resolve().getReturnType();if(!type.isReferenceType())return;
            var declaration=type.asReferenceType().getTypeDeclaration();if(declaration.isEmpty())return;
            var ast=declaration.get().toAst(ClassOrInterfaceDeclaration.class);if(ast.isEmpty())return;
            ClassOrInterfaceDeclaration protocol=ast.get();
            if(!protocol.isInterface())return;
            collect(protocol,1,"return_protocol","Returned interface may impose protocol constraints");
            if(protocol.getMethods().size()>8){gap("return_protocol_members_deferred",name(protocol),"More than eight declared methods; relevance selection requires review");return;}
            for(MethodDeclaration method:protocol.getMethods())collect(method,1,"return_protocol_method","Small returned-interface protocol; include member contracts");
        }catch(Exception|StackOverflowError e){gap("return_protocol_resolution_incomplete",name(entry),e.toString());}
    }
    @Override Map<String,Object> extract(JsonObject target)throws Exception {
        MethodDeclaration entry=null;
        if(target.get("method_name").getAsString().equals("<init>"))gap("constructor_target_not_supported",target.toString(),"Method targets only");
        else entry=find(target);
        if(entry!=null) {
            collect(entry,0,"method","Exact selected API contract");
            var type=entry.findAncestor(ClassOrInterfaceDeclaration.class);if(type.isPresent())collect(type.get(),0,"declaring_type","Declaring type requirements");
            ancestors(entry);returnProtocol(entry);
            while(!scans.isEmpty()){Scan scan=scans.remove();scanReferences(scan.node,scan.text,scan.depth,scan.role);}
        }
        gap("contract_selection_unverified",name(entry==null?new com.github.javaparser.ast.expr.NameExpr("missing"):entry),"Reference relevance is heuristic; no complete applicable-contract claim");
        return object("schema_version",2,"api",new Gson().fromJson(target,Map.class),"status",documentation.isEmpty()?"documentation_unavailable":"documentation_collected_with_gaps",
            "documentation",documentation,"implementation",Collections.emptyList(),"reference_edges",references,"selection_decisions",selections,"gaps",gaps,
            "budget",object("max_depth",maxDepth,"max_nodes",maxNodes,"max_chars",maxChars,"nodes",nodes,"included_chars",chars),"llm_requests",0,"approved_for_generation",false);
    }
}
