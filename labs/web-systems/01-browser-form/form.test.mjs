import assert from "node:assert/strict";
import test from "node:test";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.dirname(fileURLToPath(import.meta.url));
const read = (name) => fs.readFileSync(path.join(root, name), "utf8");

test("structure has one semantic form and associated controls", () => {
  const html = read("index.html");
  assert.equal((html.match(/<form\b/g) ?? []).length, 1);
  assert.match(html, /<main>/);
  assert.match(html, /<label[^>]+for="task-title"/);
  assert.match(html, /<input[^>]+id="task-title"[^>]+required/);
  assert.match(html, /<button[^>]+type="submit"/);
  assert.doesNotMatch(html, /<form[^>]*>[\s\S]*<form\b/);
});

test("event code keeps DOM-to-state flow and avoids trusted innerHTML", () => {
  const app = read("app.mjs");
  assert.match(app, /addEventListener\("submit"/);
  assert.match(app, /reportValidity\(\)/);
  assert.match(app, /replaceChildren/);
  assert.match(app, /textContent/);
  assert.doesNotMatch(app, /innerHTML/);
});

test("styles make focus and small-screen behavior reviewable", () => {
  const css = read("styles.css");
  assert.match(css, /focus-visible/);
  assert.match(css, /prefers-reduced-motion/);
  assert.match(css, /@media/);
});
