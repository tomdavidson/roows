# 0006. Specialized AI Modes for Development Phases

Date: 2025-11-11

## Status

Accepted

## Context and Problem Statement

Different development tasks (architecture, coding, testing, security) require different AI behaviors, constraints, and expertise areas. General-purpose prompts produce mediocre results.

## Decision Drivers

- Focused AI behavior produces higher quality results than general-purpose
- Domain-specific modes (Security, DevOps, TDD) provide expert-level assistance
- Boomerang mode orchestrates complex multi-phase tasks across specialists
- Reduces cognitive load by codifying best practices in mode definitions
- Separates concerns - each mode has clear responsibilities

## Considered Options

- Current approach (detailed in Decision Outcome)
- Alternative approaches were evaluated during design phase

## Decision Outcome

Chosen option: "Implement 14 specialized SPARC modes with custom instructions and Boomerang orchestrator mode"

### Consequences

**Positive:**

- Higher quality AI assistance tailored to specific domain needs
- Complex tasks delegated to appropriate specialists automatically
- Best practices encoded in modes rather than repeated in prompts

**Negative:**

- Team must learn when to use which mode (mitigated by Ask mode)
- Maintenance overhead for 14 mode definition files

## Links

- Related ADRs: See other decisions in this directory
- Implementation: `docs/zettels/` for implementation patterns
