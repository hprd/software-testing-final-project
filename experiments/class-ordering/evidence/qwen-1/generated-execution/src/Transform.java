import org.objectweb.asm.*;

import java.io.*;
import java.nio.file.*;

public final class Transform {
    public static void main(String[] args) throws Exception {
        if (args.length != 1) {
            throw new RuntimeException("Exactly one argument required: output path");
        }
        String outputPath = args[0];
        byte[] originalClassBytes = Files.readAllBytes(Paths.get("java/lang/Class.class"));
        ClassReader reader = new ClassReader(originalClassBytes);
        ClassWriter writer = new ClassWriter(ClassWriter.COMPUTE_MAXS | ClassWriter.COMPUTE_FRAMES);
        ClassVisitor visitor = new ClassVisitor(Opcodes.ASM9, writer) {
            @Override
            public MethodVisitor visitMethod(int access, String name, String descriptor, String signature, String[] exceptions) {
                if ("getDeclaredMethods".equals(name) && "()Ljava/lang/reflect/Method;".equals(descriptor)) {
                    return new MethodVisitor(Opcodes.ASM9, super.visitMethod(access, name, descriptor, signature, exceptions)) {
                        @Override
                        public void visitInsn(int opcode) {
                            if (opcode == Opcodes.ARETURN) {
                                // Inject call to ClassOrderingWitness.reverse(result, this)
                                mv.visitVarInsn(Opcodes.ALOAD, 0); // Load 'this'
                                mv.visitInsn(Opcodes.DUP); // Duplicate 'this' for the second argument
                                mv.visitMethodInsn(Opcodes.INVOKESTATIC, "java/lang/ClassOrderingWitness", "reverse", "([Ljava/lang/reflect/Method;Ljava/lang/Class;)[Ljava/lang/reflect/Method;", false);
                            }
                            super.visitInsn(opcode);
                        }
                    };
                }
                return super.visitMethod(access, name, descriptor, signature, exceptions);
            }
        };
        reader.accept(visitor, 0);
        byte[] transformedClassBytes = writer.toByteArray();
        Path outputDir = Paths.get(outputPath).getParent();
        Files.createDirectories(outputDir);
        Files.write(Paths.get(outputPath), transformedClassBytes);
    }
}