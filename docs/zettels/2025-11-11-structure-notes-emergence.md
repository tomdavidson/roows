# Structure Notes Emergence Pattern

**Date:** 2025-11-11
**Tags:** #structure #notes #emergence

## Context

Zettelkasten needs navigability without forced hierarchy. How to organize without premature taxonomy?

## Insight

Create structure notes (topic indexes) reactively when zettel clusters emerge naturally (5-10 on same topic), not proactively. Let structure emerge from content.

## Implementation

**Emergence Strategy:**

**Phase 1: Flat Structure (0-10 zettels)**
- All zettels in docs/zettels/
- Single index.md lists all chronologically
- No topic grouping yet

**Phase 2: First Clusters (10-30 zettels)**
- AI identifies themes during weekly review
- Example: 7 authentication-related zettels
- Create authentication-index.md as structure note
- Lists and summarizes related zettels
- Main index.md links to structure notes

**Phase 3: Hierarchical Structure (30+ zettels)**
- Multiple structure notes emerge
- Example:
  - authentication-index.md
  - deployment-index.md
  - database-index.md
- Structure notes can link to each other
- Zettels remain flat (no folders)

**Structure Note Template:**

```markdown
# [Topic] Index

This structure note organizes zettels related to [topic].

## Overview
[1-2 sentence summary of topic's role in project]

## Core Concepts
- [Zettel](link.md) - Summary
- [Zettel](link.md) - Summary

## Patterns & Techniques
- [Zettel](link.md) - Summary

## Related Topics
- [Other Structure Note](link.md)
```

**AI Role:**
- Weekly: "Review zettels and suggest structure notes"
- AI clusters by keywords and links
- Suggests structure note when 5+ related zettels found

## Trade-offs

**Pros:**
- Organic structure based on actual content
- No premature taxonomy that becomes outdated
- AI can automate cluster detection
- Structure notes are themselves zettels (same format)

**Cons:**
- Navigation harder in early phases (< 10 zettels)
- Requires periodic review to identify clusters
- Judgment needed to define cluster boundaries

## Links

- ADR: [0004. Zettelkasten for Evolving Knowledge](../decisions/0004-zettelkasten-for-evolving-knowledge.md)
- Zettel: [Atomic Zettel Structure](2025-11-11-atomic-zettel-structure.md)
