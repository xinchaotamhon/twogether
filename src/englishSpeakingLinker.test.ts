import { describe, expect, it } from "vitest";
import {
  ENGLISH_SPEAKING_LINKER_CARDS,
  ENGLISH_SPEAKING_LINKER_CARD_IDS,
  ENGLISH_SPEAKING_LINKER_COLLECTIONS,
} from "./englishSpeakingLinker";

describe("English speaking/linker mechanism branch", () => {
  it("publishes exactly the approved five stable mechanism cards", () => {
    expect(ENGLISH_SPEAKING_LINKER_CARDS).toHaveLength(5);
    expect(new Set(ENGLISH_SPEAKING_LINKER_CARDS.map((card) => card.id))).toEqual(ENGLISH_SPEAKING_LINKER_CARD_IDS);
    expect(ENGLISH_SPEAKING_LINKER_CARDS.every((card) => card.status === "published" && card.reviewer === "hiep-standing-policy")).toBe(true);
    expect(ENGLISH_SPEAKING_LINKER_CARDS.every((card) => card.source_refs.length > 0 && card.glossary_refs?.length)).toBe(true);
  });

  it("keeps the two approved collections as an exact card partition", () => {
    expect(ENGLISH_SPEAKING_LINKER_COLLECTIONS).toHaveLength(2);
    expect(ENGLISH_SPEAKING_LINKER_COLLECTIONS.flatMap((collection) => collection.cardIds)).toEqual([
      "english-speaking-clause-boundary-01",
      "english-speaking-parallel-01",
      "english-speaking-linker-reason-result-01",
      "english-speaking-linker-stance-relation-01",
      "english-speaking-linker-reference-back-01",
    ]);
    expect(ENGLISH_SPEAKING_LINKER_CARDS.every((card) => !card.id.includes("vocabulary") && !card.id.includes("lexeme"))).toBe(true);
  });
});
