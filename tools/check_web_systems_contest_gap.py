#!/usr/bin/env python3
"""Validate the additive Web contest-gap packet and its publication boundary.

The historical Web Core packet, approval, readiness matrix, source registry,
glossary and true-lexeme queue are fingerprinted here so the new packet cannot
silently rewrite an older authority. The new records contain technical
mechanisms only; they do not approve ordinary English vocabulary.
"""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
PACKET_PATH = ROOT / "content/drafts/web-systems-contest-gap-v1-2026-09-13.json"
APPROVAL_PATH = ROOT / "content/reviews/web-systems-contest-gap-v1-standing-approval-2026-09-13.json"
SOURCE_PATH = ROOT / "content/sources/web-systems-contest-gap-official-sources-v1-2026-09-13.json"
GLOSSARY_PATH = ROOT / "content/revisions/web-systems-contest-gap-glossary-v1-2026-09-13.json"

IMMUTABLE_HASHES = {
    "content/drafts/web-systems-generative-core-v1.json": "5AA895F9BAF77476759E0A59ACDD2C4DB2B2C7647CBDFF9A2B331B15FE468CA4",
    "content/reviews/web-systems-generative-core-v1-standing-approval-2026-09-08.json": "AA18FB9AB8106DD47C9B154FF854C47C0E9E499ACAFD0E91788C3F8898940EAB",
    "50-Evidence/web-systems-readiness-matrix-2026-09-11.json": "78B8DF6758C9B5C61D9D996E45103AB05145EF1AB288C134FC7D86F10A8EE42D",
    "content/sources/web-systems-official-sources-v1.json": "32649E724E81ED44C492FF2F4B4B8AE685A5B92A380D0048AB753E2084948C2B",
    "content/revisions/web-systems-glossary-v1.json": "FE9BB9765C1C37998DF12EFC24CC1B088E4887179967BA662FDB5DC89B908AD7",
    "content/reviews/common-vocabulary-item-review-2026-09-11.json": "E8234F624AD09B86FBB2149528B91D373FD213361CFA750097CD12AF0E66D688",
}

CARD_IDS = [f"web-contest-gap-{index:03d}" for index in range(1, 11)]
COLLECTION_IDS = [
    "collection-web-contest-forms",
    "collection-web-contest-api-boundary",
    "collection-web-contest-mongo-evidence",
    "collection-web-contest-review",
]
KNOWN_NODES = {
    "web-platform-contracts",
    "web-browser-interface",
    "web-node",
    "web-express",
    "web-data",
    "web-mongodb",
    "web-integration-flow",
    "web-integration-debug",
}
EXPECTED_NODE_BY_CARD = {
    "web-contest-gap-001": "web-platform-contracts",
    "web-contest-gap-002": "web-platform-contracts",
    "web-contest-gap-003": "web-browser-interface",
    "web-contest-gap-004": "web-express",
    "web-contest-gap-005": "web-express",
    "web-contest-gap-006": "web-mongodb",
    "web-contest-gap-007": "web-mongodb",
    "web-contest-gap-008": "web-mongodb",
    "web-contest-gap-009": "web-integration-debug",
    "web-contest-gap-010": "web-integration-debug",
}
EXPECTED_PREREQUISITES = {
    "web-contest-gap-001": [],
    "web-contest-gap-002": [],
    "web-contest-gap-003": ["web-platform-contracts"],
    "web-contest-gap-004": ["web-platform-contracts", "web-node"],
    "web-contest-gap-005": ["web-platform-contracts", "web-node"],
    "web-contest-gap-006": ["web-express", "web-data"],
    "web-contest-gap-007": ["web-data"],
    "web-contest-gap-008": ["web-data"],
    "web-contest-gap-009": ["web-integration-flow"],
    "web-contest-gap-010": ["web-integration-flow"],
}
SOURCE_IDS = {
    "official-whatwg-forms",
    "official-mdn-form-structure",
    "official-mdn-constraint-validation",
    "official-mdn-event-prevent-default",
    "official-mdn-html-accessibility",
    "official-mdn-aria-describedby",
    "official-mdn-aria-invalid",
    "official-express-routing",
    "official-express-error-handling",
    "official-express-security",
    "official-owasp-bola",
    "official-owasp-property-authorization",
    "official-mongodb-unique-index",
    "official-mongodb-query-optimization",
    "official-mongodb-explain",
    "official-mongodb-schema-validation",
    "official-mongodb-client-library-best-practices",
    "official-w3c-trace-context",
    "official-owasp-logging",
    "official-git-diff",
}
LEXEME_FIELDS = {
    "headword", "lemma", "phrase", "part_of_speech", "ipa", "meaning_vi",
    "definition", "collocations", "pronunciation",
}
GLOSSARY_FORBIDDEN_FIELDS = LEXEME_FIELDS - {"meaning_vi"}
REQUIRED_CARD_FIELDS = {
    "id", "track", "collection_id", "node_id", "card_type", "prompt",
    "model_answer", "explanation", "misconception", "transfer_prompt",
    "transfer_answer", "glossary_refs", "prerequisite_node_ids", "source_refs",
    "evidence_refs", "status", "author", "reviewer",
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def fail(errors: list[str]) -> int:
    print(f"[FAIL] Web contest-gap contract: {len(errors)} error(s)")
    for error in errors:
        print(f" - {error}")
    return 1


def main() -> int:
    errors: list[str] = []
    for relative, expected in IMMUTABLE_HASHES.items():
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"missing historical artifact: {relative}")
        elif digest(path) != expected:
            errors.append(f"historical artifact was mutated: {relative}")
    for path in (PACKET_PATH, APPROVAL_PATH, SOURCE_PATH, GLOSSARY_PATH):
        if not path.is_file():
            errors.append(f"missing additive artifact: {path.relative_to(ROOT)}")
    if errors:
        return fail(errors)

    packet = load(PACKET_PATH)
    approval = load(APPROVAL_PATH)
    sources = load(SOURCE_PATH)
    glossary = load(GLOSSARY_PATH)
    cards = packet.get("cards", [])
    collections = packet.get("collections", [])
    card_ids = [card.get("id") for card in cards]
    collection_ids = [collection.get("id") for collection in collections]
    collected_ids = [card_id for collection in collections for card_id in collection.get("card_ids", [])]
    source_records = sources.get("sources", [])
    source_ids = {source.get("id") for source in source_records}
    glossary_terms = glossary.get("terms", [])
    glossary_ids = {term.get("id") for term in glossary_terms}
    old_glossary = load(ROOT / "content/revisions/web-systems-glossary-v1.json")
    all_glossary_ids = glossary_ids | {term.get("id") for term in old_glossary.get("terms", [])}
    runtime_text = "\n".join(
        (ROOT / relative).read_text(encoding="utf-8")
        for relative in (
            "src/webSystemsContestGap.ts",
            "src/dataAdapter.ts",
            "src/collections.ts",
            "src/glossary.ts",
            "src/approvedCurriculum.ts",
        )
    )

    if packet.get("schema_version") != 1 or packet.get("packet_id") != "web-systems-contest-gap-v1-2026-09-13" or packet.get("curriculum_id") != "web-systems-contest-gap-v1" or packet.get("status") != "review":
        errors.append("packet identity/status is invalid")
    if card_ids != CARD_IDS or len(set(card_ids)) != 10:
        errors.append("packet must contain the exact ten ordered stable card IDs")
    if collection_ids != COLLECTION_IDS or len(set(collection_ids)) != 4:
        errors.append("packet must contain the exact four ordered collection IDs")
    if Counter(collected_ids) != Counter(card_ids):
        errors.append("collections must partition the ten packet cards exactly once")
    if packet.get("derived_from", {}).get("readiness_matrix") != "50-Evidence/web-systems-readiness-matrix-2026-09-11.json" or packet.get("derived_from", {}).get("readiness_matrix_sha256") != IMMUTABLE_HASHES["50-Evidence/web-systems-readiness-matrix-2026-09-11.json"]:
        errors.append("packet must fingerprint the immutable historical readiness matrix")
    if packet.get("derived_from", {}).get("source_registry") != "content/sources/web-systems-contest-gap-official-sources-v1-2026-09-13.json":
        errors.append("packet must point to the additive official source registry")
    boundary = packet.get("publication_boundary", {})
    if boundary.get("runtime_inclusion") != "candidate_until_packet_gate":
        errors.append("packet must remain candidate until the focused packet gate")
    for key in ("true_lexemes_published", "vocabulary_queue_changed", "learner_data_touched", "ui_changed", "deploy_or_cloud_changed", "runtime_dependencies_added", "raw_source_packets_mutated", "approval_manifests_mutated"):
        if boundary.get(key) is not False:
            errors.append(f"packet boundary {key} must remain false")

    if sources.get("schema_version") != 1 or sources.get("source_registry_id") != "web-systems-contest-gap-official-sources-v1" or sources.get("captured_at") != "2026-09-13" or sources.get("status") != "reviewed_official_source_map":
        errors.append("source registry identity/status/date is invalid")
    if source_ids != SOURCE_IDS or len(source_records) != 20:
        errors.append("source registry must contain exactly the 20 selected official source IDs")
    official_hosts = {
        "html.spec.whatwg.org": "html.spec.whatwg.org",
        "developer.mozilla.org": "developer.mozilla.org",
        "expressjs.com": "expressjs.com",
        "api-security.owasp.org": "api-security.owasp.org",
        "cheatsheetseries.owasp.org": "cheatsheetseries.owasp.org",
        "www.mongodb.com": "www.mongodb.com",
        "www.w3.org": "www.w3.org",
        "git-scm.com": "git-scm.com",
    }
    for source in source_records:
        parsed = urlparse(str(source.get("url", "")))
        host = (parsed.hostname or "").casefold()
        if parsed.scheme != "https" or host not in official_hosts:
            errors.append(f"{source.get('id')}: source URL is not HTTPS on an allowed official host")
        if source.get("accessed_at") != "2026-09-13" or not source.get("sections") or not all(str(section).strip() for section in source.get("sections", [])) or not str(source.get("supports", "")).strip() or not str(source.get("scope_limit", "")).strip():
            errors.append(f"{source.get('id')}: source lacks dated section/support/scope evidence")
    if len({source.get("url") for source in source_records}) != len(source_records):
        errors.append("source URLs must be unique")

    if glossary.get("schema_version") != 1 or glossary.get("revision_id") != "web-systems-contest-gap-glossary-v1-2026-09-13" or glossary.get("status") != "owner_directed_learning_scaffold" or "lexeme" not in glossary.get("non_lexeme_boundary", "").casefold():
        errors.append("technical glossary identity/status/non-lexeme boundary is invalid")
    if len(glossary_terms) != 17 or len(glossary_ids) != 17:
        errors.append("technical glossary must contain exactly 17 unique support terms")
    for term in glossary_terms:
        if not all(isinstance(term.get(field), str) and term[field].strip() for field in ("id", "label", "meaning_vi", "explanation", "example", "why_it_matters")):
            errors.append(f"{term.get('id')}: glossary support is incomplete")
        if not term.get("source_refs") or not set(term.get("source_refs", [])) <= SOURCE_IDS:
            errors.append(f"{term.get('id')}: glossary source refs are outside the additive registry")
        if set(term) & GLOSSARY_FORBIDDEN_FIELDS:
            errors.append(f"{term.get('id')}: true-lexeme field leaked into technical support")

    for card in cards:
        card_id = str(card.get("id"))
        missing = REQUIRED_CARD_FIELDS - set(card)
        if missing:
            errors.append(f"{card_id}: missing fields {sorted(missing)}")
        if card.get("track") != "web-systems-contest-gap" or card.get("status") != "review" or card.get("reviewer") is not None:
            errors.append(f"{card_id}: packet status/provenance is not review-only")
        if card.get("node_id") != EXPECTED_NODE_BY_CARD.get(card_id) or card.get("collection_id") not in COLLECTION_IDS:
            errors.append(f"{card_id}: node or collection placement is outside the bounded packet")
        if card.get("prerequisite_node_ids") != EXPECTED_PREREQUISITES.get(card_id):
            errors.append(f"{card_id}: prerequisite placement changed from the reviewed bounded DAG relation")
        for field in ("prompt", "model_answer", "explanation", "misconception", "transfer_prompt", "transfer_answer"):
            if not isinstance(card.get(field), str) or not card[field].strip():
                errors.append(f"{card_id}: empty {field}")
        if str(card.get("prompt", "")).count("?") != 1 or str(card.get("transfer_prompt", "")).count("?") != 1:
            errors.append(f"{card_id}: prompt and transfer prompt must each contain exactly one visible question mark")
        if len(str(card.get("model_answer", "")).split()) > 40:
            errors.append(f"{card_id}: model answer exceeds 40 words")
        if not card.get("source_refs") or not set(card.get("source_refs", [])) <= SOURCE_IDS:
            errors.append(f"{card_id}: source refs are empty or outside the additive registry")
        if not card.get("glossary_refs") or not set(card.get("glossary_refs", [])) <= all_glossary_ids:
            errors.append(f"{card_id}: glossary refs do not resolve to existing or additive Web support")
        if not card.get("evidence_refs") or any(not str(ref).strip() for ref in card.get("evidence_refs", [])):
            errors.append(f"{card_id}: gap evidence refs are missing")
        if set(card) & LEXEME_FIELDS:
            errors.append(f"{card_id}: true-lexeme field leaked into mechanism packet")
        if card.get("node_id") in card.get("prerequisite_node_ids", []):
            errors.append(f"{card_id}: self prerequisite is forbidden")

    card_by_id = {card.get("id"): card for card in cards}
    for collection in collections:
        if collection.get("track") != "web-systems-contest-gap" or collection.get("status") != "review" or collection.get("node_id") not in KNOWN_NODES:
            errors.append(f"{collection.get('id')}: collection metadata or root is invalid")
        if not str(collection.get("title", "")).strip() or not str(collection.get("description", "")).strip():
            errors.append(f"{collection.get('id')}: collection metadata is incomplete")
        for card_id in collection.get("card_ids", []):
            if card_id not in card_by_id or card_by_id[card_id].get("collection_id") != collection.get("id"):
                errors.append(f"{collection.get('id')}: card ownership is inconsistent for {card_id}")

    if approval.get("schema_version") != 1 or approval.get("decided_by") != "hiep" or approval.get("decision") != "approved_for_published_study_by_hiep_non_lexeme_standing_policy":
        errors.append("approval is not the exact Hiệp non-lexeme standing-policy decision")
    if approval.get("curriculum_id") != packet.get("curriculum_id") or approval.get("source_packet") != "content/drafts/web-systems-contest-gap-v1-2026-09-13.json" or approval.get("source_registry") != "content/sources/web-systems-contest-gap-official-sources-v1-2026-09-13.json" or approval.get("glossary_revision") != "content/revisions/web-systems-contest-gap-glossary-v1-2026-09-13.json":
        errors.append("approval does not bind the exact additive packet, source registry and glossary")
    if approval.get("approved_scope", {}).get("expected_count") != 10 or "no true lexeme" not in approval.get("approved_scope", {}).get("rule", ""):
        errors.append("approval scope must be exactly ten non-lexeme mechanisms")
    if approval.get("card_ids") != card_ids or approval.get("collection_ids") != collection_ids:
        errors.append("approval must name the exact ordered packet IDs")
    if approval.get("source_sha256", "").upper() != digest(PACKET_PATH) or approval.get("source_registry_sha256", "").upper() != digest(SOURCE_PATH) or approval.get("glossary_sha256", "").upper() != digest(GLOSSARY_PATH):
        errors.append("approval fingerprints do not match current additive bytes")
    if approval.get("graph_boundary", {}).get("new_nodes") != 0 or approval.get("graph_boundary", {}).get("new_edges") != 0:
        errors.append("approval must record zero new graph nodes and edges")
    review_boundary = approval.get("review_boundary", {})
    for key in ("official_sources_are_evidence_not_adopted_runtime_resources", "technical_glossary_is_non_lexeme_support"):
        if review_boundary.get(key) is not True:
            errors.append(f"approval review boundary {key} is not protected")
    for key in ("old_web_packet_mutated", "old_web_approval_mutated", "learner_data_touched", "ui_changed", "cloud_or_deploy_changed"):
        if review_boundary.get(key) is not False:
            errors.append(f"approval review boundary {key} must remain false")

    if "WEB_SYSTEMS_CONTEST_GAP_CARDS" not in runtime_text or "WEB_SYSTEMS_CONTEST_GAP_COLLECTIONS" not in runtime_text or "webSystemsContestGapGlossary" not in runtime_text or "web-contest-gap-v1-10" not in runtime_text:
        errors.append("runtime wiring is missing the additive packet, collections, glossary or content-version marker")
    if any(queue_id in runtime_text for queue_id in ("lexeme-review-001", "lexeme-review-002", "lexeme-review-003", "lexeme-review-004", "lexeme-review-005", "lexeme-review-006", "lexeme-review-007", "lexeme-review-008", "lexeme-review-009", "lexeme-review-010", "lexeme-review-011", "lexeme-review-012", "lexeme-review-013", "lexeme-review-014", "lexeme-review-015", "lexeme-review-016", "lexeme-review-017", "lexeme-review-018", "lexeme-review-019")):
        errors.append("a true-lexeme review queue ID leaked into runtime source")
    if "WEB_SYSTEMS_CONTEST_GAP_NODES" in runtime_text or "WEB_SYSTEMS_CONTEST_GAP_EDGES" in runtime_text:
        errors.append("contest-gap runtime must not invent a parallel graph")

    if errors:
        return fail(errors)
    print("[PASS] Web contest-gap packet: 10 additive non-lexeme cards, 4 collections, 17 technical supports, official source map, immutable historical boundary and runtime wiring")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
