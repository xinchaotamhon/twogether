#!/usr/bin/env python3
"""Validate the Stage 3 English audit and its publication boundaries.

The checker deliberately validates evidence links and review boundaries, not
pedagogical mastery. The speaking and vocabulary packets are review artifacts;
neither is imported by the runtime.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
HUMAN_SHA = "B7A870796B3B1B1BAF83ABB544F4150E2173CDDF346DDAA659B16AB40942CB03"
PDF_SHA = "a2c3fb113bdd9368bc6b9687e2b4cad61b64226dc773a6fdf4fa60f0f24d3d93"
CARD_TYPES = {"core_recall", "mechanism", "contrast", "boundary", "application", "production"}
CLASSIFICATIONS = {"trunk", "major_branch", "exam_layer", "later_branch"}
STATUSES = {"covered", "partial", "not_covered"}
REQUIRED_TOPICS = {
    "clause-roles-word-order",
    "be-have-do",
    "lexical-auxiliary",
    "finite-nonfinite",
    "agreement",
    "negation-questions",
    "present-past-future-meaning",
    "simple-progressive-perfect",
    "modality",
    "nouns-pronouns",
    "articles-determiners",
    "countability-quantifiers",
    "adjectives-adverbs",
    "comparison",
    "prepositions",
    "coordination-subordination",
    "relative-clauses",
    "conditionals",
    "passive",
    "reported-speech",
    "gerund-infinitive",
    "information-structure",
    "pronunciation-listening",
    "spoken-written-production",
    "discourse-linkers-repair",
}


def read_json(relative: str) -> dict[str, Any]:
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def count_unquoted_question_marks(text: str) -> int:
    # These derived packets contain no quoted question examples. Counting the
    # literal marker avoids treating an apostrophe in people's as a quote.
    return text.count("?")


def main() -> int:
    errors: list[str] = []
    matrix = read_json("50-Evidence/english-coverage-matrix-2026-09-11.json")
    speaking = read_json("content/reviews/speaking-production-corrections-v1.json")
    vocabulary = read_json("content/reviews/common-vocabulary-item-review-2026-09-11.json")
    core = read_json("content/drafts/english-core-beginner-revision-v2.json")
    graph = read_json("content/drafts/core-curriculum-drafts-v2.json")
    empower = read_json("content/drafts/empower-a2-coursebook-final-review-v1.json")

    core_cards = {card["id"]: card for card in core.get("cards", [])}
    empower_cards = {card["id"]: card for card in empower.get("cards", [])}
    known_cards = set(core_cards) | set(empower_cards)
    known_nodes = {node["id"] for node in graph.get("nodes", [])}
    queue_ids = {item.get("id") for item in vocabulary.get("items", [])}

    if matrix.get("schema_version") != 1:
        errors.append("coverage matrix schema_version must be 1")
    if matrix.get("status") != "audit_complete_next_cards_evidence_bound":
        errors.append("coverage matrix must remain an audit/evidence-bound artifact")
    source = matrix.get("coursebook_source_map", {})
    if source.get("sha256") != PDF_SHA or source.get("pdf_pages") != 176 or source.get("copy_restricted") is not True:
        errors.append("coverage matrix must retain the 176-page copy-restricted PDF fingerprint")
    rows = matrix.get("rows", [])
    row_ids = [row.get("id") for row in rows]
    if len(row_ids) != len(set(row_ids)):
        errors.append("coverage matrix row IDs must be unique")
    missing_topics = REQUIRED_TOPICS - set(row_ids)
    extra_topics = set(row_ids) - REQUIRED_TOPICS
    if missing_topics:
        errors.append(f"coverage matrix is missing required topics: {sorted(missing_topics)}")
    if extra_topics:
        errors.append(f"coverage matrix has unregistered topic IDs: {sorted(extra_topics)}")
    for row in rows:
        row_id = row.get("id")
        if row.get("classification") not in CLASSIFICATIONS:
            errors.append(f"{row_id}: invalid classification")
        if row.get("status") not in STATUSES:
            errors.append(f"{row_id}: invalid coverage status")
        if row.get("priority") not in {"P0", "P1", "P2"}:
            errors.append(f"{row_id}: invalid priority")
        evidence_ids = row.get("effective_card_ids", [])
        if len(evidence_ids) != len(set(evidence_ids)):
            errors.append(f"{row_id}: duplicate effective card evidence")
        for card_id in evidence_ids:
            if card_id not in known_cards:
                errors.append(f"{row_id}: unknown effective card evidence {card_id}")
        for evidence in row.get("course_evidence", []):
            card_id = evidence.get("card_id")
            card = empower_cards.get(card_id)
            if card is None:
                errors.append(f"{row_id}: unknown Empower source-map card {card_id}")
                continue
            if evidence.get("pdf_pages") != card.get("source_pdf_pages"):
                errors.append(f"{row_id}: page map for {card_id} does not match the immutable packet")
        if row.get("status") == "covered" and not evidence_ids:
            errors.append(f"{row_id}: covered row needs effective runtime evidence")
        if row.get("status") == "not_covered" and (evidence_ids or row.get("course_evidence")):
            errors.append(f"{row_id}: not_covered row cannot carry positive card/page evidence")

    if speaking.get("schema_version") != 1 or speaking.get("status") != "review":
        errors.append("speaking packet must remain schema 1 and review")
    if speaking.get("runtime_publication") != "not_published":
        errors.append("speaking packet must not be published in this checkpoint")
    derived = speaking.get("derived_from", {})
    if derived.get("sha256") != HUMAN_SHA or derived.get("raw_text_storage") != "outside_repository":
        errors.append("speaking packet must retain the Human attachment hash and outside-repository raw boundary")
    if any("conversation" in key.lower() or "private" in key.lower() and key != "raw_text_storage" for key in speaking):
        errors.append("speaking packet top level must not store raw/private conversation fields")
    records = speaking.get("records", [])
    record_ids = [record.get("id") for record in records]
    if len(record_ids) != len(set(record_ids)):
        errors.append("speaking record IDs must be unique")
    issue_ids = {issue_id for record in records for issue_id in record.get("issue_ids", [])}
    missing_issues = set(speaking.get("required_issue_ids", [])) - issue_ids
    if missing_issues:
        errors.append(f"speaking packet is missing derived coverage for: {sorted(missing_issues)}")
    for record in records:
        record_id = record.get("id")
        if record.get("status") != "review" or record.get("published") is not False:
            errors.append(f"{record_id}: speaking record must be review-only")
        if record.get("target_kind") not in {"mechanism", "lexeme"}:
            errors.append(f"{record_id}: target_kind must distinguish mechanism from lexeme")
        if record.get("card_type") not in CARD_TYPES:
            errors.append(f"{record_id}: invalid card_type")
        if record.get("node_id") not in known_nodes:
            errors.append(f"{record_id}: unknown target node")
        prerequisites = record.get("prerequisite_node_ids", [])
        if record.get("node_id") in prerequisites:
            errors.append(f"{record_id}: target node cannot be its own prerequisite")
        if any(node_id not in known_nodes for node_id in prerequisites):
            errors.append(f"{record_id}: unknown prerequisite node")
        for field in ["prompt", "transfer_prompt"]:
            value = str(record.get(field, ""))
            if count_unquoted_question_marks(value) != 1:
                errors.append(f"{record_id}: {field} must contain exactly one visible question")
        for queue_id in record.get("review_queue_ids", []):
            if queue_id not in queue_ids:
                errors.append(f"{record_id}: unknown vocabulary queue reference {queue_id}")
        if not any(ref.startswith(f"human-attachment:sha256:{HUMAN_SHA}") for ref in record.get("source_refs", [])):
            errors.append(f"{record_id}: missing Human source hash")
        if not str(record.get("model_answer", "")).strip() or not str(record.get("transfer_answer", "")).strip():
            errors.append(f"{record_id}: missing derived answer or transfer answer")

    if vocabulary.get("schema_version") != 1 or vocabulary.get("status") != "review":
        errors.append("vocabulary queue must remain schema 1 and review")
    if vocabulary.get("published") is not False or vocabulary.get("runtime_inclusion") != "excluded_until_individual_owner_decision":
        errors.append("vocabulary queue must be excluded from runtime until item-level approval")
    boundary = vocabulary.get("source_boundary", {})
    if boundary.get("human_attachment_sha256") != HUMAN_SHA or boundary.get("coursebook_pdf_sha256") != PDF_SHA:
        errors.append("vocabulary queue must retain both source fingerprints")
    items = vocabulary.get("items", [])
    item_ids = [item.get("id") for item in items]
    item_labels = [str(item.get("headword_or_phrase", "")).strip().lower() for item in items]
    if len(item_ids) != len(set(item_ids)) or len(item_labels) != len(set(item_labels)):
        errors.append("vocabulary queue IDs and headwords must be unique")
    for item in items:
        item_id = item.get("id")
        if item.get("status") != "review" or item.get("approved_by_hiep") is not None or item.get("published") is not False:
            errors.append(f"{item_id}: lexeme must remain individually unapproved and unpublished")
        if not item.get("headword_or_phrase") or not item.get("part_of_speech") or not item.get("meaning_vi"):
            errors.append(f"{item_id}: missing lexeme identity, part of speech, or Vietnamese meaning")
        ipa = item.get("ipa", {})
        if not ipa.get("uk") or not ipa.get("us") or not ipa.get("confidence"):
            errors.append(f"{item_id}: IPA and confidence are required")
        if not item.get("original_example") or not item.get("high_value_pattern"):
            errors.append(f"{item_id}: missing original example or high-value pattern")
        if item.get("proposed_node_id") not in known_nodes:
            errors.append(f"{item_id}: proposed node does not exist")
        for relation in item.get("proposed_relations", []):
            if relation.get("node_id") not in known_nodes:
                errors.append(f"{item_id}: proposed relation points to an unknown node")
        if not any(ref.startswith(f"human-attachment:sha256:{HUMAN_SHA}") for ref in item.get("source_refs", [])):
            errors.append(f"{item_id}: missing Human source hash")
        if not item.get("ipa_source", {}).get("provider") or not item.get("ipa_source", {}).get("access_date"):
            errors.append(f"{item_id}: missing authoritative IPA provenance")
        if item_id in known_cards:
            errors.append(f"{item_id}: vocabulary queue ID leaked into a source card ID")

    if errors:
        print(f"[FAIL] English Stage 3 contract: {len(errors)} error(s)")
        for error in errors[:40]:
            print(f" - {error}")
        return 1
    covered = sum(row.get("status") == "covered" for row in rows)
    partial = sum(row.get("status") == "partial" for row in rows)
    missing = sum(row.get("status") == "not_covered" for row in rows)
    lexeme_records = sum(record.get("target_kind") == "lexeme" for record in records)
    print(f"[PASS] English Stage 3 matrix: {len(rows)} topics ({covered} covered, {partial} partial, {missing} not covered); {len(records)} speaking records; {len(items)} lexemes queued; runtime publication unchanged")
    print(f"[INFO] Speaking packet covers {len(issue_ids)} required issue labels; {lexeme_records} records remain linked to item review")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
