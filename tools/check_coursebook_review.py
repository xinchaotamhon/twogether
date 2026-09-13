#!/usr/bin/env python3
"""Validate the immutable Empower A2 packet and both owner approvals."""

import hashlib
import json
import sys
from pathlib import Path


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    packet_path = Path("content/drafts/empower-a2-coursebook-final-review-v1.json")
    packet_bytes = packet_path.read_bytes()
    packet = json.loads(packet_bytes.decode("utf-8"))
    approval = json.loads(Path("content/reviews/empower-a2-knowledge-owner-approval-2026-09-04.json").read_text(encoding="utf-8"))
    vocabulary_approval = json.loads(Path("content/reviews/empower-a2-vocabulary-focus-owner-approval-2026-09-05.json").read_text(encoding="utf-8"))
    cards = packet.get("cards", [])
    vocabulary = [card for card in cards if str(card.get("id", "")).startswith("coursebook-a2-vocab-")]
    knowledge = [card for card in cards if card not in vocabulary]
    errors: list[str] = []
    if packet.get("status") != "review" or packet.get("provenance", {}).get("review_status") != "ai_draft_owner_review_required":
        errors.append("packet must remain explicit AI draft in owner review")
    if packet.get("source", {}).get("pdf_pages") != 176 or len(packet.get("source", {}).get("sha256", "")) != 64:
        errors.append("source must retain the inspected 176-page PDF fingerprint")
    if len(cards) != 81 or len({card.get("id") for card in cards}) != 81:
        errors.append("packet must contain 81 unique cards")
    for card in cards:
        if card.get("status") != "review" or card.get("reviewer") is not None:
            errors.append(f"{card.get('id')}: immutable source packet was changed")
        if not card.get("source_pdf_pages") or not str(card.get("transfer_answer", "")).strip():
            errors.append(f"{card.get('id')}: missing page provenance or transfer answer")
        if not card.get("prerequisite_node_ids"):
            errors.append(f"{card.get('id')}: is not anchored to English Core")
    if approval.get("decided_by") != "hiep" or approval.get("decision") != "approved_for_published_study_by_scope":
        errors.append("scoped publication lacks Hiệp's explicit approval")
    if approval.get("source_sha256") != hashlib.sha256(packet_bytes).hexdigest():
        errors.append("approval does not fingerprint the immutable source packet")
    if len(knowledge) != 74 or approval.get("approved_scope", {}).get("expected_count") != 74:
        errors.append("approved non-vocabulary scope must contain exactly 74 cards")
    if len(vocabulary) != 7 or approval.get("retained_for_vocabulary_review", {}).get("expected_count") != 7:
        errors.append("the first scope decision must retain exactly 7 cards")
    vocabulary_ids = [card.get("id") for card in vocabulary]
    if vocabulary_approval.get("decided_by") != "hiep" or vocabulary_approval.get("decision") != "approved_for_published_study_by_exact_ids":
        errors.append("the seven-card publication lacks Hiệp's exact second approval")
    if vocabulary_approval.get("source_sha256") != hashlib.sha256(packet_bytes).hexdigest():
        errors.append("the seven-card approval does not fingerprint the immutable source packet")
    if vocabulary_approval.get("expected_count") != 7 or vocabulary_approval.get("card_ids") != vocabulary_ids:
        errors.append("the second approval must list the exact seven ordered Vocabulary Focus IDs")

    corrections = json.loads(Path("content/revisions/empower-a2-transfer-corrections-v1.json").read_text(encoding="utf-8"))
    glossary = json.loads(Path("content/revisions/empower-a2-glossary-v1.json").read_text(encoding="utf-8"))
    declared_labels = {term.strip().lower() for card in cards for term in card.get("glossary_terms", [])}
    terms = glossary.get("terms", [])
    if len(terms) != 238 or {term.get("label", "").lower() for term in terms} != declared_labels:
        errors.append("glossary must cover exactly the 238 unique declared Empower terms without duplicates")
    for term in terms:
        if any(not str(term.get(field, "")).strip() for field in ["label", "meaning_vi", "explanation", "example", "why_it_matters"]):
            errors.append(f"{term.get('label')}: incomplete glossary scaffold")
    correction_records = corrections.get("overrides", [])
    if correction_records != [{
        "card_id": "coursebook-a2-course-05-01",
        "transfer_answer": "Go straight from the school gate, turn left at the office. The library is next to the science building.",
    }]:
        errors.append("Empower transfer correction must preserve the audited school-to-library answer")

    runtime = Path("src/empowerCurriculum.ts").read_text(encoding="utf-8")
    for literal in ["EMPOWER_KNOWLEDGE_CARDS", "EMPOWER_VOCABULARY_CARDS", "EMPOWER_ALL_CARDS", "knowledgeSourceCards.length !== 74", "vocabularySourceCards.length !== 7", "approved_for_published_study_by_exact_ids"]:
        if literal not in runtime:
            errors.append(f"runtime scope guard lacks {literal!r}")
    library = Path("src/CardLibraryView.tsx").read_text(encoding="utf-8")
    for literal in ["compact-card-list", "collection-empower-vocabulary-focus"]:
        if literal not in library and literal not in runtime:
            errors.append(f"compact library/publication boundary lacks {literal!r}")
    if (
        "PENDING_VOCABULARY_REVIEW_COUNT" not in library
        or "vocabulary-review-summary" not in library
        or "{PENDING_VOCABULARY_REVIEW_COUNT} từ mới thực sự chờ duyệt" not in library
    ):
        errors.append("compact library must render the computed item-level lexeme queue count, not a fixed total")
    vocabulary_runtime = Path("src/vocabularyReview.ts")
    if not vocabulary_runtime.exists():
        errors.append("runtime review library must compose the existing additive lexeme packets")
    else:
        vocabulary_source = vocabulary_runtime.read_text(encoding="utf-8")
        for literal in [
            "common-vocabulary-item-review-2026-09-11.json",
            "common-vocabulary-item-review-speaking-v1-2026-09-13.json",
            "item.approved_by_hiep !== null",
            "item.published !== false",
        ]:
            if literal not in vocabulary_source:
                errors.append(f"runtime lexeme review boundary lacks {literal!r}")
    if Path("src/CoursebookReviewPanel.tsx").exists():
        errors.append("obsolete seven-card review panel must not remain in the active source")
    if errors:
        print(f"[FAIL] coursebook review contract: {len(errors)} error(s)")
        for error in errors[:20]:
            print(f" - {error}")
        return 1
    print("[PASS] 176 inspected pages -> 74 scoped + 7 exact-ID approved = 81 published cards; immutable source, glossary and transfer provenance preserved")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
