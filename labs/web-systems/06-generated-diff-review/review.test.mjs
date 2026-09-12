import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import test from "node:test";
import { reviewSyntheticDiff } from "./review.mjs";

const root = path.dirname(fileURLToPath(import.meta.url));
const diff = fs.readFileSync(path.join(root, "synthetic-generated.patch"), "utf8");
const expected = JSON.parse(fs.readFileSync(path.join(root, "review-result.json"), "utf8"));

test("requirement and threat model exist before diff review", () => {
  assert.match(fs.readFileSync(path.join(root, "requirement.md"), "utf8"), /ownership|stale|operator/gi);
  assert.match(fs.readFileSync(path.join(root, "threat-model.md"), "utf8"), /P0\/P1|untrusted|rollback/gi);
});

test("review identifies every high-risk trust-boundary finding", () => {
  const actual = reviewSyntheticDiff(diff);
  assert.equal(actual.decision, "reject");
  assert.deepEqual(actual.findings, expected.findings);
  assert.equal(actual.findings.filter((finding) => finding.severity === "P0").length, 1);
  assert.equal(actual.findings.filter((finding) => finding.severity === "P1").length, 4);
});

test("fault and async review are explicit rather than happy-path only", () => {
  const actual = reviewSyntheticDiff(diff);
  assert.ok(actual.findings.some((finding) => finding.id === "unbounded-async-work"));
  assert.deepEqual(actual.tests_required_before_re_review, ["success", "invalid input", "wrong owner", "rejected Promise", "stale/late work"]);
});

test("the decision is bounded and reversible", () => {
  assert.equal(expected.decision, "reject");
  assert.match(expected.residual_risk, /only to this synthetic patch/);
  assert.match(expected.rollback, /Discard|revert/);
});

test("the patch contains no credential-shaped material", () => {
  assert.doesNotMatch(diff, /sk-[A-Za-z0-9]|password\s*=|mongodb(?:\+srv)?:\/\//i);
});

test("observability leakage is a recorded finding", () => {
  assert.ok(expected.findings.some((finding) => finding.id === "error-leakage"));
  assert.ok(expected.findings.some((finding) => finding.id === "missing-observability"));
});
