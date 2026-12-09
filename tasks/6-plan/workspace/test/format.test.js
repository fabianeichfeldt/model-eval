import { test } from "node:test";
import assert from "node:assert/strict";
import { humanDate, bookRow } from "../src/format.js";

test("humanDate", () => {
  assert.equal(humanDate("2026-03-07"), "7 Mar 2026");
  assert.throws(() => humanDate("2026-02-30"));
});

test("bookRow", () => {
  assert.equal(bookRow({ id: "b1", title: "Atlas" }), "b1    Atlas");
});
