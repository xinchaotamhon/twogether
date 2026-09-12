import assert from "node:assert/strict";
import { afterEach, beforeEach, describe, it } from "node:test";
import { startApiServer } from "./server.mjs";

let app;
beforeEach(async () => { app = await startApiServer(); });
afterEach(async () => { await new Promise((resolve) => app.server.close(resolve)); });

async function request(path, options = {}) {
  return fetch(`${app.origin}${path}`, { ...options, headers: { "content-type": "application/json", "x-test-user": "alice", ...(options.headers ?? {}) } });
}

describe("Express 5-style API boundary", () => {
  it("serves the documented CRUD contract", async () => {
    const listed = await request("/tasks");
    assert.equal(listed.status, 200);
    assert.deepEqual((await listed.json()).tasks[0], { id: "task-1", title: "Read the contract", done: false });
    const created = await request("/tasks", { method: "POST", body: JSON.stringify({ title: "Trace the flow" }) });
    assert.equal(created.status, 201);
    const task = (await created.json()).task;
    const updated = await request(`/tasks/${task.id}`, { method: "PATCH", body: JSON.stringify({ done: true }) });
    assert.equal(updated.status, 200);
    assert.equal((await updated.json()).task.done, true);
    const removed = await request(`/tasks/${task.id}`, { method: "DELETE" });
    assert.equal(removed.status, 204);
  });

  it("rejects malformed input before a write", async () => {
    const before = app.state.writeCount;
    assert.equal((await request("/tasks", { method: "POST", body: "{" })).status, 400);
    assert.equal((await request("/tasks", { method: "POST", body: JSON.stringify({ title: "" }) })).status, 400);
    assert.equal((await request("/tasks", { method: "POST", body: JSON.stringify({ title: "ok", ownerId: "mallory" }) })).status, 400);
    assert.equal(app.state.writeCount, before);
  });

  it("separates missing identity from wrong-owner authorization", async () => {
    const unauthenticated = await fetch(`${app.origin}/tasks`);
    assert.equal(unauthenticated.status, 401);
    const forbidden = await request("/tasks/task-1", { method: "PATCH", headers: { "x-test-user": "bob" }, body: JSON.stringify({ done: true }) });
    assert.equal(forbidden.status, 403);
    assert.equal((await forbidden.json()).error.code, "forbidden");
  });

  it("forwards a rejected async route to a safe error response", async () => {
    const response = await request("/__fault");
    assert.equal(response.status, 500);
    const body = await response.json();
    assert.deepEqual(body.error, { code: "internal_error", message: "The request could not be completed." });
    assert.doesNotMatch(JSON.stringify(body), /synthetic rejected|stack|Error/);
  });

  it("keeps parser, identity, route, 404 and error order observable", async () => {
    const notFound = await request("/missing");
    assert.equal(notFound.headers.get("x-lab-trace"), "parser>identity>route>404");
    const fault = await request("/__fault");
    assert.equal(fault.headers.get("x-lab-trace"), "parser>identity>route>error");
  });

  it("treats CORS as a browser policy rather than identity", async () => {
    const allowed = await request("/tasks", { method: "OPTIONS", headers: { origin: "http://localhost:4173", "x-test-user": "" } });
    assert.equal(allowed.status, 204);
    assert.equal(allowed.headers.get("access-control-allow-origin"), "http://localhost:4173");
    const untrusted = await request("/tasks", { method: "OPTIONS", headers: { origin: "https://evil.example", "x-test-user": "" } });
    assert.equal(untrusted.headers.get("access-control-allow-origin"), null);
  });
});
