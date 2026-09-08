import { describe, expect, it } from "vitest";
import {
  WEB_SYSTEMS_CARDS,
  WEB_SYSTEMS_COLLECTIONS,
  WEB_SYSTEMS_EDGES,
  WEB_SYSTEMS_NODES,
} from "./webSystemsCurriculum";

describe("Web Systems Generative Core v1", () => {
  it("derives exactly the owner-authorized, immediately studyable content", () => {
    expect(WEB_SYSTEMS_CARDS).toHaveLength(100);
    expect(WEB_SYSTEMS_NODES).toHaveLength(20);
    expect(WEB_SYSTEMS_EDGES).toHaveLength(25);
    expect(WEB_SYSTEMS_COLLECTIONS).toHaveLength(9);
    expect(WEB_SYSTEMS_CARDS.every((card) =>
      card.status === "published"
      && card.reviewer === "hiep-standing-policy"
      && Boolean(card.transfer_prompt.trim())
      && Boolean(card.transfer_answer?.trim())
      && card.source_refs.length > 0,
    )).toBe(true);
  });

  it("partitions every card into one collection without duplicates", () => {
    const cardIds = WEB_SYSTEMS_CARDS.map((card) => card.id);
    const collectionIds = WEB_SYSTEMS_COLLECTIONS.flatMap((collection) => collection.cardIds);
    expect(new Set(cardIds).size).toBe(100);
    expect(new Set(collectionIds).size).toBe(100);
    expect(new Set(collectionIds)).toEqual(new Set(cardIds));
  });
});
