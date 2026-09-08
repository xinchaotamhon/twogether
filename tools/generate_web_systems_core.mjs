import { createHash } from "node:crypto";
import { readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { resolve } from "node:path";

const projectRoot = fileURLToPath(new URL("../", import.meta.url));
const paths = [
  resolve(projectRoot, "tools/web_systems_core_01_26.part.js"),
  resolve(projectRoot, "tools/web_systems_core_27_65.part.js"),
  resolve(projectRoot, "tools/web_systems_core_66_90.part.js"),
  resolve(projectRoot, "tools/web_systems_core_91_100_final.part.js"),
];
const packetPath = resolve(projectRoot, "content/drafts/web-systems-generative-core-v1.json");
const approvalPath = resolve(projectRoot, "content/reviews/web-systems-generative-core-v1-standing-approval-2026-09-08.json");

const completeBody = paths.map((path) => readFileSync(path, "utf8"))
  .join("\n");

const generate = new Function("createHash", "writeFileSync", "packetPath", "approvalPath", completeBody);
generate(createHash, writeFileSync, packetPath, approvalPath);
