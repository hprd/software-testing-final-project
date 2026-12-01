package orderfixture;

import edu.illinois.nondex.extensions.ExtensionEntry;
import edu.illinois.nondex.extensions.ExtensionRuntime;
import java.lang.reflect.*;
import java.nio.file.*;
import java.security.Permission;
import java.util.*;
import edu.illinois.nondex.common.NonDex;
import edu.illinois.nondex.shuffling.ControlNondeterminism;

/** Companion controls, independent of the unchanged generated transformation. */
public final class RegistryProbe {
    static ExtensionEntry entryCache;
    static ExtensionEntry entry() {
        if (entryCache != null) return entryCache;
        try { entryCache = ExtensionRuntime.find("class-declared-methods-reversal-v1"); }
        catch (IllegalArgumentException notComposed) {
            entryCache = new ExtensionEntry("inert-stock-control", false, null, -1, null, -1, false) {
                protected Object alternate(Object original) { throw new AssertionError("inert"); }
            };
        }
        return entryCache;
    }
    public static class Parent { public void inherited() {} }
    public static class Subject extends Parent {
        public int first; protected int second; private int third;
        static { int unused=1; }
        public void alpha() {} protected void beta() {} void gamma() {} private void delta() {}
    }
    public static class Empty {}
    public interface EmptyInterface {}
    public interface Contract { void alpha(); void beta(); }
    public static class Generic<T> { public T value() { return null; } }
    public static class Bridge extends Generic<String> { public String value() { return "value"; } }
    static void check(boolean ok,String why) { if(!ok) throw new AssertionError(why); }
    static List<String> keys(Method[] methods) {
        List<String> keys=new ArrayList<>();
        for(Method m:methods) keys.add(m.getDeclaringClass().getName()+"#"+m.getName()+":"+m.getReturnType().getName()+":"+m.getModifiers());
        return keys;
    }
    static List<String> sorted(Method[] methods) { List<String> k=keys(methods);Collections.sort(k);return k; }
    static void contents() throws Exception {
        Method[] first=Subject.class.getDeclaredMethods();check(first.length==4,"contents count");
        int access=0;Set<String> names=new HashSet<>();
        for(Method m:first) {
            check(m.getDeclaringClass()==Subject.class,"inherited member");names.add(m.getName());
            int flags=m.getModifiers()&(Modifier.PUBLIC|Modifier.PROTECTED|Modifier.PRIVATE);
            access|=flags==0?8:flags;
        }
        check(access==15 && names.equals(new HashSet<>(Arrays.asList("alpha","beta","gamma","delta"))),"access/exclusions");
        List<String> membership=sorted(first);
        for(int i=0;i<20;i++)check(sorted(Subject.class.getDeclaredMethods()).equals(membership),"content/multiplicity");
        first[0].setAccessible(true);first[0]=null;
        for(Method m:Subject.class.getDeclaredMethods())check(m!=null&&!m.isAccessible(),"cache/copy flags");
        for(Class<?> c:new Class<?>[]{Empty.class,EmptyInterface.class,Subject[].class,int[].class,
            boolean.class,byte.class,char.class,short.class,int.class,long.class,float.class,double.class,void.class})
            check(c.getDeclaredMethods().length==0,"empty/special case "+c);
        Method[] bridge=Bridge.class.getDeclaredMethods();
        check(bridge.length==2 && bridge[0].getName().equals("value") && bridge[1].getName().equals("value") &&
            bridge[0].getReturnType()!=bridge[1].getReturnType() && bridge[0].isBridge()!=bridge[1].isBridge(),"bridge/return types");
        check(Contract.class.getDeclaredMethods().length==2,"interface methods");
        Method[] duplicate={bridge[0],bridge[0],bridge[1]};
        check(java.lang.ClassOrderingTransformation.perturb(duplicate)==duplicate &&
            duplicate[0]==bridge[1]&&duplicate[1]==bridge[0]&&duplicate[2]==bridge[0],"exact references and duplicates");
    }
    static void paired() throws Exception {
        entry().fixtureMode=1;
        List<String> original=keys(Subject.class.getDeclaredMethods());long choices=entry().choices;
        entry().fixtureMode=2;
        List<String> alternative=keys(Subject.class.getDeclaredMethods());
        List<String> reversed=new ArrayList<>(original);Collections.reverse(reversed);
        check(alternative.equals(reversed)&&!alternative.equals(original),"paired reversal");
        boolean failed=false;
        try { check(keys(Subject.class.getDeclaredMethods()).equals(original),"EXPECTED_ORDER_DEPENDENCY"); }
        catch(AssertionError expected) { if(!expected.getMessage().equals("EXPECTED_ORDER_DEPENDENCY"))throw expected; failed=true; }
        check(failed,"order-dependent consumer did not fail");
        entry().fixtureMode=1;
        check(keys(Subject.class.getDeclaredMethods()).equals(original),"paired disabled recheck");
        check(entry().choices==choices,"forced validation mode consumed seeded choice");
        entry().fixtureMode=2;contents();
        System.out.println("PAIRED_CONTENTS_SECURITY_READY");
    }
    static void trace(String kind) {
        entry().fixtureMode=1;
        List<String> original=keys(Subject.class.getDeclaredMethods());
        List<String> reverse=new ArrayList<>(original);Collections.reverse(reverse);
        entry().fixtureMode=0;
        if(kind.equals("disabled")) entry().enabled=false;
        Class<?> target=kind.equals("outside")?String.class:Subject.class;
        // Warm initialization outside the measured trace; no separate NonDex instance.
        ControlNondeterminism.shuffle(new Boolean[]{Boolean.FALSE,Boolean.TRUE});
        NonDex nd=NonDex.getInstance();long p=nd.getPossibleExplorations(),a=nd.getActualExplorations();
        long eligible=entry().eligible,choices=entry().choices,alternates=entry().alternates;
        StringBuilder decisions=new StringBuilder();
        for(int i=0;i<24;i++) {
            long prior=entry().alternates;
            Method[] result=target.getDeclaredMethods();
            if(kind.equals("seeded")) {
                boolean alternate=entry().alternates!=prior;
                check(keys(result).equals(alternate?reverse:original),"seeded chosen behavior mismatch");
                decisions.append(alternate?'1':'0');
            } else check(result.length>=4,"stock fallback lost contents");
        }
        long pd=nd.getPossibleExplorations()-p,ad=nd.getActualExplorations()-a;
        check(pd==24,"expected one opportunity per target call, got "+pd);
        boolean excluded=Boolean.getBoolean("probe.excluded");
        check(ad==(excluded?0:24),"filter/range attribution mismatch: "+ad);
        if(kind.equals("seeded")) {
            check(entry().eligible-eligible==24 && entry().choices-choices==24,"choice/eligibility count");
            if(excluded)check(entry().alternates==alternates,"excluded choice invoked payload");
            if(System.getProperty("nondexMode").equals("ONE"))check(decisions.chars().distinct().count()==1,"ONE mode did not repeat choice");
        } else check(entry().eligible==eligible && entry().choices==choices,"fallback consumed external choice");
        System.out.println("TRACE kind="+kind+" opportunities="+pd+" explorations="+ad+" decisions="+decisions);
    }
    static void builtins() {
        Subject.class.getDeclaredFields();ControlNondeterminism.shuffle(new Boolean[]{Boolean.FALSE,Boolean.TRUE});
        NonDex nd=NonDex.getInstance();int p=nd.getPossibleExplorations(),a=nd.getActualExplorations();
        for(int i=0;i<24;i++)check(Subject.class.getDeclaredFields().length==3,"unrelated builtin contents");
        check(nd.getPossibleExplorations()-p==24 && nd.getActualExplorations()-a==24,"unrelated builtin no longer active");
        System.out.println("UNRELATED_STOCK_BUILTIN_PASSED opportunities=24 explorations=24");
    }
    static class Deny extends SecurityManager {
        final boolean members;int denials;
        Deny(boolean members) {this.members=members;}
        public void checkPermission(Permission p) {
            if(members && p instanceof RuntimePermission && p.getName().equals("accessDeclaredMembers")) {
                denials++;throw new SecurityException("MEMBER_DENIAL");
            }
        }
        public void checkPackageAccess(String p) {
            if(!members && p.equals("orderfixture")) { denials++;throw new SecurityException("PACKAGE_DENIAL"); }
        }
    }
    static class IsolatedLoader extends ClassLoader {
        IsolatedLoader(){super(null);}
        Class<?> define(byte[] bytes){return defineClass("orderfixture.IsolatedTarget",bytes,0,bytes.length);}
    }
    static void security(boolean members,String path)throws Exception {
        Class<?> target=members?String.class:new IsolatedLoader().define(Files.readAllBytes(Path.of(path)));
        target.getDeclaredMethods();Deny deny=new Deny(members);
        // Resolve permission-check dependencies before installing the manager.
        // Loading them inside the check re-enters stock NonDex CHM instrumentation.
        deny.checkPermission(new RuntimePermission("fixtureWarmup"));deny.checkPackageAccess("java.lang");
        System.setSecurityManager(deny);
        long count=entry().eligible+entry().fallback;boolean caught=false;
        try{target.getDeclaredMethods();}catch(SecurityException expected){caught=expected.getMessage().equals(members?"MEMBER_DENIAL":"PACKAGE_DENIAL");}
        finally{System.setSecurityManager(null);}
        check(caught&&deny.denials==1,"wrong security branch");
        check(entry().eligible+entry().fallback==count,"denied call reached return hook");
        System.out.println("SECURITY_PASSED branch="+(members?"members":"package")+" hook_delta=0");
    }
    public static void main(String[] args)throws Exception {
        switch(args[0]) {
            case "paired":paired();break;
            case "plain":contents();System.out.println("PLAIN_CONTRACT_CONTROLS_PASSED");break;
            case "seeded":case "disabled":case "outside":case "stock":trace(args[0]);break;
            case "builtins":builtins();break;
            case "members":security(true,null);break;
            case "package":security(false,args[1]);break;
            default:throw new IllegalArgumentException(args[0]);
        }
    }
}
