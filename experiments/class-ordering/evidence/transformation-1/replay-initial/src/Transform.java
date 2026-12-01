import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import org.objectweb.asm.*;

/** Insert only a successful-return hook; retain original security checks and annotations. */
public final class Transform {
    public static void main(String[] args) throws Exception {
        byte[] original;
        try (InputStream in = Object.class.getModule().getResourceAsStream("java/lang/Class.class")) {
            original = in.readAllBytes();
        }
        ClassWriter writer = new ClassWriter(0);
        int[] matched = {0}, returns = {0};
        new ClassReader(original).accept(new ClassVisitor(Opcodes.ASM9, writer) {
            @Override
            public MethodVisitor visitMethod(int access, String name, String desc, String signature, String[] exceptions) {
                MethodVisitor visitor = super.visitMethod(access, name, desc, signature, exceptions);
                if (!name.equals("getDeclaredMethods") || !desc.equals("()[Ljava/lang/reflect/Method;")) return visitor;
                matched[0]++;
                return new MethodVisitor(Opcodes.ASM9, visitor) {
                    @Override
                    public void visitInsn(int opcode) {
                        if (opcode == Opcodes.ARETURN) {
                            returns[0]++;
                            super.visitVarInsn(Opcodes.ALOAD, 0);
                            super.visitMethodInsn(Opcodes.INVOKESTATIC, "java/lang/ClassOrderingWitness", "reverse",
                                    "([Ljava/lang/reflect/Method;Ljava/lang/Class;)[Ljava/lang/reflect/Method;", false);
                        }
                        super.visitInsn(opcode);
                    }
                    @Override
                    public void visitMaxs(int stack, int locals) { super.visitMaxs(stack + 1, locals); }
                };
            }
        }, 0);
        if (matched[0] != 1 || returns[0] != 1) throw new AssertionError("Unexpected target bytecode shape");
        Path destination = Path.of(args[0], "java/lang/Class.class");
        Files.createDirectories(destination.getParent());
        Files.write(destination, writer.toByteArray());
        System.out.println("TRANSFORMED java.lang.Class.getDeclaredMethods: methods=1 return_hooks=1");
    }
}
