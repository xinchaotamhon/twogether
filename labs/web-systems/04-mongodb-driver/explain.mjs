import { SyntheticMongoContractStore } from "./store.mjs";

const store = new SyntheticMongoContractStore([
  { _id: "64b000000000000000000001", ownerId: "alice", title: "Read the contract", done: false },
]);
store.createUniqueIndex("owner_title_unique", ["ownerId", "title"]);
console.log(JSON.stringify(store.explain({ ownerId: "alice", title: "Read the contract" }), null, 2));
