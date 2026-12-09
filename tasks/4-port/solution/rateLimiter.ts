export class TokenBucketRateLimiter {
  private buckets = new Map<string, { tokens: number; last: number }>();
  private capacity: number; private refill: number; private now: () => number;
  constructor(capacity: number, refill: number, now: () => number = Date.now) {
    this.capacity = capacity; this.refill = refill; this.now = now;
    if (capacity <= 0 || refill <= 0) throw new RangeError("bad");
  }
  private fill(key: string) {
    const n = this.now();
    let b = this.buckets.get(key);
    if (!b) { b = { tokens: this.capacity, last: n }; this.buckets.set(key, b); return b; }
    const el = (n - b.last) / 1000;
    if (el > 0) { b.tokens = Math.min(this.capacity, b.tokens + el * this.refill); b.last = n; }
    return b;
  }
  tryAcquire(key: string, cost = 1) {
    if (cost <= 0 || cost > this.capacity) throw new RangeError("cost");
    const b = this.fill(key); if (b.tokens < cost) return false; b.tokens -= cost; return true;
  }
  remaining(key: string) { return Math.floor(this.fill(key).tokens); }
  retryAfter(key: string, cost = 1) {
    if (cost <= 0 || cost > this.capacity) throw new RangeError("cost");
    const b = this.fill(key); if (b.tokens >= cost) return 0; return ((cost - b.tokens) / this.refill) * 1000;
  }
  reset(key: string) { this.buckets.delete(key); }
}
