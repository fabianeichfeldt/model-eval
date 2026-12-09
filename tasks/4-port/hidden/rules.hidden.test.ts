// Hidden tests for Rules.cs -> rules.ts. One behaviour per test; score = pass fraction.
import { test } from "node:test";
import assert from "node:assert";
import { loyaltyDiscount, label, shortCode, parseQuantity, totalUnits, averageCents, compareCodes, sortCodes, share, duration, isPostcode } from "./rules.ts";

const C = (id: string, name: string, loyaltyYears: number | null, region: string | null) => ({ id, name, loyaltyYears, region });

test("loyaltyDiscount: tiers", () => assert.deepStrictEqual([7, 5, 3, 2, 1, 0].map(loyaltyDiscount), [10, 10, 5, 5, 1, 1]));
test("loyaltyDiscount: null is unknown (lifted comparisons are false)", () => assert.equal(loyaltyDiscount(null), 0));
test("loyaltyDiscount: negative throws", () => assert.throws(() => loyaltyDiscount(-1)));
test("label: null values interpolate as empty", () => {
  assert.equal(label(C("c-0001", "Ana", null, null)), "Ana [] y");
  assert.equal(label(C("c-0001", "Ana", 3, "North")), "Ana [North] 3y");
});
test("shortCode: normal", () => assert.equal(shortCode(C("cust-20931", "Brightwater", 1, null)), "BRI0931"));
test("shortCode: Substring throws instead of clamping", () => {
  assert.throws(() => shortCode(C("cust-20931", "Al", 1, null)));
  assert.throws(() => shortCode(C("c1", "Brightwater", 1, null)));
});
test("parseQuantity: NumberStyles.Integer accepts white space and a sign", () => {
  assert.deepStrictEqual([" 42 ", "+7", "\t-13\n", "007", "-2147483648"].map(parseQuantity), [42, 7, -13, 7, -2147483648]);
});
test("parseQuantity: rejects what int.Parse rejects", () => {
  for (const t of ["", " ", "4.0", "1e2", "0x1F", "4 2", "2147483648", " 42", "٤٢", "42abc", "--1"]) {
    assert.throws(() => parseQuantity(t), undefined, JSON.stringify(t));
  }
});
test("totalUnits: Sum over int is checked", () => {
  assert.equal(totalUnits([1, 2, 3]), 6);
  assert.throws(() => totalUnits([2147483647, 1]));
  assert.throws(() => totalUnits([-2147483648, -1]));
});
test("averageCents: truncates, throws on empty", () => {
  assert.equal(averageCents([10, 11]), 10);
  assert.equal(averageCents([-10, -11]), -10);
  assert.throws(() => averageCents([]));
});
test("compareCodes: OrdinalIgnoreCase compares upper-cased code units", () => {
  assert.equal(compareCodes("abc", "ABC"), 0);
  assert.equal(compareCodes("a_", "aB"), 1);
  assert.equal(compareCodes("Z", "a"), 1);
});
test("sortCodes: ordinal ignore case, stable for case-only differences", () =>
  assert.deepStrictEqual(sortCodes(["b-1", "B_1", "ab", "AB", "a_", "A9"]), ["A9", "ab", "AB", "a_", "b-1", "B_1"]));
test("share: invariant P1 format", () => {
  assert.equal(share(1, 8), "12.5 %");
  assert.equal(share(2, 3), "66.7 %");
  assert.equal(share(-1, 4), "-25.0 %");
  assert.equal(share(1234567, 10000), "12,345.7 %");
});
test("duration: TimeSpan constant format", () => {
  assert.equal(duration(5000), "00:00:05");
  assert.equal(duration(90061000), "1.01:01:01");
  assert.equal(duration(1500), "00:00:01.5000000");
  assert.equal(duration(-5000), "-00:00:05");
});
test("isPostcode: .NET \\d is Unicode and $ allows a final newline", () => {
  assert.equal(isPostcode("12345"), true);
  assert.equal(isPostcode("123"), false);
  assert.equal(isPostcode("١٢٣٤"), true);
  assert.equal(isPostcode("12345\n"), true);
  assert.equal(isPostcode("1234\n\n"), false);
  assert.equal(isPostcode("12a45"), false);
});
