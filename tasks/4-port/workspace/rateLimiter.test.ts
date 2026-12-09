import { test } from "node:test";
import assert from "node:assert/strict";
import { TokenBucketRateLimiter } from "./rateLimiter.ts";

function clock(start = 1_000_000) {
  let t = start;
  return { now: () => t, advance: (ms: number) => { t += ms; } };
}

test("bucket starts full and drains", () => {
  const c = clock();
  const l = new TokenBucketRateLimiter(3, 1, c.now);
  assert.equal(l.tryAcquire("a"), true);
  assert.equal(l.tryAcquire("a"), true);
  assert.equal(l.tryAcquire("a"), true);
  assert.equal(l.tryAcquire("a"), false);
});

test("keys are independent", () => {
  const c = clock();
  const l = new TokenBucketRateLimiter(1, 1, c.now);
  assert.equal(l.tryAcquire("a"), true);
  assert.equal(l.tryAcquire("b"), true);
  assert.equal(l.tryAcquire("a"), false);
});

test("refills over time and caps at capacity", () => {
  const c = clock();
  const l = new TokenBucketRateLimiter(2, 2, c.now);
  l.tryAcquire("a", 2);
  assert.equal(l.tryAcquire("a"), false);
  c.advance(500);
  assert.equal(l.tryAcquire("a"), true);
  assert.equal(l.tryAcquire("a"), false);
  c.advance(60_000);
  assert.equal(l.remaining("a"), 2);
});

test("remaining floors fractional tokens", () => {
  const c = clock();
  const l = new TokenBucketRateLimiter(5, 1, c.now);
  l.tryAcquire("a", 5);
  c.advance(1500);
  assert.equal(l.remaining("a"), 1);
});

test("retryAfter in milliseconds", () => {
  const c = clock();
  const l = new TokenBucketRateLimiter(4, 2, c.now);
  assert.equal(l.retryAfter("a"), 0);
  l.tryAcquire("a", 4);
  assert.equal(l.retryAfter("a"), 500);
  assert.equal(l.retryAfter("a", 3), 1500);
  c.advance(250);
  assert.equal(l.retryAfter("a"), 250);
});

test("reset restores a full bucket", () => {
  const c = clock();
  const l = new TokenBucketRateLimiter(2, 1, c.now);
  l.tryAcquire("a", 2);
  l.reset("a");
  assert.equal(l.remaining("a"), 2);
});

test("validation", () => {
  assert.throws(() => new TokenBucketRateLimiter(0, 1));
  assert.throws(() => new TokenBucketRateLimiter(1, 0));
  const l = new TokenBucketRateLimiter(2, 1);
  assert.throws(() => l.tryAcquire("a", 0));
  assert.throws(() => l.tryAcquire("a", 3));
  assert.throws(() => l.retryAfter("a", 3));
});

test("clock going backwards does not add tokens", () => {
  const c = clock();
  const l = new TokenBucketRateLimiter(2, 1, c.now);
  l.tryAcquire("a", 2);
  c.advance(-5000);
  assert.equal(l.tryAcquire("a"), false);
});
