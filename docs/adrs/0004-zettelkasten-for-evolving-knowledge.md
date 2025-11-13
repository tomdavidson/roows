# 0004. Zettelkasten Method for Evolving Knowledge

Date: 2025-11-11

## Status

Accepted

## Context and Problem Statement

Need to capture atomic insights and implementation patterns that evolve as understanding deepens. Traditional hierarchical documentation forces premature structure.

## Decision Drivers

- Atomic notes (one concept per zettel) prevent conflating separate ideas
- Links between zettels create emergent knowledge graph structure
- Allows notes to evolve as understanding improves without breaking references
- Proven method for knowledge management in academic and research contexts
- AI can suggest connections and create structure notes as patterns emerge

## Considered Options

- Current approach (detailed in Decision Outcome)
- Alternative approaches were evaluated during design phase

## Decision Outcome

Chosen option: "Use Zettelkasten method with atomic, linked, timestamped notes in docs/zettels/"

### Consequences

**Positive:**

- Organic knowledge graph structure emerges from actual connections
- Implementation details too granular for ADRs have appropriate home
- Easy to update individual concepts without cascade effects

**Negative:**

- Requires discipline to keep notes truly atomic
- Can become overwhelming without regular review and structure notes

## Links

- Related ADRs: See other decisions in this directory
- Implementation: `docs/zettels/` for implementation patterns
