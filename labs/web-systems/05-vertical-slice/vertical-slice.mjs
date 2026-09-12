export const UI_STATUSES = ["loading", "empty", "ready", "saving", "error"];

export function uiStateFor({ status, items = [], error = "" }) {
  if (status === "loading" || status === "saving" || status === "error") return { status, error, visibleItems: items };
  return { status: items.length ? "ready" : "empty", error: "", visibleItems: items };
}

export function representationTrace() {
  return [
    "React form state: title string",
    "HTTP request JSON: {title}",
    "server object: {ownerId, title, done}",
    "synthetic database document: {_id, ownerId, title, done}",
    "HTTP response JSON: {id, title, done}",
    "React list key: id",
  ];
}

export function stableClientId(responseTask) {
  if (!responseTask || typeof responseTask.id !== "string" || !responseTask.id) throw new Error("A response must contain a stable string id.");
  return responseTask.id;
}
