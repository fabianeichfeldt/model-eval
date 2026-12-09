using System;
using System.Collections.Generic;

namespace Limiting;

/// <summary>Per-key token bucket. Buckets start full.</summary>
public class TokenBucketRateLimiter
{
    private readonly int _capacity;
    private readonly double _refillPerSecond;
    private readonly Func<DateTime> _now;
    private readonly Dictionary<string, Bucket> _buckets = new();

    private sealed class Bucket
    {
        public double Tokens;
        public DateTime Last;
    }

    public TokenBucketRateLimiter(int capacity, double refillPerSecond, Func<DateTime>? now = null)
    {
        if (capacity <= 0) throw new ArgumentOutOfRangeException(nameof(capacity));
        if (refillPerSecond <= 0) throw new ArgumentOutOfRangeException(nameof(refillPerSecond));
        _capacity = capacity;
        _refillPerSecond = refillPerSecond;
        _now = now ?? (() => DateTime.UtcNow);
    }

    private Bucket Refill(string key)
    {
        var now = _now();
        if (!_buckets.TryGetValue(key, out var b))
        {
            b = new Bucket { Tokens = _capacity, Last = now };
            _buckets[key] = b;
            return b;
        }
        var elapsed = (now - b.Last).TotalSeconds;
        if (elapsed > 0)
        {
            b.Tokens = Math.Min(_capacity, b.Tokens + elapsed * _refillPerSecond);
            b.Last = now;
        }
        return b;
    }

    public bool TryAcquire(string key, int cost = 1)
    {
        if (cost <= 0 || cost > _capacity) throw new ArgumentOutOfRangeException(nameof(cost));
        var b = Refill(key);
        if (b.Tokens < cost) return false;
        b.Tokens -= cost;
        return true;
    }

    public double Remaining(string key) => Math.Floor(Refill(key).Tokens);

    public TimeSpan RetryAfter(string key, int cost = 1)
    {
        if (cost <= 0 || cost > _capacity) throw new ArgumentOutOfRangeException(nameof(cost));
        var b = Refill(key);
        if (b.Tokens >= cost) return TimeSpan.Zero;
        var missing = cost - b.Tokens;
        return TimeSpan.FromSeconds(missing / _refillPerSecond);
    }

    public void Reset(string key) => _buckets.Remove(key);
}
