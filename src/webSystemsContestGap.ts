import approvalManifest from "../content/reviews/web-systems-contest-gap-v1-standing-approval-2026-09-13.json";
import curriculumPacket from "../content/drafts/web-systems-contest-gap-v1-2026-09-13.json";
import sourceRegistry from "../content/sources/web-systems-contest-gap-official-sources-v1-2026-09-13.json";
import { hasGlossaryTerm } from "./glossary";
import type { Card, CardType } from "./types";
import type { CardCollection } from "./featureTypes";

interface WebContestCard extends Card {
  track: "web-systems-contest-gap";
  collection_id: string;
  evidence_refs: string[];
}

interface WebContestCollection {
  id: string;
  track: "web-systems-contest-gap";
  node_id: string;
  title: string;
  description: string;
  card_ids: string[];
  status: "review";
}

interface WebContestPacket {
  schema_version: number;
  packet_id: string;
  status: "review";
  curriculum_id: string;
  derived_from: {
    readiness_matrix: string;
    readiness_matrix_sha256: string;
    source_registry: string;
  };
  publication_boundary: Record<string, boolean | string>;
  collections: WebContestCollection[];
  cards: WebContestCard[];
}

interface WebContestApproval {
  schema_version: number;
  decision_id: string;
  decided_by: string;
  decision: string;
  curriculum_id: string;
  source_packet: string;
  source_sha256: string;
  source_registry: string;
  source_registry_sha256: string;
  glossary_revision: string;
  glossary_sha256: string;
  approved_scope: { rule: string; expected_count: number; excluded: string[] };
  card_ids: string[];
  collection_ids: string[];
  graph_boundary: { new_nodes: number; new_edges: number; existing_nodes_reused: string[] };
}

interface WebContestSourceRegistry {
  schema_version: number;
  source_registry_id: string;
  captured_at: string;
  status: string;
  sources: Array<{
    id: string;
    url: string;
    accessed_at: string;
    sections: string[];
    supports: string;
    scope_limit: string;
  }>;
}

const packet = curriculumPacket as WebContestPacket;
const approval = approvalManifest as WebContestApproval;
const registry = sourceRegistry as WebContestSourceRegistry;
const cardTypes: readonly CardType[] = ["core_recall", "mechanism", "contrast", "boundary", "application", "production"];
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

const expectedCardIds = [
  "web-contest-gap-001",
  "web-contest-gap-002",
  "web-contest-gap-003",
  "web-contest-gap-004",
  "web-contest-gap-005",
  "web-contest-gap-006",
  "web-contest-gap-007",
  "web-contest-gap-008",
  "web-contest-gap-009",
  "web-contest-gap-010",
] as const;

const expectedCollectionIds = [
  "collection-web-contest-forms",
  "collection-web-contest-api-boundary",
  "collection-web-contest-mongo-evidence",
  "collection-web-contest-review",
] as const;

const expectedSourceIds = new Set([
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
]);

function sameOrderedIds(actual: readonly string[], expected: readonly string[]): boolean {
  return actual.length === expected.length && actual.every((id, index) => id === expected[index]);
}

function questionMarkCount(value: string): number {
  return value.split("?").length - 1;
}

function assertWebContestGapContract(): void {
  const cardIds = packet.cards.map((card) => card.id);
  const collectionIds = packet.collections.map((collection) => collection.id);
  const collectionCardIds = packet.collections.flatMap((collection) => collection.card_ids);
  const cardsById = new Map(packet.cards.map((card) => [card.id, card]));
  const boundary = packet.publication_boundary;

  if (
    packet.schema_version !== 1
    || packet.packet_id !== "web-systems-contest-gap-v1-2026-09-13"
    || packet.curriculum_id !== "web-systems-contest-gap-v1"
    || packet.status !== "review"
    || !sameOrderedIds(cardIds, expectedCardIds)
    || !sameOrderedIds(collectionIds, expectedCollectionIds)
    || !sameOrderedIds(cardIds, approval.card_ids)
    || !sameOrderedIds(collectionIds, approval.collection_ids)
    || cardIds.length !== 10
    || new Set(cardIds).size !== 10
    || collectionIds.length !== 4
    || new Set(collectionIds).size !== 4
    || new Set(collectionCardIds).size !== 10
    || !sameOrderedIds(collectionCardIds, cardIds)
    || approval.schema_version !== 1
    || approval.curriculum_id !== packet.curriculum_id
    || approval.source_packet !== "content/drafts/web-systems-contest-gap-v1-2026-09-13.json"
    || approval.source_registry !== "content/sources/web-systems-contest-gap-official-sources-v1-2026-09-13.json"
    || approval.glossary_revision !== "content/revisions/web-systems-contest-gap-glossary-v1-2026-09-13.json"
    || approval.decision !== "approved_for_published_study_by_hiep_non_lexeme_standing_policy"
    || approval.decided_by !== "hiep"
    || approval.approved_scope.expected_count !== 10
    || !approval.approved_scope.rule.includes("no true lexeme")
    || approval.graph_boundary.new_nodes !== 0
    || approval.graph_boundary.new_edges !== 0
    || registry.schema_version !== 1
    || registry.source_registry_id !== "web-systems-contest-gap-official-sources-v1"
    || registry.captured_at !== "2026-09-13"
    || registry.status !== "reviewed_official_source_map"
    || registry.sources.length !== 20
    || new Set(registry.sources.map((source) => source.id)).size !== 20
    || new Set(registry.sources.map((source) => source.id)).size !== expectedSourceIds.size
    || [...expectedSourceIds].some((id) => !registry.sources.some((source) => source.id === id))
    || registry.sources.some((source) =>
      !source.url.startsWith("https://")
      || source.accessed_at !== "2026-09-13"
      || !source.sections.length
      || source.sections.some((section) => !section.trim())
      || !source.supports.trim()
      || !source.scope_limit.trim()
    )
    || packet.derived_from.readiness_matrix !== "50-Evidence/web-systems-readiness-matrix-2026-09-11.json"
    || packet.derived_from.readiness_matrix_sha256 !== "78B8DF6758C9B5C61D9D996E45103AB05145EF1AB288C134FC7D86F10A8EE42D"
    || packet.derived_from.source_registry !== "content/sources/web-systems-contest-gap-official-sources-v1-2026-09-13.json"
    || boundary.runtime_inclusion !== "candidate_until_packet_gate"
    || boundary.true_lexemes_published !== false
    || boundary.vocabulary_queue_changed !== false
    || boundary.learner_data_touched !== false
    || boundary.ui_changed !== false
    || boundary.deploy_or_cloud_changed !== false
    || boundary.runtime_dependencies_added !== false
    || boundary.raw_source_packets_mutated !== false
    || boundary.approval_manifests_mutated !== false
    || packet.collections.some((collection) =>
      collection.track !== "web-systems-contest-gap"
      || collection.status !== "review"
      || !collection.title.trim()
      || !collection.description.trim()
      || collection.card_ids.some((id) => !cardsById.has(id))
    )
    || packet.cards.some((card) => {
      const keys = Object.keys(card);
      return card.track !== "web-systems-contest-gap"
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
        || card.source_refs.some((id) => !expectedSourceIds.has(id))
        || !card.glossary_refs?.length
        || card.glossary_refs.some((id) => !hasGlossaryTerm(id))
        || card.prerequisite_node_ids.includes(card.node_id)
        || !card.evidence_refs.length
        || keys.some((key) => forbiddenLexemeFields.has(key))
        || card.collection_id !== packet.collections.find((collection) => collection.card_ids.includes(card.id))?.id;
    })
  ) throw new Error("Web contest-gap packet hoặc standing approval không khớp contract.");
}

assertWebContestGapContract();

export const WEB_SYSTEMS_CONTEST_GAP_VERSION = "web-systems-contest-gap-v1-10-2026-09-13";

export const WEB_SYSTEMS_CONTEST_GAP_CARDS: Card[] = packet.cards.map(({
  track: _track,
  collection_id: _collectionId,
  evidence_refs: _evidenceRefs,
  ...card
}) => ({
  ...card,
  status: "published",
  reviewer: "hiep-standing-policy",
}));

export const WEB_SYSTEMS_CONTEST_GAP_CARD_IDS = new Set(
  WEB_SYSTEMS_CONTEST_GAP_CARDS.map((card) => card.id),
);

export const WEB_SYSTEMS_CONTEST_GAP_COLLECTIONS: CardCollection[] = packet.collections.map((collection) => ({
  id: collection.id,
  title: collection.title,
  description: collection.description,
  rootNodeId: collection.node_id,
  status: "published",
  cardIds: [...collection.card_ids],
}));

export const WEB_SYSTEMS_CONTEST_GAP_COLLECTION_IDS = new Set(
  WEB_SYSTEMS_CONTEST_GAP_COLLECTIONS.map((collection) => collection.id),
);
