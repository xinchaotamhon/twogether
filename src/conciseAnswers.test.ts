import { describe, expect, it } from "vitest";
import revision from "../content/revisions/concise-model-answers-v1.json";
import { APPROVED_ENGLISH_CARDS } from "./approvedCurriculum";
import { EMPOWER_ALL_CARDS } from "./empowerCurriculum";

describe("concise model-answer revision", () => {
  it("targets known cards once and is applied at runtime", () => {
    const runtimeCards = [...APPROVED_ENGLISH_CARDS, ...EMPOWER_ALL_CARDS];
    const runtimeById = new Map(runtimeCards.map((card) => [card.id, card]));
    const ids = revision.overrides.map((record) => record.card_id);

    expect(new Set(ids).size).toBe(ids.length);
    for (const override of revision.overrides) {
      expect(runtimeById.get(override.card_id)?.model_answer).toBe(
        override.model_answer,
      );
      // This is a guardrail for this reviewed revision, not a universal quota.
      expect(override.model_answer.trim().split(/\s+/).length).toBeLessThanOrEqual(55);
    }
  });

  it("keeps all 170 built-in English answers non-empty", () => {
    const cards = [...APPROVED_ENGLISH_CARDS, ...EMPOWER_ALL_CARDS];
    expect(cards).toHaveLength(170);
    expect(cards.every((card) => card.model_answer.trim().length > 0)).toBe(true);
  });
});
