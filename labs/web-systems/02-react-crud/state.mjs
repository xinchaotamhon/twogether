export function filterTasks(items, query) {
  const normalized = query.trim().toLocaleLowerCase("en");
  return normalized ? items.filter((item) => item.title.toLocaleLowerCase("en").includes(normalized)) : items;
}

export function appendTask(items, task) {
  return [...items, task];
}

export function responseIsCurrent(requestId, currentRequestId) {
  return requestId === currentRequestId;
}
