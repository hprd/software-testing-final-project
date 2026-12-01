package orderfixture;

import java.lang.ClassOrderingWitness;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

/** Compare one cached Class result within one JVM; cross-JVM order is unspecified. */
public final class PairedControls {
    public static void main(String[] args) throws Exception {
        ClassOrderingWitness.enabled = false;
        List<String> baseline = Controls.keys(Controls.Subject.class.getDeclaredMethods(), false);
        Path baselineFile = Path.of("baseline-order.txt");
        Files.write(baselineFile, baseline);
        Controls.order(baselineFile);
        long reversals = ClassOrderingWitness.reversals;
        ClassOrderingWitness.enabled = true;
        List<String> changed = Controls.keys(Controls.Subject.class.getDeclaredMethods(), false);
        List<String> expected = new ArrayList<>(baseline);
        Collections.reverse(expected);
        Controls.check(changed.equals(expected) && !changed.equals(baseline), "same-JVM exact reversal not observed");
        Controls.check(ClassOrderingWitness.reversals == reversals + 1, "same-JVM hook count mismatch");
        boolean caught = false;
        try {
            Controls.order(baselineFile);
        } catch (AssertionError failure) {
            if (!failure.getMessage().startsWith("EXPECTED_ORDER_DEPENDENCY")) throw failure;
            caught = true;
            System.out.println("EXPECTED_ORDER_DEPENDENCY_OBSERVED");
        }
        Controls.check(caught, "constructed order-dependent assertion did not fail");
        ClassOrderingWitness.enabled = false;
        List<String> recheck = Controls.keys(Controls.Subject.class.getDeclaredMethods(), false);
        Controls.check(recheck.equals(baseline), "disabled same-JVM recheck changed cached order");
        Controls.check(ClassOrderingWitness.reversals == reversals + 2, "disabled recheck invoked transformation");
        Controls.order(baselineFile);
        Files.write(Path.of("perturbed-order.txt"), changed);
        Files.write(Path.of("baseline-recheck-order.txt"), recheck);
        System.out.println("SAME_JVM_BASELINE_PERTURBATION_RECHECK_PASSED");
    }
}
