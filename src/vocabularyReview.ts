import baseQueueJson from "../content/reviews/common-vocabulary-item-review-2026-09-11.json";
import speakingQueueJson from "../content/reviews/common-vocabulary-item-review-speaking-v1-2026-09-13.json";

export interface VocabularyReviewItem {
  id: string;
  headword_or_phrase: string;
  part_of_speech: string;
  ipa: { uk: string; us: string; confidence: string };
  meaning_vi: string;
  original_example: string;
  high_value_pattern: string;
  common_confusion?: string;
  proposed_node_id: string;
  proposed_relations: ReadonlyArray<{
    type: string;
    node_id: string;
    reason: string;
  }>;
  source_refs: string[];
  ipa_source: {
    provider: string;
    access_date: string;
    note?: string;
    url?: string;
    urls?: string[];
  };
  observed_need: string;
  status: "review";
  approved_by_hiep: null;
  published: false;
}

interface VocabularyReviewPacket {
  schema_version: number;
  status: "review";
  published: false;
  runtime_inclusion: "excluded_until_individual_owner_decision";
  items: VocabularyReviewItem[];
}

function readPacket(value: unknown, label: string): VocabularyReviewItem[] {
  const packet = value as Partial<VocabularyReviewPacket>;
  if (
    packet.schema_version !== 1 ||
    packet.status !== "review" ||
    packet.published !== false ||
    packet.runtime_inclusion !== "excluded_until_individual_owner_decision" ||
    !Array.isArray(packet.items)
  ) {
    throw new Error(`${label} không phải packet review lexeme hợp lệ.`);
  }
  return packet.items.map((item) => {
    if (
      !item.id ||
      !item.headword_or_phrase ||
      item.status !== "review" ||
      item.approved_by_hiep !== null ||
      item.published !== false
    ) {
      throw new Error(`${label} chứa lexeme không còn ở trạng thái review-only.`);
    }
    return item;
  });
}

export const VOCABULARY_REVIEW_ITEMS: ReadonlyArray<VocabularyReviewItem> = [
  ...readPacket(baseQueueJson, "common-vocabulary-item-review-2026-09-11"),
  ...readPacket(speakingQueueJson, "common-vocabulary-item-review-speaking-v1-2026-09-13"),
];

export const PENDING_VOCABULARY_REVIEW_ITEMS = VOCABULARY_REVIEW_ITEMS.filter(
  (item) => item.approved_by_hiep === null && item.published === false,
);

export const PENDING_VOCABULARY_REVIEW_COUNT = PENDING_VOCABULARY_REVIEW_ITEMS.length;
