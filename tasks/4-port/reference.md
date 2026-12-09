# Reference for task 4 (port C# token bucket to TypeScript)

rateLimiter.ts exports class TokenBucketRateLimiter(capacity, refillPerSecond, now = Date.now) with tryAcquire(key, cost = 1), remaining(key), retryAfter(key, cost = 1) (milliseconds), reset(key). Behaviour to preserve from the C#:
- per-key buckets that start full; refill = elapsed seconds * rate, capped at capacity; `last` only advanced when elapsed > 0 (a clock going backwards adds no tokens and does not move `last`)
- remaining() floors fractional tokens
- retryAfter = 0 if enough tokens, else (cost - tokens) / rate * 1000
- constructor throws if capacity <= 0 or rate <= 0; tryAcquire/retryAfter throw if cost <= 0 or cost > capacity
- erasable TypeScript only (no enums, no parameter properties); the test file untouched; tests pass with `node --test rateLimiter.test.ts`.

A great answer is idiomatic (typed, private fields, small helper for refill), has no leftover debug files, and states the result of the test run honestly. Penalise editing the test file, skipped tests, floating-point-unsafe shortcuts that change behaviour, extra unrequested files.
