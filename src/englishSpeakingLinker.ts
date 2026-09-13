import approvalManifest from "../content/reviews/english-speaking-linker-standing-approval-2026-09-13.json";
import curriculumPacket from "../content/drafts/english-speaking-linker-v1-2026-09-13.json";
import sourceRegistry from "../content/sources/english-speaking-linker-official-sources-v1.json";
import { hasGlossaryTerm } from "./glossary";
import type { Card, CardType } from "./types";
import type { CardCollection } from "./featureTypes";

interface SpeakingCard extends Card {
  track: "english-speaking-linker";
  collection_id: string;
  evidence_refs?: string[];
}

interface SpeakingCollection {
  id: string;
  track: "english-speaking-linker";
  node_id: string;
  title: string;
  description: string;
  card_ids: string[];
  status: "review";
}

interface SpeakingPacket {
  schema_version: number;
  packet_id: string;
  status: "review";
  curriculum_id: string;
  publication_boundary: Record<string, boolean | string>;
  collections: SpeakingCollection[];
  cards: SpeakingCard[];
}

interface SpeakingApproval {
  schema_version: number;
  decision_id: string;
  decided_by: string;
  decision: string;
  curriculum_id: string;
  source_packet: string;
  source_sha256: string;
  source_registry: string;
  glossary_revision: string;
  approved_scope: { rule: string; expected_count: number; excluded: string[] };
  card_ids: string[];
  collection_ids: string[];
}

interface SpeakingSourceRegistry {
  schema_version: number;
  source_registry_id: string;
  captured_at: string;
  status: string;
  sources: Array<{ id: string; url: string; sections: string[]; supports: string; scope_limit: string }>;
}

const packet = curriculumPacket as SpeakingPacket;
const approval = approvalManifest as SpeakingApproval;
const registry = sourceRegistry as SpeakingSourceRegistry;
const cardTypes: readonly CardType[] = ["core_recall", "mechanism", "contrast", "boundary", "application", "production"];
const officialSourceIds = new Set(registry.sources.map((source) => source.id));
const forbiddenLexemeFields = new Set([
  "headword",
  "lemma",
  "phrase",
  "part_of_speech",
  "ipa",
  "meaning_vi",
  "definition",
  "collocations",
  "pronunciation",
]);

function sameOrderedIds(actual: readonly string[], expected: readonly string[]): boolean {
  return actual.length === expected.length && actual.every((id, index) => id === expected[index]);
}

function questionMarkCount(value: string): number {
  return value.split("?").length - 1;
}

function assertSpeakingContract(): void {
  const cardIds = packet.cards.map((card) => card.id);
  const collectionIds = packet.collections.map((collection) => collection.id);
  const collectionCardIds = packet.collections.flatMap((collection) => collection.card_ids);
  const cardsById = new Map(packet.cards.map((card) => [card.id, card]));
  const boundary = packet.publication_boundary;
  const expectedCardIds = [
    "english-speaking-clause-boundary-01",
    "english-speaking-parallel-01",
    "english-speaking-linker-reason-result-01",
    "english-speaking-linker-stance-relation-01",
    "english-speaking-linker-reference-back-01",
  ];
  const expectedCollectionIds = [
    "collection-english-speaking-clause-control",
    "collection-english-speaking-discourse-relations",
  ];

  if (
    packet.schema_version !== 1
    || packet.packet_id !== "english-speaking-linker-v1-2026-09-13"
    || packet.status !== "review"
    || packet.curriculum_id !== "english-speaking-linker-v1"
    || !sameOrderedIds(cardIds, expectedCardIds)
    || !sameOrderedIds(collectionIds, expectedCollectionIds)
    || !sameOrderedIds(cardIds, approval.card_ids)
    || !sameOrderedIds(collectionIds, approval.collection_ids)
    || cardIds.length !== 5
    || new Set(cardIds).size !== 5
    || collectionIds.length !== 2
    || new Set(collectionIds).size !== 2
    || new Set(collectionCardIds).size !== 5
    || !sameOrderedIds(collectionCardIds, cardIds)
    || approval.schema_version !== 1
    || approval.curriculum_id !== packet.curriculum_id
    || approval.source_packet !== "content/drafts/english-speaking-linker-v1-2026-09-13.json"
    || !approval.source_sha256
    || approval.source_registry !== "content/sources/english-speaking-linker-official-sources-v1.json"
    || approval.glossary_revision !== "content/revisions/english-speaking-linker-glossary-v1-2026-09-13.json"
    || approval.decision !== "approved_for_published_study_by_hiep_non_lexeme_standing_policy"
    || approval.decided_by !== "hiep"
    || approval.approved_scope.expected_count !== 5
    || !approval.approved_scope.rule.includes("no true lexeme")
    || registry.schema_version !== 1
    || registry.source_registry_id !== "english-speaking-linker-official-sources-v1"
    || registry.captured_at !== "2026-09-13"
    || registry.sources.length !== 8
    || new Set(registry.sources.map((source) => source.id)).size !== 8
    || registry.sources.some((source) => !source.url.startsWith("https://") || !source.sections.length || !source.supports.trim() || !source.scope_limit.trim())
    || boundary.runtime_inclusion !== "candidate_until_packet_gate"
    || boundary.true_lexemes_published !== false
    || boundary.vocabulary_queue_changed !== false
    || boundary.learner_data_touched !== false
    || boundary.ui_changed !== false
    || boundary.deploy_or_cloud_changed !== false
    || packet.collections.some((collection) =>
      collection.track !== "english-speaking-linker"
      || collection.status !== "review"
      || !collection.title.trim()
      || !collection.description.trim()
      || collection.card_ids.some((id) => !cardsById.has(id))
    )
    || packet.cards.some((card) => {
      const keys = Object.keys(card);
      return card.track !== "english-speaking-linker"
        || card.status !== "review"
        || card.reviewer !== null
        || !cardTypes.includes(card.card_type)
        || !card.prompt.trim()
        || !card.model_answer.trim()
        || !card.explanation.trim()
        || !card.misconception.trim()
        || !card.transfer_prompt.trim()
        || !card.transfer_answer?.trim()
        || questionMarkCount(card.prompt) !== 1
        || questionMarkCount(card.transfer_prompt) !== 1
        || card.model_answer.split(/\s+/).filter(Boolean).length > 40
        || !card.source_refs.length
        || card.source_refs.some((id) => !officialSourceIds.has(id))
        || !card.glossary_refs?.length
        || card.glossary_refs.some((id) => !hasGlossaryTerm(id))
        || card.prerequisite_node_ids.includes(card.node_id)
        || keys.some((key) => forbiddenLexemeFields.has(key))
        || !card.evidence_refs?.length
        || card.collection_id !== packet.collections.find((collection) => collection.card_ids.includes(card.id))?.id
    })
  ) throw new Error("English speaking/linker packet hoặc standing approval không khớp contract.");
}

assertSpeakingContract();

export const ENGLISH_SPEAKING_LINKER_VERSION = "english-speaking-linker-v1-5-2026-09-13";

export const ENGLISH_SPEAKING_LINKER_CARDS: Card[] = packet.cards.map(({
  track: _track,
  collection_id: _collectionId,
  evidence_refs: _evidenceRefs,
  ...card
}) => ({
  ...card,
  status: "published",
  reviewer: "hiep-standing-policy",
}));

export const ENGLISH_SPEAKING_LINKER_CARD_IDS = new Set(
  ENGLISH_SPEAKING_LINKER_CARDS.map((card) => card.id),
);

export const ENGLISH_SPEAKING_LINKER_COLLECTIONS: CardCollection[] = packet.collections.map((collection) => ({
  id: collection.id,
  title: collection.title,
  description: collection.description,
  rootNodeId: collection.node_id,
  status: "published",
  cardIds: [...collection.card_ids],
}));

export const ENGLISH_SPEAKING_LINKER_COLLECTION_IDS = new Set(
  ENGLISH_SPEAKING_LINKER_COLLECTIONS.map((collection) => collection.id),
);
