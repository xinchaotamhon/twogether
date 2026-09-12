import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { describe, expect, it } from "vitest";
import { renderToStaticMarkup } from "react-dom/server";
import { TaskBoard } from "./TaskBoard.jsx";
import { appendTask, filterTasks, responseIsCurrent } from "./state.mjs";

const root = path.dirname(fileURLToPath(import.meta.url));
const source = fs.readFileSync(path.join(root, "TaskBoard.jsx"), "utf8");

describe("React state-to-UI lab", () => {
  it("derives filtering and preserves entity identity", () => {
    expect(filterTasks([{ id: "a", title: "Read" }, { id: "b", title: "Write" }], "write")).toEqual([{ id: "b", title: "Write" }]);
    expect(source).toContain("key={item.id}");
    expect(source).not.toContain("const [filteredItems");
  });

  it("exposes controlled inputs and finite UI states", () => {
    const markup = renderToStaticMarkup(<TaskBoard loadTasks={() => Promise.resolve([])} saveTask={() => Promise.resolve({ id: "new", title: "New" })} />);
    expect(markup).toContain('data-testid="task-query"');
    expect(markup).toContain('data-testid="task-title"');
    for (const state of ["loading", "saving", "error"]) assert.match(source, new RegExp(`status === "${state}"`));
    expect(source).toContain('setStatus("ready")');
    expect(source).toContain("onChange={(event) => setTitle(event.target.value)}");
  });

  it("uses a functional state model for snapshot-dependent updates", () => {
    expect(appendTask([{ id: "a", title: "A" }], { id: "b", title: "B" })).toEqual([{ id: "a", title: "A" }, { id: "b", title: "B" }]);
    expect(source).toContain("setItems((current) => [...current, created])");
  });

  it("rejects stale responses by request identity", () => {
    expect(responseIsCurrent(1, 2)).toBe(false);
    expect(responseIsCurrent(2, 2)).toBe(true);
    expect(source).toContain("requestId !== requestSerial.current");
  });

  it("keeps the exercise local and network-independent", () => {
    expect(source).not.toContain("fetch(");
    expect(source).toContain("loadTasks(query)");
    expect(source).toContain("saveTask({ title: cleanTitle })");
  });
});
