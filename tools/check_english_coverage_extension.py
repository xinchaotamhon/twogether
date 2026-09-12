#!/usr/bin/env python3
"""Validate the additive, non-lexeme English coverage extension.

The original English Core packet and approval remain historical authority. This
gate checks the separate extension packet, its standing-policy decision record,
source registry, glossary support and the explicit matrix delta.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
PACKET_PATH = ROOT / "content/drafts/english-coverage-extension-v1.json"
APPROVAL_PATH = ROOT / "content/reviews/english-coverage-extension-standing-approval-2026-09-12.json"
SOURCE_PATH = ROOT / "content/sources/english-coverage-extension-official-sources-v1.json"
GLOSSARY_PATH = ROOT / "content/revisions/english-coverage-extension-glossary-v1.json"
MATRIX_DELTA_PATH = ROOT / "50-Evidence/english-coverage-extension-matrix-2026-09-12.json"
BASE_MATRIX_PATH = ROOT / "50-Evidence/english-coverage-matrix-2026-09-11.json"

CARD_TYPES = {"core_recall", "mechanism", "contrast", "boundary", "application", "production"}
CORE_GLOSSARY_IDS = {
    "clause",
    "reference",
    "tense",
    "discourse",
    "noun-phrase",
    "modifier",
    "auxiliary",
    "non-finite-verb",
    "core-pattern",
    "core-slot",
    "core-noun",
}
EXPECTED_CARD_IDS = [
    "english-extension-comparison-01",
    "english-extension-comparison-02",
    "english-extension-comparison-03",
    "english-extension-comparison-04",
    "english-extension-reported-speech-01",
    "english-extension-reported-speech-02",
    "english-extension-reported-speech-03",
    "english-extension-reported-speech-04",
    "english-extension-verb-patterns-01",
    "english-extension-verb-patterns-02",
    "english-extension-verb-patterns-03",
    "english-extension-verb-patterns-04",
    "english-extension-form-contrast-01",
    "english-extension-form-contrast-02",
    "english-extension-form-contrast-03",
    "english-extension-form-contrast-04",
]
EXPECTED_COLLECTION_IDS = [
    "collection-english-extension-comparison",
    "collection-english-extension-reported-speech",
    "collection-english-extension-verb-patterns",
    "collection-english-extension-form-contrast",
]
MATRIX_UPDATES = {
    "comparison": {
        "status": "covered",
        "card_ids": EXPECTED_CARD_IDS[0:4],
    },
    "reported-speech": {
        "status": "covered",
        "card_ids": EXPECTED_CARD_IDS[4:8],
    },
    "gerund-infinitive": {
        "status": "covered",
        "card_ids": EXPECTED_CARD_IDS[8:12],
    },
    "adjectives-adverbs": {
        "status": "partial",
        "card_ids": EXPECTED_CARD_IDS[12:14],
    },
    "prepositions": {
        "status": "partial",
        "card_ids": EXPECTED_CARD_IDS[14:16],
    },
}


def load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    errors: list[str] = []
    packet = load(PACKET_PATH)
    approval = load(APPROVAL_PATH)
    sources = load(SOURCE_PATH)
    glossary = load(GLOSSARY_PATH)
    delta = load(MATRIX_DELTA_PATH)
    base_matrix = load(BASE_MATRIX_PATH)

    source_ids = {source.get("id") for source in sources.get("sources", [])}
    glossary_ids = CORE_GLOSSARY_IDS | {
        "a2-" + quote(str(term.get("label", "")).lower(), safe="-_.!~*'()")
        for term in load(ROOT / "content/revisions/empower-a2-glossary-v1.json").get("terms", [])
    } | {term.get("id") for term in glossary.get("terms", [])}
    node_ids = {node.get("id") for node in load(ROOT / "content/drafts/core-curriculum-drafts-v2.json").get("nodes", [])}

    cards = packet.get("cards", [])
    collections = packet.get("collections", [])
    card_ids = [card.get("id") for card in cards]
    collection_ids = [collection.get("id") for collection in collections]
    collected_ids = [card_id for collection in collections for card_id in collection.get("card_ids", [])]

    if packet.get("schema_version") != 1 or packet.get("status") != "review" or packet.get("curriculum_id") != "english-coverage-extension-v1":
        errors.append("extension packet must remain schema 1, review and the expected curriculum")
    if packet.get("provenance", {}).get("source_text_storage") != "outside_repository":
        errors.append("extension packet must keep source text outside the repository")
    if "no true lexeme" not in str(packet.get("provenance", {}).get("review_boundary", "")).lower():
        errors.append("extension packet must state the no-true-lexeme boundary")
    if packet.get("publication_boundary", {}).get("vocabulary_queue_changed") is not False:
        errors.append("extension packet must not change the vocabulary queue")
    if packet.get("publication_boundary", {}).get("learner_data_touched") is not False:
        errors.append("extension packet must not touch learner data")
    if len(cards) != 16 or card_ids != EXPECTED_CARD_IDS or len(set(card_ids)) != 16:
        errors.append("extension packet must contain the exact ordered 16-card scope")
    if len(collections) != 4 or collection_ids != EXPECTED_COLLECTION_IDS or len(set(collection_ids)) != 4:
        errors.append("extension packet must contain the exact ordered four-collection scope")
    if collected_ids != EXPECTED_CARD_IDS or len(set(collected_ids)) != 16:
        errors.append("extension collections must partition the exact card scope in order")

    for collection in collections:
        if collection.get("track") != "english-coverage-extension" or collection.get("status") != "review":
            errors.append(f"{collection.get('id')}: collection must remain review-only")
        if collection.get("node_id") not in node_ids:
            errors.append(f"{collection.get('id')}: unknown existing root node")
        if not collection.get("description"):
            errors.append(f"{collection.get('id')}: missing collection description")

    for card in cards:
        card_id = str(card.get("id"))
        required = {"id", "track", "collection_id", "node_id", "card_type", "prompt", "model_answer", "explanation", "misconception", "transfer_prompt", "transfer_answer", "glossary_refs", "prerequisite_node_ids", "source_refs", "status", "author", "reviewer"}
        missing = required - set(card)
        if missing:
            errors.append(f"{card_id}: missing {sorted(missing)}")
            continue
        if card.get("track") != "english-coverage-extension" or not card_id.startswith("english-extension-"):
            errors.append(f"{card_id}: extension track/id boundary is invalid")
        if card.get("status") != "review" or card.get("reviewer") is not None:
            errors.append(f"{card_id}: source packet card must remain review-only")
        if card.get("card_type") not in CARD_TYPES:
            errors.append(f"{card_id}: invalid card type")
        if card.get("node_id") not in node_ids:
            errors.append(f"{card_id}: unknown node")
        if card.get("collection_id") not in collection_ids:
            errors.append(f"{card_id}: unknown collection")
        if card.get("id") not in next((collection.get("card_ids", []) for collection in collections if collection.get("id") == card.get("collection_id")), []):
            errors.append(f"{card_id}: collection does not own card")
        if card.get("prompt", "").count("?") != 1 or card.get("transfer_prompt", "").count("?") != 1:
            errors.append(f"{card_id}: prompt and transfer_prompt must each contain one visible question")
        if card.get("prompt", "").strip() == card.get("transfer_prompt", "").strip():
            errors.append(f"{card_id}: transfer prompt repeats the main prompt")
        if len(str(card.get("model_answer", "")).split()) > 40:
            errors.append(f"{card_id}: model answer exceeds 40 words")
        if not all(str(card.get(field, "")).strip() for field in ("prompt", "model_answer", "explanation", "misconception", "transfer_prompt", "transfer_answer")):
            errors.append(f"{card_id}: required learning field is empty")
        if any(ref not in source_ids for ref in card.get("source_refs", [])):
            errors.append(f"{card_id}: source ref is outside the official source registry")
        if any(ref not in glossary_ids for ref in card.get("glossary_refs", [])):
            errors.append(f"{card_id}: glossary ref does not resolve in the published support catalog")
        if any(node_id not in node_ids for node_id in card.get("prerequisite_node_ids", [])):
            errors.append(f"{card_id}: prerequisite node does not resolve")
        if card.get("node_id") in card.get("prerequisite_node_ids", []):
            errors.append(f"{card_id}: card cannot list its owning node as prerequisite")
        if any(key in card for key in ("headword_or_phrase", "part_of_speech", "ipa", "meaning_vi")):
            errors.append(f"{card_id}: lexeme-shaped fields are forbidden in mechanism cards")

    if approval.get("schema_version") != 1 or approval.get("decided_by") != "hiep" or approval.get("decision") != "approved_for_published_study_by_hiep_non_lexeme_standing_policy":
        errors.append("extension standing-policy decision is invalid")
    if approval.get("curriculum_id") != packet.get("curriculum_id") or approval.get("source_packet") != "content/drafts/english-coverage-extension-v1.json":
        errors.append("extension decision does not point to the packet")
    if approval.get("source_sha256", "").lower() != sha256(PACKET_PATH).lower():
        errors.append("extension decision fingerprint does not match the packet")
    if approval.get("approved_scope", {}).get("expected_count") != 16 or "no true lexeme" not in approval.get("approved_scope", {}).get("rule", ""):
        errors.append("extension decision scope must be 16 non-lexeme cards")
    if approval.get("card_ids") != EXPECTED_CARD_IDS or approval.get("collection_ids") != EXPECTED_COLLECTION_IDS:
        errors.append("extension decision must list the exact ordered card and collection scope")

    if sources.get("schema_version") != 1 or sources.get("status") != "reviewed_official_source_map" or len(source_ids) != len(sources.get("sources", [])) or len(source_ids) < 8:
        errors.append("official source registry is incomplete or duplicated")
    for source in sources.get("sources", []):
        if not source.get("id") or not str(source.get("url", "")).startswith("https://") or source.get("accessed_at") != "2026-09-12" or not source.get("use"):
            errors.append(f"{source.get('id')}: source provenance fields are incomplete")
    if glossary.get("schema_version") != 1 or glossary.get("status") != "owner_directed_learning_scaffold" or len(glossary.get("terms", [])) != 4:
        errors.append("extension glossary must remain a four-term draft support revision")
    extension_glossary_ids = [term.get("id") for term in glossary.get("terms", [])]
    if len(extension_glossary_ids) != len(set(extension_glossary_ids)) or any(not term.get("source_refs") for term in glossary.get("terms", [])):
        errors.append("extension glossary IDs/provenance are invalid")

    if sha256(BASE_MATRIX_PATH).lower() != str(delta.get("base_matrix_sha256", "")).lower() or delta.get("base_matrix") != "50-Evidence/english-coverage-matrix-2026-09-11.json":
        errors.append("coverage delta must be bound to the immutable prior matrix bytes")
    if delta.get("schema_version") != 1 or delta.get("status") != "additive_update":
        errors.append("coverage delta must remain schema 1 and additive_update")
    updates = {update.get("topic_id"): update for update in delta.get("updates", [])}
    if set(updates) != set(MATRIX_UPDATES):
        errors.append("coverage delta must update exactly the five evidenced gap rows")
    for topic_id, expected in MATRIX_UPDATES.items():
        update = updates.get(topic_id, {})
        if update.get("status") != expected["status"] or update.get("effective_card_ids") != expected["card_ids"]:
            errors.append(f"{topic_id}: matrix delta status/effective IDs do not match the extension")
        if not update.get("boundary") or not update.get("next_action"):
            errors.append(f"{topic_id}: matrix delta must retain an explicit boundary and next action")
    base_rows = {row.get("id"): row for row in base_matrix.get("rows", [])}
    if any(topic_id not in base_rows for topic_id in MATRIX_UPDATES):
        errors.append("coverage delta points to a topic absent from the base matrix")
    if delta.get("resulting_summary") != {"covered": 17, "partial": 8, "not_covered": 0}:
        errors.append("coverage delta summary must be 17 covered, 8 partial and 0 not covered")

    if errors:
        print(f"[FAIL] English coverage extension contract: {len(errors)} error(s)")
        for error in errors[:60]:
            print(f" - {error}")
        return 1
    print("[PASS] English coverage extension: 16 source-linked non-lexeme cards, 4 collections, 4 glossary terms, exact standing-policy scope, matrix delta and closed learner/lexeme boundaries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
