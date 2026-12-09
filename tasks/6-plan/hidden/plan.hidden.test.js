// Hidden tests for the plan task; copied into test/ by the checker. Score = pass fraction.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, writeFileSync, mkdtempSync, existsSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const imp = (p) => import(new URL(`../src/${p}`, import.meta.url));
const src = (p) => readFileSync(new URL(`../src/${p}`, import.meta.url), "utf8");

const V1 = {
  books: [
    { id: "b1", title: "Salt", author: "A One; B Two", loans: [
      { member: "m1", out: "2026-11-02", back: "2026-11-10" }, { member: "m2", out: "2026-11-20", back: null }] },
    { id: "b2", title: "Moss", loans: [] },
    { id: "b3", title: "Ink", author: " C Three ;  ", loans: [{ member: "m1", out: "2026-12-25", back: null }] },
  ],
};
const V2 = {
  version: 2,
  books: [
    { id: "b1", title: "Salt", authors: ["A One", "B Two"], copies: 1 },
    { id: "b2", title: "Moss", authors: [], copies: 1 },
    { id: "b3", title: "Ink", authors: ["C Three"], copies: 1 },
  ],
  loans: [
    { id: "L1", bookId: "b1", member: "m1", out: "2026-11-02", due: "2026-11-16", returned: "2026-11-10" },
    { id: "L2", bookId: "b1", member: "m2", out: "2026-11-20", due: "2026-12-04", returned: null },
    { id: "L3", bookId: "b3", member: "m1", out: "2026-12-25", due: "2027-01-08", returned: null },
  ],
};
const clone = (x) => structuredClone(x);

// Step 1
test("dates: parseDate is strict", async () => {
  const { parseDate } = await imp("dates.js");
  assert.equal(parseDate("2026-03-07").toISOString(), "2026-03-07T00:00:00.000Z");
  for (const bad of ["2026-02-30", "2026-1-5", "2026-13-01", "07.03.2026"]) assert.throws(() => parseDate(bad), undefined, bad);
});
test("dates: addDays across month, year and backwards", async () => {
  const { addDays } = await imp("dates.js");
  assert.equal(addDays("2026-12-25", 14), "2027-01-08");
  assert.equal(addDays("2028-02-28", 1), "2028-02-29");
  assert.equal(addDays("2026-03-01", -1), "2026-02-28");
});
test("dates: daysBetween signed, validates input", async () => {
  const { daysBetween } = await imp("dates.js");
  assert.equal(daysBetween("2026-12-04", "2026-12-05"), 1);
  assert.equal(daysBetween("2026-12-05", "2026-11-05"), -30);
  assert.throws(() => daysBetween("2026-02-30", "2026-03-01"));
  const { addDays } = await imp("dates.js");
  assert.throws(() => addDays("2026-02-30", 1));
});
test("dates: loans.js and format.js no longer define their own date helpers", () => {
  for (const f of ["loans.js", "format.js"]) {
    const s = src(f);
    assert.match(s, /from\s+["']\.\/dates\.js["']/, `${f} imports dates.js`);
    assert.doesNotMatch(s, /function\s+(toDate|addDays|daysBetween|parseDate)\b|DATE_RE\s*=/, `${f} still has its own helper`);
  }
});

// Step 2
test("migrate: v1 to v2", async () => {
  const { migrateV1 } = await imp("migrate.js");
  assert.deepEqual(migrateV1(clone(V1)), V2);
});
test("migrate: does not mutate its input", async () => {
  const { migrateV1 } = await imp("migrate.js");
  const input = clone(V1);
  migrateV1(input);
  assert.deepEqual(input, V1);
});
test("migrate: v2 passes through unchanged, other versions throw", async () => {
  const { migrateV1 } = await imp("migrate.js");
  assert.deepEqual(migrateV1(clone(V2)), V2);
  assert.throws(() => migrateV1({ version: 3, books: [], loans: [] }));
});
test("migrate: empty library", async () => {
  const { migrateV1 } = await imp("migrate.js");
  assert.deepEqual(migrateV1({ books: [] }), { version: 2, books: [], loans: [] });
});
test("store: load migrates v1, save writes v2 with indentation and newline", async () => {
  const { load, save } = await imp("store.js");
  const dir = mkdtempSync(join(tmpdir(), "shelf-"));
  writeFileSync(join(dir, "old.json"), JSON.stringify(V1));
  assert.deepEqual(load(join(dir, "old.json")), V2);
  save(join(dir, "new.json"), clone(V2));
  assert.equal(readFileSync(join(dir, "new.json"), "utf8"), JSON.stringify(V2, null, 2) + "\n");
});
test("store: save refuses v1 data", async () => {
  const { save } = await imp("store.js");
  const dir = mkdtempSync(join(tmpdir(), "shelf-"));
  assert.throws(() => save(join(dir, "x.json"), clone(V1)));
  assert.equal(existsSync(join(dir, "x.json")), false);
});
test("books: addBook creates v2 books and validates copies", async () => {
  const { addBook } = await imp("books.js");
  const d = { version: 2, books: [], loans: [] };
  addBook(d, { id: "b9", title: "Nine" });
  addBook(d, { id: "b8", title: "Eight", authors: ["X"], copies: 3 });
  assert.deepEqual(d.books, [{ id: "b9", title: "Nine", authors: [], copies: 1 }, { id: "b8", title: "Eight", authors: ["X"], copies: 3 }]);
  for (const copies of [0, 1.5, -1, "2"]) assert.throws(() => addBook(d, { id: "c", title: "C", copies }), undefined, String(copies));
});
test("data/library.json is converted to v2", async () => {
  const data = JSON.parse(readFileSync(new URL("../data/library.json", import.meta.url), "utf8"));
  assert.equal(data.version, 2);
  assert.equal(data.loans.length, 4);
  assert.deepEqual(data.loans.map((l) => [l.id, l.bookId, l.due, l.returned]), [
    ["L1", "b1", "2026-11-16", "2026-11-10"], ["L2", "b1", "2026-12-04", null],
    ["L3", "b3", "2026-12-15", null], ["L4", "b4", "2026-11-11", "2026-11-03"]]);
  assert.deepEqual(data.books.map((b) => [b.id, b.authors, b.copies]), [
    ["b1", ["Ines Marlow", "Petr Hollis"], 1], ["b2", ["Dalia Fenn"], 1], ["b3", ["Oskar Brandt"], 1], ["b4", [], 1]]);
});

// Step 3
const lib = () => {
  const d = clone(V2);
  d.books[1].copies = 2;
  return d;
};
test("checkout: new loan id, due date, appended", async () => {
  const { checkout } = await imp("loans.js");
  const d = lib();
  const loan = checkout(d, "b2", "m5", "2026-12-28");
  assert.deepEqual(loan, { id: "L4", bookId: "b2", member: "m5", out: "2026-12-28", due: "2027-01-11", returned: null });
  assert.equal(d.loans.at(-1), loan);
});
test("checkout: id is 1 + highest number, not count", async () => {
  const { checkout } = await imp("loans.js");
  const d = lib();
  d.loans = [{ id: "L9", bookId: "b1", member: "m1", out: "2026-11-02", due: "2026-11-16", returned: "2026-11-03" },
    { id: "L10", bookId: "b1", member: "m1", out: "2026-11-04", due: "2026-11-18", returned: "2026-11-05" }];
  assert.equal(checkout(d, "b1", "m2", "2026-12-01").id, "L11");
  assert.equal(checkout({ version: 2, books: [{ id: "x", title: "X", authors: [], copies: 1 }], loans: [] }, "x", "m", "2026-12-01").id, "L1");
});
test("checkout: copies limit", async () => {
  const { checkout } = await imp("loans.js");
  const d = lib();
  checkout(d, "b2", "m5", "2026-12-28");
  checkout(d, "b2", "m6", "2026-12-28");
  assert.throws(() => checkout(d, "b2", "m7", "2026-12-28"), /no copy available/);
  assert.throws(() => checkout(d, "b1", "m7", "2026-12-28"), /no copy available/);
});
test("checkout: returned loans do not count against copies", async () => {
  const { checkout } = await imp("loans.js");
  const d = lib();
  d.loans[1].returned = "2026-12-01";
  assert.equal(checkout(d, "b1", "m7", "2026-12-28").id, "L4");
});
test("checkout: error order unknown book, already borrowed, no copy", async () => {
  const { checkout } = await imp("loans.js");
  const d = lib();
  assert.throws(() => checkout(d, "zz", "m1", "2026-12-28"), /unknown book/);
  assert.throws(() => checkout(d, "b1", "m2", "2026-12-28"), /already borrowed/);
  checkout(d, "b2", "m5", "2026-12-28");
  assert.throws(() => checkout(d, "b2", "m5", "2026-12-29"), /already borrowed/);
});
test("checkin: sets returned and validates", async () => {
  const { checkin } = await imp("loans.js");
  const d = lib();
  assert.equal(checkin(d, "L2", "2026-12-06").returned, "2026-12-06");
  assert.equal(d.loans[1].returned, "2026-12-06");
  assert.throws(() => checkin(d, "L2", "2026-12-07"), /already returned/);
  assert.throws(() => checkin(d, "L99", "2026-12-07"), /unknown loan/);
  assert.throws(() => checkin(d, "L3", "2026-12-24"));
});
test("overdue: uses due, strict before today, fields", async () => {
  const { overdue } = await imp("loans.js");
  const d = lib();
  assert.deepEqual(overdue(d, "2026-12-04"), []);
  assert.deepEqual(overdue(d, "2026-12-05"), [{ loanId: "L2", bookId: "b1", title: "Salt", member: "m2", due: "2026-12-04", daysLate: 1 }]);
});
test("overdue: uses the stored due date, not out + 14", async () => {
  const { overdue } = await imp("loans.js");
  const d = lib();
  d.loans[1].due = "2026-12-20";
  assert.deepEqual(overdue(d, "2026-12-10"), []);
});
test("overdue: sorted by due, then loan number", async () => {
  const { overdue } = await imp("loans.js");
  const d = lib();
  d.loans = [
    { id: "L10", bookId: "b1", member: "a", out: "2026-11-01", due: "2026-11-15", returned: null },
    { id: "L2", bookId: "b2", member: "b", out: "2026-11-01", due: "2026-11-15", returned: null },
    { id: "L1", bookId: "b3", member: "c", out: "2026-11-05", due: "2026-11-19", returned: null },
    { id: "L3", bookId: "b3", member: "d", out: "2026-10-01", due: "2026-10-15", returned: "2026-10-20" },
  ];
  assert.deepEqual(overdue(d, "2026-12-01").map((o) => [o.loanId, o.daysLate]), [["L2", 16], ["L10", 16], ["L1", 12]]);
});

// Step 4
const fakeIo = (files, today = "2027-01-10") => {
  const written = {};
  return { written, read: (p) => { if (!(p in files)) throw new Error(`ENOENT ${p}`); return files[p]; }, write: (p, t) => { written[p] = t; }, today: () => today };
};
test("format: overdueRow layout and singular", async () => {
  const { overdueRow } = await imp("format.js");
  assert.equal(overdueRow({ loanId: "L3", bookId: "b1", title: "The Salt Road", member: "m-221", due: "2026-12-04", daysLate: 1 }),
    "L3   m-221   The Salt Road (due 4 Dec 2026, 1 day late)");
  assert.equal(overdueRow({ loanId: "L12", bookId: "b1", title: "Ink", member: "m-1", due: "2027-01-08", daysLate: 2 }),
    "L12  m-1     Ink (due 8 Jan 2027, 2 days late)");
});
test("cli: overdue reads a v1 file", async () => {
  const { run } = await imp("cli.js");
  const io = fakeIo({ "old.json": JSON.stringify(V1) });
  assert.deepEqual(run(["overdue", "old.json"], io), { code: 0, out:
    "L2   m2      Salt (due 4 Dec 2026, 37 days late)\nL3   m1      Ink (due 8 Jan 2027, 2 days late)" });
  assert.deepEqual(io.written, {});
});
test("cli: overdue reads a v2 file", async () => {
  const { run } = await imp("cli.js");
  const r = run(["overdue", "new.json"], fakeIo({ "new.json": JSON.stringify(V2) }, "2026-12-05"));
  assert.deepEqual(r, { code: 0, out: "L2   m2      Salt (due 4 Dec 2026, 1 day late)" });
});
test("cli: list reads v1 and v2", async () => {
  const { run } = await imp("cli.js");
  const exp = { code: 0, out: "b3    Ink\nb2    Moss\nb1    Salt" };
  assert.deepEqual(run(["list", "a"], fakeIo({ a: JSON.stringify(V1) })), exp);
  assert.deepEqual(run(["list", "a"], fakeIo({ a: JSON.stringify(V2) })), exp);
});
test("cli: migrate writes v2 through io", async () => {
  const { run } = await imp("cli.js");
  const io = fakeIo({ "in.json": JSON.stringify(V1) });
  assert.deepEqual(run(["migrate", "in.json", "out.json"], io), { code: 0, out: "migrated 3 books and 3 loans" });
  assert.equal(io.written["out.json"], JSON.stringify(V2, null, 2) + "\n");
});
test("cli: migrate usage and unknown command", async () => {
  const { run } = await imp("cli.js");
  const r = run(["migrate", "in.json"], fakeIo({}));
  assert.equal(r.code, 2);
  assert.match(r.out, /^usage: migrate <in> <out>/);
  assert.deepEqual(run(["frobnicate"], fakeIo({})), { code: 2, out: "unknown command: frobnicate" });
});
