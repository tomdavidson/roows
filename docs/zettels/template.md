# [Descriptive Title - Single Concept]

**Date:** YYYY-MM-DD
**Tags:** #topic1 #topic2 #topic3

## Context

[When and why did this insight emerge? What problem were you solving? What was the situation?]

[Example: "While implementing rate limiting for the API, discovered that naive in-memory counters don't work in distributed systems."]

## Insight

[The core understanding or discovery. Keep this to 1-3 sentences. This is the "aha!" moment.]

[Example: "Rate limiting in distributed systems requires shared state. Redis with TTL-based keys provides atomic increment operations and automatic cleanup."]

## Implementation

[Concrete examples, code snippets, configuration patterns, or step-by-step instructions]

[Example:
```python
import redis

def check_rate_limit(user_id: str, max_requests: int = 100, window_seconds: int = 60):
    key = f"rate_limit:{user_id}"
    pipe = redis_client.pipeline()
    pipe.incr(key)
    pipe.expire(key, window_seconds)
    current_count, _ = pipe.execute()
    return current_count <= max_requests
```

Key points:
- Use Redis INCR for atomic operations
- Set TTL to window size for automatic cleanup
- Key format: `rate_limit:{identifier}`
]

## Trade-offs

**Pros:**
- [When to use this pattern/technique]
- [Benefits and advantages]
- [Scenarios where it excels]

**Cons:**
- [When to avoid this pattern/technique]
- [Limitations and drawbacks]
- [Alternative approaches to consider]

[Example:
**Pros:**
- Atomic operations prevent race conditions
- Automatic cleanup via Redis TTL
- Horizontally scalable (shared state)
- Simple implementation

**Cons:**
- Requires Redis infrastructure
- Network latency on every request
- Redis becomes single point of failure
- Consider token bucket for more sophisticated limiting
]

## Links

[Link to related zettels, ADRs, code files, or external resources]

[Example:
- Related Zettel: [Redis Configuration Pattern](2025-11-10-redis-configuration.md)
- Related ADR: [0008. Redis for Distributed State](../decisions/0008-redis-for-distributed-state.md)
- Code: `src/middleware/rate_limiter.py`
- External: [Redis Rate Limiting Patterns](https://redis.io/docs/manual/patterns/rate-limiter/)
]

---

## Notes

- Keep zettels atomic (one concept only)
- Use descriptive titles that work out of context
- Link generously to create knowledge graph
- Update as understanding evolves
- Tag consistently for discoverability
