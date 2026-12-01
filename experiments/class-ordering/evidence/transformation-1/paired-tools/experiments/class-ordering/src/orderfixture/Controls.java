package orderfixture;

import java.lang.ClassOrderingWitness;
import java.lang.reflect.Method;
import java.lang.reflect.Modifier;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.Permission;
import java.util.*;

public final class Controls {
    public static class Parent { public void inherited() {} }
    public static class Subject extends Parent {
        static { int unused = 1; }
        public void alpha() {}
        protected void beta() {}
        void gamma() {}
        private void delta() {}
    }
    public static class Empty {}
    public interface EmptyInterface {}
    public interface Contract { void alpha(); void beta(); }
    public static class Singleton { public void only() {} }
    public static class Generic<T> { public T value() { return null; } }
    public static class Bridge extends Generic<String> {
        @Override public String value() { return "value"; }
    }
    public static final class Deny extends SecurityManager {
        final boolean members;
        int denials;
        Deny(boolean members) { this.members = members; }
        @Override public void checkPermission(Permission permission) {
            if (members && permission instanceof RuntimePermission && permission.getName().equals("accessDeclaredMembers")) {
                denials++;
                throw new SecurityException("WITNESS_MEMBER_DENIAL");
            }
        }
        @Override public void checkPackageAccess(String pkg) {
            if (!members && pkg.equals("orderfixture")) {
                denials++;
                throw new SecurityException("WITNESS_PACKAGE_DENIAL");
            }
        }
    }
    public static class IsolatedLoader extends ClassLoader {
        final byte[] bytes;
        IsolatedLoader(byte[] bytes) { super(null); this.bytes = bytes; }
        Class<?> defineTarget() { return defineClass("orderfixture.IsolatedTarget", bytes, 0, bytes.length); }
    }

    static void check(boolean condition, String message) {
        if (!condition) throw new AssertionError(message);
    }
    static String key(Method method) {
        return method.getDeclaringClass().getName() + "#" + method.getName() +
                Arrays.toString(method.getParameterTypes()) + ":" + method.getReturnType().getName() +
                ":" + method.getModifiers() + ":bridge=" + method.isBridge() + ":synthetic=" + method.isSynthetic();
    }
    static List<String> keys(Method[] methods, boolean sorted) {
        List<String> result = new ArrayList<>();
        for (Method method : methods) result.add(key(method));
        if (sorted) Collections.sort(result);
        return result;
    }

    public static void main(String[] args) throws Exception {
        switch (args[0]) {
            case "snapshot": snapshot(Path.of(args[1])); break;
            case "controls": controls(args[1].equals("patched")); break;
            case "order": order(Path.of(args[1])); break;
            case "members": security(true, null); break;
            case "package": security(false, Path.of(args[1])); break;
            default: throw new IllegalArgumentException(args[0]);
        }
    }

    static void snapshot(Path output) throws Exception {
        Files.write(output, keys(Subject.class.getDeclaredMethods(), false));
        System.out.println("SNAPSHOT_SAVED");
    }

    static void order(Path expectedFile) throws Exception {
        List<String> expected = Files.readAllLines(expectedFile);
        List<String> actual = keys(Subject.class.getDeclaredMethods(), false);
        if (!expected.equals(actual)) throw new AssertionError("EXPECTED_ORDER_DEPENDENCY expected=" + expected + " actual=" + actual);
        System.out.println("ORDER_BASELINE_PASSED");
    }

    static void controls(boolean patched) throws Exception {
        long before = ClassOrderingWitness.calls;
        Method[] first = Subject.class.getDeclaredMethods();
        check(first.length == 4, "wrong declared-method count");
        check(patched ? ClassOrderingWitness.calls > before : ClassOrderingWitness.calls == 0, "hook activation mismatch");
        Set<String> names = new HashSet<>();
        Set<Integer> access = new HashSet<>();
        for (Method method : first) {
            names.add(method.getName());
            access.add(method.getModifiers() & (Modifier.PUBLIC | Modifier.PROTECTED | Modifier.PRIVATE));
            check(method.getDeclaringClass() == Subject.class, "inherited method included");
            check(!method.getName().equals("<clinit>") && !method.getName().equals("<init>"), "initializer/constructor included");
        }
        check(names.equals(new HashSet<>(Arrays.asList("alpha", "beta", "gamma", "delta"))), "wrong method names");
        check(access.size() == 4, "access levels lost");
        List<String> membership = keys(first, true);
        for (int i = 0; i < 24; i++) check(keys(Subject.class.getDeclaredMethods(), true).equals(membership), "content/multiplicity changed");
        List<String> nextOrder = keys(Subject.class.getDeclaredMethods(), false);
        check(nextOrder.equals(keys(first, false)), "cache order toggles between calls");
        Method privateMethod = Subject.class.getDeclaredMethod("delta");
        privateMethod.setAccessible(true);
        first[0] = null;
        for (Method method : Subject.class.getDeclaredMethods()) {
            check(method != null, "caller array mutation leaked into cache");
            check(!method.isAccessible(), "accessible flag leaked across Method copies");
        }
        for (Class<?> type : new Class<?>[]{Empty.class, EmptyInterface.class, Subject[].class, int[].class,
                boolean.class, byte.class, char.class, short.class, int.class, long.class, float.class, double.class, void.class}) {
            long calls = ClassOrderingWitness.calls;
            check(type.getDeclaredMethods().length == 0, "empty-result rule violated: " + type);
            check(!patched || ClassOrderingWitness.calls == calls + 1, "empty result missed hook");
        }
        check(Singleton.class.getDeclaredMethods().length == 1, "singleton changed");
        check(Contract.class.getDeclaredMethods().length == 2, "interface methods lost");
        Method[] bridge = Bridge.class.getDeclaredMethods();
        check(bridge.length == 2, "bridge or distinct-return method lost");
        check(bridge[0].getName().equals("value") && bridge[1].getName().equals("value"), "bridge names changed");
        check(!bridge[0].getReturnType().equals(bridge[1].getReturnType()), "return types collapsed");
        check(bridge[0].isBridge() != bridge[1].isBridge(), "bridge identity lost");
        // Direct helper check: exact references and duplicate multiplicity survive.
        Method[] duplicate = {bridge[0], bridge[0], bridge[1]};
        ClassOrderingWitness.reverse(duplicate, Bridge.class);
        check(duplicate[0] == bridge[1] && duplicate[1] == bridge[0] && duplicate[2] == bridge[0], "helper lost references/multiplicity");
        Method[] outside = orderfixturex.Outside.class.getDeclaredMethods();
        Method[] unchanged = outside.clone();
        long reversals = ClassOrderingWitness.reversals;
        check(ClassOrderingWitness.reverse(outside, orderfixturex.Outside.class) == outside,
                "out-of-scope result array identity changed");
        check(Arrays.equals(outside, unchanged) && ClassOrderingWitness.reversals == reversals,
                "package-prefix boundary violated: orderfixturex is outside orderfixture.");
        System.out.println("CONTRACT_CONTROLS_PASSED mode=" + (patched ? "patched" : "unmodified") +
                " calls=" + ClassOrderingWitness.calls + " reversals=" + ClassOrderingWitness.reversals);
    }

    static void security(boolean members, Path isolatedBytes) throws Exception {
        // Use bootstrap String for member denial and a sibling loader for package denial.
        Class<?> target = members ? String.class : new IsolatedLoader(Files.readAllBytes(isolatedBytes)).defineTarget();
        target.getDeclaredMethods(); // Load/link dependencies before installing the security manager.
        Deny deny = new Deny(members);
        System.setSecurityManager(deny);
        long before = ClassOrderingWitness.calls;
        boolean denied = false;
        try {
            target.getDeclaredMethods();
        } catch (SecurityException expected) {
            denied = expected.getMessage().equals(members ? "WITNESS_MEMBER_DENIAL" : "WITNESS_PACKAGE_DENIAL");
        } finally {
            System.setSecurityManager(null);
        }
        check(denied && deny.denials == 1, "expected access-denial branch was not reached");
        check(ClassOrderingWitness.calls == before, "unsuccessful call reached return hook");
        System.out.println("SECURITY_DENIAL_PASSED branch=" + (members ? "members" : "package") + " hook_delta=0");
    }
}
