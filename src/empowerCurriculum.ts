import packetJson from "../content/drafts/empower-a2-coursebook-final-review-v1.json";
import approvalJson from "../content/reviews/empower-a2-knowledge-owner-approval-2026-09-04.json";
import vocabularyApprovalJson from "../content/reviews/empower-a2-vocabulary-focus-owner-approval-2026-09-05.json";
import transferCorrectionsJson from "../content/revisions/empower-a2-transfer-corrections-v1.json";
import graphBoundaryRevisionJson from "../content/revisions/empower-a2-graph-boundary-v1.json";
import { glossaryIdForLabel } from "./glossary";
import { CONCISE_MODEL_ANSWER_OVERRIDES } from "./conciseAnswers";
import type { CardCollection } from "./featureTypes";
import type { Card, ConceptEdge, ConceptNode } from "./types";

interface CoursebookCard extends Card {
  deck: string;
  glossary_terms: string[];
  source_pdf_pages: number[];
  source_scope: string;
  prerequisite_card_ids: string[];
  provenance_note: string;
}

interface CoursebookPacket {
  schema_version: number;
  packet_id: string;
  status: "review";
  cards: CoursebookCard[];
}

interface ScopeApproval {
  schema_version: number;
  decided_by: string;
  decision: string;
  source_sha256: string;
  approved_scope: { rule: string; expected_count: number };
  retained_for_vocabulary_review: { id_prefix: string; expected_count: number };
}

interface ExactApproval {
  schema_version: number;
  decided_by: string;
  decision: string;
  source_sha256: string;
  card_ids: string[];
  expected_count: number;
}

const packet = packetJson as CoursebookPacket;
const approval = approvalJson as ScopeApproval;
const vocabularyApproval = vocabularyApprovalJson as ExactApproval;
const vocabularyPrefix = approval.retained_for_vocabulary_review.id_prefix;
const transferCorrections = new Map(
  transferCorrectionsJson.overrides.map((record) => [record.card_id, record.transfer_answer]),
);
const graphBoundaryCardIds = new Set(graphBoundaryRevisionJson.card_ids);
if (
  graphBoundaryRevisionJson.schema_version !== 1 ||
  graphBoundaryRevisionJson.operation !== "remove_owned_node_from_prerequisite_node_ids" ||
  graphBoundaryRevisionJson.card_ids.length !== 81 ||
  graphBoundaryCardIds.size !== 81 ||
  packet.cards.some((card) => !graphBoundaryCardIds.has(card.id))
) {
  throw new Error("Empower A2 graph boundary revision không khớp 81 card nguồn.");
}
const knowledgeSourceCards = packet.cards.filter((card) => !card.id.startsWith(vocabularyPrefix));
const vocabularySourceCards = packet.cards.filter((card) => card.id.startsWith(vocabularyPrefix));
const approvedVocabularyIds = new Set(vocabularyApproval.card_ids);

if (
  packet.schema_version !== 1 ||
  packet.status !== "review" ||
  approval.schema_version !== 1 ||
  approval.decided_by !== "hiep" ||
  approval.decision !== "approved_for_published_study_by_scope" ||
  approval.approved_scope.expected_count !== knowledgeSourceCards.length ||
  approval.retained_for_vocabulary_review.expected_count !== vocabularySourceCards.length ||
  knowledgeSourceCards.length !== 74 ||
  vocabularySourceCards.length !== 7 ||
  vocabularyApproval.schema_version !== 1 ||
  vocabularyApproval.decided_by !== "hiep" ||
  vocabularyApproval.decision !== "approved_for_published_study_by_exact_ids" ||
  vocabularyApproval.source_sha256 !== approval.source_sha256 ||
  vocabularyApproval.expected_count !== vocabularySourceCards.length ||
  vocabularyApproval.card_ids.length !== vocabularySourceCards.length ||
  approvedVocabularyIds.size !== vocabularySourceCards.length ||
  vocabularySourceCards.some((card) => !approvedVocabularyIds.has(card.id))
) {
  throw new Error("Các quyết định duyệt Empower A2 không khớp packet nguồn.");
}

function toRuntimeCard(source: CoursebookCard, status: Card["status"]): Card {
  const {
    deck: _deck,
    glossary_terms: glossaryTerms,
    source_pdf_pages: _pages,
    source_scope: _scope,
    prerequisite_card_ids: _prerequisiteCards,
    provenance_note: _note,
    ...card
  } = source;
  const glossaryRefs = glossaryTerms.map((label) => {
    const id = glossaryIdForLabel(label);
    if (!id) throw new Error(`Glossary Empower A2 thiếu ${label} cho ${source.id}.`);
    return id;
  });
  return {
    ...card,
    prerequisite_node_ids: graphBoundaryCardIds.has(source.id)
      ? source.prerequisite_node_ids.filter((nodeId) => nodeId !== source.node_id)
      : [...source.prerequisite_node_ids],
    ...(transferCorrections.has(source.id)
      ? { transfer_answer: transferCorrections.get(source.id) }
      : {}),
    ...(CONCISE_MODEL_ANSWER_OVERRIDES.has(source.id)
      ? { model_answer: CONCISE_MODEL_ANSWER_OVERRIDES.get(source.id)! }
      : {}),
    glossary_refs: [...new Set([...(card.glossary_refs ?? []), ...glossaryRefs])],
    status,
    reviewer: status === "published" ? "hiep" : null,
  };
}

export const EMPOWER_KNOWLEDGE_CARDS: Card[] = knowledgeSourceCards.map((card) =>
  toRuntimeCard(card, "published"),
);

export const EMPOWER_VOCABULARY_CARDS: Card[] = vocabularySourceCards.map((card) =>
  toRuntimeCard(card, "published"),
);

export const EMPOWER_ALL_CARDS: Card[] = [
  ...EMPOWER_KNOWLEDGE_CARDS,
  ...EMPOWER_VOCABULARY_CARDS,
];

export const EMPOWER_KNOWLEDGE_CARD_IDS = new Set(EMPOWER_KNOWLEDGE_CARDS.map((card) => card.id));
export const EMPOWER_VOCABULARY_CARD_IDS = new Set(EMPOWER_VOCABULARY_CARDS.map((card) => card.id));

const collectionTitles = new Map<string, string>([
  ["core-en-module-01", "Empower · Tạo nghĩa và câu"],
  ["core-en-module-02", "Empower · Kiến trúc động từ"],
  ["core-en-module-03", "Empower · Hỏi và phủ định"],
  ["core-en-module-04", "Empower · Thời gian và tình thái"],
  ["core-en-module-05", "Empower · Danh từ và quy chiếu"],
  ["core-en-module-06", "Empower · Mở rộng mệnh đề"],
  ["core-en-module-07", "Empower · Mạch thông tin"],
  ["core-en-module-08", "Empower · Âm thanh và nghe"],
  ["core-en-module-09", "Empower · Mạng từ vựng"],
  ["core-en-module-10", "Empower · Tích hợp và sử dụng"],
]);

export const EMPOWER_KNOWLEDGE_COLLECTIONS: CardCollection[] = [...collectionTitles].flatMap(
  ([nodeId, title]) => {
    const cardIds = EMPOWER_KNOWLEDGE_CARDS.filter((card) => card.node_id === nodeId).map(
      (card) => card.id,
    );
    return cardIds.length
      ? [
          {
            id: `collection-empower-${nodeId.replace("core-en-module-", "")}`,
            title,
            description: "Kiến thức từ Empower A2 được nối vào đúng nguyên lý English Core.",
            rootNodeId: nodeId,
            status: "published" as const,
            cardIds,
          },
        ]
      : [];
  },
);

export const EMPOWER_VOCABULARY_NODE: ConceptNode = {
  id: "core-en-vocabulary-focus",
  kind: "leaf",
  title: "Từ vựng trong ngữ cảnh",
  purpose: "Dùng mạng nghĩa, collocation và ngữ cảnh để biến từ thành công cụ tạo câu.",
  status: "published",
  source_refs: ["empower-a2-long-term-learning-review-v1"],
  maintainer: "hiep",
};

export const EMPOWER_VOCABULARY_EDGE: ConceptEdge = {
  from: "core-en-module-09",
  to: EMPOWER_VOCABULARY_NODE.id,
  type: "part_of",
};

export const EMPOWER_VOCABULARY_COLLECTION: CardCollection = {
  id: "collection-empower-vocabulary-focus",
  title: "Empower · Từ vựng trong ngữ cảnh",
  description: "Bảy thẻ đã duyệt về dạng từ, collocation, số, giá tiền và đơn vị đếm.",
  rootNodeId: EMPOWER_VOCABULARY_NODE.id,
  status: "published",
  cardIds: EMPOWER_VOCABULARY_CARDS.map((card) => card.id),
};

export const EMPOWER_CONTENT_VERSION = "empower-a2-all-81-owner-approved-2026-09-05";
