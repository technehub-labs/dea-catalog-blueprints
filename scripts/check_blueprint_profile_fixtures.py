"""Research-only semantic fixture runner for the proposed Blueprint catalogue profile.

This runner exercises V2/V3 rule mechanics against synthetic source snapshots.
It is not an upstream-schema validator, canonical catalogue validator, or
profile-activation gate. No network resolution is performed.
"""
from __future__ import annotations

import copy
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUITE_PATH = ROOT / "tests" / "fixtures" / "blueprint-profile" / "fixture-suite.json"
COMMIT_SHA = re.compile(r"^[0-9a-f]{40}$")
DEFERRAL_FIELDS = {
    "approval_reference", "authorising_role", "rationale",
    "scope", "review_condition", "approved_at",
}


def _merge(base, override):
    """Recursive object merge; arrays and scalar values are replaced."""
    result = copy.deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = _merge(result[key], value)
        else:
            result[key] = copy.deepcopy(value)
    return result


def materialize_case(suite: dict, case: dict) -> dict:
    return _merge(suite["baseline"], case.get("overrides", {}))


def validate_fixture(data: dict) -> dict:
    candidate = data["candidate"]
    candidate_id = candidate.get("id", "")
    patterns = candidate.get("composition_patterns", [])
    relationships = data.get("relationships", [])
    sources = data.get("sources", {})
    findings: set[str] = set()
    blockers: set[str] = set()

    # V0 dependency-integrity mechanics. These are deliberately local flags;
    # the runner never fetches schemas, commits, tags, or source repositories.
    dependency = data.get("dependency_integrity", {})
    if dependency.get("artifact_blob_verified") is not True:
        blockers.add("DEP-001")
    if dependency.get("schema_ref_resolution") != "local-approved-closure":
        blockers.add("DEP-002")
    if blockers:
        return {"status": "block", "rule_ids": sorted(blockers)}

    # V2 identity and Blueprint-to-Architecture-Pattern composition.
    if candidate_id.startswith(("BLU-CAND-", "BLU-LEG-")):
        findings.add("ID-001")
    if not patterns:
        findings.update(("CMP-001", "CMP-003"))

    pattern_ids = [p.get("entity_id") for p in patterns]
    if len(pattern_ids) != len(set(pattern_ids)):
        findings.add("CMP-004")

    edge_keys = [
        (r.get("source"), r.get("target"), r.get("predicate"))
        for r in relationships if r.get("predicate") == "composes"
    ]
    if len(edge_keys) != len(set(edge_keys)):
        findings.add("CMP-004")

    for pattern in patterns:
        ap_id = pattern.get("entity_id")
        resolved = any(
            item.get("entity_type") == "ArchitecturePattern"
            and item.get("entity_id") == ap_id
            and item.get("repository") == pattern.get("repository")
            and item.get("source_pin") == pattern.get("source_pin")
            for item in sources.get("architecture_patterns", [])
        )
        if not resolved:
            findings.add("CMP-002")
        outgoing = any(
            edge.get("source") == candidate_id
            and edge.get("target") == ap_id
            and edge.get("predicate") == "composes"
            for edge in relationships
        )
        if not outgoing:
            findings.add("CMP-003")

    # V3 typed references and source provenance.
    for reference in candidate.get("external_catalogue_references", []):
        required = ("entity_type", "entity_id", "repository", "source_pin", "verification_status")
        if any(not reference.get(field) for field in required):
            findings.add("REF-001")
        if not COMMIT_SHA.fullmatch(str(reference.get("source_pin", ""))):
            findings.add("REF-001")

        if reference.get("verification_status") == "deferred":
            deferral = reference.get("deferral")
            if not isinstance(deferral, dict) or not DEFERRAL_FIELDS.issubset(deferral):
                findings.add("REF-005")
            if reference.get("verification_status") == "verified":
                findings.add("REF-005")

        resolved = next((
            item for item in sources.get("external_entities", [])
            if item.get("repository") == reference.get("repository")
            and item.get("entity_id") == reference.get("entity_id")
            and item.get("source_pin") == reference.get("source_pin")
        ), None)
        if reference.get("verification_status") == "verified":
            if resolved is None or resolved.get("entity_type") != reference.get("entity_type"):
                findings.add("REF-002")

        if (
            not reference.get("source_lifecycle_status")
            or not reference.get("source_approval_status")
            or reference.get("approval_inferred_from_lifecycle") is True
        ):
            findings.add("REF-003")

    # Local traceability and evidence provenance.
    scenario_ids = {s.get("scenario_id") for s in candidate.get("scenarios", [])}
    view_ids = {v.get("view_id") for v in candidate.get("architecture_views", [])}
    decision_ids = {d.get("decision_id") for d in candidate.get("decisions", [])}
    evidence_items = candidate.get("evidence", [])
    evidence_ids = {e.get("evidence_id") for e in evidence_items}

    for pattern in patterns:
        if any(value not in scenario_ids for value in pattern.get("scenario_ids", [])):
            findings.add("TRC-001")
        if any(value not in view_ids for value in pattern.get("view_ids", [])):
            findings.add("TRC-001")

    for scenario in candidate.get("scenarios", []):
        if (
            any(value not in evidence_ids for value in scenario.get("evidence_ids", []))
            or any(value not in view_ids for value in scenario.get("view_ids", []))
            or any(value not in decision_ids for value in scenario.get("decision_ids", []))
        ):
            findings.add("TRC-001")
        if (
            not scenario.get("evidence_ids")
            or any(value not in evidence_ids for value in scenario.get("evidence_ids", []))
            or any(value not in view_ids for value in scenario.get("view_ids", []))
            or any(value not in decision_ids for value in scenario.get("decision_ids", []))
        ):
            findings.add("TRC-002")

    evidence_fields = (
        "evidence_id", "evidence_type", "supports", "source",
        "observed_or_collected_at", "scope", "confidence", "review_status",
    )
    for evidence in evidence_items:
        if any(not evidence.get(field) for field in evidence_fields):
            findings.add("TRC-003")
        if any(
            support not in scenario_ids | decision_ids | view_ids
            for support in evidence.get("supports", [])
        ):
            findings.add("TRC-003")

    return {"status": "fail" if findings else "pass", "rule_ids": sorted(findings)}


def run_suite(suite: dict) -> list[dict]:
    results = []
    for case in suite["cases"]:
        actual = validate_fixture(materialize_case(suite, case))
        results.append({
            "fixture_id": case["id"],
            "expected": case["expected"],
            "actual": actual["status"],
            "expected_rule_ids": sorted(case.get("expected_rule_ids", [])),
            "actual_rule_ids": actual["rule_ids"],
            "passed": (
                actual["status"] == case["expected"]
                and actual["rule_ids"] == sorted(case.get("expected_rule_ids", []))
            ),
        })
    return results


def main() -> int:
    suite = json.loads(SUITE_PATH.read_text(encoding="utf-8"))
    results = run_suite(suite)
    for result in results:
        verdict = "PASS" if result["passed"] else "FAIL"
        print(f'{verdict} {result["fixture_id"]}: {result["actual"]} {result["actual_rule_ids"]}')
    failed = [result for result in results if not result["passed"]]
    print(f"Fixture suite: {len(results) - len(failed)}/{len(results)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
