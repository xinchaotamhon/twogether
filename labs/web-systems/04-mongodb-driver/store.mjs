const OBJECT_ID_PATTERN = /^[0-9a-f]{24}$/i;
const FILTER_FIELDS = new Set(["ownerId", "title", "done"]);
const UPDATE_FIELDS = new Set(["title", "done"]);

export class MongoContractError extends Error {
  constructor(code, message, status = 400) {
    super(message);
    this.code = code;
    this.status = status;
  }
}

export function isObjectIdString(value) {
  return typeof value === "string" && OBJECT_ID_PATTERN.test(value);
}

function clone(value) {
  return JSON.parse(JSON.stringify(value));
}

function assertObjectId(value) {
  if (!isObjectIdString(value)) throw new MongoContractError("invalid_object_id", "The URL id is not a valid ObjectId string.");
}

function assertPlainObject(value, code = "invalid_document") {
  if (!value || typeof value !== "object" || Array.isArray(value)) throw new MongoContractError(code, "A plain object is required.");
}

export class SyntheticMongoContractStore {
  constructor(seed = []) {
    this.documents = new Map();
    this.uniqueIndexes = [];
    this.queryCount = 0;
    this.writeCount = 0;
    for (const document of seed) this.documents.set(document._id, clone(document));
  }

  createUniqueIndex(name, fields) {
    if (!name || !Array.isArray(fields) || !fields.length) throw new MongoContractError("invalid_index", "An index needs a name and fields.");
    const index = { name, fields: [...fields], unique: true };
    this.assertUniqueIndex(index);
    this.uniqueIndexes.push(index);
    return clone(index);
  }

  assertUniqueIndex(index, candidate = null, ignoreId = null) {
    const documents = [...this.documents.values()];
    if (candidate) documents.push(candidate);
    const seen = new Set();
    for (const document of documents) {
      if (document._id === ignoreId) continue;
      const key = index.fields.map((field) => JSON.stringify(document[field])).join("|");
      if (seen.has(key)) throw new MongoContractError("duplicate_key", `Unique index ${index.name} rejected a duplicate document.`, 409);
      seen.add(key);
    }
  }

  assertAllUnique(candidate, ignoreId = null) {
    for (const index of this.uniqueIndexes) this.assertUniqueIndex(index, candidate, ignoreId);
  }

  insert(document) {
    assertPlainObject(document);
    if (!isObjectIdString(document._id)) throw new MongoContractError("invalid_object_id", "A document needs a valid ObjectId string.");
    if (this.documents.has(document._id)) throw new MongoContractError("duplicate_key", "The _id already exists.", 409);
    this.assertAllUnique(document);
    this.documents.set(document._id, clone(document));
    this.writeCount += 1;
    return clone(document);
  }

  findById(rawId) {
    assertObjectId(rawId);
    this.queryCount += 1;
    const document = this.documents.get(rawId);
    return document ? clone(document) : null;
  }

  findByFilter(filter) {
    assertPlainObject(filter, "invalid_filter");
    for (const key of Object.keys(filter)) {
      if (!FILTER_FIELDS.has(key) || key.startsWith("$")) throw new MongoContractError("unsafe_filter", "Filter field is not allowed.");
    }
    this.queryCount += 1;
    return [...this.documents.values()].filter((document) => Object.entries(filter).every(([key, value]) => document[key] === value)).map(clone);
  }

  updateById(rawId, patch, { ownerId, upsert = false } = {}) {
    assertObjectId(rawId);
    if (upsert) throw new MongoContractError("upsert_not_enabled", "This lab requires an explicit upsert decision before enabling it.");
    assertPlainObject(patch, "invalid_update");
    for (const key of Object.keys(patch)) {
      if (!UPDATE_FIELDS.has(key) || key.startsWith("$")) throw new MongoContractError("unsafe_update", "Update field is not allowed.");
    }
    const current = this.documents.get(rawId);
    this.queryCount += 1;
    if (!current) return null;
    if (ownerId && current.ownerId !== ownerId) throw new MongoContractError("forbidden", "The identity does not own this document.", 403);
    if ("title" in patch && (typeof patch.title !== "string" || !patch.title.trim())) throw new MongoContractError("invalid_title", "Title must be non-empty.");
    if ("done" in patch && typeof patch.done !== "boolean") throw new MongoContractError("invalid_done", "Done must be boolean.");
    const next = { ...current, ...patch, title: "title" in patch ? patch.title.trim() : current.title };
    this.assertAllUnique(next, rawId);
    this.documents.set(rawId, clone(next));
    this.writeCount += 1;
    return clone(next);
  }

  replaceById(rawId, replacement) {
    assertObjectId(rawId);
    assertPlainObject(replacement, "invalid_replacement");
    const required = ["_id", "ownerId", "title", "done"];
    if (Object.keys(replacement).some((key) => !required.includes(key)) || required.some((key) => !(key in replacement))) {
      throw new MongoContractError("invalid_replacement", "Replacement must declare the complete allowed document shape.");
    }
    if (replacement._id !== rawId || typeof replacement.ownerId !== "string" || typeof replacement.title !== "string" || typeof replacement.done !== "boolean") {
      throw new MongoContractError("invalid_replacement", "Replacement identity and field types are invalid.");
    }
    if (!this.documents.has(rawId)) return null;
    this.assertAllUnique(replacement, rawId);
    this.documents.set(rawId, clone(replacement));
    this.writeCount += 1;
    return clone(replacement);
  }

  toggleDone(rawId, ownerId) {
    const current = this.findById(rawId);
    if (!current) return null;
    if (current.ownerId !== ownerId) throw new MongoContractError("forbidden", "The identity does not own this document.", 403);
    return this.updateById(rawId, { done: !current.done }, { ownerId });
  }

  explain(filter) {
    assertPlainObject(filter, "invalid_filter");
    const index = this.uniqueIndexes.find((candidate) => candidate.fields.every((field) => field in filter));
    return {
      mode: "in_memory_contract_only",
      queryShape: clone(filter),
      queryPlanner: { winningPlan: { stage: index ? "IXSCAN" : "COLLSCAN", indexName: index?.name ?? null } },
      limitation: "This is a deterministic contract observation, not a MongoDB query planner result.",
    };
  }
}
