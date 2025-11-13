# 0001. Three-Tier Knowledge Architecture

Date: 2025-11-11

## Status

Accepted

## Context and Problem Statement

Need to manage project knowledge at different evolution rates while supporting AI-assisted development. Some knowledge is ephemeral (current tasks), some evolves (implementation patterns), and some is permanent (architectural decisions).

## Decision Drivers

- Knowledge evolves at different rates - not all information should be immutable
- AI assistants need structured, queryable working memory for current context
- Team needs auditable, version-controlled documentation
- Structure should emerge organically rather than being forced upfront

## Considered Options

- Current approach (detailed in Decision Outcome)
- Alternative approaches were evaluated during design phase

## Decision Outcome

Chosen option: "Implement three-tier architecture: KnowledgeGraph (ephemeral working memory), Zettels (evolving insights), ADRs (immutable decisions)"

### Consequences

**Positive:**

- Clear separation of concerns with appropriate persistence strategies per tier
- AI maintains context without polluting git history with ephemeral data
- Supports both rapid iteration (Zettels) and stability (ADRs)

**Negative:**

- Learning curve for team to understand when to use each tier
- Requires discipline to promote knowledge to appropriate tier

## Links

- Related ADRs: See other decisions in this directory
- Implementation: `docs/zettels/` for implementation patterns
