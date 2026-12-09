const test = require("node:test");
const assert = require("node:assert/strict");
const { add, sum, multiply, divide } = require("./calc.js");

test("add", () => assert.equal(add(2, 3), 5));
test("multiply", () => assert.equal(multiply(4, 5), 20));
test("divide", () => assert.equal(divide(9, 3), 3));
test("divide by zero", () => assert.throws(() => divide(1, 0), (e) => e instanceof RangeError && e.message === "Division by zero"));
test("sum plain", () => assert.equal(sum([1, 2, 3]), 6));
test("sum ignores junk", () => assert.equal(sum([1, "2", null, NaN, 4, undefined, Infinity]), 5));
