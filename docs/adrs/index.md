# Architecture Decision Records

This directory contains Architecture Decision Records (ADRs) for the ZFlow project.

## What is an ADR?

An ADR documents a significant architectural decision made on the project, along with its context and consequences. ADRs are:

- **Immutable**: Once accepted, they are never modified (only superseded)
- **Numbered**: Sequential IDs provide chronological order
- **Formatted**: Following MADR (Markdown Any Decision Record) template
- **Permanent**: Git-committed for team reference

## When to Create an ADR

Create an ADR for decisions that:
- Select technologies (databases, frameworks, languages)
- Define architectural patterns (microservices, event sourcing)
- Establish infrastructure approaches (cloud providers, deployment)
- Set security models (authentication, authorization)
- Impact multiple components or the entire system
- Require team consensus or stakeholder approval

## ADR List

- [0001. Three-Tier Knowledge Architecture](0001-three-tier-knowledge-architecture.md)
- [0002. Git-Committed Markdown as Source of Truth](0002-git-committed-markdown-as-source-of-truth.md)
- [0003. KnowledgeGraph MCP over Context-Portal](0003-knowledgegraph-mcp-over-context-portal.md)
- [0004. Zettelkasten Method for Evolving Knowledge](0004-zettelkasten-for-evolving-knowledge.md)
- [0005. Immutable ADRs for Architectural Decisions](0005-immutable-adrs-for-decisions.md)
- [0006. Specialized AI Modes for Development Phases](0006-specialized-ai-modes.md)
- [0007. Shodh-Memory over KnowledgeGraph MCP](0007-shodh-memory-over-knowledgegraph-mcp.md) *(supersedes 0003)*
- [0008. Single Shodh Instance with Tenant Isolation](0008-single-shodh-instance-tenant-isolation.md)

## Creating New ADRs

1. Copy `template.md` to new file: `NNNN-descriptive-title.md`
2. Use next available sequential number (0009)
3. Fill in all sections of the template
4. Set Status to "Proposed" initially
5. After team review, update Status to "Accepted"
6. Commit to git

The AI assistant can draft ADRs for you:
```
"Draft ADR for [decision description]"
```

## Superseding ADRs

When a decision is reversed:
1. Create new ADR with updated decision
2. Update old ADR Status to "Superseded by ADR-XXXX"
3. Link new ADR to old one in Links section
4. Never delete or modify the old ADR content

## Template

See [template.md](template.md) for the MADR template used for all ADRs.
