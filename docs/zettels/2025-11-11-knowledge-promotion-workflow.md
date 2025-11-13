# Knowledge Promotion Workflow Pattern

**Date:** 2025-11-11
**Tags:** #knowledge #promotion #workflow

## Context

When working with AI assistance, need clear criteria for promoting working knowledge to permanent documentation

## Insight

Knowledge flows through stages: KnowledgeGraph (draft/exploration) → Zettel (validated insight) → ADR (significant decision). AI prompts promotion when thresholds reached.

## Implementation

**Stage 1: Working Memory (KnowledgeGraph)**
- AI captures exploration notes, draft ideas, task tracking
- Example: "Exploring JWT vs OAuth for authentication"
- Queryable but ephemeral

**Stage 2: Validated Insight (Zettel)**
- When pattern validated through implementation
- Example: "JWT refresh token rotation pattern prevents theft"
- Create zettel with context, implementation, trade-offs

**Stage 3: Architectural Decision (ADR)**
- When decision has broad system impact
- Example: "Use JWT for stateless authentication"
- Formalize as ADR with alternatives and rationale

**Promotion Triggers:**
- Zettel: Pattern used successfully, gotcha discovered, technique validated
- ADR: Technology selected, architecture pattern chosen, security model defined

## Trade-offs

**Pros:**
- Clear progression path prevents premature documentation
- AI can automate promotion suggestions based on rules
- Reduces cognitive load (don't decide where knowledge goes mid-work)

**Cons:**
- Requires discipline in fast-paced work
- Judgment calls needed for edge cases
- Can forget to promote if not using UMB command

## Links

- ADR: [0001. Three-Tier Knowledge Architecture](../decisions/0001-three-tier-knowledge-architecture.md)
- Zettel: [UMB Sync Pattern](2025-11-11-umb-sync-pattern.md)
- Zettel: [Decision Matrix Pattern](2025-11-11-decision-matrix-pattern.md)
