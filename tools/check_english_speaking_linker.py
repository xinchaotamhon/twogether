#!/usr/bin/env python3
"""Validate the additive English speaking/linker packet and its boundaries."""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
PACKET_PATH = ROOT / "content/drafts/english-speaking-linker-v1-2026-09-13.json"
APPROVAL_PATH = ROOT / "content/reviews/english-speaking-linker-standing-approval-2026-09-13.json"
GLOSSARY_PATH = ROOT / "content/revisions/english-speaking-linker-glossary-v1-2026-09-13.json"
SOURCE_PATH = ROOT / "content/sources/english-speaking-linker-official-sources-v1.json"
QUEUE_PATH = ROOT / "content/reviews/common-vocabulary-item-review-speaking-v1-2026-09-13.json"
BASE_QUEUE_PATH = ROOT / "content/reviews/common-vocabulary-item-review-2026-09-11.json"
SPEAKING_REVIEW_PATH = ROOT / "content/reviews/speaking-production-corrections-v1.json"
ADAPTER_PATH = ROOT / "src/dataAdapter.ts"
COLLECTIONS_PATH = ROOT / "src/collections.ts"
GLOSSARY_RUNTIME_PATH = ROOT / "src/glossary.ts"
RUNTIME_MODULE_PATH = ROOT / "src/englishSpeakingLinker.ts"
CURRICULUM_PATH = ROOT / "src/approvedCurriculum.ts"

EXPECTED_CARD_IDS = [
    "english-speaking-clause-boundary-01",
    "english-speaking-parallel-01",
    "english-speaking-linker-reason-result-01",
    "english-speaking-linker-stance-relation-01",
    "english-speaking-linker-reference-back-01",
]
EXPECTED_COLLECTION_IDS = [
    "collection-english-speaking-clause-control",
    "collection-english-speaking-discourse-relations",
]
EXPECTED_SOURCE_IDS = {
    "official-cambridge-clauses-sentences",
    "official-cambridge-punctuation-clauses",
    "official-cambridge-finite-nonfinite",
    "official-cambridge-conjunctions-adding",
    "official-cambridge-causes-results",
    "official-cambridge-contrasting",
    "official-cambridge-discourse-markers",
    "official-cambridge-relative-whole-sentence",
}
EXPECTED_GLOSSARY_IDS = {
    "english-speaking-independent-clause",
    "english-speaking-sentence-boundary",
    "english-speaking-parallel-structure",
    "english-speaking-discourse-relation",
    "english-speaking-reason-result",
    "english-speaking-stance-marker",
    "english-speaking-proposition",
    "english-speaking-reference-back",
}
RESOLVABLE_EXISTING_GLOSSARY_IDS = {"non-finite-verb", "relative-clause"}
EXPECTED_QUEUE_IDS = [
    "lexeme-review-016-spend-time-with",
    "lexeme-review-017-worry",
    "lexeme-review-018-consider-yourself",
    "lexeme-review-019-see-yourself-as",
]
HUMAN_ATTACHMENT_SHA256 = "B7A870796B3B1B1BAF83ABB544F4150E2173CDDF346DDAA659B16AB40942CB03"
BASE_QUEUE_SHA256 = "E8234F624AD09B86FBB2149528B91D373FD213361CFA750097CD12AF0E66D688"
SPEAKING_REVIEW_SHA256 = "EE14FD18AE814E0332A5D9B0C3E7231B80A0888B4C82C9D1EA20B9DFDF4351D2"
CARD_TYPES = {"core_recall", "mechanism", "contrast", "boundary", "application", "production"}
LEXEME_FIELDS = {"headword", "lemma", "phrase", "part_of_speech", "ipa", "meaning_vi", "definition", "lexeme"}
KNOWN_NODES = {f"core-en-module-{index:02d}" for index in range(1, 11)}


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def fail(errors: list[str]) -> int:
    print(f"[FAIL] English speaking/linker contract: {len(errors)} error(s)")
    for error in errors:
        print(f" - {error}")
    return 1


def main() -> int:
    errors: list[str] = []
    required_paths = [
        PACKET_PATH, APPROVAL_PATH, GLOSSARY_PATH, SOURCE_PATH, QUEUE_PATH,
        BASE_QUEUE_PATH, SPEAKING_REVIEW_PATH, ADAPTER_PATH, COLLECTIONS_PATH,
        GLOSSARY_RUNTIME_PATH, RUNTIME_MODULE_PATH, CURRICULUM_PATH,
    ]
    for path in required_paths:
        if not path.is_file():
            errors.append(f"missing artifact: {path.relative_to(ROOT)}")
    if errors:
        return fail(errors)

    try:
        packet = read_json(PACKET_PATH)
        approval = read_json(APPROVAL_PATH)
        glossary = read_json(GLOSSARY_PATH)
        sources = read_json(SOURCE_PATH)
        queue = read_json(QUEUE_PATH)
        base_queue = read_json(BASE_QUEUE_PATH)
        speaking_review = read_json(SPEAKING_REVIEW_PATH)
    except (OSError, json.JSONDecodeError) as error:
        return fail([f"JSON artifact cannot be read: {error}"])

    cards = packet.get("cards", [])
    card_ids = [card.get("id") for card in cards]
    collections = packet.get("collections", [])
    collection_ids = [collection.get("id") for collection in collections]
    collected_ids = [card_id for collection in collections for card_id in collection.get("card_ids", [])]
    packet_boundary = packet.get("publication_boundary", {})
    source_records = sources.get("sources", [])
    source_ids = {record.get("id") for record in source_records}
    glossary_terms = glossary.get("terms", [])
    glossary_ids = {term.get("id") for term in glossary_terms}
    runtime_text = "\n".join(path.read_text(encoding="utf-8") for path in (ADAPTER_PATH, COLLECTIONS_PATH, GLOSSARY_RUNTIME_PATH, RUNTIME_MODULE_PATH, CURRICULUM_PATH))

    if packet.get("schema_version") != 1 or packet.get("packet_id") != "english-speaking-linker-v1-2026-09-13" or packet.get("curriculum_id") != "english-speaking-linker-v1" or packet.get("status") != "review":
        errors.append("packet must remain the review-stage speaking/linker v1 packet")
    if card_ids != EXPECTED_CARD_IDS or len(set(card_ids)) != len(EXPECTED_CARD_IDS):
        errors.append("packet must contain the exact five ordered stable card IDs")
    if collection_ids != EXPECTED_COLLECTION_IDS or len(set(collection_ids)) != len(EXPECTED_COLLECTION_IDS):
        errors.append("packet must contain the exact two ordered collection IDs")
    if Counter(collected_ids) != Counter(card_ids):
        errors.append("collections must partition the five packet cards exactly once")
    if packet.get("derived_from", {}).get("human_attachment_sha256") != HUMAN_ATTACHMENT_SHA256:
        errors.append("packet must preserve the observed human-attachment fingerprint")
    if packet.get("derived_from", {}).get("source_registry") != "content/sources/english-speaking-linker-official-sources-v1.json":
        errors.append("packet must point to its official source registry")
    if packet_boundary.get("runtime_inclusion") != "candidate_until_packet_gate":
        errors.append("packet must remain candidate until its focused gate")
    for key in ("true_lexemes_published", "vocabulary_queue_changed", "learner_data_touched", "ui_changed", "deploy_or_cloud_changed"):
        if packet_boundary.get(key) is not False:
            errors.append(f"packet boundary {key} must remain false")

    required_card_fields = {
        "id", "track", "collection_id", "node_id", "card_type", "prompt", "model_answer",
        "explanation", "misconception", "transfer_prompt", "transfer_answer", "glossary_refs",
        "prerequisite_node_ids", "source_refs", "evidence_refs", "status", "author", "reviewer",
    }
    card_by_id = {card.get("id"): card for card in cards}
    for card in cards:
        card_id = card.get("id")
        missing = required_card_fields - set(card)
        if missing:
            errors.append(f"{card_id}: missing fields {sorted(missing)}")
        if card.get("track") != "english-speaking-linker" or card.get("status") != "review" or card.get("reviewer") is not None:
            errors.append(f"{card_id}: packet status/provenance must be review-only")
        if card.get("card_type") not in CARD_TYPES or card.get("node_id") not in KNOWN_NODES:
            errors.append(f"{card_id}: invalid card type or node")
        for field in ("prompt", "model_answer", "explanation", "misconception", "transfer_prompt", "transfer_answer"):
            if not isinstance(card.get(field), str) or not card[field].strip():
                errors.append(f"{card_id}: empty {field}")
        if str(card.get("prompt", "")).count("?") != 1 or str(card.get("transfer_prompt", "")).count("?") != 1:
            errors.append(f"{card_id}: prompt and transfer prompt must each have one visible question mark")
        if len(str(card.get("model_answer", "")).split()) > 40:
            errors.append(f"{card_id}: model_answer exceeds the compact 40-word limit")
        if not card.get("source_refs") or not set(card.get("source_refs", [])) <= EXPECTED_SOURCE_IDS:
            errors.append(f"{card_id}: source refs are empty or outside the official speaking registry")
        if not card.get("evidence_refs") or HUMAN_ATTACHMENT_SHA256 not in " ".join(card.get("evidence_refs", [])) and card_id in EXPECTED_CARD_IDS[:2]:
            errors.append(f"{card_id}: observed-need evidence is missing")
        if not card.get("glossary_refs") or not set(card.get("glossary_refs", [])) <= (glossary_ids | RESOLVABLE_EXISTING_GLOSSARY_IDS):
            errors.append(f"{card_id}: glossary refs do not resolve")
        if card.get("node_id") in card.get("prerequisite_node_ids", []):
            errors.append(f"{card_id}: self prerequisite is forbidden")
        if set(card) & LEXEME_FIELDS:
            errors.append(f"{card_id}: a true-lexeme field leaked into the mechanism packet")
        if card.get("collection_id") not in EXPECTED_COLLECTION_IDS:
            errors.append(f"{card_id}: collection ID is outside the approved scope")

    for collection in collections:
        if collection.get("track") != "english-speaking-linker" or collection.get("status") != "review":
            errors.append(f"{collection.get('id')}: collection must remain review-only")
        if not collection.get("title", "").strip() or not collection.get("description", "").strip():
            errors.append(f"{collection.get('id')}: collection metadata is incomplete")
        if collection.get("node_id") not in KNOWN_NODES:
            errors.append(f"{collection.get('id')}: collection node is unknown")
        for card_id in collection.get("card_ids", []):
            if card_id not in card_by_id:
                errors.append(f"{collection.get('id')}: unknown card {card_id}")
            elif card_by_id[card_id].get("collection_id") != collection.get("id"):
                errors.append(f"{card_id}: card collection ownership disagrees with packet collection")

    if approval.get("schema_version") != 1 or approval.get("decided_by") != "hiep" or approval.get("decision") != "approved_for_published_study_by_hiep_non_lexeme_standing_policy":
        errors.append("approval must be the exact Hiệp non-lexeme standing-policy decision")
    if approval.get("curriculum_id") != packet.get("curriculum_id") or approval.get("source_packet") != "content/drafts/english-speaking-linker-v1-2026-09-13.json":
        errors.append("approval must name the exact packet")
    if approval.get("approved_scope", {}).get("expected_count") != 5 or "no true lexeme" not in approval.get("approved_scope", {}).get("rule", ""):
        errors.append("approval scope must be exactly five non-lexeme mechanisms")
    if approval.get("card_ids") != card_ids or approval.get("collection_ids") != collection_ids:
        errors.append("approval must name the exact ordered packet IDs")
    if approval.get("source_sha256", "").upper() != digest(PACKET_PATH):
        errors.append("approval packet fingerprint does not match current packet bytes")
    if approval.get("source_registry") != "content/sources/english-speaking-linker-official-sources-v1.json" or approval.get("glossary_revision") != "content/revisions/english-speaking-linker-glossary-v1-2026-09-13.json":
        errors.append("approval must bind the source registry and glossary revision")

    if sources.get("schema_version") != 1 or sources.get("source_registry_id") != "english-speaking-linker-official-sources-v1" or sources.get("captured_at") != "2026-09-13" or sources.get("status") != "reviewed_official_source_map":
        errors.append("source registry identity/status/date is invalid")
    if source_ids != EXPECTED_SOURCE_IDS or len(source_records) != 8:
        errors.append("source registry must contain exactly the eight official Cambridge source IDs")
    source_urls = []
    for source in source_records:
        parsed = urlparse(str(source.get("url", "")))
        source_urls.append(source.get("url"))
        if parsed.scheme != "https" or parsed.hostname != "dictionary.cambridge.org":
            errors.append(f"{source.get('id')}: source URL must be HTTPS on dictionary.cambridge.org")
        if source.get("accessed_at") != "2026-09-13" or not source.get("sections") or not all(str(section).strip() for section in source.get("sections", [])) or not str(source.get("supports", "")).strip() or not str(source.get("scope_limit", "")).strip():
            errors.append(f"{source.get('id')}: source must record date, sections, support and scope limit")
    if len(source_urls) != len(set(source_urls)):
        errors.append("source registry URLs must be unique")

    if glossary.get("schema_version") != 1 or glossary.get("revision_id") != "english-speaking-linker-glossary-v1-2026-09-13" or glossary.get("status") != "owner_directed_learning_scaffold":
        errors.append("speaking glossary revision identity/status is invalid")
    if {term.get("id") for term in glossary_terms} != EXPECTED_GLOSSARY_IDS or len(glossary_terms) != 8:
        errors.append("speaking glossary must contain exactly eight ordered support terms")
    for term in glossary_terms:
        if not all(isinstance(term.get(field), str) and term[field].strip() for field in ("id", "label", "meaning_vi", "explanation", "example", "why_it_matters")):
            errors.append(f"{term.get('id')}: glossary support is incomplete")
        if not term.get("source_refs") or not set(term.get("source_refs", [])) <= EXPECTED_SOURCE_IDS:
            errors.append(f"{term.get('id')}: glossary source refs are invalid")

    if digest(BASE_QUEUE_PATH) != BASE_QUEUE_SHA256 or len(base_queue.get("items", [])) != 15 or base_queue.get("status") != "review" or base_queue.get("published") is not False or base_queue.get("runtime_inclusion") != "excluded_until_individual_owner_decision":
        errors.append("the historical 15-item vocabulary queue must remain byte-identical and review-only")
    if digest(SPEAKING_REVIEW_PATH) != SPEAKING_REVIEW_SHA256 or len(speaking_review.get("records", [])) != 21 or speaking_review.get("status") != "review" or speaking_review.get("runtime_publication") != "not_published":
        errors.append("the historical 21-record speaking packet must remain byte-identical and unpublished")

    queue_items = queue.get("items", [])
    queue_ids = [item.get("id") for item in queue_items]
    if queue.get("schema_version") != 1 or queue.get("packet_id") != "common-vocabulary-item-review-speaking-v1-2026-09-13" or queue.get("status") != "review" or queue.get("published") is not False or queue.get("runtime_inclusion") != "excluded_until_individual_owner_decision":
        errors.append("new vocabulary queue must remain review-only and excluded from runtime")
    if queue_ids != EXPECTED_QUEUE_IDS or len(set(queue_ids)) != 4:
        errors.append("new vocabulary queue must contain exactly the four ordered 016–019 IDs")
    if queue.get("source_boundary", {}).get("human_attachment_sha256") != HUMAN_ATTACHMENT_SHA256 or queue.get("source_boundary", {}).get("base_queue") != "content/reviews/common-vocabulary-item-review-2026-09-11.json":
        errors.append("new vocabulary queue must preserve its source and base-queue boundary")
    if queue.get("review_surface", {}).get("decision_granularity") != "one item at a time" or queue.get("review_surface", {}).get("default_decision") is not None:
        errors.append("new vocabulary queue must require one-item-at-a-time decisions")
    for item in queue_items:
        if not isinstance(item.get("headword_or_phrase"), str) or not item["headword_or_phrase"].strip() or not isinstance(item.get("part_of_speech"), str) or not item["part_of_speech"].strip() or not isinstance(item.get("meaning_vi"), str) or not item["meaning_vi"].strip() or not isinstance(item.get("original_example"), str) or not item["original_example"].strip() or not isinstance(item.get("high_value_pattern"), str) or not item["high_value_pattern"].strip():
            errors.append(f"{item.get('id')}: queue item metadata is incomplete")
        ipa = item.get("ipa", {})
        if not isinstance(ipa.get("uk"), str) or not ipa["uk"].strip() or not isinstance(ipa.get("us"), str) or not ipa["us"].strip() or not isinstance(ipa.get("confidence"), str) or not ipa["confidence"].strip():
            errors.append(f"{item.get('id')}: queue item IPA/confidence metadata is incomplete")
        if item.get("status") != "review" or item.get("approved_by_hiep") is not None or item.get("published") is not False:
            errors.append(f"{item.get('id')}: queue item has crossed its individual approval boundary")
        if item.get("proposed_node_id") not in KNOWN_NODES or not item.get("proposed_relations"):
            errors.append(f"{item.get('id')}: queue item proposed graph placement is incomplete")
        if not item.get("source_refs") or HUMAN_ATTACHMENT_SHA256 not in " ".join(item.get("source_refs", [])):
            errors.append(f"{item.get('id')}: queue item lacks human observed-need provenance")
        ipa_source = item.get("ipa_source", {})
        if ipa_source.get("provider") != "Cambridge Dictionary" or ipa_source.get("access_date") != "2026-09-13":
            errors.append(f"{item.get('id')}: IPA provenance must remain Cambridge/date-bound")

    for queue_id in EXPECTED_QUEUE_IDS:
        if queue_id in runtime_text:
            errors.append(f"{queue_id}: review-only lexeme leaked into runtime source")
    for marker in ("ENGLISH_SPEAKING_LINKER_CARDS", "ENGLISH_SPEAKING_LINKER_COLLECTIONS", "speakingLinkerGlossary", "ENGLISH_SPEAKING_LINKER_VERSION"):
        if marker not in runtime_text:
            errors.append(f"runtime wiring is missing {marker}")
    if "speaking-linker-v1-5" not in CURRICULUM_PATH.read_text(encoding="utf-8"):
        errors.append("approved content version must include the speaking/linker additive revision")

    if errors:
        return fail(errors)
    print("[PASS] English speaking/linker packet, official-source map, glossary scaffold, lexeme queue boundary and runtime wiring are valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
