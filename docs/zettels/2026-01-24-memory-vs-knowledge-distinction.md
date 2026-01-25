# Memory vs Knowledge Distinction

External memory and on-the-fly knowledge building solve related but different problems. Memory gives agents an unbounded log of experience; knowledge building transforms that log into stable, structured, reusable artifacts.

## Context

When evaluating tools like Supermemory, Shodh, MemGPT, or planning systems like Clairvex, the memory/knowledge distinction clarifies what each layer should do.

## The Distinction

| Aspect | Memory | Knowledge |
|--------|--------|-----------|
| What it stores | Raw episodes, events, observations | Derived facts, patterns, rules, schemas |
| Mutability | Append-mostly, decays over time | Updated when understanding changes |
| Retrieval | "What happened?" / "What did I see?" | "What is true?" / "How does X work?" |
| Structure | Embeddings + temporal/entity links | Graphs, ontologies, normalized facts |
| Example | "User prefers TypeScript" (observed) | "TypeScript config pattern" (synthesized) |

## Implications for Architecture

**Memory layer** (Shodh, Supermemory):
- Store everything, retrieve selectively
- Importance scoring and decay handle unbounded growth
- Graph links between entities emerge from extraction
- Answers: "What context do I need for this task?"

**Knowledge layer** (Clairvex, future):
- Synthesize patterns across memories
- Evaluate consistency and confidence
- Maintain canonical facts vs uncertain hypotheses
- Answers: "What should I believe? How confident am I?"

## Practical Rule

> Memory is what you *saw*. Knowledge is what you *concluded*.

Shodh provides memory + proto-knowledge (auto-extracted KG). True knowledge building requires a reasoning layer that:
1. Detects patterns across episodes
2. Writes back derived artifacts
3. Evaluates truth/confidence
4. Maintains consistency

## Related
- [[AI Working Memory Strategy](20251111-ai-working-memory-strategy.md)
- [ADR-0007](../adrs/0007-shodh-memory-over-knowledgegraph-mcp.md)
- Future: Clairvex architecture

---
Created: 2026-01-24
Tags: #memory #knowledge #architecture #clairvex
Source: mcp-superassistant
