# Threat and review checklist

Review the patch before reading it as a success claim.

1. Browser input is untrusted; the server must validate it again.
2. Client identity and owner fields are untrusted claims; authorization must be
   enforced by the server-side identity plus the resource query/update.
3. Mongo-style operators and arbitrary update fields must not cross the data
   boundary.
4. Rejected Promises, stale responses, retries and database failures must not
   hang, duplicate or silently overwrite newer intent.
5. Error output and logs must not expose stacks, tokens, raw private input or
   provider metadata.
6. The diff must include observable tests, bounded work and a reversible
   accept/reject decision.

Any unresolved P0/P1 correctness or security finding rejects this synthetic
patch.
