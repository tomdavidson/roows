# 0005. Immutable ADRs for Architectural Decisions

Date: 2025-11-11

## Status

Accepted

## Context and Problem Statement

Need permanent record of significant architectural decisions with rationale preserved for future reference. Editing historical decisions loses context.

## Decision Drivers

- Immutability preserves historical context and decision rationale
- Sequential numbering provides chronological trace of project evolution
- MADR (Markdown Any Decision Record) template is industry-standard
- Prevents decision rationale from being lost or rewritten over time
- Separates significant architectural decisions from implementation details

## Considered Options

- Current approach (detailed in Decision Outcome)
- Alternative approaches were evaluated during design phase

## Decision Outcome

Chosen option: "Use immutable, numbered ADRs following MADR template in docs/decisions/"

### Consequences

**Positive:**

- Clear historical record of why decisions were made
- New team members can understand project evolution chronologically
- Prevents revisiting already-decided questions

**Negative:**

- Immutability means mistakes can't be edited (only superseded)
- Determining ADR-worthy significance requires judgment and experience

## Links

- Related ADRs: See other decisions in this directory
- Implementation: `docs/zettels/` for implementation patterns
