# Memory Provider: Shodh

**Implements:** `.zflow/core/architecture.md` abstract memory interface

---

## Overview

- **Type:** Shodh Memory MCP
- **Storage:** `~/.shodh/` (SQLite + embeddings)
- **Features:** 3-tier cognitive architecture, spreading activation, Hebbian learning

---

## Interface Mapping

| Abstract | Shodh Tool | Notes |
|----------|------------|-------|
| `memory.store()` | `remember` | Stores experience with type and metadata |
| `memory.recall()` | `recall` | Semantic search + graph traversal |
| `memory.update()` | `update_memory` | Modify content or metadata |
| `memory.list()` | `list_memories` | Filter by type, project, status |

---

## MCP Configuration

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

---

## Experience Types

Shodh categorizes memories by cognitive type:

| Type | ZFlow Usage | Example |
|------|-------------|---------|
| `Conversation` | Session context | "User asked about rate limiting" |
| `Decision` | Choices made | "Chose Redis over Memcached" |
| `Learning` | Validated insights | "TTL pattern prevents memory leaks" |
| `Error` | Gotchas, dead ends | "Don't use sync calls in async context" |
| `Discovery` | Novel findings | "This library supports streaming" |
| `Pattern` | Recurring solutions | "Repository pattern for data access" |

---

## Tool Usage

### remember(content, type, metadata)

**Store new memory:**

```javascript
remember({
  content: "Redis sorted sets perfect for sliding window rate limiting",
  type: "Learning",
  metadata: {
    user: "tom",
    project: "zflow",
    domain: "code",
    validated: false,
    tags: ["redis", "rate-limiting"]
  }
})
```

### recall(query, filters)

**Semantic search with filters:**

```javascript
// Find validated learnings for current project
recall({
  query: "rate limiting patterns",
  filters: {
    project: "zflow",
    type: "Learning",
    validated: true
  },
  limit: 10
})

// Get recent context
recall({
  filters: {
    project: "zflow",
    recent: true
  },
  limit: 5
})
```

### update_memory(id, updates)

**Modify existing memory:**

```javascript
// Mark as validated
update_memory({
  id: "mem_abc123",
  updates: {
    validated: true,
    tags: ["pattern", "redis", "performance"]
  }
})

// Mark as archived (after UMB promotion)
update_memory({
  id: "mem_abc123",
  updates: {
    archived: true,
    promoted_to: "zettel",
    file_path: "docs/zettels/2026-01-24-redis-rate-limiting.md"
  }
})
```

### list_memories(filters)

**List by criteria:**

```javascript
// Ready for UMB
list_memories({
  project: "zflow",
  validated: true,
  archived: false
})

// All decisions
list_memories({
  project: "zflow",
  type: "Decision"
})
```

---

## Todo Integration

Shodh includes GTD-style task management:

### add_todo(task)

```javascript
add_todo({
  title: "Implement rate limiter middleware",
  project: "zflow",
  context: "@code",
  priority: "high",
  notes: "Use sliding window algorithm per ADR-0012"
})
```

### list_todos(filters)

```javascript
list_todos({
  project: "zflow",
  context: "@code",
  status: "pending"
})
```

### complete_todo(id)

```javascript
complete_todo({id: "todo_xyz789"})
```

---

## Project/Domain Isolation

**ID Scheme (per ADR-0008):**

```
user: tom              # Global identity
domain: code | legal   # High-level separation
project: zflow         # Workspace
```

**Always include in metadata:**

```javascript
metadata: {
  user: "tom",
  domain: "code",
  project: "zflow"
}
```

**Default queries scoped to current project.** Cross-project only when explicit.

---

## Cognitive Features

### Spreading Activation

Recall doesn't just do vector similarity - it traverses entity relationships:

```
Query: "authentication"
  → Finds memories mentioning auth
  → Follows links to JWT, OAuth, session memories
  → Returns contextually related cluster
```

### Importance Decay

Memories have activation levels that decay over time. Frequently accessed or explicitly validated memories stay prominent.

### Consolidation

Shodh can consolidate related memories into higher-level patterns. Use `consolidate()` periodically or let it run automatically.

---

## ZFlow Workflows

### Session Start

```javascript
const context = await recall({
  filters: {project: 'zflow', recent: true},
  limit: 10
})
// Display summary to user
```

### During Work

```javascript
// Capture observation
await remember({
  content: insight,
  type: 'Learning',
  metadata: {project: 'zflow', validated: false}
})

// Mark validated
await update_memory({id, updates: {validated: true}})
```

### UMB Promotion

```javascript
// Get promotable content
const ready = await list_memories({
  project: 'zflow',
  validated: true,
  archived: false
})

// After creating zettels/ADRs
for (const mem of promoted) {
  await update_memory({
    id: mem.id,
    updates: {archived: true, promoted_to: 'zettel'}
  })
}
```

---

## Error Handling

| Condition | Response |
|-----------|----------|
| Shodh unavailable | Fall back to session-only memory; warn user |
| Query returns empty | Report no results; suggest broader query |
| Update fails | Retry once; report if persistent |

---

## Migration from KnowledgeGraph

**Mapping:**

| KnowledgeGraph | Shodh |
|----------------|-------|
| `add_observation()` | `remember()` |
| `query_observations()` | `recall()` / `list_memories()` |
| `update_observation()` | `update_memory()` |
| `open_nodes()` | `recall({recent: true})` |
| `fuzzy_search()` | `recall({query: ...})` |

**Node → Type mapping:**

| KG Node | Shodh Type |
|---------|------------|
| `potential_zettels` | `Learning` |
| `draft_decisions` | `Decision` |
| `session_log` | `Conversation` |
| `discovered_patterns` | `Pattern` |
