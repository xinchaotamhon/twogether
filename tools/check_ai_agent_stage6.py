#!/usr/bin/env python3
"""Validate the historical review-only AI-agent research checkpoint.

This gate protects the official-source boundary, candidate-only resource
adoption state, review-stage DAG placement and plan-only lab boundary. It does
not assert that a separate, newer approved AI-agent card packet is absent from
runtime; that packet has its own publication-contract gate.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SOURCE_PATH = ROOT / "50-Evidence" / "ai-agent-source-comparison-2026-09-11.json"
ADOPTION_PATH = ROOT / "content" / "reviews" / "ai-agent-resource-adoption-review-2026-09-11.json"
GRAPH_PATH = ROOT / "content" / "reviews" / "ai-agent-curriculum-graph-v1-2026-09-11.json"
LAB_PATH = ROOT / "50-Evidence" / "ai-agent-lab-plan-2026-09-11.json"
CANDIDATE_PATH = ROOT / "40-State" / "RESOURCE_CANDIDATES.json"
ADOPTIONS_PATH = ROOT / "10-Resources" / "RESOURCE_ADOPTIONS.json"

SOURCE_IDS = {
    "microsoft.ai-agents-for-beginners",
    "anthropic.agent-mechanisms-and-evals",
    "openai.agents-responses-tools-evals",
    "model-context-protocol.specification",
    "owasp.genai-llm-risks",
}
CANDIDATE_IDS = {
    "course.microsoft-ai-agents-for-beginners",
    "guide.anthropic-agent-mechanisms-and-evals",
    "guide.openai-agents-responses-evals",
    "spec.model-context-protocol",
    "security.owasp-genai-llm-top10-2026",
}
NODE_IDS = {
    "ai-language-vs-program",
    "ai-instructions-context-state",
    "ai-tools-schemas-loop",
    "ai-workflow-vs-agent",
    "ai-planning-delegation",
    "ai-retrieval-grounding",
    "ai-permissions-sandbox",
    "ai-reliability-recovery",
    "ai-evaluation-evidence",
    "ai-human-oversight",
    "ai-adversarial-containment",
    "ai-mcp-boundary",
}
COMMON_NODE_IDS = {
    "twogether-common-system",
    "twogether-common-representation",
    "twogether-common-transformation",
    "twogether-common-state",
    "twogether-common-boundary",
    "twogether-common-constraints",
    "twogether-common-feedback",
}
LAB_IDS = {
    "ai-lab-01-deterministic-workflow-baseline",
    "ai-lab-02-bounded-tool-loop",
    "ai-lab-03-typed-tool-schemas",
    "ai-lab-04-state-and-memory",
    "ai-lab-05-retrieval-with-citations",
    "ai-lab-06-eval-harness",
    "ai-lab-07-fault-injection-retry",
    "ai-lab-08-human-approval",
    "ai-lab-09-prompt-injection-containment",
    "ai-lab-10-explicit-agent-permissions",
}
OFFICIAL_HOSTS = {
    "microsoft.ai-agents-for-beginners": {"github.com"},
    "anthropic.agent-mechanisms-and-evals": {"www.anthropic.com", "anthropic.com", "platform.claude.com"},
    "openai.agents-responses-tools-evals": {"developers.openai.com", "platform.openai.com", "learn.chatgpt.com"},
    "model-context-protocol.specification": {"modelcontextprotocol.io"},
    "owasp.genai-llm-risks": {"genai.owasp.org", "owasp.org"},
}
FORBIDDEN_SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9_-]{12,}"),
    re.compile(r"(?:api[_-]?key|token|secret)\s*=\s*[^\s<]+", re.IGNORECASE),
    re.compile(r"mongodb(?:\+srv)?://", re.IGNORECASE),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def strings(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        result: list[str] = []
        for child in value.values():
            result.extend(strings(child))
        return result
    if isinstance(value, list):
        result = []
        for child in value:
            result.extend(strings(child))
        return result
    return []


def main() -> int:
    errors: list[str] = []
    source = read_json(SOURCE_PATH)
    adoption = read_json(ADOPTION_PATH)
    graph = read_json(GRAPH_PATH)
    labs = read_json(LAB_PATH)
    candidates = read_json(CANDIDATE_PATH)
    adoptions = read_json(ADOPTIONS_PATH)

    for path in [SOURCE_PATH, ADOPTION_PATH, GRAPH_PATH, LAB_PATH, CANDIDATE_PATH, ADOPTIONS_PATH]:
        if not path.is_file():
            errors.append(f"missing required artifact: {path}")

    if source.get("schema_version") != 1 or source.get("status") != "research_complete_review_required":
        errors.append("source comparison must remain schema 1 and research_complete_review_required")
    boundary = source.get("authority_boundary", {})
    for key in [
        "runtime_cards_changed",
        "ai_agent_cards_published",
        "learner_data_touched",
        "cloud_or_deploy_changed",
        "raw_source_packets_mutated",
        "approval_manifests_mutated",
        "new_lexemes_published",
    ]:
        if boundary.get(key) is not False:
            errors.append(f"source boundary {key} must remain false")

    source_records = source.get("sources", [])
    actual_source_ids = [item.get("id") for item in source_records]
    if set(actual_source_ids) != SOURCE_IDS or len(actual_source_ids) != len(set(actual_source_ids)):
        errors.append("source comparison must contain the five required official sources exactly once")
    source_by_id = {item.get("id"): item for item in source_records}
    required_source_fields = [
        "organization",
        "title",
        "source_urls",
        "accessed_at",
        "version_or_commit",
        "authority",
        "license_or_reuse_boundary",
        "learning_goals",
        "prerequisites",
        "conceptual_model",
        "labs",
        "evaluation",
        "safety",
        "maintenance_freshness",
        "twogether_should_adopt",
        "twogether_should_not_adopt",
        "resource_candidate_id",
    ]
    for source_id, record in source_by_id.items():
        if record.get("accessed_at") != "2026-09-11":
            errors.append(f"{source_id}: access date must be 2026-09-11")
        for field in required_source_fields:
            if not record.get(field):
                errors.append(f"{source_id}: missing comparison field {field}")
        if record.get("resource_candidate_id") not in CANDIDATE_IDS:
            errors.append(f"{source_id}: unknown resource candidate link")
        for url in record.get("source_urls", []):
            parsed = urlparse(str(url))
            if parsed.scheme != "https" or parsed.hostname not in OFFICIAL_HOSTS.get(source_id, set()):
                errors.append(f"{source_id}: non-official or non-HTTPS source URL {url}")

    if adoption.get("schema_version") != 1 or adoption.get("status") != "review" or adoption.get("decision") != "candidate_only_no_runtime_authority":
        errors.append("adoption review must remain a review-stage candidate-only decision")
    adoption_boundary = adoption.get("publication_boundary", {})
    for key in [
        "runtime_cards_changed",
        "ai_agent_cards_published",
        "runtime_dependencies_added",
        "learner_data_touched",
        "cloud_or_deploy_changed",
        "raw_source_packets_mutated",
        "approval_manifests_mutated",
        "lexeme_queue_changed",
    ]:
        if adoption_boundary.get(key) is not False:
            errors.append(f"adoption boundary {key} must remain false")
    decisions = adoption.get("decisions", [])
    decision_ids = [item.get("candidate_id") for item in decisions]
    if set(decision_ids) != CANDIDATE_IDS or len(decision_ids) != len(set(decision_ids)):
        errors.append("adoption review must contain the five candidate decisions exactly once")
    for decision in decisions:
        candidate_id = decision.get("candidate_id")
        if decision.get("adoption_decision") != "do_not_adopt_as_runtime_authority_yet":
            errors.append(f"{candidate_id}: adoption decision must remain pending")
        if decision.get("official") is not True or decision.get("owner_review", {}).get("approved_by_hiep") is not None:
            errors.append(f"{candidate_id}: official/owner review boundary is invalid")
        if not decision.get("task_gate") or not decision.get("rollback") or not decision.get("unknowns"):
            errors.append(f"{candidate_id}: task gate, rollback and unknowns are required")
        parsed = urlparse(str(decision.get("source_url", "")))
        source_id = next((sid for sid, item in source_by_id.items() if item.get("resource_candidate_id") == candidate_id), None)
        if source_id and parsed.hostname not in OFFICIAL_HOSTS.get(source_id, set()):
            errors.append(f"{candidate_id}: adoption URL is outside its official source boundary")
    if adoption.get("process", {}).get("new_adoptions_in_this_checkpoint") != 0:
        errors.append("adoption review must record zero new adoptions")

    candidate_records = candidates.get("candidates", [])
    candidate_by_id = {item.get("id"): item for item in candidate_records}
    for candidate_id in CANDIDATE_IDS:
        candidate = candidate_by_id.get(candidate_id)
        if candidate is None:
            errors.append(f"candidate registry is missing {candidate_id}")
        elif candidate.get("status") != "candidate_not_adopted" or not candidate.get("source") or not candidate.get("license") or not candidate.get("scope") or not candidate.get("next_gate"):
            errors.append(f"{candidate_id}: candidate registry record is incomplete or promoted")
    adopted_ids = {item.get("id") for item in adoptions.get("resources", [])}
    if CANDIDATE_IDS & adopted_ids:
        errors.append("a Stage 6 candidate leaked into RESOURCE_ADOPTIONS.json")

    if graph.get("schema_version") != 1 or graph.get("status") != "review" or graph.get("published") is not False or graph.get("runtime_inclusion") != "excluded_until_owner_review_and_approval":
        errors.append("curriculum graph must remain review-only and unpublished")
    graph_boundary = graph.get("publication_boundary", {})
    for key in [
        "runtime_cards_changed",
        "ai_agent_cards_published",
        "runtime_nodes_changed",
        "runtime_collections_changed",
        "learner_data_touched",
        "cloud_or_deploy_changed",
        "new_lexemes_created",
        "source_packets_mutated",
        "approval_manifests_mutated",
    ]:
        if graph_boundary.get(key) is not False:
            errors.append(f"graph boundary {key} must remain false")
    if graph.get("shared_principle_placement", {}).get("existing_root_id") != "twogether-common-system":
        errors.append("graph must attach to the existing modest common-system lens")

    nodes = graph.get("nodes", [])
    node_ids = [node.get("id") for node in nodes]
    if set(node_ids) != NODE_IDS or len(node_ids) != len(set(node_ids)):
        errors.append("graph must contain the twelve required AI-agent nodes exactly once")
    known_node_ids = NODE_IDS | COMMON_NODE_IDS
    primary_pairs: set[tuple[str, str]] = set()
    for node in nodes:
        node_id = node.get("id")
        if node.get("status") != "review" or node.get("published") is not False or node.get("runtime_inclusion") != "excluded":
            errors.append(f"{node_id}: node must remain review-only")
        if node.get("placement") not in {"trunk", "branch", "lesson", "application"}:
            errors.append(f"{node_id}: invalid placement")
        for field in ["purpose", "predict_or_do", "primary_prerequisite_node_ids", "why_primary_prerequisite", "collection_id", "source_refs"]:
            if not node.get(field):
                errors.append(f"{node_id}: missing graph field {field}")
        if node_id in node.get("primary_prerequisite_node_ids", []):
            errors.append(f"{node_id}: self prerequisite is forbidden")
        for prerequisite in node.get("primary_prerequisite_node_ids", []):
            if prerequisite not in known_node_ids:
                errors.append(f"{node_id}: unknown primary prerequisite {prerequisite}")
            primary_pairs.add((prerequisite, node_id))
        for relation in node.get("secondary_relations", []):
            if relation.get("node_id") not in known_node_ids or not relation.get("relation") or not relation.get("reason"):
                errors.append(f"{node_id}: malformed secondary relation")
        for source_id in node.get("source_refs", []):
            if source_id not in SOURCE_IDS:
                errors.append(f"{node_id}: unknown official source {source_id}")

    collections = graph.get("collections", [])
    collection_ids = [collection.get("id") for collection in collections]
    if len(collection_ids) != len(set(collection_ids)) or len(collections) != 6:
        errors.append("graph must contain six unique review collections")
    owned_nodes: list[str] = []
    for collection in collections:
        if collection.get("status") != "review" or collection.get("runtime_inclusion") != "excluded" or not collection.get("owner_node_ids"):
            errors.append(f"{collection.get('id')}: collection boundary or ownership is incomplete")
        owned_nodes.extend(collection.get("owner_node_ids", []))
    if set(owned_nodes) != NODE_IDS or len(owned_nodes) != len(set(owned_nodes)):
        errors.append("review collections must partition the twelve graph nodes exactly once")

    edges = graph.get("edges", [])
    edge_keys = [(edge.get("from"), edge.get("to"), edge.get("type")) for edge in edges]
    if len(edge_keys) != len(set(edge_keys)):
        errors.append("graph edges must be unique")
    for edge in edges:
        if edge.get("from") not in known_node_ids or edge.get("to") not in known_node_ids:
            errors.append(f"edge points to an unknown node: {edge}")
        if edge.get("type") not in {"prerequisite", "secondary_relation", "applies_to"}:
            errors.append(f"edge has an invalid relation type: {edge}")
        if edge.get("is_learning_dependency") not in {True, False} or not edge.get("why") or not edge.get("enables"):
            errors.append(f"edge lacks dependency rationale or learner outcome: {edge}")
    actual_primary_pairs = {(edge.get("from"), edge.get("to")) for edge in edges if edge.get("type") == "prerequisite"}
    if actual_primary_pairs != primary_pairs:
        errors.append("primary prerequisite fields and prerequisite edges do not match")
    for edge in edges:
        if edge.get("type") == "prerequisite" and edge.get("is_learning_dependency") is not True:
            errors.append("prerequisite edges must be marked as learning dependencies")
        if edge.get("type") != "prerequisite" and edge.get("is_learning_dependency") is not False:
            errors.append("secondary/applies edges must not be mistaken for prerequisites")

    adjacency: dict[str, list[str]] = defaultdict(list)
    for source_id, target_id in actual_primary_pairs:
        adjacency[source_id].append(target_id)
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node_id: str) -> None:
        if node_id in visiting:
            errors.append(f"prerequisite graph contains a cycle through {node_id}")
            return
        if node_id in visited:
            return
        visiting.add(node_id)
        for child in adjacency.get(node_id, []):
            visit(child)
        visiting.remove(node_id)
        visited.add(node_id)

    for node_id in known_node_ids:
        visit(node_id)

    if graph.get("lab_ids") != [
        "ai-lab-01-deterministic-workflow-baseline",
        "ai-lab-02-bounded-tool-loop",
        "ai-lab-03-typed-tool-schemas",
        "ai-lab-04-state-and-memory",
        "ai-lab-05-retrieval-with-citations",
        "ai-lab-06-eval-harness",
        "ai-lab-07-fault-injection-retry",
        "ai-lab-08-human-approval",
        "ai-lab-09-prompt-injection-containment",
        "ai-lab-10-explicit-agent-permissions",
    ]:
        errors.append("graph lab IDs must preserve the ten-lab review order")

    if labs.get("schema_version") != 1 or labs.get("status") != "review" or labs.get("implementation_status") != "plan_only":
        errors.append("AI-agent lab plan must remain review and plan_only")
    lab_boundary = labs.get("publication_boundary", {})
    if lab_boundary.get("runtime_cards_changed") is not False or lab_boundary.get("runtime_inclusion") != "excluded" or lab_boundary.get("learner_data_touched") is not False or lab_boundary.get("credentials_required") is not False:
        errors.append("AI-agent lab publication boundary is not closed")
    lab_records = labs.get("labs", [])
    actual_lab_ids = [lab.get("id") for lab in lab_records]
    if set(actual_lab_ids) != LAB_IDS or len(actual_lab_ids) != len(set(actual_lab_ids)) or len(lab_records) != 10:
        errors.append("lab plan must contain the ten registered labs exactly once")
    for lab in lab_records:
        lab_id = lab.get("id")
        if lab.get("status") != "planned" or lab.get("implemented") is not False or lab.get("learner_data") is not False or lab.get("credentials_required") is not False or lab.get("cloud_or_deploy") is not False:
            errors.append(f"{lab_id}: lab must remain planned, unimplemented and isolated")
        if not lab.get("goal") or not lab.get("scope") or not lab.get("non_goals") or not lab.get("success_criteria"):
            errors.append(f"{lab_id}: lab goal, scope, non-goals and success criteria are required")
        if not set(lab.get("node_ids", [])) <= NODE_IDS:
            errors.append(f"{lab_id}: unknown graph node reference")
        if not set(lab.get("source_refs", [])) <= SOURCE_IDS:
            errors.append(f"{lab_id}: unknown source reference")
        if len(lab.get("acceptance_tests", [])) < 4 or len(lab.get("review_checklist", [])) < 4:
            errors.append(f"{lab_id}: at least four acceptance tests and four review checks are required")
        test_ids = [test.get("id") for test in lab.get("acceptance_tests", [])]
        if len(test_ids) != len(set(test_ids)) or any(not test.get("runner") or not test.get("command_template") or not test.get("expected") for test in lab.get("acceptance_tests", [])):
            errors.append(f"{lab_id}: acceptance tests need unique IDs, runner, command and expected result")

    serialized = json.dumps([source, adoption, graph, labs], ensure_ascii=False)
    for pattern in FORBIDDEN_SECRET_PATTERNS:
        if pattern.search(serialized):
            errors.append(f"review artifacts match a forbidden secret pattern: {pattern.pattern}")
    for artifact, label in [(graph, "graph"), (labs, "labs"), (adoption, "adoption")]:
        if any(key == "published" and value is True for item in [artifact] for key, value in item.items()):
            errors.append(f"{label}: published true is forbidden")

    if errors:
        print(f"[FAIL] AI-agent Stage 6 research contract: {len(errors)} error(s)")
        for error in errors[:80]:
            print(f" - {error}")
        return 1

    prerequisite_count = sum(edge.get("type") == "prerequisite" for edge in edges)
    print(f"[PASS] AI-agent Stage 6 research: {len(source_records)} official sources, {len(nodes)} review nodes, {len(edges)} edges ({prerequisite_count} prerequisites), {len(collections)} collections, {len(lab_records)} plan-only labs; 0 new adoptions; historical research artifacts remain unchanged")
    print("[INFO] Separate AI-agent runtime cards are checked by content.ai-agent-core-publication-contract")
    print(f"[INFO] Candidate-only adoption boundary: {len(decisions)} resources remain pending item-level owner review")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
