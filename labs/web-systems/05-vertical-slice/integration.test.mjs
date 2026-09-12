import assert from "node:assert/strict";
import { afterEach, beforeEach, describe, it } from "node:test";
import { startApiServer } from "../03-express-api/server.mjs";
import { representationTrace, stableClientId, uiStateFor, UI_STATUSES } from "./vertical-slice.mjs";

let app;
beforeEach(async () => { app = await startApiServer(); });
afterEach(async () => { await new Promise((resolve) => app.server.close(resolve)); });

async function request(path, options = {}) {
  return fetch(`${app.origin}${path}`, { ...options, headers: { "content-type": "application/json", "x-test-user": "alice", ...(options.headers ?? {}) } });
}

describe("local vertical contract", () => {
  it("creates one synthetic task and preserves its stable id", async () => {
    const response = await request("/tasks", { method: "POST", body: JSON.stringify({ title: "Practice boundaries" }) });
    assert.equal(response.status, 201);
    const task = (await response.json()).task;
    assert.match(stableClientId(task), /^task-/);
    const listed = await request("/tasks");
    assert.equal((await listed.json()).tasks.some((candidate) => candidate.id === task.id), true);
  });

  it("updates and deletes through the same id boundary", async () => {
    const created = await request("/tasks", { method: "POST", body: JSON.stringify({ title: "Change me" }) });
    const id = (await created.json()).task.id;
    assert.equal((await request(`/tasks/${id}`, { method: "PATCH", body: JSON.stringify({ done: true }) })).status, 200);
    assert.equal((await request(`/tasks/${id}`, { method: "DELETE" })).status, 204);
  });

  it("does not write invalid input", async () => {
    const before = app.state.writeCount;
    assert.equal((await request("/tasks", { method: "POST", body: JSON.stringify({ title: "" }) })).status, 400);
    assert.equal(app.state.writeCount, before);
  });

  it("rejects another identity at the server boundary", async () => {
    const forbidden = await request("/tasks/task-1", { method: "DELETE", headers: { "x-test-user": "bob" } });
    assert.equal(forbidden.status, 403);
  });

  it("keeps a forced server failure bounded and redacted", async () => {
    const response = await request("/__fault");
    assert.equal(response.status, 500);
    assert.doesNotMatch(await response.text(), /stack|synthetic rejected/);
  });

  it("records UI states and every representation boundary", () => {
    assert.deepEqual(UI_STATUSES, ["loading", "empty", "ready", "saving", "error"]);
    assert.equal(uiStateFor({ status: "ready", items: [] }).status, "empty");
    assert.equal(uiStateFor({ status: "ready", items: [{ id: "task-1" }] }).status, "ready");
    assert.deepEqual(representationTrace().length, 6);
  });
});
