#!/usr/bin/env python3
"""Validate the Web Systems readiness checkpoint.

This is an evidence and planning gate.  It checks the immutable Web packet,
the official-source boundary, honest readiness classifications and six
reviewable labs.  It does not claim that any lab has been implemented.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
MATRIX_PATH = ROOT / "50-Evidence" / "web-systems-readiness-matrix-2026-09-11.json"
LAB_PATH = ROOT / "50-Evidence" / "web-systems-lab-plan-2026-09-11.json"
PACKET_PATH = ROOT / "content" / "drafts" / "web-systems-generative-core-v1.json"
APPROVAL_PATH = ROOT / "content" / "reviews" / "web-systems-generative-core-v1-standing-approval-2026-09-08.json"
SOURCE_PATH = ROOT / "content" / "sources" / "web-systems-official-sources-v1.json"

PACKET_SHA = "5aa895f9baf77476759e0a59acdd2c4db2b2c7647cbdff9a2b331b15fe468ca4"
APPROVAL_SHA = "aa18fb9ab8106dd47c9b154ff854c47c0e9e499acafd0e91788c3f8898940eab"
SOURCE_SHA = "32649e724e81ed44c492ff2f4b4b8ae685a5b92a380d0048ab753e2084948c2b"

ROW_IDS = {
    "html-semantics-forms-a11y",
    "css-system",
    "javascript-language-and-browser-async",
    "bootstrap-5-3",
    "react-current-public-model",
    "node-runtime",
    "express-5-api-boundary",
    "mongodb-native-driver",
    "http-rest-and-trust-boundaries",
    "testing-debugging-git-ops",
    "cursor-generated-diff-judgment",
}
LAB_IDS = {
    "web-lab-01-browser-form",
    "web-lab-02-react-crud",
    "web-lab-03-express-api",
    "web-lab-04-mongodb-driver",
    "web-lab-05-vertical-slice",
    "web-lab-06-generated-diff-review",
}
CLASSIFICATIONS = {"trunk", "major_branch", "exam_stack_layer", "later_branch"}
STATUSES = {"covered", "partial", "not_covered"}
PRIORITIES = {"P0", "P1", "P2"}


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    errors: list[str] = []
    matrix = read_json(MATRIX_PATH)
    labs = read_json(LAB_PATH)
    packet = read_json(PACKET_PATH)
    approval = read_json(APPROVAL_PATH)
    registry = read_json(SOURCE_PATH)

    if matrix.get("schema_version") != 1 or matrix.get("status") != "readiness_audit_complete_lab_bound":
        errors.append("readiness matrix must remain schema 1 and readiness_audit_complete_lab_bound")
    if labs.get("schema_version") != 1 or labs.get("status") != "review" or labs.get("implementation_status") != "plan_only":
        errors.append("lab plan must remain schema 1, review and plan_only")

    matrix_boundary = matrix.get("publication_boundary", {})
    if (
        matrix_boundary.get("runtime_cards_changed") is not False
        or matrix_boundary.get("runtime_inclusion") != "evidence_only"
        or matrix_boundary.get("lexeme_queue_changed") is not False
        or matrix_boundary.get("learner_data_touched") is not False
        or matrix_boundary.get("deploy_or_cloud_changed") is not False
    ):
        errors.append("readiness matrix publication boundary is not closed")
    lab_boundary = labs.get("publication_boundary", {})
    if (
        lab_boundary.get("runtime_cards_changed") is not False
        or lab_boundary.get("runtime_inclusion") != "excluded"
        or lab_boundary.get("learner_data_touched") is not False
    ):
        errors.append("lab plan publication boundary is not closed")

    if sha256(PACKET_PATH) != PACKET_SHA:
        errors.append("immutable Web packet fingerprint changed")
    if sha256(APPROVAL_PATH) != APPROVAL_SHA:
        errors.append("Web approval manifest fingerprint changed")
    if sha256(SOURCE_PATH) != SOURCE_SHA:
        errors.append("official Web source registry fingerprint changed")

    cards = packet.get("cards", [])
    nodes = packet.get("nodes", [])
    edges = packet.get("edges", [])
    collections = packet.get("collections", [])
    card_ids = [card.get("id") for card in cards]
    collection_ids = [collection.get("id") for collection in collections]
    approved_card_ids = approval.get("card_ids", [])
    approved_collection_ids = approval.get("collection_ids", [])
    known_card_ids = set(card_ids)

    if len(cards) != 100 or len(set(card_ids)) != 100:
        errors.append("immutable Web packet must contain 100 unique cards")
    if len(nodes) != 20 or len(edges) != 25 or len(collections) != 9:
        errors.append("immutable Web packet shape must remain 100/20/25/9")
    if approval.get("approved_scope", {}).get("expected_count") != 100:
        errors.append("Web approval expected count must remain 100")
    if set(card_ids) != set(approved_card_ids) or set(collection_ids) != set(approved_collection_ids):
        errors.append("Web packet and approval manifest scopes no longer match")
    if "no true lexeme" not in str(packet.get("provenance", {}).get("review_boundary", "")).lower():
        errors.append("Web packet must retain its no-true-lexeme publication boundary")

    snapshot = matrix.get("effective_snapshot", {})
    expected_snapshot = {
        "web_packet_sha256": PACKET_SHA,
        "web_approved_card_count": 100,
        "web_node_count": 20,
        "web_edge_count": 25,
        "web_collection_count": 9,
        "built_in_card_count": 270,
        "built_in_node_count": 31,
        "built_in_edge_count": 39,
        "built_in_collection_count": 27,
    }
    for key, expected in expected_snapshot.items():
        if snapshot.get(key) != expected:
            errors.append(f"effective snapshot {key} must be {expected!r}")

    registry_ids = {source.get("id") for source in registry.get("sources", [])}
    registry_ids.add(registry.get("source_registry_id"))
    supplemental = matrix.get("source_version_boundary", {}).get("supplemental_official_sources", [])
    supplemental_ids = [source.get("id") for source in supplemental]
    if len(supplemental_ids) != len(set(supplemental_ids)):
        errors.append("supplemental official source IDs must be unique")
    source_ids = registry_ids | set(supplemental_ids)
    if matrix.get("source_version_boundary", {}).get("registry_sha256") != SOURCE_SHA:
        errors.append("matrix does not record the current source-registry fingerprint")
    for source in supplemental:
        if not source.get("id") or not str(source.get("url", "")).startswith("https://"):
            errors.append(f"supplemental source has an invalid identity or URL: {source!r}")
        if not source.get("accessed_at") or not source.get("authority") or not source.get("use"):
            errors.append(f"supplemental source lacks access, authority or use metadata: {source.get('id')}")
    for observation in matrix.get("source_version_boundary", {}).get("source_observations", []):
        if observation.get("source_id") not in source_ids or observation.get("kind") != "source_fact":
            errors.append(f"source observation is not linked to an official source: {observation.get('source_id')}")

    rows = matrix.get("rows", [])
    row_ids = [row.get("id") for row in rows]
    if set(row_ids) != ROW_IDS or len(row_ids) != len(set(row_ids)):
        errors.append("readiness matrix rows must contain the registered Web areas exactly once")
    for row in rows:
        row_id = row.get("id")
        if row.get("classification") not in CLASSIFICATIONS:
            errors.append(f"{row_id}: invalid classification")
        if row.get("status") not in STATUSES:
            errors.append(f"{row_id}: invalid status")
        if row.get("priority") not in PRIORITIES:
            errors.append(f"{row_id}: invalid priority")
        evidence_ids = row.get("effective_card_ids", [])
        if len(evidence_ids) != len(set(evidence_ids)):
            errors.append(f"{row_id}: duplicate effective card evidence")
        if any(card_id not in known_card_ids for card_id in evidence_ids):
            errors.append(f"{row_id}: unknown effective card evidence")
        if row.get("status") == "covered" and not evidence_ids:
            errors.append(f"{row_id}: covered area needs effective card evidence")
        if not row.get("covered_targets") or not row.get("gap_targets"):
            errors.append(f"{row_id}: covered and gap targets must both be explicit")
        for source_id in row.get("source_refs", []):
            if source_id not in source_ids:
                errors.append(f"{row_id}: unknown official source {source_id}")
        for lab_id in row.get("lab_ids", []):
            if lab_id not in LAB_IDS:
                errors.append(f"{row_id}: unknown lab {lab_id}")

    summary = matrix.get("coverage_summary", {})
    computed = {status: sum(row.get("status") == status for row in rows) for status in STATUSES}
    for status, count in computed.items():
        if summary.get(status) != count:
            errors.append(f"coverage summary {status} does not match the rows")
    if summary.get("high_risk_gaps") != len(matrix.get("high_risk_gap_register", [])):
        errors.append("high-risk gap summary does not match the register")

    gaps = matrix.get("high_risk_gap_register", [])
    gap_ids = [gap.get("id") for gap in gaps]
    if len(gap_ids) != len(set(gap_ids)) or any(gap.get("status") != "planned_not_implemented" for gap in gaps):
        errors.append("high-risk gaps must be unique and explicitly planned, not falsely completed")
    if any(lab_id not in LAB_IDS for gap in gaps for lab_id in gap.get("addressed_by", [])):
        errors.append("high-risk gap points to an unknown lab")

    lab_records = labs.get("labs", [])
    actual_lab_ids = [lab.get("id") for lab in lab_records]
    if len(lab_records) != 6 or set(actual_lab_ids) != LAB_IDS or len(actual_lab_ids) != len(set(actual_lab_ids)):
        errors.append("lab plan must contain the six registered labs exactly once")
    all_tags: set[str] = set()
    for lab in lab_records:
        lab_id = lab.get("id")
        if lab.get("status") != "planned" or lab.get("implemented") is not False or lab.get("learner_data") is not False:
            errors.append(f"{lab_id}: lab must remain planned, unimplemented and learner-data-free")
        if not lab.get("goal") or not lab.get("scope") or not lab.get("non_goals"):
            errors.append(f"{lab_id}: goal, scope and non-goals are required")
        tags = set(lab.get("coverage_tags", []))
        all_tags |= tags
        if len(lab.get("acceptance_tests", [])) < 5:
            errors.append(f"{lab_id}: at least five acceptance tests are required")
        if len(lab.get("review_checklist", [])) < 5:
            errors.append(f"{lab_id}: at least five review checks are required")
        test_ids = [test.get("id") for test in lab.get("acceptance_tests", [])]
        if len(test_ids) != len(set(test_ids)):
            errors.append(f"{lab_id}: acceptance test IDs must be unique")
        for test in lab.get("acceptance_tests", []):
            if not test.get("runner") or not test.get("command_template") or not test.get("expected"):
                errors.append(f"{lab_id}: each acceptance test needs runner, command and expected result")
        for source_id in lab.get("source_refs", []):
            if source_id not in source_ids:
                errors.append(f"{lab_id}: unknown official source {source_id}")
        for prerequisite in lab.get("prerequisites", []):
            if prerequisite not in known_card_ids and prerequisite not in LAB_IDS:
                errors.append(f"{lab_id}: unknown prerequisite {prerequisite}")
        serialized = json.dumps(lab, ensure_ascii=False).lower()
        forbidden = ["mongodb_uri=", "sk-", "password=", "private key"]
        if any(token in serialized for token in forbidden):
            errors.append(f"{lab_id}: possible credential or learner-data material in lab plan")

    required_tag_groups = [
        {"html", "forms", "accessibility"},
        {"react", "state"},
        {"express", "http"},
        {"mongodb", "data-modeling"},
        {"integration"},
        {"code-review", "testing", "security"},
    ]
    for group in required_tag_groups:
        if not group <= all_tags:
            errors.append(f"lab plan is missing coverage tags: {sorted(group - all_tags)}")
    if "cursor" not in set(labs.get("labs", [])[-1].get("coverage_tags", [])):
        errors.append("the sixth lab must explicitly cover Cursor-generated diff review")
    matrix_lab_ids = {lab_id for row in rows for lab_id in row.get("lab_ids", [])}
    if matrix_lab_ids != LAB_IDS:
        errors.append("matrix and lab plan do not reference the same six labs")

    if errors:
        print(f"[FAIL] Web Stage 5 readiness contract: {len(errors)} error(s)")
        for error in errors[:60]:
            print(f" - {error}")
        return 1

    covered = computed["covered"]
    partial = computed["partial"]
    missing = computed["not_covered"]
    print(f"[PASS] Web Stage 5 readiness: {len(rows)} areas ({covered} covered, {partial} partial, {missing} not covered); 6 labs planned; runtime publication unchanged")
    print(f"[INFO] Official source boundary: {len(registry_ids)} registry sources + {len(supplemental_ids)} supplemental sources; high-risk gaps remain explicitly lab-bound")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
