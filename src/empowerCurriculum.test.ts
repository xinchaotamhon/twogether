import { describe, expect, it } from "vitest";
import {
  EMPOWER_ALL_CARDS,
  EMPOWER_KNOWLEDGE_CARDS,
  EMPOWER_VOCABULARY_CARDS,
} from "./empowerCurriculum";
import { glossaryTermsFor } from "./glossary";

describe("Empower A2 runtime curriculum", () => {
  it("resolves every declared glossary term for all 81 cards", () => {
    const cards = EMPOWER_ALL_CARDS;
    expect(cards).toHaveLength(81);
    for (const card of cards) {
      const refs = card.glossary_refs ?? [];
      expect(refs.length, card.id).toBeGreaterThan(0);
      expect(glossaryTermsFor(refs), card.id).toHaveLength(new Set(refs).size);
    }
  });

  it("publishes the exact seven Vocabulary Focus cards from Hiệp's approval", () => {
    expect(EMPOWER_VOCABULARY_CARDS).toHaveLength(7);
    expect(
      EMPOWER_VOCABULARY_CARDS.every(
        (card) => card.status === "published" && card.reviewer === "hiep",
      ),
    ).toBe(true);
  });

  it("answers the corrected school-to-library transfer situation", () => {
    const card = EMPOWER_KNOWLEDGE_CARDS.find(
      (candidate) => candidate.id === "coursebook-a2-course-05-01",
    );
    expect(card?.transfer_prompt).toContain("cổng trường đến thư viện");
    expect(card?.transfer_answer).toContain("library");
    expect(card?.transfer_answer).not.toContain("bank");
  });

  it("does not treat the owning node as its own prerequisite", () => {
    expect(
      EMPOWER_ALL_CARDS.every(
        (card) => !card.prerequisite_node_ids.includes(card.node_id),
      ),
    ).toBe(true);
  });
});
