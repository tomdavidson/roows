# Zettel Index

This is the main navigation hub for the project's zettelkasten (knowledge base).

## What are Zettels?

Zettels are atomic, linked notes that capture:
- Implementation patterns and techniques
- Technical discoveries and "gotchas"
- Code examples and configurations
- Insights that are too detailed for ADRs but too valuable to lose

Each zettel:
- Focuses on **one concept** (atomic)
- Links to related zettels (creating a knowledge graph)
- Can evolve as understanding improves
- Includes concrete examples and trade-offs

## Creating Zettels

Use the template: [template.md](template.md)

**Naming Convention:**
- Format: `YYYY-MM-DD-descriptive-title.md`
- Example: `2025-11-11-jwt-refresh-rotation.md`
- Date: When created (use ISO format with dashes)

**When to Create:**
- Pattern validated through implementation
- Technique worth remembering
- Gotcha/edge case discovered
- Configuration that took time to figure out

**AI Commands:**
```
"Create zettel about [topic]"
"Link this to related zettels"
```

## All Zettels (Chronological)

### 2026-01-24

- [Memory vs Knowledge Distinction](2026-01-24-memory-vs-knowledge-distinction.md) - Infinite memory ≠ on-the-fly knowledge; memory is raw log, knowledge is derived
- [Cross-Client MCP Configuration](2026-01-24-cross-client-mcp-configuration.md) - Same zflow workflow across Roo, LibreChat, Perplexity via prompts + MCP config

### 2025-11-11

- [Knowledge Promotion Workflow](20251111-knowledge-promotion-workflow.md) - How knowledge flows between tiers
- [Atomic Zettel Structure](20251111-atomic-zettel-structure.md) - Template and "one concept per zettel" pattern  
- [AI Working Memory Strategy](20251111-ai-working-memory-strategy.md) - How KnowledgeGraph MCP works
- [UMB Sync Pattern](20251111-umb-sync-pattern.md) - End-of-session sync ritual
- [Decision Matrix Pattern](20251111-decision-matrix-pattern.md) - Classification rules for knowledge
- [Structure Notes Emergence](20251111-structure-notes-emergence.md) - Reactive indexing strategy
- [MADR Template Usage](20251111-madr-template-usage.md) - How to use ADR template
- [Boomerang Delegation Pattern](20251111-boomerang-delegation-pattern.md) - Multi-mode orchestration workflow

## Structure Notes (Topic Indexes)

Structure notes organize related zettels by topic. They emerge naturally as clusters form (see [Structure Notes Emergence](20251111-structure-notes-emergence.md)).

### Workflow & Processes
- [Knowledge Promotion Workflow](20251111-knowledge-promotion-workflow.md)
- [UMB Sync Pattern](20251111-umb-sync-pattern.md)
- [Decision Matrix Pattern](20251111-decision-matrix-pattern.md)

### AI Integration
- [AI Working Memory Strategy](20251111-ai-working-memory-strategy.md)
- [Boomerang Delegation Pattern](20251111-boomerang-delegation-pattern.md)
- [Memory vs Knowledge Distinction](2026-01-24-memory-vs-knowledge-distinction.md)

### Multi-Client & Configuration
- [Cross-Client MCP Configuration](2026-01-24-cross-client-mcp-configuration.md)

### Documentation Patterns
- [Atomic Zettel Structure](20251111-atomic-zettel-structure.md)
- [MADR Template Usage](20251111-madr-template-usage.md)
- [Structure Notes Emergence](20251111-structure-notes-emergence.md)

---

**Tip:** Use your AI assistant to navigate: "Show me all zettels about [topic]" or "What patterns relate to [concept]?"
