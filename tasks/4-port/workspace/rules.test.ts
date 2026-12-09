// Visible smoke tests. The port is also checked against a larger hidden test suite.
import { test } from "node:test";
import assert from "node:assert";
import { loyaltyDiscount, shortCode, parseQuantity, isPostcode } from "./rules.ts";

test("loyalty tiers", () => assert.deepStrictEqual([6, 3].map(loyaltyDiscount), [10, 5]));
test("short code", () => assert.equal(shortCode({ id: "cust-11111", name: "Marlow", loyaltyYears: 2, region: "West" }), "MAR1111"));
test("quantity", () => assert.equal(parseQuantity("12"), 12));
test("postcode", () => assert.equal(isPostcode("80331"), true));
