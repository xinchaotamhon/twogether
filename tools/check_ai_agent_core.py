#!/usr/bin/env python3
"""Validate the additive AI-agent mechanism packet and its runtime boundary.

The five official source records and the original review graph remain
candidate/review artifacts.  This checker covers the separate project-owned
non-lexeme mechanism packet, its exact approval fingerprint, graph-boundary
revision, glossary support and runtime wiring.
"""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
PACKET_PATH = ROOT / "content/drafts/ai-agent-core-v1-2026-09-13.json"
APPROVAL_PATH = ROOT / "content/reviews/ai-agent-core-v1-standing-approval-2026-09-13.json"
GLOSSARY_PATH = ROOT / "content/revisions/ai-agent-core-glossary-v1-2026-09-13.json"
BOUNDARY_PATH = ROOT / "content/revisions/ai-agent-graph-boundary-v1-2026-09-13.json"
REVIEW_GRAPH_PATH = ROOT / "content/reviews/ai-agent-curriculum-graph-v1-2026-09-11.json"
SOURCE_PATH = ROOT / "50-Evidence/ai-agent-source-comparison-2026-09-11.json"
CLAIM_EVIDENCE_PATH = ROOT / "50-Evidence/ai-agent-claim-evidence-v1-2026-09-13.json"
ADOPTION_PATH = ROOT / "content/reviews/ai-agent-resource-adoption-review-2026-09-11.json"
CANDIDATE_PATH = ROOT / "40-State/RESOURCE_CANDIDATES.json"
ADOPTIONS_PATH = ROOT / "10-Resources/RESOURCE_ADOPTIONS.json"
LEXEME_QUEUE_PATH = ROOT / "content/reviews/common-vocabulary-item-review-2026-09-11.json"

SOURCE_IDS = {
    "microsoft.ai-agents-for-beginners",
    "anthropic.agent-mechanisms-and-evals",
    "openai.agents-responses-tools-evals",
    "model-context-protocol.specification",
    "owasp.genai-llm-risks",
}
CLAIM_EVIDENCE_SOURCE_IDS = {
    "ms.agent-framework-checkpoints",
    "ms.agent-framework-session-state",
    "ms.agent-framework-durable-extension",
    "ms.durable-task-at-least-once",
    "ms.transient-fault-handling",
    "anthropic.agent-loop-ground-truth",
    "anthropic.citations-source-locations",
    "openai.agent-builder-safety",
    "openai.hosted-sandbox-network-policy",
    "owasp.llm01-prompt-injection-2025",
    "owasp.llm06-excessive-agency-2025",
    "mcp.specification-2026-07-28",
}
CLAIM_EVIDENCE_CARD_IDS = {
    "ai-core-007", "ai-core-011", "ai-core-021", "ai-core-022", "ai-core-023",
    "ai-core-024", "ai-core-026", "ai-core-029", "ai-core-030", "ai-core-031",
    "ai-core-032", "ai-core-042", "ai-core-043", "ai-core-046",
}
CLAIM_EVIDENCE_GLOSSARY_IDS = {
    "ai-grounding", "ai-sandbox", "ai-idempotency", "ai-confused-deputy",
    "ai-data-exfiltration", "ai-capability-negotiation",
}
NODE_IDS = [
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
]
COLLECTION_IDS = [
    "ai-agent-foundations",
    "ai-agent-loop-and-choice",
    "ai-agent-planning-and-grounding",
    "ai-agent-safety-boundaries",
    "ai-agent-reliability-and-evaluation",
    "ai-agent-interoperability-leaf",
]
CARD_TYPES = {"core_recall", "mechanism", "contrast", "boundary", "application", "production"}
CANDIDATE_IDS = {
    "course.microsoft-ai-agents-for-beginners",
    "guide.anthropic-agent-mechanisms-and-evals",
    "guide.openai-agents-responses-evals",
    "spec.model-context-protocol",
    "security.owasp-genai-llm-top10-2026",
}


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    errors: list[str] = []
    paths = [
        PACKET_PATH,
        APPROVAL_PATH,
        GLOSSARY_PATH,
        BOUNDARY_PATH,
        REVIEW_GRAPH_PATH,
        SOURCE_PATH,
        CLAIM_EVIDENCE_PATH,
        ADOPTION_PATH,
        CANDIDATE_PATH,
        ADOPTIONS_PATH,
        LEXEME_QUEUE_PATH,
    ]
    for path in paths:
        if not path.is_file():
            errors.append(f"missing artifact: {path.relative_to(ROOT)}")
    if errors:
        return report(errors)

    packet = read_json(PACKET_PATH)
    approval = read_json(APPROVAL_PATH)
    glossary = read_json(GLOSSARY_PATH)
    boundary = read_json(BOUNDARY_PATH)
    review_graph = read_json(REVIEW_GRAPH_PATH)
    sources = read_json(SOURCE_PATH)
    claim_evidence = read_json(CLAIM_EVIDENCE_PATH)
    adoption = read_json(ADOPTION_PATH)
    candidates = read_json(CANDIDATE_PATH)
    adoptions = read_json(ADOPTIONS_PATH)
    lexeme_queue = read_json(LEXEME_QUEUE_PATH)

    source_ids = {record.get("id") for record in sources.get("sources", [])}
    if source_ids != SOURCE_IDS:
        errors.append("AI packet source comparison does not contain the five required official source IDs")

    cards = packet.get("cards", [])
    card_ids = [card.get("id") for card in cards]
    collections = packet.get("collections", [])
    collection_ids = [collection.get("id") for collection in collections]
    glossary_terms = glossary.get("terms", [])
    glossary_ids = [term.get("id") for term in glossary_terms]
    graph_nodes = review_graph.get("nodes", [])
    graph_node_ids = [node.get("id") for node in graph_nodes]
    packet_boundary = packet.get("publication_boundary", {})
    evidence_anchors = claim_evidence.get("source_anchors", [])
    evidence_anchor_ids = [source.get("id") for source in evidence_anchors]
    evidence_anchor_id_set = set(evidence_anchor_ids)
    evidence_cards = claim_evidence.get("card_claims", [])
    evidence_card_ids = [item.get("card_id") for item in evidence_cards]
    evidence_card_by_id = {item.get("card_id"): item for item in evidence_cards}
    evidence_terms = claim_evidence.get("glossary_claims", [])
    evidence_term_ids = [item.get("term_id") for item in evidence_terms]
    evidence_term_by_id = {item.get("term_id"): item for item in evidence_terms}

    if packet.get("schema_version") != 1 or packet.get("packet_id") != "ai-agent-core-v1-2026-09-13" or packet.get("curriculum_id") != "ai-agent-core-v1" or packet.get("status") != "review":
        errors.append("AI packet must remain the review-stage v1 packet")
    if len(cards) != 48 or len(set(card_ids)) != 48:
        errors.append("AI packet must contain 48 unique stable card IDs")
    if len(collections) != 6 or len(set(collection_ids)) != 6 or collection_ids != COLLECTION_IDS:
        errors.append("AI packet must contain the six ordered review collections")
    collected_ids = [card_id for collection in collections for card_id in collection.get("card_ids", [])]
    if Counter(collected_ids) != Counter(card_ids):
        errors.append("AI collections must partition the 48 cards exactly once")
    if Counter(card.get("node_id") for card in cards) != Counter({node_id: 4 for node_id in NODE_IDS}):
        errors.append("AI packet must provide four cards for each of the twelve mechanism nodes")

    required_fields = {
        "id", "track", "collection_id", "node_id", "card_type", "prompt", "model_answer",
        "explanation", "misconception", "transfer_prompt", "transfer_answer", "glossary_refs",
        "prerequisite_node_ids", "source_refs", "status", "author", "reviewer",
    }
    for card in cards:
        missing = required_fields - set(card)
        if missing:
            errors.append(f"{card.get('id')}: missing fields {sorted(missing)}")
        if card.get("track") != "ai-agent-core" or card.get("status") != "review" or card.get("reviewer") is not None:
            errors.append(f"{card.get('id')}: packet provenance/status is not review-only")
        if card.get("card_type") not in CARD_TYPES or card.get("node_id") not in NODE_IDS:
            errors.append(f"{card.get('id')}: invalid card type or node")
        for field in ("prompt", "model_answer", "explanation", "misconception", "transfer_prompt", "transfer_answer"):
            if not isinstance(card.get(field), str) or not card[field].strip():
                errors.append(f"{card.get('id')}: empty {field}")
        if str(card.get("prompt", "")).count("?") != 1 or str(card.get("transfer_prompt", "")).count("?") != 1:
            errors.append(f"{card.get('id')}: prompt and transfer_prompt must each contain exactly one question mark")
        if len(str(card.get("model_answer", "")).split()) > 40:
            errors.append(f"{card.get('id')}: model_answer exceeds 40 words")
        if card.get("prompt", "").strip() == card.get("transfer_prompt", "").strip():
            errors.append(f"{card.get('id')}: transfer prompt repeats the main prompt")
        if not card.get("source_refs") or not set(card.get("source_refs", [])) <= SOURCE_IDS:
            errors.append(f"{card.get('id')}: source refs are empty or outside the official source comparison")
        card_evidence_refs = card.get("claim_evidence_refs", [])
        if card.get("id") in CLAIM_EVIDENCE_CARD_IDS:
            evidence_record = evidence_card_by_id.get(card.get("id"), {})
            if not card_evidence_refs or card_evidence_refs != evidence_record.get("source_anchor_ids"):
                errors.append(f"{card.get('id')}: card-level evidence refs do not match the additive source-anchor record")
        elif card_evidence_refs:
            errors.append(f"{card.get('id')}: unregistered card-level evidence refs")
        if not card.get("glossary_refs") or not set(card.get("glossary_refs", [])) <= set(glossary_ids):
            errors.append(f"{card.get('id')}: glossary refs do not resolve to the AI glossary")
        if card.get("node_id") in card.get("prerequisite_node_ids", []):
            errors.append(f"{card.get('id')}: self prerequisite is forbidden")
        if any(key in card for key in ("headword", "ipa", "part_of_speech", "lexeme")):
            errors.append(f"{card.get('id')}: a true-lexeme field leaked into the mechanism packet")

    if packet.get("source_comparison_ref") != "50-Evidence/ai-agent-source-comparison-2026-09-11.json":
        errors.append("AI packet must point to the captured official-source comparison")
    if packet.get("publication_policy") != "project_owned_source_linked_non_lexeme_under_hiep_standing_policy":
        errors.append("AI packet must use the project-owned non-lexeme standing policy")
    if packet_boundary.get("runtime_cards_changed") is not True:
        errors.append("AI packet must accurately record its additive runtime-card publication")
    for key in ("true_lexemes_published", "lexeme_queue_changed", "resource_adoptions_changed", "runtime_dependencies_added", "learner_data_touched", "ui_changed", "cloud_or_deploy_changed", "raw_source_packets_mutated", "approval_manifests_mutated"):
        if packet_boundary.get(key) is not False:
            errors.append(f"AI packet publication boundary {key} must remain false")

    if len(glossary_terms) != 43 or len(set(glossary_ids)) != 43:
        errors.append("AI glossary must contain 43 unique technical support terms")
    if glossary.get("status") != "draft" or glossary.get("non_lexeme_boundary") != "Các mục dưới đây chỉ là chú giải cho cơ chế kỹ thuật trong packet AI-agent; không phải queue để tự phê duyệt từ vựng giao tiếp.":
        errors.append("AI glossary must remain draft support under the explicit non-lexeme boundary")
    for term in glossary_terms:
        if not all(isinstance(term.get(field), str) and term[field].strip() for field in ("id", "label", "meaning_vi", "explanation", "example", "why_it_matters")):
            errors.append(f"{term.get('id')}: incomplete glossary support")
        if term.get("status") != "draft" or not set(term.get("source_refs", [])) <= SOURCE_IDS:
            errors.append(f"{term.get('id')}: glossary status or source boundary is invalid")
        term_evidence_refs = term.get("claim_evidence_refs", [])
        if term.get("id") in CLAIM_EVIDENCE_GLOSSARY_IDS:
            evidence_record = evidence_term_by_id.get(term.get("id"), {})
            if not term_evidence_refs or term_evidence_refs != evidence_record.get("source_anchor_ids"):
                errors.append(f"{term.get('id')}: glossary evidence refs do not match the additive source-anchor record")
        elif term_evidence_refs:
            errors.append(f"{term.get('id')}: unregistered glossary evidence refs")

    if claim_evidence.get("schema_version") != 1 or claim_evidence.get("artifact_id") != "ai-agent-claim-evidence-v1-2026-09-13" or claim_evidence.get("status") != "claim_evidence_only_reviewed_with_source_anchors":
        errors.append("claim-level evidence artifact has an invalid identity or status")
    if set(evidence_anchor_ids) != CLAIM_EVIDENCE_SOURCE_IDS or len(evidence_anchor_ids) != len(CLAIM_EVIDENCE_SOURCE_IDS):
        errors.append("claim-level evidence must contain the exact set of official source anchors")
    for source in evidence_anchors:
        parsed_url = urlparse(str(source.get("url", "")))
        official_domain = str(source.get("official_domain", "")).casefold()
        host = (parsed_url.hostname or "").casefold()
        if parsed_url.scheme != "https" or not official_domain or not (host == official_domain or host.endswith("." + official_domain)):
            errors.append(f"{source.get('id')}: evidence URL is not HTTPS on its recorded official domain")
        source_sections = source.get("sections")
        required_anchor_fields = ("organization", "title", "supports", "scope_limit")
        if (
            not isinstance(source_sections, list)
            or not source_sections
            or not all(isinstance(section, str) and section.strip() for section in source_sections)
            or not all(
                isinstance(source.get(field), str) and source[field].strip()
                for field in required_anchor_fields
            )
        ):
            errors.append(f"{source.get('id')}: source anchor is missing section/support/scope evidence")
    if set(evidence_card_ids) != CLAIM_EVIDENCE_CARD_IDS or len(evidence_card_ids) != len(CLAIM_EVIDENCE_CARD_IDS):
        errors.append("claim-level evidence must cover the exact reviewed card claim set once")
    if set(evidence_term_ids) != CLAIM_EVIDENCE_GLOSSARY_IDS or len(evidence_term_ids) != len(CLAIM_EVIDENCE_GLOSSARY_IDS):
        errors.append("claim-level evidence must cover the exact reviewed glossary term set once")
    for record in [*evidence_cards, *evidence_terms]:
        refs = record.get("source_anchor_ids", [])
        if not refs or not set(refs) <= evidence_anchor_id_set or not record.get("support_type"):
            errors.append(f"{record.get('card_id', record.get('term_id'))}: claim record has unresolved source anchors")
    adoption_boundary = claim_evidence.get("resource_adoption_boundary", {})
    if adoption_boundary.get("new_resource_candidates_added") != 0 or adoption_boundary.get("new_resource_adoptions") != 0 or adoption_boundary.get("runtime_dependencies_added") != 0 or adoption_boundary.get("source_urls_are_claim_evidence_not_curriculum_or_runtime_adoptions") is not True:
        errors.append("supplemental claim sources must remain evidence-only under the resource-adoption process")

    if approval.get("schema_version") != 1 or approval.get("decided_by") != "hiep" or approval.get("decision") != "approved_for_published_study_by_hiep_non_lexeme_standing_policy":
        errors.append("AI approval must be the recorded Hiệp non-lexeme standing-policy decision")
    if approval.get("curriculum_id") != packet.get("curriculum_id") or approval.get("approved_scope", {}).get("expected_count") != 48:
        errors.append("AI approval scope does not match the packet")
    if approval.get("card_ids") != card_ids or approval.get("collection_ids") != collection_ids:
        errors.append("AI approval must name the exact ordered packet IDs")
    if approval.get("source_sha256", "").casefold() != sha256(PACKET_PATH):
        errors.append("AI approval packet fingerprint does not match current packet bytes")
    if approval.get("glossary_sha256", "").casefold() != sha256(GLOSSARY_PATH):
        errors.append("AI approval glossary fingerprint does not match current glossary bytes")
    if approval.get("graph_boundary_sha256", "").casefold() != sha256(BOUNDARY_PATH):
        errors.append("AI approval graph-boundary fingerprint does not match current revision bytes")
    if approval.get("review_boundary", {}).get("official_sources_remain_candidate_only_runtime_resources") is not True or approval.get("review_boundary", {}).get("ordinary_words_or_phrases_published") is not False:
        errors.append("AI approval does not preserve candidate-only sources and ordinary-lexeme boundary")

    if review_graph.get("schema_version") != 1 or review_graph.get("status") != "review" or review_graph.get("published") is not False or review_graph.get("runtime_inclusion") != "excluded_until_owner_review_and_approval":
        errors.append("original AI review graph must remain review-only")
    if graph_node_ids != NODE_IDS:
        errors.append("original AI review graph node set/order changed")
    base_prerequisites = {(edge.get("from"), edge.get("to"), edge.get("type")) for edge in review_graph.get("edges", []) if edge.get("type") == "prerequisite"}
    removed = boundary.get("edge_policy", {}).get("removed_from_runtime", [])
    removed_key = ("twogether-common-system", "ai-language-vs-program", "prerequisite")
    if len(removed) != 1 or tuple(removed[0].get(field) for field in ("from", "to", "type")) != removed_key or not removed[0].get("reason"):
        errors.append("graph boundary must explicitly remove only the questionable common-root prerequisite")
    if removed_key not in base_prerequisites:
        errors.append("base review graph no longer contains the historical edge being dispositioned")
    if boundary.get("schema_version") != 1 or boundary.get("status") != "approved_for_runtime_graph_boundary":
        errors.append("AI graph boundary revision is not approved for its additive runtime boundary")
    if boundary.get("base_graph_sha256", "").casefold() != sha256(REVIEW_GRAPH_PATH):
        errors.append("AI graph boundary base fingerprint does not match the immutable review graph")
    if boundary.get("node_policy", {}).get("source_node_ids") != NODE_IDS:
        errors.append("AI graph boundary does not preserve the twelve source node IDs")
    attachment = boundary.get("runtime_attachment", {})
    if attachment.get("domain_id") != "twogether-domain-ai-agent" or attachment.get("visual_anchor_node_id") != "twogether-common-transformation" or attachment.get("visual_anchor_edge_type") != "part_of" or attachment.get("domain_member_root") != "ai-language-vs-program":
        errors.append("AI graph boundary does not name the transformation anchor and AI domain root")

    if adoption.get("decision") != "candidate_only_no_runtime_authority" or adoption.get("process", {}).get("new_adoptions_in_this_checkpoint") != 0:
        errors.append("original five-source adoption review must remain candidate-only")
    if CANDIDATE_IDS & {item.get("id") for item in adoptions.get("resources", [])}:
        errors.append("an official AI candidate leaked into RESOURCE_ADOPTIONS.json")
    candidate_records = {item.get("id"): item for item in candidates.get("candidates", [])}
    for candidate_id in CANDIDATE_IDS:
        if candidate_records.get(candidate_id, {}).get("status") != "candidate_not_adopted":
            errors.append(f"{candidate_id}: candidate status was promoted")
    if lexeme_queue.get("status") != "review" or any(str(item.get("id", "")).startswith("ai-") for item in lexeme_queue.get("items", [])):
        errors.append("AI mechanism work must not publish or create true lexeme queue records")

    adapter = (ROOT / "src/dataAdapter.ts").read_text(encoding="utf-8")
    collections_runtime = (ROOT / "src/collections.ts").read_text(encoding="utf-8")
    framework = (ROOT / "src/knowledgeFramework.ts").read_text(encoding="utf-8")
    glossary_runtime = (ROOT / "src/glossary.ts").read_text(encoding="utf-8")
    curriculum_runtime = (ROOT / "src/aiAgentCurriculum.ts").read_text(encoding="utf-8")
    version_runtime = (ROOT / "src/approvedCurriculum.ts").read_text(encoding="utf-8")
    required_runtime_markers = {
        "src/aiAgentCurriculum.ts": ["AI_AGENT_CORE_CARDS", "AI_AGENT_CORE_NODES", "AI_AGENT_CORE_EDGES", "AI_AGENT_CORE_COLLECTIONS", "ai-agent-graph-boundary-v1-2026-09-13"],
        "src/dataAdapter.ts": ["AI_AGENT_CORE_CARDS", "AI_AGENT_CORE_NODES", "AI_AGENT_CORE_EDGES"],
        "src/collections.ts": ["AI_AGENT_CORE_COLLECTIONS"],
        "src/knowledgeFramework.ts": ["twogether-domain-ai-agent"],
        "src/glossary.ts": ["ai-agent-core-glossary-v1-2026-09-13", "aiAgentTerms"],
        "src/approvedCurriculum.ts": ["ai-agent-core-v1-48-2026-09-13"],
    }
    runtime_texts = {
        "src/aiAgentCurriculum.ts": curriculum_runtime,
        "src/dataAdapter.ts": adapter,
        "src/collections.ts": collections_runtime,
        "src/knowledgeFramework.ts": framework,
        "src/glossary.ts": glossary_runtime,
        "src/approvedCurriculum.ts": version_runtime,
    }
    for relative, markers in required_runtime_markers.items():
        for marker in markers:
            if marker not in runtime_texts[relative]:
                errors.append(f"{relative}: missing runtime marker {marker}")
    if "twogether-common-system" not in curriculum_runtime or "edge.type === \"prerequisite\"" not in curriculum_runtime:
        errors.append("AI runtime module must show the explicit historical common-root prerequisite removal")
    if "ai-agent-core-v1-48-2026-09-13" not in version_runtime:
        errors.append("content version pointer does not include AI Core")

    if errors:
        return report(errors)
    print("[PASS] AI-agent Core: 48 source-linked cards, 43 technical glossary supports, claim-level official anchors, exact approval and graph/runtime contract")
    print("[INFO] Source candidates remain unadopted; no ordinary lexeme, external dependency, learner data, UI, cloud setting or deployment was added")
    return 0


def report(errors: list[str]) -> int:
    print(f"[FAIL] AI-agent Core publication contract: {len(errors)} error(s)")
    for error in errors[:100]:
        print(f" - {error}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
