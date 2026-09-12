import assert from "node:assert/strict";
import { beforeEach, describe, it } from "node:test";
import { MongoContractError, SyntheticMongoContractStore } from "./store.mjs";

const firstId = "64b000000000000000000001";
const secondId = "64b000000000000000000002";
let store;

beforeEach(() => {
  store = new SyntheticMongoContractStore([
    { _id: firstId, ownerId: "alice", title: "Read the contract", done: false },
    { _id: secondId, ownerId: "alice", title: "Trace the flow", done: true },
  ]);
  store.createUniqueIndex("owner_title_unique", ["ownerId", "title"]);
});

describe("Mongo native-driver safety contract", () => {
  it("rejects an invalid ObjectId before a driver query", () => {
    assert.throws(() => store.findById("not-an-object-id"), (error) => error instanceof MongoContractError && error.code === "invalid_object_id");
    assert.equal(store.queryCount, 0);
    assert.equal(store.findById(firstId)._id, firstId);
    assert.equal(store.queryCount, 1);
  });

  it("distinguishes allow-listed $set-style updates from replacement and upsert", () => {
    assert.equal(store.updateById(firstId, { done: true }, { ownerId: "alice" }).done, true);
    assert.throws(() => store.updateById(firstId, { $set: { done: false } }, { ownerId: "alice" }), /not allowed/);
    assert.throws(() => store.updateById(firstId, { done: false }, { ownerId: "alice", upsert: true }), /upsert decision/);
    assert.throws(() => store.replaceById(firstId, { _id: firstId, ownerId: "alice", title: "only partial" }), /complete allowed/);
    assert.equal(store.replaceById(firstId, { _id: firstId, ownerId: "alice", title: "Replaced", done: false }).title, "Replaced");
  });

  it("enforces the justified unique synthetic index", () => {
    const duplicateId = "64b000000000000000000003";
    assert.throws(() => store.insert({ _id: duplicateId, ownerId: "alice", title: "Read the contract", done: false }), (error) => error.code === "duplicate_key" && error.status === 409);
    assert.equal(store.insert({ _id: duplicateId, ownerId: "bob", title: "Read the contract", done: false }).ownerId, "bob");
  });

  it("rejects operator-shaped filters and updates", () => {
    assert.throws(() => store.findByFilter({ $where: "true" }), (error) => error.code === "unsafe_filter");
    assert.throws(() => store.updateById(firstId, { "$inc": { done: 1 } }), (error) => error.code === "unsafe_update");
    assert.deepEqual(store.findByFilter({ ownerId: "alice" }).map((task) => task._id), [firstId, secondId]);
  });

  it("makes the single-document atomic boundary observable", () => {
    const beforeWrites = store.writeCount;
    const toggled = store.toggleDone(firstId, "alice");
    assert.equal(toggled.done, true);
    assert.equal(store.findById(firstId).done, true);
    assert.equal(store.writeCount, beforeWrites + 1);
  });

  it("returns an explicit synthetic explain limitation", () => {
    const observation = store.explain({ ownerId: "alice", title: "Read the contract" });
    assert.equal(observation.mode, "in_memory_contract_only");
    assert.equal(observation.queryPlanner.winningPlan.stage, "IXSCAN");
    assert.match(observation.limitation, /not a MongoDB query planner result/);
  });
});
