#!/usr/bin/env python3
"""Validate the root-first cross-domain curriculum contract."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "50-Evidence/common-principles-coverage-2026-09-13.json"
FRAMEWORK = ROOT / "src/knowledgeFramework.ts"
ADAPTER = ROOT / "src/dataAdapter.ts"


def main() -> int:
    data = json.loads(MATRIX.read_text(encoding="utf-8"))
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
    if "AI_AGENT" in adapter_text or "AI_AGENT_CARDS" in adapter_text:
        errors.append("AI-agent content appears to have entered the runtime adapter during the audit checkpoint")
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
    if errors:
        print(f"[FAIL] common principles coverage: {len(errors)} error(s)")
        for error in errors:
            print(f" - {error}")
        return 1
    print("[PASS] root-first matrix and source/runtime checks cover one common root, six lenses and the required domain attachments")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
