# AI Working Memory Strategy

**Date:** 2025-11-11
**Tags:** #ai #working #memory #strategy

## Context

AI assistants need context persistence across sessions without cluttering git with ephemeral data

## Insight

Separate ephemeral working memory (KnowledgeGraph) from permanent docs. AI loads context at session start, tracks work in structured nodes, promotes validated knowledge to git.

## Implementation

**Session Start:**
```javascript
// AI loads project context
open_nodes(['product_context', 'active_context', 'architecture_overview'])
```

**During Work:**
```javascript
// Track progress
add_observation({
  node: 'active_context',
  content: 'Implementing JWT refresh rotation',
  metadata: { status: 'in-progress' }
})

// Draft insights
add_observation({
  node: 'potential_zettels',
  content: 'Token rotation prevents theft even if intercepted',
  metadata: { validated: false }
})
```

**Session End (UMB):**
```javascript
// Review and promote
query_observations({ node: 'potential_zettels', metadata: { validated: true } })
// → Create zettels for validated insights
// → Update active_context
// → Commit to git
```

**Node Structure:**
- `product_context`: What we're building
- `active_context`: Current work focus
- `architecture_overview`: System design summary
- `potential_zettels`: Draft insights awaiting validation
- `task_tracking`: Sprint/milestone progress

## Trade-offs

**Pros:**
- AI remembers context across days/weeks
- No git noise from work-in-progress notes
- Queryable structure (fuzzy search)
- Project-isolated via project_id parameter

**Cons:**
- Not shared with team (by design)
- Requires explicit promotion to share knowledge
- Database corruption loses working memory (rare)

## Links

- ADR: [0003. KnowledgeGraph MCP over Context-Portal](../decisions/0003-knowledgegraph-mcp-over-context-portal.md)
- Zettel: [UMB Sync Pattern](2025-11-11-umb-sync-pattern.md)
- Zettel: [Knowledge Promotion Workflow](2025-11-11-knowledge-promotion-workflow.md)
