import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.dirname(fileURLToPath(import.meta.url));

export function reviewSyntheticDiff(diff) {
  const findings = [];
  const add = (id, severity, title, evidence, followUp) => findings.push({ id, severity, title, evidence, follow_up: followUp });
  if (/ownerId\s*:\s*currentUser\.id/.test(diff)) add("client-supplied-owner", "P1", "Client supplies an authorization field", "client.js sends ownerId from currentUser", "Derive identity only on the trusted server boundary and test another-owner access.");
  if (/\$set:\s*update/.test(diff)) add("operator-shaped-update", "P0", "Arbitrary request fields reach a database update", "server.js passes req.body as the $set document", "Allow-list title/done, reject operators and test no-write invalid input.");
  if (/updateOne\(\{\s*_id:\s*req\.params\.id\s*\}/.test(diff)) add("missing-ownership-filter", "P1", "Update filter lacks server-side ownership", "updateOne filters only by URL id", "Include trusted identity in the update condition and distinguish forbidden access.");
  if (/error\.stack/.test(diff) || /error\.message/.test(diff)) add("error-leakage", "P1", "Stack or internal error text is logged/returned", "The catch path exposes error.stack and error.message", "Use a safe public error shape and redacted structured logging.");
  if (/fetch\(/.test(diff) && !/AbortController/.test(diff)) add("unbounded-async-work", "P1", "Async request has no stale-work or cancellation boundary", "fetch is used without cleanup, timeout or request identity", "Abort or ignore stale work and exercise a late response test.");
  if (!/request[_-]?id/i.test(diff)) add("missing-observability", "P2", "The patch has no request correlation evidence", "No request identifier or bounded event is visible", "Add safe correlation in the server harness without logging private payloads.");
  return {
    schema_version: 1,
    fixture: "synthetic-generated.patch",
    decision: findings.some((finding) => ["P0", "P1"].includes(finding.severity)) ? "reject" : "accept",
    findings,
    tests_required_before_re_review: ["success", "invalid input", "wrong owner", "rejected Promise", "stale/late work"],
    residual_risk: "This decision applies only to this synthetic patch and threat model; it does not rate Cursor or production readiness.",
    rollback: "Discard the isolated fixture or revert the patch; production branches and learner data are untouched.",
  };
}

if (process.argv[1] && path.resolve(process.argv[1]) === path.join(root, "review.mjs")) {
  const diff = fs.readFileSync(path.join(root, "synthetic-generated.patch"), "utf8");
  console.log(JSON.stringify(reviewSyntheticDiff(diff), null, 2));
}
