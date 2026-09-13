#!/usr/bin/env python3
"""Validate the root-first cross-domain curriculum contract."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "50-Evidence/common-principles-coverage-2026-09-13.json"
AI_RUNTIME_DELTA = ROOT / "50-Evidence/common-principles-coverage-ai-agent-runtime-delta-2026-09-13.json"
ENGLISH_SPEAKING_RUNTIME_DELTA = ROOT / "50-Evidence/common-principles-coverage-english-speaking-runtime-delta-2026-09-13.json"
WEB_RUNTIME_DELTA = ROOT / "50-Evidence/common-principles-coverage-web-contest-runtime-delta-2026-09-13.json"
FRAMEWORK = ROOT / "src/knowledgeFramework.ts"
ADAPTER = ROOT / "src/dataAdapter.ts"


def main() -> int:
    data = json.loads(MATRIX.read_text(encoding="utf-8"))
    delta = json.loads(AI_RUNTIME_DELTA.read_text(encoding="utf-8"))
    speaking_delta = json.loads(ENGLISH_SPEAKING_RUNTIME_DELTA.read_text(encoding="utf-8"))
    web_delta = json.loads(WEB_RUNTIME_DELTA.read_text(encoding="utf-8"))
    errors: list[str] = []
    expected_lenses = {
        "representation",
        "transformation",
        "state-identity-time",
        "boundary-contract",
        "constraints-tradeoffs",
        "feedback-evidence",
    }
    expected_domains = {"ai-agent", "english", "web-contest-stack"}
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if data.get("status") != "root_first_audit_complete_expansion_reopened":
        errors.append("matrix must record a completed root-first audit with expansion reopened")
    root = data.get("common_root", {})
    if root.get("node_id") != "twogether-common-system":
        errors.append("common root must remain twogether-common-system")
    lens_ids = {str(item.get("id")) for item in data.get("principle_lenses", [])}
    if lens_ids != expected_lenses:
        errors.append(f"principle lenses mismatch: {sorted(lens_ids)}")
    domains = data.get("domains", [])
    domain_ids = {str(item.get("id")) for item in domains}
    if not expected_domains <= domain_ids:
        errors.append(f"required domain set is incomplete: {sorted(expected_domains - domain_ids)}")
    if len(domain_ids) != len(domains):
        errors.append("domain IDs must be unique")
    lens_node_by_id = {
        str(item.get("id")): str(item.get("node_id"))
        for item in data.get("principle_lenses", [])
    }
    framework_text = FRAMEWORK.read_text(encoding="utf-8")
    adapter_text = ADAPTER.read_text(encoding="utf-8")
    collections_text = (ROOT / "src/collections.ts").read_text(encoding="utf-8")
    expected_framework_nodes = {
        "twogether-common-system",
        "twogether-common-representation",
        "twogether-common-transformation",
        "twogether-common-state",
        "twogether-common-boundary",
        "twogether-common-constraints",
        "twogether-common-feedback",
    }
    for node_id in expected_framework_nodes:
        if node_id not in framework_text:
            errors.append(f"framework source is missing common node {node_id}")
    if 'anchorId: "twogether-common-representation"' not in framework_text:
        errors.append("English runtime anchor is not representation")
    if '"twogether-common-constraints"' not in framework_text:
        errors.append("English/Web runtime wiring does not mention constraints")
    for domain in domains:
        domain_id = str(domain.get("id"))
        if not domain.get("content_root"):
            errors.append(f"{domain_id} must declare a content_root")
        primary_node = str(domain.get("planned_visual_anchor"))
        primary_lens = next(
            (lens_id for lens_id, node_id in lens_node_by_id.items() if node_id == primary_node),
            None,
        )
        if primary_lens is None:
            errors.append(f"{domain_id} planned visual anchor is not a common lens")
        secondary = set(domain.get("secondary_lenses", []))
        if secondary | ({primary_lens} if primary_lens else set()) != expected_lenses:
            errors.append(f"{domain_id} does not map to all six common lenses")
        artifact = domain.get("current_artifact")
        if not artifact or not (ROOT / artifact).is_file():
            errors.append(f"{domain_id} current artifact is missing: {artifact}")
        else:
            actual_hash = hashlib.sha256((ROOT / artifact).read_bytes()).hexdigest().upper()
            if actual_hash != str(domain.get("current_artifact_sha256", "")).upper():
                errors.append(f"{domain_id} artifact hash does not match the audited bytes")
        if not domain.get("current_status") or not domain.get("coverage", {}).get("genuine_gap"):
            errors.append(f"{domain_id} must state status and genuine gap")
        runtime_root = domain.get("runtime_domain_root")
        runtime = domain.get("actual_runtime_attachment", {})
        if domain.get("current_runtime_inclusion"):
            if not runtime_root or runtime.get("status") != "composed_by_knowledge_framework":
                errors.append(f"{domain_id} claims runtime inclusion without a composed runtime attachment")
            primary_edge = runtime.get("primary_edge", {})
            if primary_edge.get("type") != "part_of" or primary_edge.get("to") != runtime_root:
                errors.append(f"{domain_id} runtime primary edge must be part_of to its runtime domain root")
        elif runtime.get("status") != "not_composed" or runtime_root is not None:
            errors.append(f"{domain_id} must explicitly remain outside runtime composition")
    english = next((item for item in domains if item.get("id") == "english"), {})
    english_edges = english.get("actual_runtime_attachment", {}).get("secondary_edges", [])
    if not any(
        edge.get("from") == "twogether-common-constraints"
        and edge.get("to") == "twogether-domain-english"
        and edge.get("type") == "applies_to"
        for edge in english_edges
    ):
        errors.append("English matrix must record the runtime constraints applies_to edge")
    ai = next((item for item in domains if item.get("id") == "ai-agent"), {})
    review_edge = ai.get("review_graph_attachment", {}).get("edge", {})
    if review_edge.get("type") != "prerequisite" or not ai.get("review_graph_attachment", {}).get("requires_additive_graph_boundary_decision_before_runtime"):
        errors.append("AI review-only prerequisite boundary is not explicitly protected")
    boundary = data.get("publication_boundary", {})
    for key in (
        "runtime_cards_changed_in_this_checkpoint",
        "true_lexemes_published",
        "learner_data_touched",
        "ui_changed",
        "cloud_or_deploy_changed",
        "raw_source_packets_mutated",
        "approval_manifests_mutated",
    ):
        if boundary.get(key) is not False:
            errors.append(f"publication boundary {key} must remain false in this audit checkpoint")
    if delta.get("schema_version") != 1 or delta.get("delta_id") != "common-principles-coverage-ai-agent-runtime-delta-2026-09-13" or delta.get("status") != "runtime_reconciled_additive_delta":
        errors.append("AI runtime reconciliation delta has an invalid identity or status")
    if delta.get("base_matrix") != "50-Evidence/common-principles-coverage-2026-09-13.json":
        errors.append("AI runtime reconciliation delta must point to the historical root-first matrix")
    if delta.get("base_matrix_sha256", "").casefold() != hashlib.sha256(MATRIX.read_bytes()).hexdigest():
        errors.append("AI runtime reconciliation delta base matrix fingerprint does not match the historical matrix")
    runtime = delta.get("runtime_snapshot", {})
    if runtime != {
        "verified_at": "2026-09-13",
        "card_count": 334,
        "node_count": 43,
        "edge_count": 54,
        "collection_count": 37,
        "source_report": "50-Evidence/effective-card-quality-report-2026-09-13.json",
    }:
        errors.append("AI runtime reconciliation delta counts/source report are not the verified effective snapshot")
    ai_update = delta.get("ai_agent_runtime_update", {})
    if ai_update.get("runtime_inclusion") is not True or ai_update.get("runtime_source") != "src/dataAdapter.ts":
        errors.append("AI runtime reconciliation delta does not record the current runtime inclusion")
    visual_anchor = ai_update.get("visual_anchor", {})
    if visual_anchor != {"from": "twogether-common-transformation", "to": "twogether-domain-ai-agent", "type": "part_of"}:
        errors.append("AI runtime reconciliation delta has the wrong visual anchor")
    membership = ai_update.get("domain_membership", {})
    if membership != {"from": "twogether-domain-ai-agent", "to": "ai-language-vs-program", "type": "part_of"}:
        errors.append("AI runtime reconciliation delta has the wrong AI domain membership")
    secondary = ai_update.get("secondary_lens_relations", [])
    if len(secondary) != 5 or any(edge.get("type") != "applies_to" for edge in secondary):
        errors.append("AI runtime reconciliation delta must preserve five non-learning secondary lens relations")
    if ai_update.get("learning_boundary", "").find("not promoted") < 0:
        errors.append("AI runtime reconciliation delta must preserve the non-promotion learning boundary")
    publication = delta.get("publication_boundary", {})
    for key in ("true_lexemes_published", "ordinary_phrases_published", "vendor_resources_adopted", "runtime_dependencies_added", "learner_data_touched", "ui_changed", "cloud_or_deploy_changed", "raw_source_packets_mutated", "old_approval_manifests_mutated"):
        if publication.get(key) is not False:
            errors.append(f"AI runtime reconciliation boundary {key} must remain false")
    if "AI_AGENT_CORE_CARDS" not in adapter_text or "AI_AGENT_CORE_NODES" not in adapter_text or "AI_AGENT_CORE_EDGES" not in adapter_text:
        errors.append("current adapter must include the additive AI Agent Core runtime projection")
    speaking_runtime = speaking_delta.get("runtime_snapshot", {})
    if speaking_delta.get("schema_version") != 1 or speaking_delta.get("delta_id") != "common-principles-coverage-english-speaking-runtime-delta-2026-09-13" or speaking_delta.get("status") != "runtime_reconciled_additive_delta":
        errors.append("English speaking runtime reconciliation delta has an invalid identity or status")
    if speaking_delta.get("base_matrix") != "50-Evidence/common-principles-coverage-2026-09-13.json" or speaking_delta.get("base_matrix_sha256", "").casefold() != hashlib.sha256(MATRIX.read_bytes()).hexdigest():
        errors.append("English speaking runtime reconciliation delta base matrix fingerprint does not match the historical matrix")
    if speaking_runtime != {
        "verified_at": "2026-09-13",
        "card_count": 339,
        "node_count": 43,
        "edge_count": 54,
        "collection_count": 39,
        "source_report": "50-Evidence/effective-card-quality-report-2026-09-13.json",
    }:
        errors.append("English speaking runtime reconciliation delta counts/source report are not the verified effective snapshot")
    speaking_update = speaking_delta.get("english_speaking_runtime_update", {})
    if speaking_update.get("runtime_inclusion") is not True or speaking_update.get("runtime_source") != "src/dataAdapter.ts" or len(speaking_update.get("card_ids", [])) != 5 or len(speaking_update.get("collection_ids", [])) != 2:
        errors.append("English speaking runtime reconciliation delta does not record its exact five-card/two-collection inclusion")
    if speaking_update.get("graph_change") != "none; the five cards reuse core-en-module-06 and core-en-module-07 and add no node or prerequisite edge":
        errors.append("English speaking runtime reconciliation delta must preserve the no-new-graph-edge boundary")
    if speaking_update.get("common_lens_mapping") != ["representation", "transformation", "state-identity-time", "boundary-contract", "constraints-tradeoffs", "feedback-evidence"]:
        errors.append("English speaking runtime reconciliation delta must map all six common lenses")
    speaking_publication = speaking_delta.get("publication_boundary", {})
    for key in ("true_lexemes_published", "ordinary_phrases_published", "vendor_resources_adopted", "runtime_dependencies_added", "learner_data_touched", "ui_changed", "cloud_or_deploy_changed", "raw_source_packets_mutated", "old_approval_manifests_mutated"):
        if speaking_publication.get(key) is not False:
            errors.append(f"English speaking runtime boundary {key} must remain false")
    if "ENGLISH_SPEAKING_LINKER_CARDS" not in adapter_text or "ENGLISH_SPEAKING_LINKER_COLLECTIONS" not in collections_text:
        errors.append("current runtime must include the additive English speaking/linker projection")
    web_runtime = web_delta.get("runtime_snapshot", {})
    if web_delta.get("schema_version") != 1 or web_delta.get("delta_id") != "common-principles-coverage-web-contest-runtime-delta-2026-09-13" or web_delta.get("status") != "runtime_reconciled_additive_delta":
        errors.append("Web contest runtime reconciliation delta has an invalid identity or status")
    if web_delta.get("base_matrix") != "50-Evidence/common-principles-coverage-2026-09-13.json" or web_delta.get("base_matrix_sha256", "").casefold() != hashlib.sha256(MATRIX.read_bytes()).hexdigest():
        errors.append("Web contest runtime reconciliation delta base matrix fingerprint does not match the historical matrix")
    if web_runtime != {
        "verified_at": "2026-09-13",
        "card_count": 349,
        "node_count": 43,
        "edge_count": 54,
        "collection_count": 43,
        "source_report": "50-Evidence/effective-card-quality-report-2026-09-13.json",
    }:
        errors.append("Web contest runtime reconciliation delta counts/source report are not the verified effective snapshot")
    web_update = web_delta.get("web_contest_runtime_update", {})
    if web_update.get("runtime_inclusion") is not True or web_update.get("runtime_source") != "src/dataAdapter.ts" or len(web_update.get("card_ids", [])) != 10 or len(web_update.get("collection_ids", [])) != 4:
        errors.append("Web contest runtime reconciliation delta does not record its exact ten-card/four-collection inclusion")
    if web_update.get("graph_change") != "none; the ten cards reuse existing Web nodes and add no node or prerequisite edge":
        errors.append("Web contest runtime reconciliation delta must preserve the no-new-graph boundary")
    if web_update.get("common_lens_mapping") != ["representation", "transformation", "state-identity-time", "boundary-contract", "constraints-tradeoffs", "feedback-evidence"]:
        errors.append("Web contest runtime reconciliation delta must map all six common lenses")
    web_publication = web_delta.get("publication_boundary", {})
    for key in ("true_lexemes_published", "ordinary_phrases_published", "vendor_resources_adopted", "runtime_dependencies_added", "learner_data_touched", "ui_changed", "cloud_or_deploy_changed", "raw_source_packets_mutated", "old_approval_manifests_mutated"):
        if web_publication.get(key) is not False:
            errors.append(f"Web contest runtime boundary {key} must remain false")
    if "WEB_SYSTEMS_CONTEST_GAP_CARDS" not in adapter_text or "WEB_SYSTEMS_CONTEST_GAP_COLLECTIONS" not in collections_text:
        errors.append("current runtime must include the additive Web contest-gap projection")
    if errors:
        print(f"[FAIL] common principles coverage: {len(errors)} error(s)")
        for error in errors:
            print(f" - {error}")
        return 1
    print("[PASS] root-first matrix and source/runtime checks cover one common root, six lenses and the required domain attachments")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
