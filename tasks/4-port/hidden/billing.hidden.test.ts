// Hidden tests for the port (the agent never sees this file). One behaviour per test; score = pass fraction.
import { test } from "node:test";
import assert from "node:assert";
import {
  period, periodIndex, prorateCents, unusedCreditCents, dailyRateCents, applyDiscount, taxCents, formatCents,
  dueDate, renderLine, InvoiceBuilder,
} from "./billing.ts";

const P = (p: any) => [p.start, p.end, p.days];
const L = (inv: any) => inv.lines.map((l: any) => [l.sku, l.description, l.quantity, l.unitPriceCents, l.discountPercent, l.totalCents]);

test("period: month-end anchor clamps to February", () => assert.deepStrictEqual(P(period("2027-01-31", 1)), ["2027-02-28", "2027-03-31", 31]));
test("period: month-end anchor does not drift", () => assert.deepStrictEqual(P(period("2027-01-31", 2)), ["2027-03-31", "2027-04-30", 30]));
test("period: leap year", () => assert.deepStrictEqual(P(period("2028-01-30", 1)), ["2028-02-29", "2028-03-30", 30]));
test("period: crosses year end", () => assert.deepStrictEqual(P(period("2026-11-15", 2)), ["2027-01-15", "2027-02-15", 31]));
test("period: negative n throws", () => assert.throws(() => period("2027-01-01", -1)));
test("periodIndex: day before clamped boundary", () => {
  assert.equal(periodIndex("2027-01-31", "2027-02-27"), 0);
  assert.equal(periodIndex("2027-01-31", "2027-02-28"), 1);
});
test("periodIndex: month count overshoots", () => assert.equal(periodIndex("2027-01-31", "2027-03-30"), 1));
test("periodIndex: day before anchor throws", () => assert.throws(() => periodIndex("2027-01-31", "2027-01-30")));
test("prorateCents: banker's rounding (half to even)", () => {
  assert.equal(prorateCents(5, 1, 2), 2);
  assert.equal(prorateCents(15, 1, 2), 8);
});
test("prorateCents: negative halves round to even", () => {
  assert.equal(prorateCents(-5, 1, 2), -2);
  assert.equal(prorateCents(-15, 1, 2), -8);
});
test("prorateCents: non-half values", () => {
  assert.equal(prorateCents(1000, 1, 3), 333);
  assert.equal(prorateCents(2000, 1, 3), 667);
});
test("prorateCents: argument checks", () => {
  assert.throws(() => prorateCents(100, 4, 3));
  assert.throws(() => prorateCents(100, 0, 0));
  assert.throws(() => prorateCents(100, -1, 3));
});
test("unusedCreditCents: rounds the used part, not the unused part", () =>
  assert.equal(unusedCreditCents(1005, period("2027-04-01", 0), "2027-04-16"), -503));
test("unusedCreditCents: cancel before the period starts refunds everything", () =>
  assert.equal(unusedCreditCents(3100, period("2027-01-01", 0), "2026-12-20"), -3100));
test("unusedCreditCents: cancel after the period ends refunds nothing", () =>
  assert.equal(unusedCreditCents(3100, period("2027-01-01", 0), "2027-03-01"), 0));
test("dailyRateCents: integer division truncates toward zero", () => {
  assert.equal(dailyRateCents(1009, 10), 100);
  assert.equal(dailyRateCents(-1001, 10), -100);
});
test("applyDiscount: truncation toward zero for credits", () => {
  assert.equal(applyDiscount(999, 15), 850);
  assert.equal(applyDiscount(-999, 15), -850);
});
test("applyDiscount: out of range throws", () => {
  assert.throws(() => applyDiscount(100, 101));
  assert.throws(() => applyDiscount(100, -1));
});
test("taxCents: midpoint away from zero", () => {
  assert.equal(taxCents(150, 190), 29);
  assert.equal(taxCents(-150, 190), -29);
});
test("formatCents: thousands separators", () => {
  assert.equal(formatCents(123456789), "1,234,567.89");
  assert.equal(formatCents(100000), "1,000.00");
});
test("formatCents: small and negative", () => {
  assert.equal(formatCents(-5), "-0.05");
  assert.equal(formatCents(0), "0.00");
  assert.equal(formatCents(-123456), "-1,234.56");
});
test("dueDate: NET30 into a weekend moves to Monday", () => assert.equal(dueDate("2027-01-29", "NET30"), "2027-03-01"));
test("dueDate: NET0 on a Saturday", () => assert.equal(dueDate("2027-05-01", "NET0"), "2027-05-03"));
test("dueDate: EOM is the last day of the following month", () => {
  assert.equal(dueDate("2027-02-10", "EOM"), "2027-03-31");
  assert.equal(dueDate("2027-03-15", "EOM"), "2027-04-30");
});
test("dueDate: EOM across year end, Sunday shift", () => assert.equal(dueDate("2026-12-31", "EOM"), "2027-02-01"));
test("dueDate: terms are trimmed and case-insensitive", () => assert.equal(dueDate("2027-10-16", " net14 "), "2027-11-01"));
test("dueDate: malformed terms throw", () => {
  for (const t of ["NET", "NET-5", "NET 5", "30", "NET+5", "EOM1"]) assert.throws(() => dueDate("2027-01-04", t), undefined, t);
});
test("renderLine: fixed-width layout", () => {
  assert.equal(renderLine({ sku: "AB-1", description: "x", quantity: 3, unitPriceCents: 123456, discountPercent: 15, totalCents: 314813 }),
    "AB-1          3 x   1,234.56  -15% =     3,148.13");
  assert.equal(renderLine({ sku: "LONG-SKU-12345", description: "x", quantity: -2, unitPriceCents: 50, discountPercent: 0, totalCents: -100 }),
    "LONG-SKU-12345   -2 x       0.50       =        -1.00");
});
test("builder: invoice number and due date", () => {
  const inv = new InvoiceBuilder(190, "EOM").addLine("a", "A", 1, 1000).build("2027-03-15", 42);
  assert.equal(inv.number, "INV-202703-00042");
  assert.equal(inv.issueDate, "2027-03-15");
  assert.equal(inv.dueDate, "2027-04-30");
});
test("builder: default terms NET30 and tax 190 permille", () => {
  const inv = new InvoiceBuilder().addLine("a", "A", 1, 150).build("2027-01-29", 1);
  assert.equal(inv.dueDate, "2027-03-01");
  assert.deepStrictEqual([inv.subtotalCents, inv.taxCents, inv.totalCents], [150, 29, 179]);
});
test("builder: groups by normalised sku, price and discount; first non-empty description", () => {
  const inv = new InvoiceBuilder(0).addLine(" ab-1 ", "  ", 2, 500).addLine("AB-1", " Widget ", 3, 500).addLine("ab-1", "Other", 1, 450).build("2027-01-04", 7);
  assert.deepStrictEqual(L(inv), [["AB-1", "Widget", 5, 500, 0, 2500], ["AB-1", "Other", 1, 450, 0, 450]]);
});
test("builder: description falls back to the sku", () => {
  const inv = new InvoiceBuilder(0).addLine("x-9", null as any, 1, 100).build("2027-01-04", 7);
  assert.equal(inv.lines[0].description, "X-9");
});
test("builder: lines that net to zero quantity are dropped", () => {
  const inv = new InvoiceBuilder(0).addLine("a", "A", 2, 100).addLine("b", "B", 1, 100).addLine("A", "", -2, 100).build("2027-01-04", 1);
  assert.deepStrictEqual(L(inv), [["B", "B", 1, 100, 0, 100]]);
});
test("builder: sort by total desc, then sku ordinal (not locale)", () => {
  const inv = new InvoiceBuilder(0).addLine("B_2", "", 1, 100).addLine("a9", "", 1, 100).addLine("B-2", "", 1, 100).addLine("z", "", 1, 900).build("2027-01-04", 1);
  assert.deepStrictEqual(inv.lines.map((l: any) => l.sku), ["Z", "A9", "B-2", "B_2"]);
});
test("builder: credit note has no tax and discount truncates toward zero", () => {
  const inv = new InvoiceBuilder(190).addLine("r", "Return", -3, 333, 15).build("2027-01-04", 1);
  assert.deepStrictEqual([inv.lines[0].totalCents, inv.subtotalCents, inv.taxCents, inv.totalCents], [-850, -850, 0, -850]);
});
test("builder: count and argument checks", () => {
  const b = new InvoiceBuilder();
  b.addLine("a", "", 1, 1).addLine("a", "", 1, 1);
  assert.equal(b.count, 2);
  assert.throws(() => b.addLine("   ", "", 1, 1));
  assert.throws(() => b.addLine("a", "", 1, 1, 101));
  assert.throws(() => b.build("2027-01-04", 0));
  assert.throws(() => b.build("2027-01-04", 100000));
  assert.throws(() => new InvoiceBuilder(-1));
});
