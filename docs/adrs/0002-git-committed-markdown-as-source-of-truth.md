# 0002. Git-Committed Markdown as Source of Truth

Date: 2025-11-11

## Status

Accepted

## Context and Problem Statement

Need project knowledge to be auditable, portable, and team-accessible across tool changes. Proprietary formats and databases lock knowledge into specific tools.

## Decision Drivers

- Human-readable format enables manual editing and code review
- Survives tool changes and remains portable across platforms
- Version control provides auditability and collaboration features
- Compatible with existing developer workflows (git, pull requests)
- No vendor lock-in or proprietary database dependencies

## Considered Options

- Current approach (detailed in Decision Outcome)
- Alternative approaches were evaluated during design phase

## Decision Outcome

Chosen option: "All permanent project knowledge (ADRs and Zettels) lives in git-committed markdown files"

### Consequences

**Positive:**

- Knowledge survives AI tool migrations and platform changes
- Standard git workflows for collaboration (branches, PRs, reviews)
- Text-based format works with all developer tools

**Negative:**

- Requires discipline to maintain markdown consistency
- Binary assets (images, diagrams) need separate handling

## Links

- Related ADRs: See other decisions in this directory
- Implementation: `docs/zettels/` for implementation patterns
