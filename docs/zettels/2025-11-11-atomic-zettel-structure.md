# Atomic Zettel Structure Pattern

**Date:** 2025-11-11
**Tags:** #atomic #zettel #structure

## Context

Zettels should capture single concepts to maximize reusability and enable effective linking

## Insight

One zettel = one insight. Use links to connect related concepts instead of combining them into larger documents.

## Implementation

**Zettel Template Structure:**

```markdown
# [Descriptive Title - Single Concept]

**Context:** When/why this insight emerged

**Insight:** Core understanding (1-3 sentences)

**Implementation:**
- Concrete examples
- Code snippets
- Configuration patterns

**Trade-offs:**
Pros:
- When to use
- Benefits

Cons:
- When to avoid
- Limitations

**Links:**
- Related zettels
- Referenced ADRs
- Code locations
```

**Atomic Test:** Can this zettel be reused in a different context? If no, it's too specific. Can it be split? If yes, it's not atomic.

**Example:**
- ✅ Good: "JWT Token Refresh Strategy"
- ❌ Bad: "Authentication System" (too broad)
- ❌ Bad: "JWT Refresh for User Login API" (too specific)

## Trade-offs

**Pros:**
- Maximum reusability across projects
- Clear linking structure emerges
- Easy to update single concept without side effects
- AI can suggest relevant zettels accurately

**Cons:**
- More files to manage
- Requires discipline to avoid scope creep
- Initial effort to decompose knowledge atomically

## Links

- ADR: [0004. Zettelkasten for Evolving Knowledge](../decisions/0004-zettelkasten-for-evolving-knowledge.md)
- Zettel: [Structure Notes Emergence Pattern](20251111-structure-notes-emergence.md)
- External: [Zettelkasten Method](https://zettelkasten.de/introduction/)
