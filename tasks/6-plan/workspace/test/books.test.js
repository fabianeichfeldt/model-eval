import { test } from "node:test";
import assert from "node:assert/strict";
import { findBook, listBooks } from "../src/books.js";

const data = { books: [{ id: "b2", title: "Moss" }, { id: "b1", title: "Atlas" }] };

test("listBooks sorts by title", () => {
  assert.deepEqual(listBooks(data).map((b) => b.id), ["b1", "b2"]);
});

test("findBook returns null for unknown ids", () => {
  assert.equal(findBook(data, "b9"), null);
  assert.equal(findBook(data, "b2").title, "Moss");
});
