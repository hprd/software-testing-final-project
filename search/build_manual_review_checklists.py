#!/usr/bin/env python3
"""Build durable per-project human-review checklists from the frozen API lookup."""
import argparse
import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_LOOKUPS = ROOT / "Agent/results/exhaustive-api-inventory-20261201/test-api-lookups"
DEFAULT_OUTPUT = ROOT / "search/manual-review-20261208"
FIELDS = [
    "project", "selector", "sites", "files", "method_invocations", "constructors",
    "method_references", "example_file", "example_line", "review_status",
    "documentation_source", "call_assumption", "contract_comparison",
    "legal_perturbation", "nondex_result", "finding", "evidence",
]

# Human dispositions recorded in MANUAL-REVIEW-20261208.md. Keys are pinned
# project/API selectors, not model response IDs.
REVIEWED = {
    ("P03", "org.joda.time.LocalDateTime.centuryOfEra()"): (
        "reviewed_no_legal_variation", "Pinned Joda-Time source Javadoc", "Property represents century-of-era field",
        "@return says year-of-era, contradicted by implementation; documentation typo, no alternate semantics permitted",
        "none", "not_run", "no_new_finding", "search/MANUAL-REVIEW-20261208.md#dispositions"),
    ("P04", "com.cloudera.oryx.lambda.Functions.last()"): (
        "reviewed_no_legal_variation", "Pinned Oryx Javadoc/source", "Function returns second argument",
        "Documentation and implementation agree; returning first argument is prohibited",
        "none", "not_run", "no_new_finding", "search/MANUAL-REVIEW-20261208.md#dispositions"),
    ("P03", "org.joda.time.format.ISODateTimeFormat.hourMinuteSecondFraction()"): (
        "reviewed_no_legal_variation", "Pinned Joda-Time Javadoc/source", "Tests use formatter/parser at cited sites",
        "Three-digit formatting and parsing up to nine digits retaining first three are compatible statements",
        "none", "not_run", "no_new_finding", "search/MANUAL-REVIEW-20261208.md#dispositions"),
    ("P03", "org.joda.time.Instant.toMutableDateTimeISO()"): (
        "reviewed_no_legal_variation", "Pinned Joda-Time Javadoc/source", "Returns mutable DateTime for same millis",
        "Deprecated alias delegates to toMutableDateTime; deterministic and specified",
        "none", "not_run", "no_new_finding", "search/MANUAL-REVIEW-20261208.md#dispositions"),
    ("P14", "org.assertj.core.api.AbstractIterableAssert.usingFieldByFieldElementComparator()"): (
        "reviewed_no_legal_variation", "Pinned AssertJ Javadoc/source", "Tests deliberately select field/property comparison",
        "Comparator choice is explicit API configuration, not an unspecified choice",
        "none", "not_run", "no_new_finding", "search/MANUAL-REVIEW-20261208.md#dispositions"),
    ("P14", "org.assertj.core.api.AbstractListAssert.isSorted()"): (
        "reviewed_no_legal_variation", "Pinned AssertJ Javadoc/source", "Checks natural-order sortedness",
        "Natural ascending order is explicit; alternative comparison is not legal",
        "none", "not_run", "no_new_finding", "search/MANUAL-REVIEW-20261208.md#dispositions"),
    ("P03", "org.joda.time.base.AbstractInstant.isEqual(long)"): (
        "reviewed_no_legal_variation", "Pinned Joda-Time Javadoc/source", "Caller expects equality by millisecond",
        "Implementation compares millisecond equality; stale return-Javadoc says before",
        "none", "not_run", "no_new_finding", "search/MANUAL-REVIEW-20261208.md#dispositions"),
    ("P03", "org.joda.time.base.AbstractInstant.isEqualNow()"): (
        "reviewed_no_legal_variation", "Pinned Joda-Time Javadoc/source", "Caller expects equality with current millisecond",
        "Delegates to isEqual(currentTimeMillis); stale return-Javadoc says before",
        "none", "not_run", "no_new_finding", "search/MANUAL-REVIEW-20261208.md#dispositions"),
    ("P14", "org.assertj.core.api.AbstractIterableAssert.inHexadecimal()"): (
        "reviewed_no_legal_variation", "Pinned AssertJ Javadoc/source", "Configures hexadecimal failure rendering",
        "Explicit formatting configuration, not an unspecified result variation",
        "none", "not_run", "no_new_finding", "search/MANUAL-REVIEW-20261208.md#dispositions"),
    ("P03", "org.joda.time.chrono.GJChronology.getInstance()"): (
        "reviewed_no_legal_variation", "Pinned Joda-Time Javadoc/source", "No-arg factory is default zone; UTC factory is distinct",
        "Model conflated separate overloads; each factory's zone behavior is explicit",
        "none", "not_run", "no_new_finding", "search/MANUAL-REVIEW-20261208.md#dispositions"),
    ("S03", "com.fasterxml.jackson.core.util.ByteArrayBuilder.getClearAndRelease()"): (
        "reviewed_no_legal_variation", "Pinned Jackson Core Javadoc/source", "Tests retrieve accumulated bytes and release builder storage",
        "Documented compound behavior; no contract-permitted alternate found",
        "none", "not_run", "no_new_finding", "search/MANUAL-REVIEW-20261208.md#dispositions"),
    ("S03", "com.fasterxml.jackson.core.util.DefaultPrettyPrinter.withoutSpacesInObjectEntries()"): (
        "reviewed_no_legal_variation", "Pinned Jackson Core Javadoc/source", "Returns configured printer; tests exercise output formatting",
        "Same-instance versus new-instance behavior is explicitly conditional on existing configuration",
        "none", "not_run", "no_new_finding", "search/MANUAL-REVIEW-20261208.md#dispositions"),
    ("S03", "com.fasterxml.jackson.core.util.JsonRecyclerPools.newBoundedPool(int)"): (
        "reviewed_no_legal_variation", "Pinned Jackson Core Javadoc/source and pool tests", "Tests distinguish new pool from sharedBoundedPool",
        "@return shared-instance phrase is copy/paste typo; new factory allocates BoundedPool, shared factory returns GLOBAL",
        "none", "not_run", "no_new_finding", "search/MANUAL-REVIEW-20261208.md#dispositions"),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lookups", type=Path, default=DEFAULT_LOOKUPS)
    ap.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = ap.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    total = reviewed = 0
    summary = []
    for path in sorted(args.lookups.glob("[PS][0-9][0-9].csv")):
        project = path.stem
        existing_path = args.output / f"{project}.csv"
        existing = {}
        if existing_path.exists():
            with existing_path.open(newline="") as f:
                existing = {r["selector"]: r for r in csv.DictReader(f)}
        rows = []
        with path.open(newline="") as f:
            for source in csv.DictReader(f):
                total += 1
                if source["selector"] in existing:
                    saved = existing[source["selector"]]
                    rows.append(saved)
                    reviewed += saved["review_status"].startswith("reviewed_")
                    continue
                disposition = REVIEWED.get((project, source["selector"]))
                if disposition:
                    reviewed += 1
                status, docs, assumption, comparison, perturb, nondex, finding, evidence = disposition or (
                    "not_reviewed", "", "", "", "", "not_run", "undetermined", "")
                rows.append({
                    "project": project, **source, "review_status": status,
                    "documentation_source": docs, "call_assumption": assumption,
                    "contract_comparison": comparison, "legal_perturbation": perturb,
                    "nondex_result": nondex, "finding": finding, "evidence": evidence,
                })
        out = args.output / f"{project}.csv"
        with out.open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        summary.append({"project": project, "api_entries": len(rows),
                        "human_reviewed": sum(r["review_status"].startswith("reviewed_") for r in rows),
                        "remaining": sum(not r["review_status"].startswith("reviewed_") for r in rows),
                        "in_review": sum(r["review_status"] == "in_review" for r in rows),
                        "checklist": str(out.relative_to(ROOT))})
    with (args.output / "INDEX.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["project", "api_entries", "human_reviewed", "remaining", "in_review", "checklist"])
        writer.writeheader()
        writer.writerows(summary)
    print(f"entries={total} human_reviewed={reviewed} remaining={total-reviewed} projects={len(summary)}")


if __name__ == "__main__":
    main()
