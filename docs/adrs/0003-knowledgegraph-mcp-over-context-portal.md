# 0003. KnowledgeGraph MCP over Context-Portal

Date: 2025-11-11

## Status

Accepted

## Context and Problem Statement

Context-Portal requires heavy dependencies (NVIDIA embedding models, ~2GB), is project-local only, and ties us to specific AI client. Need lightweight, shared working memory.

## Decision Drivers

- Lightweight - no ML model dependencies, minimal resource footprint
- Shared across AI clients (Roo Code, LibreChat, Claude Desktop) via MCP protocol
- Project isolation via project_id parameter instead of separate databases
- Fuzzy search built-in for context retrieval
- Standard MCP protocol ensures interoperability and future-proofing

## Considered Options

- Current approach (detailed in Decision Outcome)
- Alternative approaches were evaluated during design phase

## Decision Outcome

Chosen option: "Use KnowledgeGraph MCP as AI working memory instead of Context-Portal"

### Consequences

**Positive:**

- Reduced resource requirements (no embedding models)
- Knowledge accessible across multiple AI tools seamlessly
- Easier setup and deployment (npx installation)

**Negative:**

- Global database instead of per-project (mitigated by project_id isolation)
- Different API from Context-Portal requires migration effort

## Links

- Related ADRs: See other decisions in this directory
- Implementation: `docs/zettels/` for implementation patterns
