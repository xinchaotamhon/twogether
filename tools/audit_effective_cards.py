#!/usr/bin/env python3
"""Audit the cards that the local built-in runtime actually composes.

The audit mirrors the project-owned composition boundary in
``src/approvedCurriculum.ts``, ``src/empowerCurriculum.ts``,
``src/englishCoverageExtension.ts``, ``src/webSystemsCurriculum.ts``,
``src/aiAgentCurriculum.ts``, ``src/englishSpeakingLinker.ts``,
``src/webSystemsContestGap.ts`` and
``src/localWorkspace.ts``. It deliberately
does not read browser-local learner state: that state is private, mutable and
not part of the built-in content artifact.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
REPORT_PATH = ROOT / "50-Evidence/effective-card-quality-report-2026-09-13.json"
REVIEW_PATH = ROOT / "50-Evidence/effective-card-quality-review-2026-09-13.md"

CARD_TYPES = {
    "core_recall",
    "mechanism",
    "contrast",
    "boundary",
    "application",
    "production",
}
REQUIRED_CARD_FIELDS = {
    "id",
    "node_id",
    "card_type",
    "prompt",
    "model_answer",
    "explanation",
    "misconception",
    "transfer_prompt",
    "transfer_answer",
    "glossary_refs",
    "prerequisite_node_ids",
    "source_refs",
    "status",
    "author",
    "reviewer",
}
EDGE_TYPES = {"prerequisite", "part_of", "contrasts_with", "applies_to", "example_of"}

CONTENT_FIELDS = (
    "prompt",
    "model_answer",
    "explanation",
    "misconception",
    "transfer_prompt",
    "transfer_answer",
)

# These are only used for deterministic triage. Semantic approval remains a
# review obligation and the report keeps the exact card ID and field.
STOP_WORDS = {
    "a", "about", "after", "again", "all", "an", "and", "are", "as", "at",
    "be", "because", "before", "being", "between", "by", "can", "do", "does",
    "for", "from", "give", "has", "have", "how", "if", "in", "into", "is", "it",
    "its", "of", "on", "one", "or", "that", "the", "their", "then", "these", "this",
    "to", "use", "what", "when", "where", "which", "who", "why", "with", "would",
    "you", "your", "và", "có", "cho", "của", "câu", "gì", "là", "nào", "như", "sao",
    "thế", "trong", "với", "một", "để", "khi", "nếu", "này", "đó", "được", "từ",
}
TOKEN_RE = re.compile(r"[A-Za-zÀ-ỹ]+(?:[-'][A-Za-zÀ-ỹ]+)*|\d+")
COGNITIVE_VERB_RE = re.compile(
    r"\b(?:explain|describe|identify|distinguish|compare|diagnose|apply|predict|produce|"
    r"name|choose|write|show|tell|list|provide)\b",
    re.IGNORECASE,
)
JOINED_TASK_RE = re.compile(
    r"\b(?:and|or)\s+(?:why|how|when|what|which|whether|explain|describe|identify|"
    r"compare|distinguish|give|name|show|tell|list|provide|apply|predict|produce|diagnose)\b",
    re.IGNORECASE,
)
VN_JOINED_TASK_RE = re.compile(
    r"\b(?:hãy|nêu|chỉ ra|viết|tạo|phân tích|xác định|chọn|dùng|biến|nói|hỏi|"
    r"so sánh|phân biệt|kiểm tra|đoán|ghép|đổi|sửa|trả lời|thiết kế|suy)\b"
    r"[^?]{0,140}\b(?:và|rồi|sau đó|tiếp theo|đồng thời|rồi mới)\b",
    re.IGNORECASE,
)
HIDDEN_SECOND_TASK_RE = re.compile(
    r"\b(?:explain|describe|state|give|provide|name)\b.{0,90}\b(?:why|when|another example|an example|a boundary|an exception)\b",
    re.IGNORECASE,
)


def load_json(relative: str) -> dict[str, Any]:
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def sha256(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


def js_encode_uri_component(value: str) -> str:
    # JavaScript encodeURIComponent leaves these punctuation characters intact.
    return quote(value, safe="-_.!~*'()")


def tokens(value: str) -> set[str]:
    return {
        token.lower()
        for token in TOKEN_RE.findall(value)
        if token.lower() not in STOP_WORDS and len(token) > 1
    }


def normalized(value: str) -> str:
    return " ".join(sorted(tokens(value)))


def whole_term(text: str, label: str) -> bool:
    escaped = re.escape(label.lower())
    return re.search(rf"(?<![\w-]){escaped}(?![\w-])", text.lower()) is not None


def retrieval_question_marks(text: str) -> int:
    """Count prompt punctuation, excluding quoted examples and URL/query syntax."""

    closing_quote: str | None = None
    count = 0
    for index, character in enumerate(text):
        if closing_quote:
            if character == closing_quote:
                closing_quote = None
            continue
        if character in {"‘", "“", "`"}:
            closing_quote = {"‘": "’", "“": "”", "`": "`"}[character]
            continue
        if character in {"’", "”"}:
            continue
        if character == '"':
            closing_quote = '"'
            continue
        if character == "'":
            previous = text[index - 1] if index else ""
            following = text[index + 1] if index + 1 < len(text) else ""
            if previous.isalpha() and following.isalpha():
                continue
            closing_quote = "'"
            continue
        if character == "?":
            following = text[index + 1] if index + 1 < len(text) else ""
            # A query delimiter such as /tasks/42?view=compact is not a
            # visible retrieval question.
            if following and not following.isspace() and following not in ".,;:)]}»”'":
                continue
            count += 1
    return count


class Audit:
    def __init__(self) -> None:
        self.findings: dict[str, list[dict[str, Any]]] = {
            "blocker": [],
            "correction": [],
            "warning": [],
            "pass": [],
        }

    def add(
        self,
        category: str,
        code: str,
        message: str,
        *,
        card_id: str | None = None,
        field: str | None = None,
        evidence: str | None = None,
    ) -> None:
        item: dict[str, Any] = {"code": code, "message": message}
        if card_id is not None:
            item["card_id"] = card_id
        if field is not None:
            item["field"] = field
        if evidence is not None:
            item["evidence"] = evidence[:240]
        self.findings[category].append(item)

    def passed(self, code: str, message: str) -> None:
        self.add("pass", code, message)


def build_glossary_catalog(audit: Audit) -> tuple[dict[str, str], dict[str, dict[str, str]]]:
    """Return glossary ID -> label and the subset of technical labels."""

    catalog: dict[str, str] = {}
    technical_by_track: dict[str, dict[str, str]] = {
        "english": {},
        "empower": {},
        "english-coverage-extension": {},
        "web-systems": {},
        "web-systems-contest-gap": {},
        "ai-agent-core": {},
        "english-speaking-linker": {},
    }
    glossary_source = (ROOT / "src/glossary.ts").read_text(encoding="utf-8")
    for match in re.finditer(r'\{ id: "([^"]+)", label: "([^"]+)"', glossary_source):
        catalog[match.group(1)] = match.group(2)
        # These are the canonical English Core terms. The runtime's
        # GlossaryText also auto-links them when an older card omitted an
        # explicit ref, so missing refs are review signals rather than
        # unresolved glossary failures.
        technical_by_track["english"][match.group(1)] = match.group(2)
        technical_by_track["empower"][match.group(1)] = match.group(2)

    empower = load_json("content/revisions/empower-a2-glossary-v1.json")
    for term in empower.get("terms", []):
        label = str(term.get("label", ""))
        catalog[f"a2-{js_encode_uri_component(label.lower())}"] = label

    core_terms = load_json("content/revisions/english-core-terminology-v1.json")
    for term in core_terms.get("terms", []):
        label = str(term.get("label", ""))
        term_id = f"core-{js_encode_uri_component(label)}"
        catalog[term_id] = label

    web_terms = load_json("content/revisions/web-systems-glossary-v1.json")
    for term in web_terms.get("terms", []):
        term_id = str(term.get("id", ""))
        label = str(term.get("label", ""))
        catalog[term_id] = label

    extension_terms = load_json("content/revisions/english-coverage-extension-glossary-v1.json")
    for term in extension_terms.get("terms", []):
        term_id = str(term.get("id", ""))
        label = str(term.get("label", ""))
        catalog[term_id] = label
        technical_by_track["english-coverage-extension"][term_id] = label

    ai_terms = load_json("content/revisions/ai-agent-core-glossary-v1-2026-09-13.json")
    for term in ai_terms.get("terms", []):
        term_id = str(term.get("id", ""))
        label = str(term.get("label", ""))
        catalog[term_id] = label
        technical_by_track["ai-agent-core"][term_id] = label

    speaking_terms = load_json("content/revisions/english-speaking-linker-glossary-v1-2026-09-13.json")
    for term in speaking_terms.get("terms", []):
        term_id = str(term.get("id", ""))
        label = str(term.get("label", ""))
        catalog[term_id] = label
        technical_by_track["english-speaking-linker"][term_id] = label

    web_contest_gap_terms = load_json("content/revisions/web-systems-contest-gap-glossary-v1-2026-09-13.json")
    for term in web_contest_gap_terms.get("terms", []):
        term_id = str(term.get("id", ""))
        label = str(term.get("label", ""))
        catalog[term_id] = label
        technical_by_track["web-systems-contest-gap"][term_id] = label

    duplicates = len(catalog) - len(set(catalog))
    if duplicates:
        audit.add("blocker", "glossary.duplicate-id", f"Glossary catalog has {duplicates} duplicate IDs")
    return catalog, technical_by_track


def compose_effective_content(audit: Audit) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    """Mirror the built-in runtime composition and return cards/nodes/edges/collections."""

    english_packet = load_json("content/drafts/english-core-beginner-revision-v2.json")
    english_approval = load_json("content/reviews/english-generative-core-v2-owner-approval-2026-09-01.json")
    english_transfer = load_json("content/revisions/english-core-transfer-novelty-v3.json")
    concise = load_json("content/revisions/concise-model-answers-v1.json")
    concise_by_id = {record["card_id"]: record["model_answer"] for record in concise.get("overrides", [])}
    english_transfer_by_id = {
        record["card_id"]: {key: value for key, value in record.items() if key != "card_id"}
        for record in english_transfer.get("overrides", [])
    }
    approved_english_ids = set(english_approval.get("card_ids", []))
    english_cards = []
    for source in english_packet.get("cards", []):
        if source.get("track") != "english" or source.get("id") not in approved_english_ids:
            continue
        card = {key: value for key, value in source.items() if key not in {"track", "revision_of", "revision_reason"}}
        card.update(english_transfer_by_id.get(card.get("id"), {}))
        if card.get("id") in concise_by_id:
            card["model_answer"] = concise_by_id[card["id"]]
        card.update({"status": "published", "reviewer": "hiep"})
        english_cards.append(card)

    empower_packet = load_json("content/drafts/empower-a2-coursebook-final-review-v1.json")
    empower_approval = load_json("content/reviews/empower-a2-knowledge-owner-approval-2026-09-04.json")
    empower_vocab_approval = load_json("content/reviews/empower-a2-vocabulary-focus-owner-approval-2026-09-05.json")
    empower_transfer = load_json("content/revisions/empower-a2-transfer-corrections-v1.json")
    empower_graph_boundary = load_json("content/revisions/empower-a2-graph-boundary-v1.json")
    empower_transfer_by_id = {
        record["card_id"]: record["transfer_answer"] for record in empower_transfer.get("overrides", [])
    }
    empower_graph_boundary_ids = set(empower_graph_boundary.get("card_ids", []))
    vocab_prefix = empower_approval.get("retained_for_vocabulary_review", {}).get("id_prefix", "")
    vocab_ids = set(empower_vocab_approval.get("card_ids", []))
    empower_glossary_labels = {
        str(term.get("label", "")): f"a2-{js_encode_uri_component(str(term.get('label', '')).lower())}"
        for term in load_json("content/revisions/empower-a2-glossary-v1.json").get("terms", [])
    }
    empower_cards = []
    for source in empower_packet.get("cards", []):
        card = dict(source)
        extra_refs = [empower_glossary_labels[label] for label in source.get("glossary_terms", []) if label in empower_glossary_labels]
        card["glossary_refs"] = list(dict.fromkeys([*card.get("glossary_refs", []), *extra_refs]))
        for key in ["deck", "glossary_terms", "source_pdf_pages", "source_scope", "prerequisite_card_ids", "provenance_note"]:
            card.pop(key, None)
        if card.get("id") in empower_transfer_by_id:
            card["transfer_answer"] = empower_transfer_by_id[card["id"]]
        if card.get("id") in empower_graph_boundary_ids:
            card["prerequisite_node_ids"] = [
                node_id for node_id in card.get("prerequisite_node_ids", [])
                if node_id != card.get("node_id")
            ]
        if card.get("id") in concise_by_id:
            card["model_answer"] = concise_by_id[card["id"]]
        card.update({"status": "published", "reviewer": "hiep"})
        empower_cards.append(card)

    web_packet = load_json("content/drafts/web-systems-generative-core-v1.json")
    web_approval = load_json("content/reviews/web-systems-generative-core-v1-standing-approval-2026-09-08.json")
    web_ids = set(web_approval.get("card_ids", []))
    web_cards = []
    for source in web_packet.get("cards", []):
        if source.get("id") not in web_ids:
            continue
        card = {key: value for key, value in source.items() if key not in {"track", "deck"}}
        card.update({"status": "published", "reviewer": "hiep-standing-policy"})
        web_cards.append(card)

    extension_packet = load_json("content/drafts/english-coverage-extension-v1.json")
    extension_approval = load_json("content/reviews/english-coverage-extension-standing-approval-2026-09-12.json")
    extension_ids = set(extension_approval.get("card_ids", []))
    extension_cards = []
    for source in extension_packet.get("cards", []):
        if source.get("id") not in extension_ids:
            continue
        card = {key: value for key, value in source.items() if key not in {"track", "collection_id"}}
        card.update({"status": "published", "reviewer": "hiep-standing-policy"})
        extension_cards.append(card)

    ai_packet = load_json("content/drafts/ai-agent-core-v1-2026-09-13.json")
    ai_approval = load_json("content/reviews/ai-agent-core-v1-standing-approval-2026-09-13.json")
    ai_graph = load_json("content/reviews/ai-agent-curriculum-graph-v1-2026-09-11.json")
    ai_boundary = load_json("content/revisions/ai-agent-graph-boundary-v1-2026-09-13.json")
    ai_ids = set(ai_approval.get("card_ids", []))
    ai_cards = []
    for source in ai_packet.get("cards", []):
        if source.get("id") not in ai_ids:
            continue
        card = {key: value for key, value in source.items() if key not in {"track", "collection_id"}}
        card.update({"status": "published", "reviewer": "hiep-standing-policy"})
        ai_cards.append(card)

    speaking_packet = load_json("content/drafts/english-speaking-linker-v1-2026-09-13.json")
    speaking_approval = load_json("content/reviews/english-speaking-linker-standing-approval-2026-09-13.json")
    speaking_ids = set(speaking_approval.get("card_ids", []))
    speaking_cards = []
    for source in speaking_packet.get("cards", []):
        if source.get("id") not in speaking_ids:
            continue
        card = {key: value for key, value in source.items() if key not in {"track", "collection_id", "evidence_refs"}}
        card.update({"status": "published", "reviewer": "hiep-standing-policy"})
        speaking_cards.append(card)

    web_contest_gap_packet = load_json("content/drafts/web-systems-contest-gap-v1-2026-09-13.json")
    web_contest_gap_approval = load_json("content/reviews/web-systems-contest-gap-v1-standing-approval-2026-09-13.json")
    web_contest_gap_ids = set(web_contest_gap_approval.get("card_ids", []))
    web_contest_gap_cards = []
    for source in web_contest_gap_packet.get("cards", []):
        if source.get("id") not in web_contest_gap_ids:
            continue
        card = {key: value for key, value in source.items() if key not in {"track", "collection_id", "evidence_refs"}}
        card.update({"status": "published", "reviewer": "hiep-standing-policy"})
        web_contest_gap_cards.append(card)

    common_spoken_vocab_packet = load_json("content/drafts/common-spoken-vocabulary-v1-2026-09-15.json")
    common_spoken_vocab_approval = load_json("content/reviews/common-spoken-vocabulary-v1-owner-approval-2026-09-15.json")
    common_spoken_vocab_ids = set(common_spoken_vocab_approval.get("card_ids", []))
    common_spoken_vocab_cards = []
    for source in common_spoken_vocab_packet.get("cards", []):
        if source.get("id") not in common_spoken_vocab_ids:
            continue
        card = dict(source)
        card.update({"status": "published", "reviewer": "hiep"})
        common_spoken_vocab_cards.append(card)

    graph_packet = load_json("content/drafts/core-curriculum-drafts-v2.json")
    english_node_ids = {card.get("node_id") for card in english_cards}
    english_nodes = [
        {**node, "status": "published"}
        for node in graph_packet.get("nodes", [])
        if node.get("id") in english_node_ids
    ]
    english_edges = [
        dict(edge)
        for edge in graph_packet.get("edges", [])
        if edge.get("from") in english_node_ids and edge.get("to") in english_node_ids
    ]
    vocabulary_node = {
        "id": "core-en-vocabulary-focus",
        "kind": "leaf",
        "title": "Từ vựng trong ngữ cảnh",
        "purpose": "Dùng mạng nghĩa, collocation và ngữ cảnh để biến từ thành công cụ tạo câu.",
        "status": "published",
        "source_refs": ["empower-a2-long-term-learning-review-v1"],
        "maintainer": "hiep",
    }
    ai_node_ids = {node.get("id") for node in ai_graph.get("nodes", [])}
    ai_nodes = [{**node, "status": "published"} for node in ai_graph.get("nodes", [])]
    ai_edges = []
    for edge in ai_graph.get("edges", []):
        if edge.get("type") == "prerequisite" and edge.get("from") == "twogether-common-system" and edge.get("to") == "ai-language-vs-program":
            continue
        if edge.get("from") not in ai_node_ids or edge.get("to") not in ai_node_ids:
            continue
        ai_edges.append({
            "from": edge.get("from"),
            "to": edge.get("to"),
            "type": "applies_to" if edge.get("type") == "secondary_relation" else edge.get("type"),
        })
    nodes = [*english_nodes, vocabulary_node, *[{**node, "status": "published"} for node in web_packet.get("nodes", [])], *ai_nodes]
    edges = [
        *english_edges,
        {"from": "core-en-module-09", "to": "core-en-vocabulary-focus", "type": "part_of"},
        *[dict(edge) for edge in web_packet.get("edges", [])],
        *ai_edges,
    ]

    english_collections = [
        {
            "id": collection.get("id"),
            "rootNodeId": collection.get("node_id"),
            "cardIds": list(collection.get("card_ids", [])),
            "status": "published",
            "track": "english",
        }
        for collection in english_packet.get("collections", [])
        if collection.get("track") == "english" and collection.get("id") in set(english_approval.get("collection_ids", []))
    ]
    empower_collection_ids = defaultdict(list)
    for card in empower_cards:
        card_id = str(card.get("id", ""))
        if card_id.startswith(vocab_prefix):
            empower_collection_ids["collection-empower-vocabulary-focus"].append(card_id)
        else:
            module = card.get("node_id", "")
            collection_id = f"collection-empower-{str(module).replace('core-en-module-', '')}"
            empower_collection_ids[collection_id].append(card_id)
    empower_collections = [
        {
            "id": collection_id,
            "rootNodeId": ("core-en-vocabulary-focus" if collection_id.endswith("vocabulary-focus") else f"core-en-module-{collection_id.rsplit('-', 1)[-1]}"),
            "cardIds": ids,
            "status": "published",
            "track": "empower",
        }
        for collection_id, ids in empower_collection_ids.items()
    ]
    web_collections = [
        {
            "id": collection.get("id"),
            "rootNodeId": collection.get("node_id"),
            "cardIds": list(collection.get("card_ids", [])),
            "status": "published",
            "track": "web-systems",
        }
        for collection in web_packet.get("collections", [])
    ]
    extension_collections = [
        {
            "id": collection.get("id"),
            "rootNodeId": collection.get("node_id"),
            "cardIds": list(collection.get("card_ids", [])),
            "status": "published",
            "track": "english-coverage-extension",
        }
        for collection in extension_packet.get("collections", [])
        if collection.get("id") in set(extension_approval.get("collection_ids", []))
    ]
    ai_collections = [
        {
            "id": collection.get("id"),
            "rootNodeId": collection.get("node_id"),
            "cardIds": list(collection.get("card_ids", [])),
            "status": "published",
            "track": "ai-agent-core",
        }
        for collection in ai_packet.get("collections", [])
    ]
    speaking_collections = [
        {
            "id": collection.get("id"),
            "rootNodeId": collection.get("node_id"),
            "cardIds": list(collection.get("card_ids", [])),
            "status": "published",
            "track": "english-speaking-linker",
        }
        for collection in speaking_packet.get("collections", [])
        if collection.get("id") in set(speaking_approval.get("collection_ids", []))
    ]
    web_contest_gap_collections = [
        {
            "id": collection.get("id"),
            "rootNodeId": collection.get("node_id"),
            "cardIds": list(collection.get("card_ids", [])),
            "status": "published",
            "track": "web-systems-contest-gap",
        }
        for collection in web_contest_gap_packet.get("collections", [])
        if collection.get("id") in set(web_contest_gap_approval.get("collection_ids", []))
    ]
    common_spoken_vocab_collection = {
        "id": common_spoken_vocab_packet["collection"]["id"],
        "rootNodeId": common_spoken_vocab_packet["collection"]["node_id"],
        "cardIds": list(common_spoken_vocab_packet["collection"]["card_ids"]),
        "status": "published",
        "track": "english-spoken-vocabulary",
    }
    collections = [*english_collections, *empower_collections, *extension_collections, *web_collections, *ai_collections, *speaking_collections, *web_contest_gap_collections, common_spoken_vocab_collection]
    cards = [*english_cards, *empower_cards, *extension_cards, *web_cards, *ai_cards, *speaking_cards, *web_contest_gap_cards, *common_spoken_vocab_cards]
    packets = {
        "english": {
            "packet_path": "content/drafts/english-core-beginner-revision-v2.json",
            "approval_path": "content/reviews/english-generative-core-v2-owner-approval-2026-09-01.json",
            "packet_sha256": sha256("content/drafts/english-core-beginner-revision-v2.json"),
            "recorded_sha256": english_approval.get("source_sha256"),
            "approval": english_approval,
            "graph_packet_path": "content/drafts/core-curriculum-drafts-v2.json",
            "graph_packet": graph_packet,
            "packet": english_packet,
        },
        "empower": {
            "packet_path": "content/drafts/empower-a2-coursebook-final-review-v1.json",
            "approval_path": "content/reviews/empower-a2-knowledge-owner-approval-2026-09-04.json",
            "vocabulary_approval_path": "content/reviews/empower-a2-vocabulary-focus-owner-approval-2026-09-05.json",
            "packet_sha256": sha256("content/drafts/empower-a2-coursebook-final-review-v1.json"),
            "recorded_sha256": empower_approval.get("source_sha256"),
            "approval": empower_approval,
            "vocabulary_approval": empower_vocab_approval,
            "graph_boundary_revision_path": "content/revisions/empower-a2-graph-boundary-v1.json",
            "graph_boundary_revision": empower_graph_boundary,
            "packet": empower_packet,
        },
        "web-systems": {
            "packet_path": "content/drafts/web-systems-generative-core-v1.json",
            "approval_path": "content/reviews/web-systems-generative-core-v1-standing-approval-2026-09-08.json",
            "packet_sha256": sha256("content/drafts/web-systems-generative-core-v1.json"),
            "recorded_sha256": web_approval.get("source_sha256"),
            "approval": web_approval,
            "packet": web_packet,
        },
        "english-coverage-extension": {
            "packet_path": "content/drafts/english-coverage-extension-v1.json",
            "approval_path": "content/reviews/english-coverage-extension-standing-approval-2026-09-12.json",
            "source_registry_path": "content/sources/english-coverage-extension-official-sources-v1.json",
            "packet_sha256": sha256("content/drafts/english-coverage-extension-v1.json"),
            "recorded_sha256": extension_approval.get("source_sha256"),
            "approval": extension_approval,
            "packet": extension_packet,
        },
        "ai-agent-core": {
            "packet_path": "content/drafts/ai-agent-core-v1-2026-09-13.json",
            "approval_path": "content/reviews/ai-agent-core-v1-standing-approval-2026-09-13.json",
            "graph_boundary_revision_path": "content/revisions/ai-agent-graph-boundary-v1-2026-09-13.json",
            "source_registry_path": "50-Evidence/ai-agent-source-comparison-2026-09-11.json",
            "packet_sha256": sha256("content/drafts/ai-agent-core-v1-2026-09-13.json"),
            "recorded_sha256": ai_approval.get("source_sha256"),
            "approval": ai_approval,
            "graph_boundary_revision": ai_boundary,
            "packet": ai_packet,
        },
        "english-speaking-linker": {
            "packet_path": "content/drafts/english-speaking-linker-v1-2026-09-13.json",
            "approval_path": "content/reviews/english-speaking-linker-standing-approval-2026-09-13.json",
            "source_registry_path": "content/sources/english-speaking-linker-official-sources-v1.json",
            "packet_sha256": sha256("content/drafts/english-speaking-linker-v1-2026-09-13.json"),
            "recorded_sha256": speaking_approval.get("source_sha256"),
            "approval": speaking_approval,
            "packet": speaking_packet,
        },
        "web-systems-contest-gap": {
            "packet_path": "content/drafts/web-systems-contest-gap-v1-2026-09-13.json",
            "approval_path": "content/reviews/web-systems-contest-gap-v1-standing-approval-2026-09-13.json",
            "source_registry_path": "content/sources/web-systems-contest-gap-official-sources-v1-2026-09-13.json",
            "packet_sha256": sha256("content/drafts/web-systems-contest-gap-v1-2026-09-13.json"),
            "recorded_sha256": web_contest_gap_approval.get("source_sha256"),
            "approval": web_contest_gap_approval,
            "packet": web_contest_gap_packet,
        },
        "english-spoken-vocabulary": {
            "packet_path": "content/drafts/common-spoken-vocabulary-v1-2026-09-15.json",
            "approval_path": "content/reviews/common-spoken-vocabulary-v1-owner-approval-2026-09-15.json",
            "packet_sha256": sha256("content/drafts/common-spoken-vocabulary-v1-2026-09-15.json"),
            "recorded_sha256": common_spoken_vocab_approval.get("source_sha256"),
            "approval": common_spoken_vocab_approval,
            "packet": common_spoken_vocab_packet,
        },
    }
    return cards, nodes, edges, {"collections": collections, "packets": packets, "concise": concise}


def validate_packets(audit: Audit, packets: dict[str, Any]) -> None:
    for track, record in packets.items():
        packet = record["packet"]
        approval = record["approval"]
        packet_path = record["packet_path"]
        approval_path = record["approval_path"]
        if packet.get("status") != "review":
            audit.add("blocker", "provenance.packet-status", f"{track} packet is not review-only", evidence=packet_path)
        recorded = record.get("recorded_sha256")
        if recorded:
            if str(recorded).casefold() != str(record["packet_sha256"]).casefold():
                audit.add("blocker", "provenance.fingerprint-mismatch", f"{track} approval fingerprint does not match packet bytes", evidence=f"{approval_path} != {packet_path}")
            else:
                audit.passed(f"provenance.{track}-fingerprint", f"{track} packet matches its recorded approval fingerprint")
        else:
            audit.add(
                "warning",
                "provenance.fingerprint-not-recorded",
                f"{track} approval records an exact packet path and ID set but no byte SHA-256 field; current bytes are reported for review, not treated as an invented historical fingerprint.",
                evidence=f"{approval_path} -> {record['packet_sha256']}",
            )
        if approval.get("decided_by") != "hiep":
            audit.add("blocker", "approval.owner", f"{track} publication authority is not Hiệp", evidence=approval_path)
        if not approval.get("decision", "").startswith("approved_for_published_study"):
            audit.add("blocker", "approval.decision", f"{track} approval decision is not a publication decision", evidence=approval_path)

    empower = packets["empower"]
    vocab_approval = empower["vocabulary_approval"]
    if vocab_approval.get("source_sha256") != empower["packet_sha256"]:
        audit.add("blocker", "approval.empower-vocabulary-fingerprint", "Empower exact-ID approval does not match packet bytes", evidence=empower["vocabulary_approval_path"])
    else:
        audit.passed("approval.empower-vocabulary-fingerprint", "Empower exact-ID approval matches the immutable packet")
    if vocab_approval.get("decided_by") != "hiep" or vocab_approval.get("decision") != "approved_for_published_study_by_exact_ids":
        audit.add("blocker", "approval.empower-vocabulary-decision", "Empower Vocabulary Focus approval boundary is invalid", evidence=empower["vocabulary_approval_path"])

    web_scope = packets["web-systems"]["approval"].get("approved_scope", {})
    if web_scope.get("rule", "").find("no true lexeme") < 0:
        audit.add("blocker", "approval.lexeme-boundary", "Web Systems approval does not preserve the no-true-lexeme boundary", evidence=packets["web-systems"]["approval_path"])
    else:
        audit.passed("approval.web-non-lexeme-boundary", "Web Systems approval explicitly excludes true lexeme records")
    web_gap_scope = packets["web-systems-contest-gap"]["approval"].get("approved_scope", {})
    if web_gap_scope.get("rule", "").find("no true lexeme") < 0:
        audit.add("blocker", "approval.web-contest-gap-lexeme-boundary", "Web contest-gap approval does not preserve the no-true-lexeme boundary", evidence=packets["web-systems-contest-gap"]["approval_path"])
    else:
        audit.passed("approval.web-contest-gap-non-lexeme-boundary", "Web contest-gap approval explicitly excludes true lexeme records")


def validate_revisions(audit: Audit, cards: list[dict[str, Any]], packets: dict[str, Any]) -> None:
    card_ids = {str(card.get("id")) for card in cards}
    revisions = [
        ("content/revisions/english-core-transfer-novelty-v3.json", "overrides", "card_id"),
        ("content/revisions/empower-a2-transfer-corrections-v1.json", "overrides", "card_id"),
        ("content/revisions/concise-model-answers-v1.json", "overrides", "card_id"),
    ]
    for relative, key, id_key in revisions:
        revision = load_json(relative)
        records = revision.get(key, [])
        ids = [record.get(id_key) for record in records]
        if len(ids) != len(set(ids)):
            audit.add("blocker", "revision.duplicate-id", f"Revision {relative} repeats a card ID")
        unknown = sorted(set(ids) - card_ids)
        if unknown:
            audit.add("blocker", "revision.unknown-card", f"Revision {relative} targets unknown effective cards", evidence=", ".join(unknown))
        else:
            audit.passed(f"revision.{Path(relative).stem}", f"Revision {Path(relative).name} targets only stable effective card IDs")
        if revision.get("schema_version") != 1:
            audit.add("blocker", "revision.schema", f"Revision {relative} has unsupported schema")

    graph_relative = "content/revisions/empower-a2-graph-boundary-v1.json"
    graph_revision = load_json(graph_relative)
    graph_ids = [str(card.get("id")) for card in cards if str(card.get("id", "")).startswith("coursebook-")]
    target_ids = graph_revision.get("card_ids", [])
    if graph_revision.get("operation") != "remove_owned_node_from_prerequisite_node_ids":
        audit.add("blocker", "revision.graph-operation", "Empower graph revision uses an unsupported operation", evidence=graph_relative)
    if target_ids != graph_ids:
        audit.add("blocker", "revision.graph-scope", "Empower graph revision must cover the ordered effective 81-card scope", evidence=graph_relative)
    if len(target_ids) != len(set(target_ids)):
        audit.add("blocker", "revision.graph-duplicate-id", "Empower graph revision repeats a stable card ID", evidence=graph_relative)
    else:
        audit.passed("revision.empower-a2-graph-boundary-v1", "Empower graph revision targets the exact stable effective card scope")

    ai_record = packets["ai-agent-core"]
    ai_boundary_relative = "content/revisions/ai-agent-graph-boundary-v1-2026-09-13.json"
    ai_boundary = ai_record["graph_boundary_revision"]
    ai_boundary_digest = sha256(ai_boundary_relative)
    if ai_boundary.get("schema_version") != 1 or ai_boundary.get("status") != "approved_for_runtime_graph_boundary":
        audit.add("blocker", "revision.ai-agent-graph-status", "AI-agent graph boundary revision is not approved for its scoped runtime relation", evidence=ai_boundary_relative)
    if ai_boundary.get("base_graph_sha256", "").casefold() != sha256("content/reviews/ai-agent-curriculum-graph-v1-2026-09-11.json"):
        audit.add("blocker", "revision.ai-agent-base-fingerprint", "AI-agent graph boundary does not fingerprint the immutable review graph", evidence=ai_boundary_relative)
    if ai_record["approval"].get("graph_boundary_sha256", "").casefold() != ai_boundary_digest:
        audit.add("blocker", "revision.ai-agent-boundary-fingerprint", "AI-agent approval does not fingerprint its graph-boundary revision", evidence=ai_record["approval_path"])
    removed = ai_boundary.get("edge_policy", {}).get("removed_from_runtime", [])
    if len(removed) != 1 or (removed[0].get("from"), removed[0].get("to"), removed[0].get("type")) != ("twogether-common-system", "ai-language-vs-program", "prerequisite"):
        audit.add("blocker", "revision.ai-agent-common-root-boundary", "AI-agent runtime must disposition exactly the questionable common-root prerequisite", evidence=ai_boundary_relative)
    else:
        audit.passed("revision.ai-agent-graph-boundary-v1", "AI-agent runtime retains the internal DAG without promoting the questionable common-root prerequisite")


def validate_cards(
    audit: Audit,
    cards: list[dict[str, Any]],
    glossary: dict[str, str],
    technical_by_track: dict[str, dict[str, str]],
) -> None:
    ids = [str(card.get("id")) for card in cards]
    if len(ids) != len(set(ids)):
        audit.add("blocker", "card.unique-id", "Effective built-in cards contain duplicate IDs")
    else:
        audit.passed("card.unique-id", f"{len(ids)} effective built-in cards have unique stable IDs")

    automatic_help_counts: Counter[str] = Counter()
    for card in cards:
        card_id = str(card.get("id", "<missing>"))
        missing = sorted(REQUIRED_CARD_FIELDS - set(card))
        if missing:
            audit.add("blocker", "card.required-fields", f"Missing required fields: {', '.join(missing)}", card_id=card_id)
            continue
        if card.get("card_type") not in CARD_TYPES:
            audit.add("blocker", "card.card-type", f"Invalid card_type {card.get('card_type')!r}", card_id=card_id)
        if card.get("status") != "published":
            audit.add("blocker", "card.status", "Effective built-in card is not published", card_id=card_id)
        if not card.get("reviewer"):
            audit.add("blocker", "card.reviewer", "Published built-in card has no reviewer/standing-policy authority", card_id=card_id)
        for field in ("prompt", "model_answer", "explanation", "misconception", "transfer_prompt", "transfer_answer"):
            if not isinstance(card.get(field), str) or not card[field].strip():
                audit.add("blocker", "card.empty-field", "Required learning field is empty", card_id=card_id, field=field)
        for field in ("prerequisite_node_ids", "source_refs", "glossary_refs"):
            if not isinstance(card.get(field), list):
                audit.add("blocker", "card.array-field", "Required array field is not an array", card_id=card_id, field=field)
        if not card.get("source_refs"):
            audit.add("blocker", "provenance.card-source", "Published card has no source reference", card_id=card_id, field="source_refs")
        refs = card.get("glossary_refs", [])
        if not refs:
            audit.add("blocker", "glossary.card-refs", "Effective card has no glossary refs", card_id=card_id, field="glossary_refs")
        for ref in refs:
            if ref not in glossary:
                audit.add("blocker", "glossary.unresolved-id", f"Glossary ref {ref!r} does not resolve", card_id=card_id, field="glossary_refs")
        combined = " ".join(str(card.get(field, "")) for field in CONTENT_FIELDS)
        track = (
            "english" if card_id.startswith("core-en-")
            else "empower" if card_id.startswith("coursebook-")
            else "english-coverage-extension" if card_id.startswith("english-extension-")
            else "web-systems-contest-gap" if card_id.startswith("web-contest-gap-")
            else "web-systems" if card_id.startswith("web-")
            else "ai-agent-core" if card_id.startswith("ai-core-")
            else "english-speaking-linker" if card_id.startswith("english-speaking-")
            else ""
        )
        for term_id, label in technical_by_track.get(track, {}).items():
            if whole_term(combined, label) and term_id not in refs:
                # GlossaryText is part of the effective runtime and performs
                # whole-term automatic linking for canonical terms even when
                # an older card omitted an explicit ref. Keep this as an
                # observable coverage signal, not a false unresolved-ID error.
                automatic_help_counts[track] += 1

        for field in ("prompt", "transfer_prompt"):
            value = str(card.get(field, ""))
            question_marks = retrieval_question_marks(value)
            if question_marks > 1:
                audit.add(
                    "warning",
                    "question.multiple-question-marks",
                    f"{field} has {question_marks} unquoted question marks; inspect whether the visible task is still one retrieval target",
                    card_id=card_id,
                    field=field,
                    evidence=value,
                )
        prompt = str(card.get("prompt", ""))
        answer = str(card.get("model_answer", ""))
        transfer_prompt = str(card.get("transfer_prompt", ""))
        transfer_answer = str(card.get("transfer_answer", ""))
        prompt_overlap = tokens(prompt) & tokens(answer)
        transfer_overlap = tokens(transfer_prompt) & tokens(transfer_answer)
        if not prompt_overlap:
            audit.add(
                "warning",
                "alignment.cross-language-review",
                "Prompt and model_answer share no token after normalization; Vietnamese prompt/English answer can make this heuristic inconclusive, so semantic review is required.",
                card_id=card_id,
                field="model_answer",
                evidence=f"prompt={prompt}; answer={answer}",
            )
        if not transfer_overlap:
            audit.add(
                "warning",
                "alignment.cross-language-review",
                "Transfer prompt and transfer_answer share no token after normalization; Vietnamese instruction/English worked example can make this heuristic inconclusive, so semantic review is required.",
                card_id=card_id,
                field="transfer_answer",
                evidence=f"prompt={transfer_prompt}; answer={transfer_answer}",
            )
        if not isinstance(card.get("model_answer"), str):
            continue
        answer_words = len(answer.split())
        if answer_words > 40:
            audit.add("warning", "answer.compact-review", f"model_answer has {answer_words} words; semantic review is required before any shortening", card_id=card_id, field="model_answer")
        if SequenceMatcher(None, normalized(prompt), normalized(answer)).ratio() > 0.92:
            audit.add("warning", "answer.copy-risk", "model_answer is nearly a copy of the prompt after normalization", card_id=card_id, field="model_answer")
        if SequenceMatcher(None, normalized(answer), normalized(str(card.get("explanation", "")))).ratio() > 0.92:
            audit.add("warning", "explanation.repeat-risk", "explanation is nearly identical to model_answer; verify causal teaching depth", card_id=card_id, field="explanation")

        joined = (
            JOINED_TASK_RE.search(prompt)
            or VN_JOINED_TASK_RE.search(prompt)
            or HIDDEN_SECOND_TASK_RE.search(prompt)
        )
        cognitive_verbs = COGNITIVE_VERB_RE.findall(prompt)
        if joined:
            audit.add("warning", "question.joined-task", "Heuristic found a possible joined or hidden second task; inspect the single retrieval target", card_id=card_id, field="prompt", evidence=prompt)
        if len(cognitive_verbs) > 1:
            audit.add("warning", "question.multiple-target-verbs", f"Heuristic found multiple target verbs: {', '.join(cognitive_verbs)}", card_id=card_id, field="prompt", evidence=prompt)

        transfer_normalized = normalized(transfer_prompt)
        prompt_normalized = normalized(prompt)
        similarity = SequenceMatcher(None, prompt_normalized, transfer_normalized).ratio()
        new_transfer_tokens = tokens(transfer_prompt) - tokens(prompt)
        if prompt.strip().casefold() == transfer_prompt.strip().casefold() or similarity >= 0.88:
            audit.add("correction", "transfer.novelty", f"Transfer prompt is too similar to the main prompt (similarity {similarity:.2f})", card_id=card_id, field="transfer_prompt", evidence=transfer_prompt)
        elif not new_transfer_tokens:
            audit.add("correction", "transfer.new-situation", "Transfer prompt adds no meaningful situation token", card_id=card_id, field="transfer_prompt", evidence=transfer_prompt)
        elif similarity >= 0.76:
            audit.add("warning", "transfer.similarity-review", f"Transfer prompt is structurally close (similarity {similarity:.2f}); verify that the concrete situation is genuinely new", card_id=card_id, field="transfer_prompt", evidence=transfer_prompt)

    for track, count in sorted(automatic_help_counts.items()):
        if count:
            audit.passed(
                f"glossary.{track}-automatic-help-coverage",
                f"{count} canonical technical-term occurrences without explicit refs remain explainable through the runtime whole-term glossary fallback",
            )


def validate_graph(audit: Audit, cards: list[dict[str, Any]], nodes: list[dict[str, Any]], edges: list[dict[str, Any]]) -> None:
    node_ids = {str(node.get("id")) for node in nodes}
    if len(node_ids) != len(nodes):
        audit.add("blocker", "graph.unique-node-id", "Effective graph contains duplicate node IDs")
    for card in cards:
        card_id = str(card.get("id", "<missing>"))
        node_id = card.get("node_id")
        if node_id not in node_ids:
            audit.add("blocker", "graph.card-node", f"Card node {node_id!r} does not resolve", card_id=card_id)
        for prerequisite in card.get("prerequisite_node_ids", []):
            if prerequisite not in node_ids:
                audit.add("blocker", "graph.card-prerequisite", f"Prerequisite node {prerequisite!r} does not resolve", card_id=card_id)
            if prerequisite == node_id:
                audit.add("blocker", "graph.self-prerequisite", "Card lists its own node as a prerequisite", card_id=card_id)
    adjacency: dict[str, list[str]] = defaultdict(list)
    for edge in edges:
        edge_from = edge.get("from")
        edge_to = edge.get("to")
        if edge.get("type") not in EDGE_TYPES:
            audit.add("blocker", "graph.edge-type", f"Unknown edge type {edge.get('type')!r}")
        if edge_from not in node_ids or edge_to not in node_ids:
            audit.add("blocker", "graph.edge-node", "Graph edge references an unknown node", evidence=json.dumps(edge, ensure_ascii=False))
        if edge.get("type") == "prerequisite":
            adjacency[str(edge_from)].append(str(edge_to))
    colour: dict[str, int] = {}
    stack: list[str] = []

    def visit(node: str) -> None:
        if colour.get(node) == 1:
            cycle_start = stack.index(node) if node in stack else 0
            audit.add("blocker", "graph.prerequisite-cycle", "Prerequisite graph contains a cycle", evidence=" -> ".join([*stack[cycle_start:], node]))
            return
        if colour.get(node) == 2:
            return
        colour[node] = 1
        stack.append(node)
        for child in adjacency.get(node, []):
            visit(child)
        stack.pop()
        colour[node] = 2

    for node in node_ids:
        visit(node)
    if not audit.findings["blocker"] or not any(item["code"].startswith("graph.") for item in audit.findings["blocker"]):
        audit.passed("graph.dag", f"{len(node_ids)} effective nodes and prerequisite relations are acyclic")


def validate_collections(audit: Audit, cards: list[dict[str, Any]], collections: list[dict[str, Any]], nodes: list[dict[str, Any]]) -> None:
    card_ids = [str(card.get("id")) for card in cards]
    collection_ids = [str(collection.get("id")) for collection in collections]
    if len(collection_ids) != len(set(collection_ids)):
        audit.add("blocker", "collection.unique-id", "Effective collections contain duplicate IDs")
    if Counter(card_id for collection in collections for card_id in collection.get("cardIds", [])) != Counter(card_ids):
        audit.add("blocker", "collection.partition", "Collections do not partition every effective card exactly once")
    else:
        audit.passed("collection.partition", f"{len(collections)} collections partition all {len(cards)} effective cards exactly once")
    node_ids = {str(node.get("id")) for node in nodes}
    for collection in collections:
        if collection.get("rootNodeId") not in node_ids:
            audit.add("blocker", "collection.root-node", f"Collection {collection.get('id')} has an unresolved root node", evidence=str(collection.get("rootNodeId")))


def make_report(audit: Audit, cards: list[dict[str, Any]], nodes: list[dict[str, Any]], edges: list[dict[str, Any]], composed: dict[str, Any], glossary: dict[str, str]) -> dict[str, Any]:
    counts = {key: len(value) for key, value in audit.findings.items()}
    packets = {}
    for track, record in composed["packets"].items():
        packets[track] = {
            key: value
            for key, value in record.items()
            if key in {
                "packet_path",
                "approval_path",
                "vocabulary_approval_path",
                "graph_packet_path",
                "graph_boundary_revision_path",
                "source_registry_path",
                "packet_sha256",
                "recorded_sha256",
            }
        }
    return {
        "schema_version": 1,
            "report_id": "effective-card-quality-2026-09-13",
        "scope": {
            "effective_builtin_cards": len(cards),
            "effective_nodes": len(nodes),
            "effective_edges": len(edges),
            "effective_collections": len(composed["collections"]),
            "glossary_ids": len(glossary),
            "local_workspace_edits": "not included; browser-local learner/project state is a separate mutable boundary",
        },
        "composition": {
            "sources": packets,
            "revisions": [
                "content/revisions/english-core-transfer-novelty-v3.json",
                "content/revisions/empower-a2-transfer-corrections-v1.json",
                "content/revisions/empower-a2-graph-boundary-v1.json",
                "content/revisions/concise-model-answers-v1.json",
                "content/revisions/english-coverage-extension-glossary-v1.json",
                "content/revisions/ai-agent-core-glossary-v1-2026-09-13.json",
                "content/revisions/ai-agent-graph-boundary-v1-2026-09-13.json",
                "content/revisions/english-speaking-linker-glossary-v1-2026-09-13.json",
                "content/revisions/web-systems-contest-gap-glossary-v1-2026-09-13.json",
            ],
            "runtime_mirror": [
                "src/approvedCurriculum.ts",
                "src/empowerCurriculum.ts",
                "src/englishCoverageExtension.ts",
                "src/webSystemsCurriculum.ts",
                "src/aiAgentCurriculum.ts",
                "src/englishSpeakingLinker.ts",
                "src/webSystemsContestGap.ts",
                "src/glossary.ts",
                "src/dataAdapter.ts",
                "src/localWorkspace.ts",
            ],
        },
        "summary": counts,
        "findings": audit.findings,
        "acceptance": {
            "blockers_must_be_zero": counts["blocker"] == 0,
            "corrections_must_be_zero": counts["correction"] == 0,
            "warnings_are_review_only": True,
            "semantic_human_review_is_not_replaced": True,
            "warning_rationales": {
                "provenance.fingerprint-not-recorded": "The historical English approval predates the fingerprint field; the current SHA-256 is recorded as evidence without changing the manifest.",
                "alignment.cross-language-review": "The built-in cards intentionally use Vietnamese instructions with English examples in many places; token overlap is triage, not semantic proof.",
                "question.multiple-question-marks": "Multiple unquoted punctuation marks are a review signal; quoted English examples and URL query delimiters are excluded, while the authoring contract remains one retrieval target with at most one visible question mark.",
                "answer.compact-review": "Answers over the drafting shape are retained pending semantic review; the audit never truncates approved teaching content mechanically.",
                "question.joined-task": "Joined-task heuristics require card-by-card semantic review because a bounded multi-part production result can still express one mechanism.",
                "question.multiple-target-verbs": "Multiple-verb heuristics are triage only; the reviewer must identify the actual retrieval target before splitting a card.",
            },
        },
    }


def render_review(report: dict[str, Any]) -> str:
    lines = [
        "# Effective card quality review — 2026-09-13",
        "",
        "This packet audits the composed built-in runtime after approval and revision maps. It does not read or alter learner-local state, raw source packets or approval manifests.",
        "",
        "## Scope",
        "",
        f"- Effective cards: {report['scope']['effective_builtin_cards']}",
        f"- Effective nodes/edges: {report['scope']['effective_nodes']}/{report['scope']['effective_edges']}",
        f"- Effective collections: {report['scope']['effective_collections']}",
        f"- Resolved glossary IDs: {report['scope']['glossary_ids']}",
        "- Browser-local learner/workspace state: intentionally excluded from this built-in artifact audit.",
        "",
    ]
    labels = [("blocker", "Blockers"), ("correction", "Corrections requiring a versioned revision"), ("warning", "Warnings requiring semantic review"), ("pass", "Passes")]
    for key, title in labels:
        lines.extend([f"## {title}", ""])
        items = report["findings"][key]
        if not items:
            lines.append("None.")
        else:
            for item in items:
                location = ""
                if item.get("card_id"):
                    location += f" `{item['card_id']}`"
                if item.get("field"):
                    location += f" · `{item['field']}`"
                evidence = f" — {' '.join(str(item['evidence']).split())}" if item.get("evidence") else ""
                lines.append(f"- `{item['code']}`{location}: {item['message']}{evidence}")
        lines.append("")
    lines.extend([
        "## Review boundary",
        "",
        "- A green deterministic audit establishes schema, composition, provenance/fingerprint checks, glossary resolution, DAG integrity and heuristic triage; it does not prove conceptual mastery, natural English, speaking ability or coding ability.",
        "- Warnings are not permission to publish a new lexeme. Any future true word/phrase record stays in Hiệp's item-level review queue.",
        "- Confirmed semantic defects must be corrected by a new additive revision keyed by the stable card ID; do not rewrite packets or approval manifests.",
        "",
        "## Warning dispositions",
        "",
    ])
    for code, rationale in report["acceptance"]["warning_rationales"].items():
        lines.append(f"- `{code}`: {rationale}")
    lines.extend([
        "",
        f"Machine-readable report: `{REPORT_PATH.relative_to(ROOT).as_posix()}`",
    ])
    return "\n".join(lines) + "\n"


def run(write_outputs: bool = True) -> tuple[int, dict[str, Any]]:
    audit = Audit()
    try:
        glossary, technical_glossary = build_glossary_catalog(audit)
        cards, nodes, edges, composed = compose_effective_content(audit)
        validate_packets(audit, composed["packets"])
        validate_revisions(audit, cards, composed["packets"])
        validate_cards(audit, cards, glossary, technical_glossary)
        validate_graph(audit, cards, nodes, edges)
        validate_collections(audit, cards, composed["collections"], nodes)
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        audit.add("blocker", "audit.execution", f"Audit could not compose the effective runtime: {error}")
        cards, nodes, edges, composed = [], [], [], {"collections": [], "packets": {}}

    report = make_report(audit, cards, nodes, edges, composed, glossary if "glossary" in locals() else {})
    if write_outputs:
        REPORT_PATH.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        REVIEW_PATH.write_text(render_review(report), encoding="utf-8")
    for item in audit.findings["pass"][:20]:
        print(f"[PASS] {item['code']}: {item['message']}")
    if len(audit.findings["pass"]) > 20:
        print(f"[PASS] ... {len(audit.findings['pass']) - 20} more; see the machine report")
    for item in audit.findings["warning"][:20]:
        print(f"[WARN] {item['code']}{' '+item.get('card_id','')}: {item['message']}")
    if len(audit.findings["warning"]) > 20:
        print(f"[WARN] ... {len(audit.findings['warning']) - 20} more; see the review packet")
    for category in ("correction", "blocker"):
        for item in audit.findings[category][:20]:
            print(f"[{'FAIL' if category == 'blocker' else 'CORRECT'}] {item['code']}{' '+item.get('card_id','')}: {item['message']}")
        if len(audit.findings[category]) > 20:
            print(f"[{'FAIL' if category == 'blocker' else 'CORRECT'}] ... {len(audit.findings[category]) - 20} more; see the machine report")
    summary = report["summary"]
    print(f"Effective card audit: {len(cards)} cards; blockers={summary['blocker']} corrections={summary['correction']} warnings={summary['warning']}")
    print(f"Machine report: {REPORT_PATH.relative_to(ROOT).as_posix()}")
    print(f"Review packet: {REVIEW_PATH.relative_to(ROOT).as_posix()}")
    return (1 if summary["blocker"] or summary["correction"] else 0), report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-write", action="store_true", help="Run checks without writing derived reports")
    args = parser.parse_args()
    code, _ = run(write_outputs=not args.no_write)
    return code


if __name__ == "__main__":
    sys.exit(main())
