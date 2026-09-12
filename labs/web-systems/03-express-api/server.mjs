import http from "node:http";

export class HttpError extends Error {
  constructor(status, code, message) {
    super(message);
    this.status = status;
    this.code = code;
  }
}

export function createApiState() {
  return {
    nextId: 2,
    writeCount: 0,
    tasks: [{ id: "task-1", ownerId: "alice", title: "Read the contract", done: false }],
  };
}

function sendJson(response, status, body) {
  response.writeHead(status, { "Content-Type": "application/json; charset=utf-8" });
  response.end(JSON.stringify(body));
}

async function readJson(request) {
  const chunks = [];
  let size = 0;
  for await (const chunk of request) {
    size += chunk.length;
    if (size > 10_000) throw new HttpError(413, "body_too_large", "Request body is too large.");
    chunks.push(chunk);
  }
  if (!chunks.length) return {};
  try {
    return JSON.parse(Buffer.concat(chunks).toString("utf8"));
  } catch {
    throw new HttpError(400, "invalid_json", "Request body must be valid JSON.");
  }
}

function validateTaskPatch(body, { create = false } = {}) {
  if (!body || typeof body !== "object" || Array.isArray(body)) throw new HttpError(400, "invalid_body", "Body must be an object.");
  const allowed = new Set(create ? ["title"] : ["title", "done"]);
  for (const key of Object.keys(body)) {
    if (!allowed.has(key) || key.startsWith("$")) throw new HttpError(400, "unknown_field", "Field is not allowed.");
  }
  if (create && (typeof body.title !== "string" || !body.title.trim() || body.title.length > 80)) {
    throw new HttpError(400, "invalid_title", "Title must be a non-empty string of at most 80 characters.");
  }
  if (!create && "title" in body && (typeof body.title !== "string" || !body.title.trim() || body.title.length > 80)) {
    throw new HttpError(400, "invalid_title", "Title must be a non-empty string of at most 80 characters.");
  }
  if ("done" in body && typeof body.done !== "boolean") throw new HttpError(400, "invalid_done", "Done must be boolean.");
}

function taskFor(state, id) {
  return state.tasks.find((task) => task.id === id);
}

async function handleRequest(request, response, state) {
  const trace = ["parser"];
  response.setHeader("Cache-Control", "no-store");
  try {
    const url = new URL(request.url ?? "/", "http://localhost");
    const origin = request.headers.origin;
    if (origin === "http://localhost:4173") {
      response.setHeader("Access-Control-Allow-Origin", origin);
      response.setHeader("Vary", "Origin");
    }
    if (request.method === "OPTIONS") {
      trace.push("cors");
      response.setHeader("Access-Control-Allow-Methods", "GET,POST,PATCH,DELETE,OPTIONS");
      response.setHeader("Access-Control-Allow-Headers", "content-type,x-test-user");
      response.setHeader("x-lab-trace", trace.join(">"));
      response.writeHead(204).end();
      return;
    }

    trace.push("identity");
    const userId = typeof request.headers["x-test-user"] === "string" ? request.headers["x-test-user"].trim() : "";
    if (!userId) {
      response.setHeader("x-lab-trace", trace.join(">"));
      sendJson(response, 401, { error: { code: "unauthenticated", message: "A test identity is required." } });
      return;
    }

    trace.push("route");
    if (url.pathname === "/__fault") await Promise.reject(new Error("synthetic rejected Promise"));

    if (url.pathname === "/tasks" && request.method === "GET") {
      response.setHeader("x-lab-trace", trace.join(">"));
      sendJson(response, 200, { tasks: state.tasks.filter((task) => task.ownerId === userId).map(({ ownerId, ...task }) => task) });
      return;
    }

    if (url.pathname === "/tasks" && request.method === "POST") {
      const body = await readJson(request);
      validateTaskPatch(body, { create: true });
      const task = { id: `task-${state.nextId++}`, ownerId: userId, title: body.title.trim(), done: false };
      state.tasks.push(task);
      state.writeCount += 1;
      response.setHeader("x-lab-trace", trace.join(">"));
      sendJson(response, 201, { task: { id: task.id, title: task.title, done: task.done } });
      return;
    }

    const taskMatch = url.pathname.match(/^\/tasks\/([^/]+)$/);
    if (taskMatch && ["PATCH", "DELETE"].includes(request.method)) {
      const task = taskFor(state, taskMatch[1]);
      if (!task) {
        response.setHeader("x-lab-trace", trace.join(">"));
        sendJson(response, 404, { error: { code: "not_found", message: "Task was not found." } });
        return;
      }
      if (task.ownerId !== userId) {
        response.setHeader("x-lab-trace", trace.join(">"));
        sendJson(response, 403, { error: { code: "forbidden", message: "The identity cannot change this task." } });
        return;
      }
      if (request.method === "PATCH") {
        const body = await readJson(request);
        validateTaskPatch(body);
        if ("title" in body) task.title = body.title.trim();
        if ("done" in body) task.done = body.done;
        state.writeCount += 1;
        response.setHeader("x-lab-trace", trace.join(">"));
        sendJson(response, 200, { task: { id: task.id, title: task.title, done: task.done } });
        return;
      }
      state.tasks = state.tasks.filter((candidate) => candidate.id !== task.id);
      state.writeCount += 1;
      response.setHeader("x-lab-trace", trace.join(">"));
      response.writeHead(204).end();
      return;
    }

    trace.push("404");
    response.setHeader("x-lab-trace", trace.join(">"));
    sendJson(response, 404, { error: { code: "not_found", message: "Route was not found." } });
  } catch (error) {
    trace.push("error");
    response.setHeader("x-lab-trace", trace.join(">"));
    const status = error instanceof HttpError ? error.status : 500;
    const code = error instanceof HttpError ? error.code : "internal_error";
    const message = error instanceof HttpError ? error.message : "The request could not be completed.";
    if (!response.headersSent) sendJson(response, status, { error: { code, message } });
  }
}

export function createApiServer(state = createApiState()) {
  const server = http.createServer((request, response) => { void handleRequest(request, response, state); });
  return { server, state };
}

export async function startApiServer() {
  const app = createApiServer();
  await new Promise((resolve) => app.server.listen(0, "127.0.0.1", resolve));
  const address = app.server.address();
  const port = typeof address === "object" && address ? address.port : 0;
  return { ...app, origin: `http://127.0.0.1:${port}` };
}
