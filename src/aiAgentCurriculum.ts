import approvalManifest from "../content/reviews/ai-agent-core-v1-standing-approval-2026-09-13.json";
import curriculumPacket from "../content/drafts/ai-agent-core-v1-2026-09-13.json";
import graphBoundaryRevision from "../content/revisions/ai-agent-graph-boundary-v1-2026-09-13.json";
import curriculumGraph from "../content/reviews/ai-agent-curriculum-graph-v1-2026-09-11.json";
import { hasGlossaryTerm } from "./glossary";
import type { Card, CardType, ConceptEdge, ConceptNode, NodeKind } from "./types";
import type { CardCollection } from "./featureTypes";

interface AiPacketCard extends Card {
  track: "ai-agent-core";
  collection_id: string;
  claim_evidence_refs?: string[];
}

interface AiPacketCollection {
  id: string;
  track: "ai-agent-core";
  node_id: string;
  title: string;
  description: string;
  card_ids: string[];
  status: "review";
}

interface AiPacket {
  schema_version: number;
  packet_id: string;
  curriculum_id: string;
  status: "review";
  publication_boundary: Record<string, boolean>;
  cards: AiPacketCard[];
  collections: AiPacketCollection[];
}

interface AiApproval {
  schema_version: number;
  decided_by: string;
  decision: string;
  curriculum_id: string;
  approved_scope: { expected_count: number };
  card_ids: string[];
  collection_ids: string[];
}

type ReviewGraphPlacement = "trunk" | "branch" | "application";

interface ReviewGraphNode {
  id: string;
  title: string;
  placement: ReviewGraphPlacement;
  status: "review";
  published: boolean;
  runtime_inclusion: string;
  purpose: string;
  predict_or_do: string[];
  primary_prerequisite_node_ids: string[];
  secondary_relations: Array<{ node_id: string; relation: string; reason: string }>;
  why_primary_prerequisite: string;
  collection_id: string;
  source_refs: string[];
}

interface ReviewGraphEdge {
  from: string;
  to: string;
  type: "prerequisite" | "part_of" | "applies_to" | "secondary_relation";
  is_learning_dependency?: boolean;
}

interface ReviewGraph {
  schema_version: number;
  status: "review";
  nodes: ReviewGraphNode[];
  edges: ReviewGraphEdge[];
}

interface BoundaryRevision {
  schema_version: number;
  status: string;
  base_graph_sha256: string;
  node_policy: { source_node_ids: string[] };
  edge_policy: {
    removed_from_runtime: Array<{ from: string; to: string; type: string }>;
  };
  runtime_attachment: {
    domain_id: string;
    visual_anchor_node_id: string;
    visual_anchor_edge_type: ConceptEdge["type"];
    domain_member_root: string;
    domain_membership_edge_type: ConceptEdge["type"];
  };
}

const packet = curriculumPacket as AiPacket;
const approval = approvalManifest as AiApproval;
const reviewGraph = curriculumGraph as unknown as ReviewGraph;
const boundary = graphBoundaryRevision as BoundaryRevision;
const cardTypes: readonly CardType[] = ["core_recall", "mechanism", "contrast", "boundary", "application", "production"];

function sameOrderedIds(actual: readonly string[], expected: readonly string[]): boolean {
  return actual.length === expected.length && actual.every((id, index) => id === expected[index]);
}

function edgeKey(edge: Pick<ConceptEdge, "from" | "to" | "type">): string {
  return `${edge.from}\u0000${edge.to}\u0000${edge.type}`;
}

function assertAiAgentContract(): void {
  const cardIds = packet.cards.map((card) => card.id);
  const collectionIds = packet.collections.map((collection) => collection.id);
  const collectionCardIds = packet.collections.flatMap((collection) => collection.card_ids);
  const graphNodeIds = reviewGraph.nodes.map((node) => node.id);
  const expectedNodeIds = new Set(boundary.node_policy.source_node_ids);
  const cardNodeIds = new Set(packet.cards.map((card) => card.node_id));
  const boundaryFlags = [
    "runtime_cards_changed",
    "true_lexemes_published",
    "lexeme_queue_changed",
    "resource_adoptions_changed",
    "runtime_dependencies_added",
    "learner_data_touched",
    "ui_changed",
    "cloud_or_deploy_changed",
    "raw_source_packets_mutated",
    "approval_manifests_mutated",
  ];
  const removed = boundary.edge_policy.removed_from_runtime;

  if (
    packet.schema_version !== 1
    || packet.packet_id !== "ai-agent-core-v1-2026-09-13"
    || packet.curriculum_id !== "ai-agent-core-v1"
    || packet.status !== "review"
    || cardIds.length !== 48
    || new Set(cardIds).size !== cardIds.length
    || collectionIds.length !== 6
    || new Set(collectionIds).size !== collectionIds.length
    || new Set(collectionCardIds).size !== cardIds.length
    || !sameOrderedIds(cardIds, approval.card_ids)
    || !sameOrderedIds(collectionIds, approval.collection_ids)
    || approval.schema_version !== 1
    || approval.curriculum_id !== packet.curriculum_id
    || approval.decision !== "approved_for_published_study_by_hiep_non_lexeme_standing_policy"
    || approval.decided_by !== "hiep"
    || approval.approved_scope.expected_count !== 48
    || new Set(graphNodeIds).size !== graphNodeIds.length
    || graphNodeIds.length !== expectedNodeIds.size
    || graphNodeIds.some((id) => !expectedNodeIds.has(id))
    || cardNodeIds.size !== expectedNodeIds.size
    || [...cardNodeIds].some((id) => !expectedNodeIds.has(id))
    || packet.collections.some((collection) => collection.track !== "ai-agent-core" || collection.status !== "review")
    || packet.cards.some((card) =>
      card.track !== "ai-agent-core"
      || card.status !== "review"
      || card.reviewer !== null
      || !cardTypes.includes(card.card_type)
      || !card.prompt.trim()
      || !card.model_answer.trim()
      || !card.explanation.trim()
      || !card.misconception.trim()
      || !card.transfer_prompt.trim()
      || !card.transfer_answer?.trim()
      || card.prompt.split("?").length - 1 !== 1
      || card.transfer_prompt.split("?").length - 1 !== 1
      || card.model_answer.split(/\s+/).filter(Boolean).length > 40
      || !card.source_refs.length
      || !card.glossary_refs?.length
      || card.glossary_refs.some((id) => !hasGlossaryTerm(id))
      || card.prerequisite_node_ids.includes(card.node_id)
    )
    || boundary.schema_version !== 1
    || boundary.status !== "approved_for_runtime_graph_boundary"
    || boundary.node_policy.source_node_ids.length !== 12
    || boundary.runtime_attachment.domain_id !== "twogether-domain-ai-agent"
    || boundary.runtime_attachment.visual_anchor_node_id !== "twogether-common-transformation"
    || boundary.runtime_attachment.visual_anchor_edge_type !== "part_of"
    || boundary.runtime_attachment.domain_member_root !== "ai-language-vs-program"
    || boundary.runtime_attachment.domain_membership_edge_type !== "part_of"
    || removed.length !== 1
    || removed[0].from !== "twogether-common-system"
    || removed[0].to !== "ai-language-vs-program"
    || removed[0].type !== "prerequisite"
    || packet.publication_boundary.runtime_cards_changed !== true
    || boundaryFlags.slice(1).some((key) => packet.publication_boundary[key] !== false)
  ) throw new Error("AI-agent Core packet hoặc graph boundary không khớp approval contract.");
}

assertAiAgentContract();

export const AI_AGENT_CORE_CONTENT_VERSION = "ai-agent-core-v1-48-2026-09-13";

export const AI_AGENT_CORE_CARDS: Card[] = packet.cards.map(({
  track: _track,
  collection_id: _collectionId,
  claim_evidence_refs: _claimEvidenceRefs,
  ...card
}) => ({
  ...card,
  status: "published",
  reviewer: "hiep-standing-policy",
}));

export const AI_AGENT_CORE_CARD_IDS = new Set(AI_AGENT_CORE_CARDS.map((card) => card.id));

function runtimeNodeKind(placement: ReviewGraphPlacement): NodeKind {
  return placement === "application" ? "leaf" : placement;
}

export const AI_AGENT_CORE_NODES: ConceptNode[] = reviewGraph.nodes.map((node) => ({
  id: node.id,
  kind: runtimeNodeKind(node.placement),
  title: node.title,
  purpose: node.purpose,
  status: "published",
  source_refs: [...node.source_refs],
  maintainer: "hiep",
}));

/**
 * The old review graph's common-root prerequisite is deliberately not promoted.
 * Internal secondary relations are retained as non-learning applies_to edges so
 * the runtime keeps useful cross-links without fabricating a prerequisite.
 */
export const AI_AGENT_CORE_EDGES: ConceptEdge[] = reviewGraph.edges
  .filter((edge) => {
    if (edge.type === "prerequisite" && edge.from === "twogether-common-system" && edge.to === "ai-language-vs-program") return false;
    return AI_AGENT_CORE_NODES.some((node) => node.id === edge.from) && AI_AGENT_CORE_NODES.some((node) => node.id === edge.to);
  })
  .map((edge) => ({
    from: edge.from,
    to: edge.to,
    type: edge.type === "secondary_relation" ? "applies_to" : edge.type,
  }))
  .filter((edge, index, edges) => edges.findIndex((candidate) => edgeKey(candidate) === edgeKey(edge)) === index);

export const AI_AGENT_CORE_COLLECTIONS: CardCollection[] = packet.collections.map((collection) => ({
  id: collection.id,
  title: collection.title,
  description: collection.description,
  rootNodeId: collection.node_id,
  status: "published",
  cardIds: [...collection.card_ids],
}));
