# Context Store Provider: KnowledgeGraph MCP

**Implementation for:** `.roo/rules/01-zflow-architecture.md`

## Provider Details

- **Type:** KnowledgeGraph MCP
- **Storage:** `~/.knowledge-graph/knowledgegraph.db`
- **Characteristics:** Ephemeral (not in git), shared across AI clients, persists between sessions

## Interface Implementation

**Abstract → KnowledgeGraph MCP:**
```javascript
context.store()      → add_observation()
context.retrieve()   → query_observations()
context.update()     → update_observation()
context.initialize() → open_nodes()
context.search()     → fuzzy_search()
```

## MCP Configuration

**Location:** `.vscode/mcp_settings.json`

```json
{
  "mcpServers": {
    "knowledge-graph": {
      "command": "npx",
      "args": ["-y", "knowledgegraph-mcp"],
      "env": {"KNOWLEDGEGRAPH_PROJECT": "/absolute/path/to/project"}
    },
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/absolute/path/to/project/docs"]
    }
  }
}
```

## Tools

### add_observation(node, content, metadata)
**Add to node with optional metadata**

```javascript
// Common patterns
add_observation('active_context', 'Debugging rate limiter', {status: 'blocked'})
add_observation('potential_zettels', 'Redis TTL pattern', {validated: false, category: 'pattern'})
add_observation('draft_decisions', 'JWT vs OAuth', {options: ['JWT', 'OAuth'], status: 'evaluating'})
add_observation('completed_tasks', 'Auth middleware done', {ready_for_umb: true})
```

### query_observations(node, project_id, metadata_filter)
**Retrieve from node with optional filters**

```javascript
// Get validated insights
query_observations('potential_zettels', current_project, {validated: true})

// Get accepted decisions
query_observations('draft_decisions', current_project, {status: 'accepted'})

// Get completed work
query_observations('completed_tasks', current_project, {ready_for_umb: true})
```

### open_nodes([node_names])
**Load multiple nodes (session init)**

```javascript
open_nodes(['active_context', 'product_context', 'architecture_overview'])
```

### update_observation(node, observation_id, updates)
**Modify content or metadata**

```javascript
// Mark validated
update_observation('potential_zettels', 'obs_id', {metadata: {validated: true}})

// Update status
update_observation('active_context', 'task_id', {metadata: {status: 'resolved'}})
```

### fuzzy_search(query, project_id)
**Search all nodes**

```javascript
fuzzy_search('authentication JWT', current_project)
fuzzy_search('rate limit redis', current_project)
```

## Standard Nodes

### active_context
**Current work focus**

Format: Currently → Status → Progress → Blockers

Metadata: `{task_id, status, priority, started_at}`

### product_context
**Product goals**

Format: Building → Users → Requirements → Constraints → Success Criteria

Metadata: `{domain, industry, compliance, scale_target}`

### architecture_overview
**System design**

Format: Architecture → Stack → Components → Patterns

Metadata: `{pattern, cloud, orchestrator, languages}`

### potential_zettels
**Draft insights**

Format: Insight → Category → Context → Implementation → Trade-offs

Metadata: `{validated: true/false, category, tags, ready_for_zettel: true/false}`

**Promotion:** `validated: true` + clear example + trade-offs understood

### draft_decisions
**Decisions under discussion**

Format: Decision → Options → Drivers → Evaluation → Recommendation → Status

Metadata: `{status: 'evaluating'|'accepted'|'rejected', impact, ready_for_adr: true/false}`

**Promotion:** `status: 'accepted'` + options documented + justification clear

### completed_tasks
**Recent accomplishments**

Format: Task → Completed → Files → Insights → Test Coverage

Metadata: `{ready_for_umb: true/false, has_insights, has_decision, task_type}`

**Cleared:** After `/umb` (archived)

### draft_questions
**Open questions**

Format: Question → Status → Context → Leads → Answer

Metadata: `{status: 'investigating'|'answered', priority}`

### session_log
**Work log**

Format: `[Timestamp] - [Action/observation]`

Metadata: `{session_id, started_at}`

**Note:** Extract insights to `potential_zettels`, don't promote logs directly

### discovered_patterns
**Patterns found during work**

Format: Pattern → Context → Implementation → Used In → Generalizability

Metadata: `{validated: true/false, generalizability: 'high'|'medium'|'low', category}`

## Workflows

### Session Start
```javascript
1. open_nodes(['active_context', 'product_context', 'architecture_overview'])
2. Display summary
3. If empty: Initialize with user input
```

### During Work
```javascript
add_observation('potential_zettels', insight, {validated: false})
update_observation('active_context', {current_task: 'New task'})
update_observation('potential_zettels', {validated: true, tags: [...]})
```

### UMB Preparation
```javascript
const insights = query_observations('potential_zettels', proj, {validated: true})
const decisions = query_observations('draft_decisions', proj, {status: 'accepted'})
const completed = query_observations('completed_tasks', proj, {ready_for_umb: true})

// Create zettels/ADRs → Git commit → Archive promoted content
```

## Error Handling

**KnowledgeGraph unavailable:**
```
[ZFLOW: ERROR] KnowledgeGraph MCP not connected
Check: .vscode/mcp_settings.json, KNOWLEDGEGRAPH_PROJECT env var
Fallback: Can work without context persistence
```

**Empty project:**
```
[ZFLOW: NEW PROJECT] No context found
Prompt for: product description, requirements, constraints
Initialize nodes with user input
```

**No results:**
```javascript
if (query_observations(...).length === 0) {
  return "No validated insights yet. Keep working!"
}
```

## Best Practices

**DO:**
- ✅ Load context every session start
- ✅ Update `active_context` on task switch
- ✅ Add metadata for filtering (`validated`, `status`, `category`)
- ✅ Mark validated explicitly (`validated: true`)

**DON'T:**
- ❌ Store code (reference file paths instead)
- ❌ Store secrets (use env vars)
- ❌ Duplicate ADR/zettel content (link instead)
- ❌ Forget to promote validated content

## Migration

**Switch providers by updating:**
1. Interface mapping (this section)
2. Tool implementations
3. Rule 1 stays unchanged

**Example - File-based:**
```javascript
context.store()    → writeFile('context/{node}.json', content)
context.retrieve() → readFile('context/{node}.json')
```

**Example - ContextPortal:**
```javascript
context.store()    → portal.addContext(node, content, metadata)
context.retrieve() → portal.getContext(node, filter)
```

---

**Remember:** KnowledgeGraph is ephemeral. Promote to zettels/ADRs via `/umb` to persist in git.
