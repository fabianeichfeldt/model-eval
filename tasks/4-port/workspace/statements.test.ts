// Visible smoke tests. The port is also checked against a larger hidden test suite.
import { test } from "node:test";
import assert from "node:assert";
import { parsePayments, cardFee, weekly } from "./statements.ts";

test("parse two payments", () => {
  const ps = parsePayments("2027-03-01;ana;20.00\n2027-03-04;ben;5.25\n");
  assert.deepStrictEqual(ps.map((p) => [p.date, p.payer, p.amount]), [["2027-03-01", "ana", 20], ["2027-03-04", "ben", 5.25]]);
  assert.match(ps[0].reference, /^20270301-\d\d$/);
});

test("card fee", () => assert.equal(cardFee(100), 1.65));

test("weekly summary", () => {
  const w = weekly(parsePayments("2027-03-01;ana;20.00\n2027-03-04;ben;5.25\n"));
  assert.deepStrictEqual(w.map((x) => [x.week, x.count, x.total, x.largest]), [["2027-W09", 2, 25.25, 20]]);
});
