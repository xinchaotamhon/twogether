import approvalManifest from "../content/reviews/english-coverage-extension-standing-approval-2026-09-12.json";
import curriculumPacket from "../content/drafts/english-coverage-extension-v1.json";
import { hasGlossaryTerm } from "./glossary";
import type { Card, CardType, ConceptNode } from "./types";
import type { CardCollection } from "./featureTypes";

interface ExtensionCard extends Card {
  track: "english-coverage-extension";
  collection_id: string;
}

interface ExtensionCollection {
  id: string;
  track: "english-coverage-extension";
  node_id: string;
  title: string;
  description: string;
  card_ids: string[];
  status: "review";
}

interface ExtensionPacket {
  schema_version: number;
  packet_id: string;
  status: "review";
  curriculum_id: string;
  collections: ExtensionCollection[];
  cards: ExtensionCard[];
}

interface ExtensionApproval {
  schema_version: number;
  decision_id: string;
  decided_by: string;
  decision: string;
  curriculum_id: string;
  source_sha256: string;
  approved_scope: { rule: string; expected_count: number };
  card_ids: string[];
  collection_ids: string[];
}

const packet = curriculumPacket as ExtensionPacket;
const approval = approvalManifest as ExtensionApproval;
const cardTypes: readonly CardType[] = ["core_recall", "mechanism", "contrast", "boundary", "application", "production"];

function sameOrderedIds(actual: readonly string[], expected: readonly string[]): boolean {
  return actual.length === expected.length && actual.every((id, index) => id === expected[index]);
}

function assertExtensionContract(): void {
  const cardIds = packet.cards.map((card) => card.id);
  const collectionIds = packet.collections.map((collection) => collection.id);
  const cardsById = new Map(packet.cards.map((card) => [card.id, card]));
  const collectionCardIds = packet.collections.flatMap((collection) => collection.card_ids);

  if (
    packet.schema_version !== 1
    || packet.packet_id !== "english-coverage-extension-v1-2026-09-12"
    || packet.status !== "review"
    || packet.curriculum_id !== "english-coverage-extension-v1"
    || approval.schema_version !== 1
    || approval.curriculum_id !== packet.curriculum_id
    || approval.decision !== "approved_for_published_study_by_hiep_non_lexeme_standing_policy"
    || approval.decided_by !== "hiep"
    || approval.approved_scope.expected_count !== 16
    || !approval.approved_scope.rule.includes("no true lexeme")
    || !sameOrderedIds(cardIds, approval.card_ids)
    || !sameOrderedIds(collectionIds, approval.collection_ids)
    || cardIds.length !== 16
    || new Set(cardIds).size !== 16
    || collectionIds.length !== 4
    || new Set(collectionIds).size !== 4
    || new Set(collectionCardIds).size !== 16
    || !sameOrderedIds(collectionCardIds, cardIds)
    || packet.collections.some((collection) => collection.status !== "review" || collection.track !== "english-coverage-extension")
    || packet.cards.some((card) =>
      card.track !== "english-coverage-extension"
      || card.status !== "review"
      || card.reviewer !== null
      || !cardTypes.includes(card.card_type)
      || !card.transfer_answer?.trim()
      || !card.source_refs.length
      || (card.glossary_refs ?? []).some((id) => !hasGlossaryTerm(id))
      || !cardsById.has(card.id)
    )
  ) throw new Error("English coverage extension contract không khớp packet/standing approval.");
}

assertExtensionContract();

export const ENGLISH_COVERAGE_EXTENSION_VERSION = "english-coverage-extension-v1-2026-09-12";

export const ENGLISH_COVERAGE_EXTENSION_CARDS: Card[] = packet.cards.map(({
  track: _track,
  collection_id: _collectionId,
  ...card
}) => ({
  ...card,
  status: "published",
  reviewer: "hiep-standing-policy",
}));

export const ENGLISH_COVERAGE_EXTENSION_CARD_IDS = new Set(
  ENGLISH_COVERAGE_EXTENSION_CARDS.map((card) => card.id),
);

export const ENGLISH_COVERAGE_EXTENSION_COLLECTIONS: CardCollection[] = packet.collections.map((collection) => ({
  id: collection.id,
  title: collection.title,
  description: collection.description,
  rootNodeId: collection.node_id,
  status: "published",
  cardIds: [...collection.card_ids],
}));

export const ENGLISH_COVERAGE_EXTENSION_COLLECTION_IDS = new Set(
  ENGLISH_COVERAGE_EXTENSION_COLLECTIONS.map((collection) => collection.id),
);

/** The extension reuses existing English nodes; it adds no speculative graph ancestry. */
export const ENGLISH_COVERAGE_EXTENSION_NODES: ConceptNode[] = [];
