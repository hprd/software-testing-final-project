import java.io.InputStream;
import java.nio.file.*;
import java.util.*;
import java.util.zip.*;
import java.io.StringWriter;
import java.io.PrintWriter;
import org.objectweb.asm.*;
import org.objectweb.asm.tree.*;
import org.objectweb.asm.util.*;

/** External companion: inspect/compose generated artifacts, never NonDex sources. */
public final class RegistryInstrumenter {
    static final String STOCK = "edu/illinois/nondex/shuffling/ControlNondeterminism";
    static final String SHUFFLE = "([Ljava/lang/Object;)[Ljava/lang/Object;";
    static byte[] bytes(String jar, String owner) throws Exception {
        try (ZipFile zip = new ZipFile(jar)) {
            ZipEntry e = zip.getEntry(owner + ".class");
            if (e != null) return zip.getInputStream(e).readAllBytes();
        }
        try (InputStream in = Object.class.getModule().getResourceAsStream(owner + ".class")) {
            if (in == null) throw new IllegalArgumentException("Missing java.base class " + owner);
            return in.readAllBytes();
        }
    }
    static ClassNode node(byte[] b) { ClassNode n = new ClassNode(); new ClassReader(b).accept(n,0); return n; }
    static MethodNode target(ClassNode n, String name, String desc) {
        List<MethodNode> found = new ArrayList<>();
        for (MethodNode m : n.methods) if (m.name.equals(name) && m.desc.equals(desc)) found.add(m);
        if (found.size() != 1) throw new IllegalArgumentException("Exact target method count: " + found.size());
        MethodNode m = found.get(0);
        if ((m.access & (Opcodes.ACC_STATIC|Opcodes.ACC_NATIVE|Opcodes.ACC_ABSTRACT)) != 0)
            throw new IllegalArgumentException("Only concrete instance methods supported");
        return m;
    }
    static boolean stock(AbstractInsnNode n) {
        if (!(n instanceof MethodInsnNode)) return false;
        MethodInsnNode m = (MethodInsnNode)n;
        return m.getOpcode()==Opcodes.INVOKESTATIC && m.owner.equals(STOCK) && m.name.equals("shuffle") && m.desc.equals(SHUFFLE);
    }
    static AbstractInsnNode previous(AbstractInsnNode n) {
        do { n=n.getPrevious(); } while (n!=null && n.getOpcode()<0);
        return n;
    }
    static String trace(MethodNode m) {
        Textifier t=new Textifier();m.accept(new TraceMethodVisitor(t));
        StringWriter w=new StringWriter();t.print(new PrintWriter(w));return w.toString();
    }
    public static void main(String[] a) throws Exception {
        if (a[0].equals("helper")) {
            ClassNode n=node(Files.readAllBytes(Path.of(a[1])));
            if (!n.name.equals(a[2])) throw new IllegalArgumentException("Helper owner mismatch");
            long count=n.methods.stream().filter(m->m.name.equals(a[3]) && m.desc.equals(a[4]) &&
                (m.access & (Opcodes.ACC_PUBLIC|Opcodes.ACC_STATIC))==(Opcodes.ACC_PUBLIC|Opcodes.ACC_STATIC)).count();
            if(count!=1) throw new IllegalArgumentException("Missing public static helper interface");
            System.out.println("HELPER_INTERFACE_VERIFIED");return;
        }
        ClassNode n=node(bytes(a[1],a[2]));MethodNode m=target(n,a[3],a[4]);
        Type ret=Type.getReturnType(m.desc);
        if (ret.getSort()!=Type.ARRAY || ret.getDimensions()!=1 || ret.getElementType().getSort()!=Type.OBJECT)
            throw new IllegalArgumentException("Only one-dimensional reference-array returns supported");
        int returns=0, hooks=0, allHooks=0;
        for (AbstractInsnNode i : m.instructions) {
            if(i.getOpcode()==Opcodes.ARETURN) returns++;
            if(stock(i)) hooks++;
            if(i instanceof MethodInsnNode && ((MethodInsnNode)i).owner.startsWith("edu/illinois/nondex/")) allHooks++;
        }
        if(a[0].equals("inspect")) {
            System.out.println("{\"returns\":"+returns+",\"stock_hooks\":"+hooks+",\"all_nondex_calls\":"+allHooks+",\"method_count\":1}");return;
        }
        String policy=a[5], adapter=a[6];int expected=Integer.parseInt(a[7]);
        if(returns!=expected) throw new IllegalArgumentException("Return-hook count mismatch");
        if(policy.equals("replace_exact_stock_hook")) {
            if(hooks!=expected || allHooks!=hooks) throw new IllegalArgumentException("Ambiguous/missing stock hook");
        } else if(!policy.equals("add_uncovered") || allHooks!=0) throw new IllegalArgumentException("Stock overlap or unsupported policy");
        Map<String,String> untouched=new TreeMap<>();
        for(MethodNode other:n.methods) if(other!=m) untouched.put(other.name+other.desc,trace(other));
        String dispatch="("+ret.getDescriptor()+"Ljava/lang/Class;)"+ret.getDescriptor();
        for(AbstractInsnNode i:m.instructions.toArray()) {
            if(i.getOpcode()!=Opcodes.ARETURN) continue;
            if(policy.equals("replace_exact_stock_hook")) {
                AbstractInsnNode cast=previous(i), call=previous(cast);
                if(!(cast instanceof TypeInsnNode) || cast.getOpcode()!=Opcodes.CHECKCAST ||
                    !((TypeInsnNode)cast).desc.equals(ret.getInternalName()) || !stock(call))
                    throw new IllegalArgumentException("Expected exact stock shuffle/cast/return pattern");
                m.instructions.insertBefore(call,new VarInsnNode(Opcodes.ALOAD,0));
                MethodInsnNode c=(MethodInsnNode)call;c.owner=adapter;c.name="apply";c.desc=dispatch;
            } else {
                InsnList insert=new InsnList();insert.add(new VarInsnNode(Opcodes.ALOAD,0));
                insert.add(new MethodInsnNode(Opcodes.INVOKESTATIC,adapter,"apply",dispatch,false));m.instructions.insertBefore(i,insert);
            }
        }
        ClassWriter w=new ClassWriter(ClassWriter.COMPUTE_MAXS);n.accept(w);byte[] result=w.toByteArray();
        new ClassReader(result).accept(new CheckClassAdapter(new ClassWriter(0)),0);
        ClassNode after=node(result);
        for(MethodNode other:after.methods) if(!(other.name.equals(m.name)&&other.desc.equals(m.desc)))
            if(!trace(other).equals(untouched.remove(other.name+other.desc))) throw new IllegalStateException("Unrelated method changed");
        if(!untouched.isEmpty()) throw new IllegalStateException("Unrelated method removed");
        int actual=0,remaining=0;
        for(AbstractInsnNode i:target(after,a[3],a[4]).instructions) {
            if(stock(i)) remaining++;
            if(i instanceof MethodInsnNode && ((MethodInsnNode)i).owner.equals(adapter)) actual++;
        }
        if(actual!=expected || remaining!=0) throw new IllegalStateException("Composition verification failed");
        Files.write(Path.of(a[8]),result);
        System.out.println("{\"extension_hooks\":"+actual+",\"remaining_stock_hooks\":"+remaining+",\"unrelated_methods_verified\":"+(after.methods.size()-1)+"}");
    }
}
