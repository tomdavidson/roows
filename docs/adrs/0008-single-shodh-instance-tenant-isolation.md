# ADR-0008: Single Shodh Instance with Tenant Isolation

## Status
Accepted

## Context

With Shodh-memory as the working memory substrate (ADR-0007), we must decide how to handle multiple domains (code projects vs legal work) and multiple MCP clients (Roo, LibreChat, Perplexity).

Options considered:
1. **Separate instances**: Different Shodh servers for code vs legal
2. **Single instance, tenant isolation**: One Shodh backend with ID-based separation
3. **Single instance, no isolation**: Everything in one pool

Constraints:
- Legal work may have different retention/privacy requirements
- Cross-project learning is valuable (patterns transfer)
- Operational simplicity matters (one thing to run, backup, upgrade)
- Future Clairvex layer needs unified access

## Decision

Use **single Shodh instance with tenant isolation via ID conventions**.

### ID Scheme
```
user:{username}          # Global identity (tom)
domain:{code|legal}      # High-level separation
project:{project-name}   # Workspace-level (zflow, custody-case)
```

Every memory/todo includes these in metadata, enabling:
- Default queries scoped to current project
- Cross-project queries within a domain
- Full cross-domain queries when explicitly requested

### Separation Enforcement
- Prompt-level: System prompts default to current project scope
- Query-level: Always pass project filter unless user asks for broader search
- No hard technical barrier (single DB), but consistent conventions

## Consequences

### Positive
- Single server to manage, backup, upgrade
- Cross-project pattern discovery when useful
- Simpler MCP config (same server for all clients)
- Clairvex can reason across entire knowledge base

### Negative
- No hard air-gap between legal and code (if compliance requires, revisit)
- Requires discipline in ID tagging
- Misconfigured queries could leak context across domains

### Neutral
- Can split to separate instances later if needed (ID scheme supports it)
- Backup/restore operates on entire store

## Implementation

1. Configure single Shodh server in all MCP clients
2. System prompts inject project context:
   ```
   Current project: zflow
   Domain: code
   ```
3. Tool calls include metadata:
   ```json
   {
     "content": "...",
     "metadata": {
       "user": "tom",
       "domain": "code",
       "project": "zflow"
     }
   }
   ```
4. Queries default to project scope, broaden only on request

## Links
- Depends on: [ADR-0007](0007-shodh-memory-over-knowledgegraph-mcp.md)
- Related: [Cross-Client MCP Configuration](../zettels/2026-01-24-cross-client-mcp-configuration.md)

---
Date: 2026-01-24
Deciders: Tom, AI Assistant (Perplexity)
Source: mcp-superassistant
