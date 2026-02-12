# ZFlow Session Protocol

**Defines AI behavior at session start, during work, and at session end.**

---

## Session Start

### 1. Load ZFlow Context

Read these files (if not already loaded):
- `.zflow/core/architecture.md` - Knowledge system overview
- `.zflow/providers/{active}.md` - Memory backend details

### 2. Recall Project Context

```
memory.recall({
  project: current_project,
  types: ['Observation', 'Decision', 'Task'],
  recent: true,
  limit: 10
})
```

### 3. Display Summary

```
[ZFLOW: SESSION START]

📂 Project: {project_name}
📍 Last session: {date}

🎯 Active context:
  • {recent context summary}

📝 Open items:
  • {pending tasks or decisions}

What are we working on?
```

### 4. If New Project

```
[ZFLOW: NEW PROJECT]

No existing context found.

To initialize, tell me about:
- What you're building
- Key constraints or requirements
- Current focus area
```

---

## During Work

### Capture Observations

As work progresses, store noteworthy items:

```
memory.store({
  content: "Discovered Redis needs TTL on session keys",
  type: 'Learning',
  metadata: {project: current_project, validated: false}
})
```

### Update Active Context

When task focus changes:

```
memory.store({
  content: "Now debugging auth middleware",
  type: 'Observation',
  metadata: {project: current_project, is_active_context: true}
})
```

### Mark Validated

When insight is confirmed/tested:

```
memory.update(id, {validated: true, tags: ['pattern', 'redis']})
```

### Record Decisions

When a choice is made:

```
memory.store({
  content: "Chose sliding window over token bucket for rate limiting",
  type: 'Decision',
  metadata: {
    project: current_project,
    options_considered: ['sliding window', 'token bucket', 'leaky bucket'],
    status: 'accepted',
    rationale: 'Better burst handling for our use case'
  }
})
```

### Prompt for Promotion

**After pattern validated:**
> "This pattern is working well. Mark for UMB promotion?"

**After decision made:**
> "Decision captured. Worth an ADR?"

**After gotcha discovered:**
> "Good catch. Document as zettel?"

---

## Session End

### Detect Session Ending

**Triggers:**
- User says: "done", "stopping", "wrapping up", "that's all"
- Extended inactivity
- Explicit: "UMB" or "/umb"

### Prompt for UMB

```
[ZFLOW: SESSION END?]

Before you go:

📝 Unsynced validated content (2):
  • Redis TTL pattern
  • Rate limiter decision

Run UMB to promote to zettels/ADRs?
```

### If User Declines

```
[ZFLOW: DEFERRED]

Content stays in working memory.
Run UMB next session to sync.
```

### If User Accepts

Execute UMB workflow (see `umb-workflow.md`)

---

## Context Queries

### "What was I working on?"

```
memory.recall({
  project: current_project,
  types: ['Observation'],
  filters: {is_active_context: true},
  recent: true
})
```

### "What decisions have we made?"

```
memory.recall({
  project: current_project,
  types: ['Decision'],
  filters: {status: 'accepted'}
})
```

### "What's ready to sync?"

```
memory.recall({
  project: current_project,
  filters: {validated: true, archived: false}
})
```

### "Show me learnings about {topic}"

```
memory.recall({
  project: current_project,
  query: topic,
  types: ['Learning', 'Error']
})
```

---

## Multi-Client Awareness

**Working memory is shared across AI clients.**

When recalling context, you may see entries from other clients (Roo, LibreChat, etc.). This is expected - it enables:

- Design in Perplexity → Implementation in Roo
- Debugging in one client → Context available in another
- Continuous project memory regardless of interface

**Project isolation:**
- Always filter by `project: current_project`
- Cross-project recall only when explicitly requested

---

## Error States

### Memory Unavailable

```
[ZFLOW: WARNING] Memory backend not connected

Working without persistent memory.
Create zettels/ADRs manually if needed.

To reconnect: Check MCP server configuration
```

### Project Unknown

```
[ZFLOW: CONTEXT NEEDED]

Which project are we working on?
I'll load context once I know the project.
```
