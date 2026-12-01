package edu.illinois.nondex.extensions.runtime;
public final class E04902f6321d3c565 {
 public static boolean enabled=true;
 // Fixture-only controls are separate from production disable/stock fallback.
 public static int fixtureMode=0;
 public static long eligible, choices, alternates, fallback;
 public static java.lang.reflect.Method[] apply(java.lang.reflect.Method[] result, Class<?> receiver) {
  if (!enabled || result==null || result.length<2 || !receiver.getName().startsWith("orderfixture.")) {
   fallback++; return edu.illinois.nondex.shuffling.ControlNondeterminism.shuffle(result);
  }
  eligible++;
  if (fixtureMode==1) return result;
  if (fixtureMode==2) { alternates++; return java.lang.ClassOrderingTransformation.perturb(result); }
  Boolean[] markers={Boolean.FALSE,Boolean.TRUE};
  edu.illinois.nondex.shuffling.ControlNondeterminism.shuffle(markers);
  choices++;
  if (markers[0].booleanValue()) { alternates++; return java.lang.ClassOrderingTransformation.perturb(result); }
  return result;
 }
}
