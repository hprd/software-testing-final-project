# P15 jscep: `X509Certificate.getSubjectDN()` implementation-specific Principal

Lead from the December 10 manual review of P15 escalations (receipt `e223d3d3af5f1e93d24a`,
`X509Certificate.getSubjectDN()` at `CertStoreInspectorTest.java:81`, lines 83-84 similar).

## Caller and contract

- The parameterized `CertStoreInspectorTest#example` (run through `DefaultCertStoreInspectorTest` and
  `HarmonyCertStoreInspectorTest`) loads certificates from a JKS store (JDK `X509CertImpl`) and asserts
  `assertEquals("CN=ca", ...getSubjectDN().getName())`.
- JDK 11 `X509Certificate.getSubjectDN()`: "Denigrated, replaced by getSubjectX500Principal(). This
  method returns the subject as an implementation specific Principal object, which should not be relied
  upon by portable code." `Principal.getName()` only "Returns the name of this principal."

## Variation and result

`patch/sun/security/x509/X509CertImpl.java` is the JDK 11.0.33 source with `getSubjectDN()` returning
a Principal named by the RFC 2253 canonical rendering of the same distinguished name
(`X500Principal.getName(CANONICAL)`, e.g. `cn=ca`). `run.sh` on both concrete test classes
(v330-014, `runs/20261210T035204Z/`):

| Configuration | Result |
| --- | --- |
| plain | OK (16 tests) |
| patched `getSubjectDN` | 16 failures, all `expected:<[CN]=ca...> but was:<[cn]=ca...>` at the subject-name assertions |
| plain recheck | OK (16 tests) |

16 parameterized cases of two test methods (8 parameters each). Stock NonDex never flagged them.

## Limits

- Standalone JDK patch, not a NonDex integration.
- Legality rests on "implementation specific Principal object". The canonical form is one rendering;
  the RFC 1779/2253 default renderings both give `CN=ca` for these names, so only a canonical or
  OID-style rendering changes the result. Report this as a moderate case.
