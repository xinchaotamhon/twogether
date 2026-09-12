# Twogether Web Systems local labs

This directory contains isolated synthetic practice artifacts derived from
the dated six-lab plan. It is not imported by the production app and never
uses learner data, Supabase, FSRS, cloud settings or real credentials.

Run the complete suite from the repository root with:

```text
node labs/web-systems/run_all.mjs
```

The suite runs static and browser checks for Lab 01, the isolated React
component contract for Lab 02, a package-free Express-5-style application
contract for Lab 03, an explicitly in-memory Mongo contract for Lab 04, a
synthetic vertical HTTP contract for Lab 05, and a deterministic review of the
synthetic generated diff for Lab 06.

Lab 04 is deliberately labelled `in_memory_contract_only`: there is no local
MongoDB service in the current environment, so its output is not evidence of
real BSON/ObjectId, unique-index, duplicate-key, query-planner, transaction or
connection-pool behavior. A future real-driver run must be a separate,
authorized, disposable lab result and must not alter this production project.

The implementation manifest is
`labs/web-systems/implementation-manifest.json`. The original dated plan
remains unchanged and remains a plan-only packet.
