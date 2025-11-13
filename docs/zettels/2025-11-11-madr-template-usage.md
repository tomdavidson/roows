# MADR Template for ADR Consistency

**Date:** 2025-11-11
**Tags:** #madr #template #usage

## Context

ADRs need consistent structure for team readability and tooling compatibility

## Insight

MADR (Markdown Any Decision Record) provides comprehensive template that AI can populate from discussion context. Standardizes format while allowing flexibility.

## Implementation

**MADR Sections:**

1. **Title & Metadata**
   - Number: Sequential (0001, 0002, ...)
   - Title: Short problem + solution
   - Date: Decision date
   - Status: Proposed → Accepted → Deprecated/Superseded

2. **Context**
   - Problem statement (2-3 sentences)
   - Why decision needed

3. **Decision Drivers**
   - Forces, concerns, requirements
   - Bullet list

4. **Considered Options**
   - All alternatives evaluated
   - Not just chosen option

5. **Decision Outcome**
   - Chosen option + justification
   - Consequences (positive + negative)

6. **Pros/Cons of Options** (optional)
   - Detailed comparison
   - Arguments for each option

7. **Links**
   - Related ADRs
   - Supersedes/Superseded by
   - Implementation references

**AI Workflow:**

```
Developer: "We need to decide on authentication method"
AI: [Logs exploration to KnowledgeGraph]

[Discussion happens, options evaluated]

Developer: "Let's go with JWT"
AI: "This seems like an ADR. Draft decision record?"

Developer: "Yes"
AI: [Extracts from KnowledgeGraph]
   - Context: From initial discussion
   - Options: JWT, OAuth, Session cookies (all explored)
   - Drivers: From requirements conversation
   - Decision: JWT (current consensus)
   - Consequences: Identified trade-offs

[AI drafts ADR following MADR template]

Developer: [Reviews, edits, approves]
AI: [Commits as 0007-jwt-authentication.md]
```

**Template Location:**
- `docs/decisions/template.md`
- Copy for new ADRs
- AI references for structure

## Trade-offs

**Pros:**
- Consistent format across all ADRs
- Comprehensive sections ensure nothing missed
- AI can auto-populate from context
- Industry standard (compatible with tools)

**Cons:**
- Can feel bureaucratic for small decisions
- Requires discipline to complete all sections
- Template may be overkill for simple choices

## Links

- ADR: [0005. Immutable ADRs for Decisions](../decisions/0005-immutable-adrs-for-decisions.md)
- External: [MADR Project](https://adr.github.io/madr/)
- Template: [docs/decisions/template.md](../decisions/template.md)
