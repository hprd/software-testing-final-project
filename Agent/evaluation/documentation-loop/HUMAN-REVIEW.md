# Review the documentation classifications

These seven labels are provisional and were used during prompt development. A human reviewer can help most by checking the actual JDK documentation and the scope of each statement, including class-level, inherited and linked contracts. The exact source excerpts, API IDs, source passage IDs and JDK source hashes are in [CASES.json](CASES.json). The JDK 21 excerpts came from a legacy artifact without a verified documentation-artifact hash, so independently checking their source is especially useful.

| ID | Provisional label | Question to review |
| --- | --- | --- |
| `class_result` | Guarantee | Does the requirement cover each same-name/same-parameter method with a different return type, under the stated condition? |
| `class_empty` | Guarantee | Is an empty array required when the class or interface has no declared methods? |
| `class_order` | No guarantee | Is the order unspecified, and what still has to be preserved? |
| `collector_order` | Guarantee | Does `toList()` preserve the encounter order of an ordered stream? |
| `collector_mutability` | No guarantee | Which returned-list properties are expressly not guaranteed, and what other contracts constrain an implementation? |
| `findfirst_choice` | Permission | Is choosing any stream element allowed only when encounter order is absent? |
| `hashtable_mutation` | Undefined condition | Under the stated structural-modification condition, is the result undefined, and does that prohibit the modification? |

For each item, record whether the label is correct, the exact required condition and scope, any missing source or stronger receiver guarantee, and a valid and invalid behavior when useful. Flag ambiguous wording rather than forcing an answer. Independent examples involving empty results, nulls, exceptions, ordered sources and unknown concrete receivers would help build evaluation cases that were not used to tune the prompt.

For a concrete integration case, independently review the [Commons Lang collector witness](../../../experiments/classifying-nondeterministic-specification/evidence/uncovered-tolist-20261201/RESULTS.md): does an unmodifiable result preserve every applicable JDK 11 collector requirement, including characteristics and parallel reduction? Identify any relevant missing documentation before treating the witness as broadly valid.
