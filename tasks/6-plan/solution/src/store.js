import { readFileSync, writeFileSync } from "node:fs";
import { migrateV1 } from "./migrate.js";

export function load(path) {
  return migrateV1(JSON.parse(readFileSync(path, "utf8")));
}

export function serialize(data) {
  if (data?.version !== 2) throw new Error("only format v2 can be saved");
  return JSON.stringify(data, null, 2) + "\n";
}

export function save(path, data) {
  writeFileSync(path, serialize(data));
}
