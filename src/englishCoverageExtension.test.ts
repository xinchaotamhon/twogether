import { describe, expect, it } from "vitest";
import {
  ENGLISH_COVERAGE_EXTENSION_CARDS,
  ENGLISH_COVERAGE_EXTENSION_COLLECTIONS,
  ENGLISH_COVERAGE_EXTENSION_CARD_IDS,
} from "./englishCoverageExtension";

describe("English coverage extension", () => {
  it("publishes only the bounded source-linked mechanism packet", () => {
    expect(ENGLISH_COVERAGE_EXTENSION_CARDS).toHaveLength(16);
    expect(ENGLISH_COVERAGE_EXTENSION_COLLECTIONS).toHaveLength(4);
    expect(new Set(ENGLISH_COVERAGE_EXTENSION_CARDS.map((card) => card.id)).size).toBe(16);
    expect(new Set(ENGLISH_COVERAGE_EXTENSION_COLLECTIONS.flatMap((collection) => collection.cardIds))).toEqual(ENGLISH_COVERAGE_EXTENSION_CARD_IDS);
    expect(ENGLISH_COVERAGE_EXTENSION_CARDS.every((card) => card.status === "published" && card.reviewer === "hiep-standing-policy")).toBe(true);
    expect(ENGLISH_COVERAGE_EXTENSION_CARDS.every((card) => card.source_refs.length > 0 && card.glossary_refs?.length)).toBe(true);
  });

  it("keeps the new lexeme boundary closed", () => {
    expect(ENGLISH_COVERAGE_EXTENSION_CARDS.every((card) => card.id.startsWith("english-extension-") && !card.id.includes("vocabulary"))).toBe(true);
  });
});
