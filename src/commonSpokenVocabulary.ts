import packetJson from "../content/drafts/common-spoken-vocabulary-v1-2026-09-15.json";
import approvalJson from "../content/reviews/common-spoken-vocabulary-v1-owner-approval-2026-09-15.json";
import type { Card, CardType } from "./types";
import type { CardCollection } from "./featureTypes";

interface SpokenVocabCard extends Card {
  author: string;
}

interface SpokenVocabPacket {
  schema_version: number;
  packet_id: string;
  curriculum_id: string;
  status: "review";
  collection: {
    id: string;
    title: string;
    description: string;
    node_id: string;
    card_ids: string[];
  };
  cards: SpokenVocabCard[];
}

interface SpokenVocabApproval {
  schema_version: number;
  decision_id: string;
  decided_at: string;
  decided_by: string;
  decision: string;
  curriculum_id: string;
  source_packet: string;
  source_sha256: string;
  approved_scope: { rule: string; expected_count: number };
  card_ids: string[];
  collection_ids: string[];
}

const packet = packetJson as SpokenVocabPacket;
const approval = approvalJson as SpokenVocabApproval;
const cardTypes: readonly CardType[] = ["core_recall", "mechanism", "contrast", "boundary", "application", "production"];

function assertVocabContract(): void {
  const cardIds = packet.cards.map((c) => c.id);
  if (
    packet.schema_version !== 1 ||
    packet.status !== "review" ||
    packet.cards.length !== 19 ||
    approval.schema_version !== 1 ||
    approval.decided_by !== "hiep" ||
    approval.decision !== "approved_for_published_study_by_exact_ids" ||
    approval.approved_scope.expected_count !== 19 ||
    cardIds.length !== 19 ||
    new Set(cardIds).size !== 19 ||
    approval.card_ids.length !== 19
  ) {
    throw new Error("Common spoken vocabulary packet hoặc approval không khớp hợp đồng.");
  }

  for (const card of packet.cards) {
    if (
      !card.id ||
      !card.prompt.trim() ||
      !card.model_answer.trim() ||
      !card.explanation.trim() ||
      !card.transfer_prompt.trim() ||
      !card.transfer_answer?.trim() ||
      !cardTypes.includes(card.card_type) ||
      !card.glossary_refs?.length ||
      !card.source_refs?.length
    ) {
      throw new Error(`Card ${card.id} không hợp lệ hoặc thiếu trường bắt buộc.`);
    }
  }
}

assertVocabContract();

export const COMMON_SPOKEN_VOCABULARY_VERSION = "common-spoken-vocabulary-v1-19-2026-09-15";

export const COMMON_SPOKEN_VOCABULARY_CARDS: Card[] = packet.cards.map((card) => ({
  ...card,
  status: "published",
  reviewer: "hiep",
}));

export const COMMON_SPOKEN_VOCABULARY_CARD_IDS = new Set(
  COMMON_SPOKEN_VOCABULARY_CARDS.map((card) => card.id),
);

export const COMMON_SPOKEN_VOCABULARY_COLLECTION: CardCollection = {
  id: packet.collection.id,
  title: packet.collection.title,
  description: packet.collection.description,
  rootNodeId: packet.collection.node_id,
  status: "published",
  cardIds: [...packet.collection.card_ids],
};
