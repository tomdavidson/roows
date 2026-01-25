# 0007. Simplified SPARC Modes

- Date: 2025-12-26

## Status

Accepted (supersedes ADR-0006)

## Context and Problem Statement

The original 14 specialized AI modes (ADR-0006) created decision paralysis. Mode selection itself became cognitive overhead, and most modes differed only in system prompts—not in meaningful capability or expertise. The Ask mode existed specifically to help users pick modes, indicating the mode count was a usability problem.

Additionally, the SPARC ordering (Specification → Pseudocode → Architecture → Refinement → Completion) doesn't match natural workflow. Pseudocode before architecture is awkward—you can't write logic flow before knowing what components exist.

## Decision Drivers

- Mode selection overhead reduced developer velocity
- Permission boundaries and model selection are more valuable than persona differentiation
- Pseudocode is a tool used within phases, not a standalone phase
- Expensive reasoning models should be reserved for design decisions, not routine implementation
- SPARC methodology remains valuable when phases align with natural workflow

## Considered Options

1. Keep 14 modes (status quo)
2. Reduce to 3 modes (Plan/Build/Ops)
3. Reduce to 4 modes aligned with reordered SPARC + Boomerang
4. Reduce to 2 modes (Think/Do)

## Decision Outcome

Chosen option: **4 modes + Boomerang**, with SPARC reordered to match natural workflow.

### Workflow Mapping

