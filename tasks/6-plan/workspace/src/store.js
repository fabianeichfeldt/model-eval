import { readFileSync, writeFileSync } from "node:fs";

export function load(path) {
  return JSON.parse(readFileSync(path, "utf8"));
}

export function save(path, data) {
  writeFileSync(path, JSON.stringify(data, null, 2) + "\n");
}
