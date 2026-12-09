// Visible smoke tests. The port is also checked against a larger hidden test suite.
import { test } from "node:test";
import assert from "node:assert";
import { period, prorateCents, formatCents, dueDate, InvoiceBuilder } from "./billing.ts";

test("period of a mid-month anchor", () => {
  const p = period("2027-03-10", 0);
  assert.deepStrictEqual([p.start, p.end, p.days], ["2027-03-10", "2027-04-10", 31]);
});

test("prorate an exact share", () => assert.equal(prorateCents(3000, 10, 30), 1000));

test("format cents", () => assert.equal(formatCents(123450), "1,234.50"));

test("NET14 on a weekday", () => assert.equal(dueDate("2027-03-01", "NET14"), "2027-03-15"));

test("simple invoice", () => {
  const inv = new InvoiceBuilder(190, "NET14")
    .addLine("pen-1", "Pen", 2, 250)
    .addLine("pad-a4", "Pad", 1, 1200, 10)
    .build("2027-03-01", 3);
  assert.equal(inv.number, "INV-202703-00003");
  assert.deepStrictEqual(inv.lines.map((l) => [l.sku, l.quantity, l.totalCents]), [["PAD-A4", 1, 1080], ["PEN-1", 2, 500]]);
  assert.deepStrictEqual([inv.subtotalCents, inv.taxCents, inv.totalCents], [1580, 300, 1880]);
});
