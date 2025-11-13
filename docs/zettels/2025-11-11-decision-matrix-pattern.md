# Decision Matrix for Knowledge Classification

**Date:** 2025-11-11
**Tags:** #decision #matrix #pattern

## Context

Team needs clear guidelines for determining what knowledge belongs in Zettel vs ADR vs KnowledgeGraph

## Insight

Use two dimensions to classify: Significance (how many components affected) and Mutability (how likely to change). Creates 3x2 decision matrix.

## Implementation

**Classification Matrix:**

| Type | Significance | Mutability | Examples |
|------|-------------|-----------|----------|
| **KnowledgeGraph** | Any | High (draft) | Current tasks, exploration notes, draft ideas |
| **Zettel** | Low-Medium | Medium | Implementation patterns, gotchas, configurations |
| **ADR** | High | Low (immutable) | Tech selection, architecture, security model |

**Decision Tree:**

1. **Is it done/validated?**
   - No → KnowledgeGraph
   - Yes → Continue

2. **Does it affect multiple components or set direction?**
   - Yes → ADR
   - No → Continue

3. **Is it a pattern/technique worth remembering?**
   - Yes → Zettel
   - No → Keep in KnowledgeGraph or discard

**Real Examples:**

- JWT vs OAuth decision:
  - KnowledgeGraph: Exploration notes, pros/cons list
  - Zettel: JWT refresh rotation implementation
  - ADR: Decision to use JWT for authentication

- Rate limiting implementation:
  - KnowledgeGraph: Research on algorithms, testing notes
  - Zettel: Redis-based rate limiter pattern
  - ADR: If it becomes system-wide standard (maybe)

- Bug fix for null pointer:
  - KnowledgeGraph: Debugging notes (temporary)
  - Zettel: Only if reveals broader pattern
  - ADR: No (too low significance)

## Trade-offs

**Pros:**
- Clear classification rules reduce decision paralysis
- AI can apply rules programmatically
- Prevents over-documentation (not everything is ADR-worthy)
- Enables proper knowledge flow through tiers

**Cons:**
- Edge cases still require judgment
- Rules may need refinement as team gains experience
- Can feel bureaucratic initially

## Links

- ADR: [0001. Three-Tier Knowledge Architecture](../decisions/0001-three-tier-knowledge-architecture.md)
- Zettel: [Knowledge Promotion Workflow](20251111-knowledge-promotion-workflow.md)
