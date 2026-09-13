import { describe, expect, it } from "vitest";
import {
  PENDING_VOCABULARY_REVIEW_COUNT,
  PENDING_VOCABULARY_REVIEW_ITEMS,
} from "./vocabularyReview";

describe("vocabulary review queue", () => {
  it("composes the two additive packets without publishing lexemes", () => {
    expect(PENDING_VOCABULARY_REVIEW_COUNT).toBe(19);
    expect(PENDING_VOCABULARY_REVIEW_ITEMS).toHaveLength(19);
    expect(new Set(PENDING_VOCABULARY_REVIEW_ITEMS.map((item) => item.id)).size).toBe(19);
    expect(PENDING_VOCABULARY_REVIEW_ITEMS.every((item) => (
      item.status === "review" && item.approved_by_hiep === null && item.published === false
    ))).toBe(true);
    expect(PENDING_VOCABULARY_REVIEW_ITEMS.map((item) => item.headword_or_phrase)).toEqual(expect.arrayContaining([
      "furthermore",
      "opportunity",
      "earn a living",
      "spend time with",
      "see yourself as",
    ]));
  });
});
