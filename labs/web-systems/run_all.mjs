import assert from "node:assert/strict";
import crypto from "node:crypto";
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const labRoot = path.join(root, "labs", "web-systems");
const manifest = JSON.parse(fs.readFileSync(path.join(labRoot, "implementation-manifest.json"), "utf8"));
const planPath = path.join(root, manifest.plan_ref);
const planSha = crypto.createHash("sha256").update(fs.readFileSync(planPath)).digest("hex");
const expectedIds = [
  "web-lab-01-browser-form",
  "web-lab-02-react-crud",
  "web-lab-03-express-api",
  "web-lab-04-mongodb-driver",
  "web-lab-05-vertical-slice",
  "web-lab-06-generated-diff-review",
];
assert.equal(manifest.schema_version, 1);
assert.equal(manifest.status, "local_contracts_recorded");
assert.equal(planSha, manifest.plan_sha256);
assert.deepEqual(manifest.labs.map((lab) => lab.id), expectedIds);
assert.ok(manifest.labs.every((lab) => lab.status === "implemented_local" && lab.result === "pass"));
assert.equal(manifest.publication_boundary.runtime_cards_changed, false);
assert.equal(manifest.publication_boundary.learner_data_touched, false);
assert.equal(manifest.publication_boundary.cloud_or_deployment, "not_used");

const node = process.execPath;
const npmCli = path.join(path.dirname(node), "node_modules", "npm", "bin", "npm-cli.js");
const npmCommand = process.platform === "win32" ? node : "npm";
const npmPrefix = process.platform === "win32" ? [npmCli] : [];
const checks = [
  ["web-lab-01-static", node, ["--test", "labs/web-systems/01-browser-form/form.test.mjs"]],
  ["web-lab-01-browser", node, ["labs/web-systems/01-browser-form/browser-check.mjs"]],
  ["web-lab-02-react", npmCommand, [...npmPrefix, "test", "--", "--run", "labs/web-systems/02-react-crud/react-crud.test.jsx"]],
  ["web-lab-03-api", node, ["--test", "labs/web-systems/03-express-api/api.test.mjs"]],
  ["web-lab-04-data-contract", node, ["--test", "labs/web-systems/04-mongodb-driver/mongo.test.mjs"]],
  ["web-lab-05-vertical", node, ["--test", "labs/web-systems/05-vertical-slice/integration.test.mjs"]],
  ["web-lab-06-diff-review", node, ["--test", "labs/web-systems/06-generated-diff-review/review.test.mjs"]],
];

for (const [label, command, args] of checks) {
  console.log(`\n[RUN] ${label}: ${command} ${args.join(" ")}`);
  const result = spawnSync(command, args, { cwd: root, stdio: "inherit", windowsHide: true, env: { ...process.env, VITE_STUDY_MODE: "session", VITE_SYNC_MODE: "local" } });
  if (result.error) throw result.error;
  if (result.status !== 0) {
    console.error(`[FAIL] ${label} exited with ${result.status}`);
    process.exit(result.status ?? 1);
  }
  console.log(`[PASS] ${label}`);
}

console.log(`\nWeb Systems local lab suite: ${checks.length}/${checks.length} commands passed; runtime, cloud and learner-data boundaries remain closed.`);
