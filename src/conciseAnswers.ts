import revisionJson from "../content/revisions/concise-model-answers-v1.json";

interface ConciseAnswerRevision {
  schema_version: number;
  revision_id: string;
  status: string;
  decided_by: string;
  overrides: Array<{ card_id: string; model_answer: string }>;
}

const revision = revisionJson as ConciseAnswerRevision;
const ids = revision.overrides.map((record) => record.card_id);

if (
  revision.schema_version !== 1 ||
  revision.status !== "owner_directed_runtime_revision" ||
  revision.decided_by !== "hiep" ||
  ids.length !== new Set(ids).size ||
  revision.overrides.some((record) => !record.card_id || !record.model_answer.trim())
) {
  throw new Error("Gói rút gọn đáp án không hợp lệ.");
}

export const CONCISE_MODEL_ANSWER_OVERRIDES = new Map(
  revision.overrides.map((record) => [record.card_id, record.model_answer]),
);

export const CONCISE_MODEL_ANSWER_REVISION_ID = revision.revision_id;
