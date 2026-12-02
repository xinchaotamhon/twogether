import { describe, expect, it } from "vitest";
import {
  COMMON_SPOKEN_VOCABULARY_CARDS,
  COMMON_SPOKEN_VOCABULARY_COLLECTION,
} from "./commonSpokenVocabulary";

describe("commonSpokenVocabulary", () => {
  it("derives exactly 19 published cards approved by Hiệp", () => {
    expect(COMMON_SPOKEN_VOCABULARY_CARDS).toHaveLength(19);
    for (const card of COMMON_SPOKEN_VOCABULARY_CARDS) {
      expect(card.status).toBe("published");
      expect(card.reviewer).toBe("hiep");
      expect(card.prompt).toContain("?");
      expect(card.transfer_prompt).toContain("?");
      expect(card.model_answer.length).toBeGreaterThan(5);
      expect(card.transfer_answer?.length).toBeGreaterThan(5);
      expect(card.glossary_refs?.length).toBeGreaterThan(0);
    }
  });

  it("exports a valid collection for the English tree", () => {
    expect(COMMON_SPOKEN_VOCABULARY_COLLECTION.id).toBe("collection-english-spoken-vocabulary");
    expect(COMMON_SPOKEN_VOCABULARY_COLLECTION.cardIds).toHaveLength(19);
    expect(COMMON_SPOKEN_VOCABULARY_COLLECTION.status).toBe("published");
  });
});
