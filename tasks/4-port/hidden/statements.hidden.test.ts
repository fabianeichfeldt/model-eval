// Hidden tests for Statements.cs -> statements.ts. One behaviour per test; score = pass fraction.
import { test } from "node:test";
import assert from "node:assert";
import { parsePayments, reference, cardFee, weekly, byReference, largestRefund, pages } from "./statements.ts";

const P = (date: string, amount: number, payer = "p") => ({ reference: reference(payer, date), date, amount, payer });

test("reference: short names", () => {
  assert.equal(reference("ana", "2027-03-01"), "20270301-65");
  assert.equal(reference("x", "2027-03-01"), "20270301-33");
});
test("reference: int32 overflow wraps (unchecked)", () => assert.equal(reference("Brightwater Cooperative", "2027-03-01"), "20270301-36"));
test("reference: upper-cases before hashing", () => assert.equal(reference("zoe", "2027-03-01"), reference("ZOE", "2027-03-01")));
test("reference: non-ASCII letters", () => assert.equal(reference("Ödön Kis", "2027-03-01"), "20270301-03"));
test("parsePayments: trims, skips blanks and comments, keeps CRLF files working", () => {
  const ps = parsePayments("# export\r\n 2027-03-01 ; ana ; 12.50 \r\n\r\n   \n2027-03-02;ben;-3\n#2027-03-03;x;1\n");
  assert.deepStrictEqual(ps.map((p) => [p.date, p.payer, p.amount, p.reference]),
    [["2027-03-01", "ana", 12.5, "20270301-65"], ["2027-03-02", "ben", -3, reference("ben", "2027-03-02")]]);
});
test("parsePayments: amount forms accepted by decimal.Parse", () => {
  const ps = parsePayments("2027-03-01;a;+7.5\n2027-03-01;b;.25\n2027-03-01;c;12.\n2027-03-01;d;3.10\n2027-03-01;e;1.500");
  assert.deepStrictEqual(ps.map((p) => p.amount), [7.5, 0.25, 12, 3.1, 1.5]);
});
test("parsePayments: rejects exponent, hex, thousands separators and blanks", () => {
  for (const a of ["1e3", "0x10", "1,000.00", "", "-", "1.2.3", "Infinity", "12 50"]) {
    assert.throws(() => parsePayments(`2027-03-01;a;${a}`), undefined, JSON.stringify(a));
  }
});
test("parsePayments: rejects more than two decimals", () => assert.throws(() => parsePayments("2027-03-01;a;1.005")));
test("parsePayments: strict dates and column count", () => {
  for (const l of ["2027-02-30;a;1", "2027-3-01;a;1", "01.03.2027;a;1", "2027-03-01;a", "2027-03-01;a;1;x"]) {
    assert.throws(() => parsePayments(l), undefined, l);
  }
});
test("parsePayments: empty payer column is allowed", () => assert.equal(parsePayments("2027-03-01;;5")[0].payer, ""));
test("cardFee: midpoint rounds to even on exact decimals", () => {
  assert.equal(cardFee(12.5), 0.42);
  assert.equal(cardFee(37.5), 0.78);
});
test("cardFee: normal, cap and refunds", () => {
  assert.equal(cardFee(13.5), 0.44);
  assert.equal(cardFee(400), 5);
  assert.equal(cardFee(-20), 0);
  assert.equal(cardFee(0), 0);
});
test("weekly: totals are exact decimals", () => {
  const w = weekly([P("2027-03-01", 0.1), P("2027-03-02", 0.2), P("2027-03-03", 0.7)]);
  assert.deepStrictEqual(w.map((x) => [x.week, x.count, x.total, x.largest]), [["2027-W09", 3, 1, 0.7]]);
  assert.equal(weekly([P("2027-03-01", 0.1), P("2027-03-02", 0.2)])[0].total, 0.3);
});
test("weekly: ISO weeks across the year end, sorted, refunds excluded", () => {
  const w = weekly([P("2027-01-11", 5), P("2027-01-01", 2), P("2026-12-28", 3), P("2026-12-21", 4), P("2027-01-02", -9)]);
  assert.deepStrictEqual(w.map((x) => [x.week, x.count, x.total, x.largest]),
    [["2026-W52", 1, 4, 4], ["2026-W53", 2, 5, 3], ["2027-W02", 1, 5, 5]]);
});
test("weekly: week 10 after week 9 and early-January week 1", () => {
  const w = weekly([P("2027-03-08", 1), P("2027-03-01", 1), P("2024-12-30", 1)]);
  assert.deepStrictEqual(w.map((x) => x.week), ["2025-W01", "2027-W09", "2027-W10"]);
});
test("byReference: exactly one match", () => {
  const ps = [P("2027-03-01", 1, "ana"), P("2027-03-01", 2, "ben"), P("2027-03-01", 3, "ana")];
  assert.equal(byReference(ps, reference("ben", "2027-03-01")).amount, 2);
  assert.throws(() => byReference(ps, reference("ana", "2027-03-01")));
  assert.throws(() => byReference(ps, "20270301-00"));
});
test("largestRefund: most negative, throws without refunds", () => {
  assert.equal(largestRefund([P("2027-03-01", -2), P("2027-03-01", 5), P("2027-03-01", -7.5)]), -7.5);
  assert.throws(() => largestRefund([P("2027-03-01", 5)]));
});
test("pages: newest first, stable, chunked", () => {
  const ps = [P("2027-03-01", 1, "a"), P("2027-03-03", 2, "b"), P("2027-03-01", 3, "c"), P("2027-03-02", 4, "d"), P("2027-03-03", 5, "e")];
  assert.deepStrictEqual(pages(ps, 2).map((pg) => pg.map((p) => p.payer)), [["b", "e"], ["d", "a"], ["c"]]);
  assert.deepStrictEqual(pages([], 3), []);
  assert.throws(() => pages(ps, 0));
});
