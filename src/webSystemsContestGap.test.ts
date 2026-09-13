import { describe, expect, it } from "vitest";
import {
  WEB_SYSTEMS_CONTEST_GAP_CARDS,
  WEB_SYSTEMS_CONTEST_GAP_COLLECTIONS,
} from "./webSystemsContestGap";

describe("Web Systems contest-gap additive packet", () => {
  it("publishes exactly the bounded source-linked mechanisms", () => {
    expect(WEB_SYSTEMS_CONTEST_GAP_CARDS).toHaveLength(10);
    expect(WEB_SYSTEMS_CONTEST_GAP_COLLECTIONS).toHaveLength(4);
    expect(WEB_SYSTEMS_CONTEST_GAP_CARDS.every((card) =>
      card.status === "published"
      && card.reviewer === "hiep-standing-policy"
      && card.source_refs.length > 0
      && Boolean(card.glossary_refs?.length)
      && Boolean(card.transfer_prompt.trim())
      && Boolean(card.transfer_answer?.trim()),
    )).toBe(true);
  });

  it("partitions the ten stable cards without creating a parallel graph", () => {
    const cardIds = WEB_SYSTEMS_CONTEST_GAP_CARDS.map((card) => card.id);
    const collectionCardIds = WEB_SYSTEMS_CONTEST_GAP_COLLECTIONS.flatMap((collection) => collection.cardIds);
    expect(new Set(cardIds).size).toBe(10);
    expect(new Set(collectionCardIds).size).toBe(10);
    expect(new Set(collectionCardIds)).toEqual(new Set(cardIds));
    expect(WEB_SYSTEMS_CONTEST_GAP_COLLECTIONS.every((collection) =>
      collection.rootNodeId !== null
      && ["web-platform-contracts", "web-express", "web-mongodb", "web-integration-debug"].includes(collection.rootNodeId),
    )).toBe(true);
  });
});
