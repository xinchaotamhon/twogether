import { useEffect, useMemo, useRef, useState } from "react";
import { filterTasks } from "./state.mjs";

export function TaskBoard({ loadTasks, saveTask }) {
  const [items, setItems] = useState([]);
  const [query, setQuery] = useState("");
  const [title, setTitle] = useState("");
  const [status, setStatus] = useState("idle");
  const [error, setError] = useState("");
  const requestSerial = useRef(0);

  useEffect(() => {
    const requestId = ++requestSerial.current;
    let active = true;
    setStatus("loading");
    setError("");
    loadTasks(query).then((nextItems) => {
      if (!active || requestId !== requestSerial.current) return;
      setItems(nextItems);
      setStatus("ready");
    }).catch(() => {
      if (!active || requestId !== requestSerial.current) return;
      setStatus("error");
      setError("Could not load tasks.");
    });
    return () => { active = false; };
  }, [loadTasks, query]);

  const visibleItems = useMemo(() => filterTasks(items, query), [items, query]);

  async function handleSubmit(event) {
    event.preventDefault();
    const cleanTitle = title.trim();
    if (!cleanTitle) {
      setError("Enter a task title.");
      return;
    }
    setStatus("saving");
    setError("");
    try {
      const created = await saveTask({ title: cleanTitle });
      setItems((current) => [...current, created]);
      setTitle("");
      setStatus("ready");
    } catch {
      setStatus("error");
      setError("Could not save task.");
    }
  }

  const statusCopy = status === "loading" ? "Loading…" : status === "saving" ? "Saving…" : status === "error" ? error : visibleItems.length ? "Ready" : "No tasks";

  return (
    <main>
      <h1>React task lab</h1>
      <label htmlFor="task-query">Filter tasks</label>
      <input id="task-query" data-testid="task-query" value={query} onChange={(event) => setQuery(event.target.value)} />
      <form onSubmit={handleSubmit}>
        <label htmlFor="task-title">New task</label>
        <input id="task-title" data-testid="task-title" value={title} onChange={(event) => setTitle(event.target.value)} />
        <button type="submit">Save task</button>
      </form>
      <p data-testid="status" role="status">{statusCopy}</p>
      <ul>
        {visibleItems.map((item) => <li key={item.id}>{item.title}</li>)}
      </ul>
    </main>
  );
}
