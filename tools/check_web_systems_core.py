#!/usr/bin/env python3
"""Validate the immutable Web Systems packet, glossary, approval and runtime wiring."""

from __future__ import annotations

import hashlib
import json
from collections import Counter, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKET_PATH = ROOT / "content/drafts/web-systems-generative-core-v1.json"
APPROVAL_PATH = ROOT / "content/reviews/web-systems-generative-core-v1-standing-approval-2026-09-08.json"
SOURCES_PATH = ROOT / "content/sources/web-systems-official-sources-v1.json"
GLOSSARY_PATH = ROOT / "content/revisions/web-systems-glossary-v1.json"


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> int:
    packet = load(PACKET_PATH)
    approval = load(APPROVAL_PATH)
    sources = load(SOURCES_PATH)
    glossary = load(GLOSSARY_PATH)

    cards = packet.get("cards", [])
    nodes = packet.get("nodes", [])
    edges = packet.get("edges", [])
    collections = packet.get("collections", [])
    card_ids = [card.get("id") for card in cards]
    node_ids = {node.get("id") for node in nodes}
    collection_ids = [collection.get("id") for collection in collections]
    approved_card_ids = approval.get("card_ids", [])
    approved_collection_ids = approval.get("collection_ids", [])

    require(packet.get("schema_version") == 1, "packet schema_version must be 1")
    require(packet.get("curriculum_id") == "web-systems-generative-core-v1", "unexpected curriculum id")
    require(packet.get("status") == "review", "immutable packet must remain review-only")
    require(len(cards) == len(set(card_ids)) == 100, "expected 100 unique cards")
    require(len(nodes) == len(node_ids) == 20, "expected 20 unique content nodes")
    require(len(edges) == 25, "expected 25 graph edges")
    require(len(collections) == len(set(collection_ids)) == 9, "expected nine unique collections")
    require(
        [len(collection.get("card_ids", [])) for collection in collections]
        == [8, 18, 13, 6, 20, 7, 8, 10, 10],
        "collection sizes changed unexpectedly",
    )

    source_ids = {sources.get("source_registry_id"), *(source.get("id") for source in sources.get("sources", []))}
    glossary_ids = {term.get("id") for term in glossary.get("terms", [])}
    require(len(glossary_ids) == len(glossary.get("terms", [])) == 83, "expected 83 unique glossary terms")
    required_fields = {
        "id", "node_id", "card_type", "prompt", "model_answer", "explanation",
        "misconception", "transfer_prompt", "transfer_answer", "glossary_refs",
        "prerequisite_node_ids", "source_refs", "status", "author", "reviewer",
    }
    for card in cards:
        missing = required_fields - set(card)
        require(not missing, f"{card.get('id')} missing fields: {sorted(missing)}")
        require(card.get("track") == "web-systems", f"{card['id']} has wrong track")
        require(card.get("status") == "review" and card.get("reviewer") is None, f"{card['id']} rewrites immutable review provenance")
        require(all(str(card.get(field, "")).strip() for field in ("prompt", "model_answer", "explanation", "transfer_prompt", "transfer_answer")), f"{card['id']} has an empty learning field")
        require(card["prompt"].strip() != card["transfer_prompt"].strip(), f"{card['id']} repeats its main prompt as transfer")
        require(len(card["model_answer"].split()) <= 40, f"{card['id']} model answer exceeds 40 words")
        require(card.get("node_id") in node_ids, f"{card['id']} references an unknown node")
        require(set(card.get("prerequisite_node_ids", [])) <= node_ids, f"{card['id']} has an unknown prerequisite")
        require(set(card.get("source_refs", [])) <= source_ids, f"{card['id']} has an unknown source ref")
        require(set(card.get("glossary_refs", [])) <= glossary_ids, f"{card['id']} has an unknown glossary ref")

    collected = [card_id for collection in collections for card_id in collection.get("card_ids", [])]
    require(Counter(collected) == Counter(card_ids), "collections must partition all cards exactly once")
    require(all(collection.get("status") == "review" for collection in collections), "source collections must remain review-only")
    require(all(collection.get("node_id") in node_ids for collection in collections), "collection root missing from graph")

    require(approval.get("schema_version") == 1, "approval schema_version must be 1")
    require(approval.get("decided_by") == "hiep", "only the recorded owner decision may publish this packet")
    require(approval.get("curriculum_id") == packet.get("curriculum_id"), "approval points to another packet")
    require(approval.get("decision") == "approved_for_published_study_by_owner_request_and_non_lexeme_standing_policy", "unexpected approval decision")
    require(approval.get("approved_scope", {}).get("expected_count") == 100, "approval count must be 100")
    require(approved_card_ids == card_ids, "approval must name the exact ordered card IDs")
    require(approved_collection_ids == collection_ids, "approval must name the exact ordered collection IDs")
    digest = hashlib.sha256(PACKET_PATH.read_bytes()).hexdigest()
    require(approval.get("source_sha256") == digest, "approval fingerprint does not match immutable packet")

    indegree = {node_id: 0 for node_id in node_ids}
    children = {node_id: [] for node_id in node_ids}
    for edge in edges:
        require(edge.get("from") in node_ids and edge.get("to") in node_ids, "edge references an unknown node")
        require(edge.get("from") != edge.get("to"), "self-edge is forbidden")
        children[edge["from"]].append(edge["to"])
        indegree[edge["to"]] += 1
    pending = deque(node_id for node_id, degree in indegree.items() if degree == 0)
    visited = 0
    while pending:
        current = pending.popleft()
        visited += 1
        for child in children[current]:
            indegree[child] -= 1
            if indegree[child] == 0:
                pending.append(child)
    require(visited == len(node_ids), "Web Systems graph must remain acyclic")

    runtime = (ROOT / "src/webSystemsCurriculum.ts").read_text(encoding="utf-8")
    adapter = (ROOT / "src/dataAdapter.ts").read_text(encoding="utf-8")
    collection_runtime = (ROOT / "src/collections.ts").read_text(encoding="utf-8")
    framework = (ROOT / "src/knowledgeFramework.ts").read_text(encoding="utf-8")
    require("WEB_SYSTEMS_CARDS" in adapter and "WEB_SYSTEMS_NODES" in adapter and "WEB_SYSTEMS_EDGES" in adapter, "runtime adapter does not include Web Systems")
    require("WEB_SYSTEMS_COLLECTIONS" in collection_runtime, "runtime collection catalogue does not include Web Systems")
    require("hiep-standing-policy" in runtime, "runtime publication boundary is missing")
    require("twogether-common-system" in framework and "web-system-root" in framework, "shared-principle tree is not wired")

    print("[PASS] Web Systems Core v1: 100 cards, 9 collections, 83 glossary terms, exact approval, source refs, DAG and runtime wiring")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
