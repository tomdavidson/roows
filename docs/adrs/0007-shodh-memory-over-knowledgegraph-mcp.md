# ADR-0007: Shodh-Memory over KnowledgeGraph MCP

## Status
Accepted

## Context

ZFlow's working memory layer (Tier 1) was originally implemented with `knowledgegraph-mcp`, a simple entity-relation store. As we expand to multi-client usage (Roo, LibreChat, Perplexity via mcp-superassistant), we need:

- Richer memory types beyond generic entities
- Cross-session persistence with intelligent decay
- Semantic + graph-aware retrieval
- Shared todo/task management for design→implementation handoffs
- Single backend serving multiple MCP clients

`knowledgegraph-mcp` stores entities and relations but lacks:
- Memory consolidation and importance scoring
- Built-in experience types (Decision, Learning, Error, Discovery)
- Spreading activation retrieval
- Task management integration

## Decision

Replace `knowledgegraph-mcp` with `shodh-memory` as the working memory substrate.

Shodh provides:
- **3-tier cognitive architecture**: working → session → long-term memory
- **Experience types**: Conversation, Decision, Learning, Error, Discovery, Pattern
- **Graph-aware retrieval**: Spreading activation over extracted entities, not just vector similarity
- **Consolidation**: Hebbian learning, activation decay, importance scoring
- **Integrated todos**: GTD-style task management with projects, contexts, priorities
- **Multi-tenant**: User/project isolation via ID scheme

## Consequences

### Positive
- Richer working memory with semantic types
- Cross-client task handoffs (Perplexity design → Roo implementation)
- Better retrieval via spreading activation + embeddings
- Single source of truth for memory across all MCP clients
- Future Clairvex integration has better substrate

### Negative
- Migration: existing knowledgegraph data needs export/import
- Dependency: Shodh is newer, less battle-tested than simple KG
- Complexity: more features = more to understand

### Neutral
- ADR/Zettel promotion workflow unchanged (still markdown files)
- MCP interface similar; mostly config change in `.roo/mcp.json`

## Implementation

1. Update `.roo/mcp.json`:
```json
{
  "shodh-memory": {
    "command": "npx",
    "args": ["-y", "@shodh/memory-mcp"],
    "env": {
      "SHODH_DATA_DIR": "~/.shodh",
      "SHODH_DEFAULT_USER": "tom"
    }
  }
}
```

2. Use consistent ID scheme: `user:tom`, `domain:code|legal`, `project:{name}`

3. Update system prompts to use Shodh tool names (`remember`, `recall`, `add_todo`, etc.)

## Links
- Supersedes: [ADR-0003](0003-knowledgegraph-mcp-over-context-portal.md)
- Related: [AI Working Memory Strategy](../zettels/20251111-ai-working-memory-strategy.md)

---
Date: 2026-01-24
Deciders: Tom, AI Assistant (Perplexity)
Source: mcp-superassistant
