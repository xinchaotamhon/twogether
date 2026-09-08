import approvalManifest from "../content/reviews/web-systems-generative-core-v1-standing-approval-2026-09-08.json";
import curriculumPacket from "../content/drafts/web-systems-generative-core-v1.json";
import type { CardCollection } from "./featureTypes";
import type { Card, ConceptEdge, ConceptNode } from "./types";

interface WebSystemsCard extends Card {
  track: "web-systems";
  deck: string;
}

interface WebSystemsCollection {
  id: string;
  track: "web-systems";
  node_id: string;
  title: string;
  description: string;
  card_ids: string[];
  status: "review";
}

interface WebSystemsPacket {
  schema_version: number;
  curriculum_id: string;
  status: "review";
  cards: WebSystemsCard[];
  nodes: ConceptNode[];
  edges: ConceptEdge[];
  collections: WebSystemsCollection[];
}

interface WebSystemsApproval {
  schema_version: number;
  decided_by: string;
  decision: string;
  curriculum_id: string;
  approved_scope: { expected_count: number };
  card_ids: string[];
  collection_ids: string[];
}

const packet = curriculumPacket as WebSystemsPacket;
const approval = approvalManifest as WebSystemsApproval;
const packetCardIds = packet.cards.map((card) => card.id);
const packetCollectionIds = packet.collections.map((collection) => collection.id);
const approvedCardIds = new Set(approval.card_ids);
const approvedCollectionIds = new Set(approval.collection_ids);
const collectionCardIds = packet.collections.flatMap((collection) => collection.card_ids);

function exactSet(actual: readonly string[], expected: ReadonlySet<string>): boolean {
  return actual.length === expected.size && actual.every((id) => expected.has(id));
}

function assertWebSystemsApproval(): void {
  if (
    packet.schema_version !== 1
    || packet.curriculum_id !== "web-systems-generative-core-v1"
    || packet.status !== "review"
    || approval.schema_version !== 1
    || approval.curriculum_id !== packet.curriculum_id
    || approval.decision !== "approved_for_published_study_by_owner_request_and_non_lexeme_standing_policy"
    || approval.decided_by !== "hiep"
    || approval.approved_scope.expected_count !== 100
    || packetCardIds.length !== 100
    || new Set(packetCardIds).size !== 100
    || packet.collections.length !== 9
    || new Set(packetCollectionIds).size !== 9
    || !exactSet(packetCardIds, approvedCardIds)
    || !exactSet(packetCollectionIds, approvedCollectionIds)
    || !exactSet(collectionCardIds, new Set(packetCardIds))
    || packet.cards.some((card) =>
      card.status !== "review"
      || !card.transfer_prompt.trim()
      || !card.transfer_answer?.trim()
      || !card.source_refs.length
    )
  ) throw new Error("Web Systems Core v1 approval manifest không khớp packet nguồn.");
}

assertWebSystemsApproval();

export const WEB_SYSTEMS_CONTENT_VERSION = "web-systems-generative-core-v1-100-2026-09-08";

export const WEB_SYSTEMS_CARDS: Card[] = packet.cards.map(({
  track: _track,
  deck: _deck,
  ...card
}) => ({
  ...card,
  status: "published",
  reviewer: "hiep-standing-policy",
}));

export const WEB_SYSTEMS_NODES: ConceptNode[] = packet.nodes.map((node) => ({
  ...node,
  status: "published",
}));

export const WEB_SYSTEMS_EDGES: ConceptEdge[] = packet.edges.map((edge) => ({ ...edge }));

export const WEB_SYSTEMS_COLLECTIONS: CardCollection[] = packet.collections.map((collection) => ({
  id: collection.id,
  title: collection.title,
  description: collection.description,
  rootNodeId: collection.node_id,
  status: "published",
  cardIds: [...collection.card_ids],
}));
