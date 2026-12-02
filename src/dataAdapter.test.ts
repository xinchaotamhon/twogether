import { describe, expect, it } from "vitest";
import { AuthorizationError, LOCAL_DATA_STORAGE_KEY, createLocalDataAdapter, createMemoryStorage, hashCardState } from "./dataAdapter";
import { createInitialFsrsCard } from "./scheduler";

describe("local development data adapter", () => {
  it("keeps learner state isolated and rejects cross-account access", () => {
    const adapter = createLocalDataAdapter(createMemoryStorage());

    expect(() => adapter.readLearner("hoang", "hiep")).toThrow(AuthorizationError);
    const hiep = adapter.readLearner("hiep", "hiep");
    const hoang = adapter.readLearner("hoang", "hoang");
    expect(hiep.reviewEvents).toHaveLength(0);
    expect(hoang.reviewEvents).toHaveLength(0);
    expect(adapter.listCards()).toHaveLength(368);
    expect(Object.keys(hiep.cardStates)).toHaveLength(368);
    const aiCards = adapter.listCards().filter((card) => card.id.startsWith("ai-core-"));
    expect(aiCards).toHaveLength(48);
    expect(aiCards.every((card) => hiep.cardStates[card.id]?.reviewCount === 0)).toBe(true);
    expect(hiep.reviewEvents.some((event) => event.cardId.startsWith("ai-core-"))).toBe(false);
  });

  it("makes a duplicate review write idempotent", () => {
    const adapter = createLocalDataAdapter(createMemoryStorage());
    const card = adapter.listCards()[0];
    const initial = adapter.readLearner("hiep", "hiep");
    const input = {
      sessionLearnerId: "hiep" as const,
      requestedLearnerId: "hiep" as const,
      cardId: card.id,
      rating: "Good" as const,
      attemptKind: "mental" as const,
      occurredAt: new Date("2026-08-18T10:00:00.000Z"),
      idempotencyKey: "fixed-key",
      oldStateHash: hashCardState(initial.cardStates[card.id]),
    };
    const first = adapter.recordReview(input);
    const second = adapter.recordReview(input);

    expect(first.event.id).toBe(second.event.id);
    expect(adapter.readLearner("hiep", "hiep").reviewEvents).toHaveLength(1);
  });

  it("migrates v1 state without deleting fixture history", () => {
    const storage = createMemoryStorage();
    const oldState = { learnerId: "hiep", cardId: "fixture-recall-01", fsrs: createInitialFsrsCard(), reviewCount: 3, lastRating: "Good", lastReviewedAt: "2026-08-25T08:00:00.000Z" };
    const oldEvent = { id: "old-event", idempotencyKey: "old-key", learnerId: "hiep", cardId: "fixture-recall-01", oldStateHash: "old", newStateHash: "new", rating: "Good", attemptKind: "mental", occurredAt: "2026-08-25T08:00:00.000Z", appVersion: "0.1.0-local" };
    storage.setItem(LOCAL_DATA_STORAGE_KEY, JSON.stringify({ version: 1, learners: {
      hiep: { learnerId: "hiep", cardStates: { "fixture-recall-01": oldState }, reviewEvents: [oldEvent], dailyGoalMinutes: 20 },
      hoang: { learnerId: "hoang", cardStates: {}, reviewEvents: [], dailyGoalMinutes: 15 },
    } }));

    const snapshot = createLocalDataAdapter(storage).readLearner("hiep", "hiep");
    expect(snapshot.cardStates["fixture-recall-01"].reviewCount).toBe(3);
    expect(snapshot.reviewEvents).toHaveLength(1);
    expect(snapshot.dailyGoalMinutes).toBe(20);
    expect(Object.keys(snapshot.cardStates)).toHaveLength(369);
  });

  it("initializes all seven approved Vocabulary Focus cards without inventing review events", () => {
    const adapter = createLocalDataAdapter(createMemoryStorage());
    const snapshot = adapter.readLearner("hiep", "hiep");
    const vocabularyIds = adapter.listCards()
      .filter((card) => card.id.startsWith("coursebook-a2-vocab-"))
      .map((card) => card.id);

    expect(vocabularyIds).toHaveLength(7);
    expect(vocabularyIds.every((id) => snapshot.cardStates[id]?.reviewCount === 0)).toBe(true);
    expect(snapshot.reviewEvents).toEqual([]);
  });

  it("initializes all 19 approved common spoken vocabulary cards without inventing review events", () => {
    const adapter = createLocalDataAdapter(createMemoryStorage());
    const snapshot = adapter.readLearner("hiep", "hiep");
    const spokenVocabIds = adapter.listCards()
      .filter((card) => card.id.startsWith("spoken-vocab-"))
      .map((card) => card.id);

    expect(spokenVocabIds).toHaveLength(19);
    expect(spokenVocabIds.every((id) => snapshot.cardStates[id]?.reviewCount === 0)).toBe(true);
    expect(snapshot.reviewEvents).toEqual([]);
  });
});
