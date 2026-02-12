# ZFlow Three-Tier Knowledge Architecture

**This document defines the zflow knowledge system. Load at session start.**

## Overview

ZFlow is a self-documenting development workflow with three knowledge tiers:

```
┌─────────────────────────────────────────────┐
│  Working Memory (Ephemeral)                 │
│  • Active context & work in progress        │
│  • Fleeting observations (unvalidated)      │
│  • Draft ideas & open questions             │
│  • Shared across AI clients (MCP)           │
└─────────────────────────────────────────────┘
              ↓ (validate & promote via UMB)
┌─────────────────────────────────────────────┐
│  Zettels (Atomic Knowledge, Evolving)       │
│  docs/zettels/*.md                          │
│  • Validated patterns & techniques          │
│  • Problem-solutions & gotchas              │
│  • Categorized via tags, not folders        │
└─────────────────────────────────────────────┘
              ↓ (formalize significant decisions)
┌─────────────────────────────────────────────┐
│  ADRs (Architectural Decisions, Immutable)  │
│  docs/adrs/*.md                             │
│  • Technology selections                    │
│  • Architectural patterns                   │
│  • Security & infrastructure decisions      │
└─────────────────────────────────────────────┘
```

**Provider Implementation:** See `.zflow/providers/` for memory backend details

---

## Tier 1: Working Memory

**Purpose:** Scratchpad for current session - captures everything, validates later

**Characteristics:**
- Ephemeral (NOT in git)
- Shared across AI clients
- Persists between sessions (same project)

**What Goes Here:** Fleeting observations, work logs, open questions, draft ideas, active context

### Abstract Interface

The provider must support:

```
memory.store(content, type, metadata)    // Save with metadata
memory.recall(query, filters?)           // Semantic search + filters
memory.update(id, updates)               // Modify content/metadata
memory.list(filters?)                    // List by type/status
```

### Memory Types

| Type | Purpose | Promotion |
|------|---------|-----------|
| Observation | Fleeting notes, context | → Zettel if validated |
| Decision | Choices under discussion | → ADR if significant |
| Learning | Insights, patterns found | → Zettel if validated |
| Error | Gotchas, dead ends | → Zettel if recurring |
| Task | Work items, todos | Stays in memory |

### Session Behavior

**At start:** Recall recent context for current project
**During work:** Store observations, update context, log progress
**When validated:** Mark `{validated: true}` or `{ready_for_umb: true}`
**At end:** Run UMB to promote validated content

---

## Tier 2: Zettels (Atomic Knowledge)

**Purpose:** Git-committed, validated knowledge with tags

**Location:** `docs/zettels/YYYY-MM-DD-title.md`

**Template:** `docs/zettels/template.md`

**Structure:** Context → Insight → Implementation → Trade-offs → Links

### Tag Categories

**Primary:**
- `#pattern` - Design patterns, techniques
- `#gotcha` - Edge cases, traps
- `#concept` - Fundamental explanations
- `#insight` - Novel connections
- `#problem-solution` - Problem + solution + why

**Secondary:**
- `#debug`, `#config`, `#integration`, `#source`

**Domain (for clustering):**
- `#topic-auth`, `#topic-k8s`, `#topic-rust`, etc.

### Decision Matrix - Create Zettel When:

✅ Pattern validated through implementation
✅ Problem solved (non-trivial)
✅ Concept understood in your own words
✅ Gotcha discovered
✅ Insight from source with YOUR interpretation

❌ Easily-Googled syntax
❌ Still exploring (keep in Working Memory)
❌ Session-specific work log

### Creating Zettels

1. Detect zettel-worthy insight (decision matrix)
2. Suggest tags (2-4)
3. Load template: `docs/zettels/template.md`
4. Fill sections
5. Write file: `docs/zettels/YYYY-MM-DD-title.md`
6. Update index: `docs/zettels/index.md`

### Structure Notes

**When:** 5+ zettels share a domain tag
**Naming:** `{topic}-index.md`
**AI:** Suggest when clusters detected

---

## Tier 3: ADRs (Architectural Decisions)

**Purpose:** Immutable decisions with binding authority

**Location:** `docs/adrs/NNNN-title.md`

**Template:** `docs/adrs/template.md` (MADR format)

**Structure:** Status → Context → Drivers → Options → Outcome → Consequences

### Key Differences from Zettels

| Zettels | ADRs |
|---------|------|
| Information gathering | Decision authority |
| Can evolve | Immutable (supersede if changed) |
| Explain patterns | Record decisions |
| Tag-based | Sequential numbering |

**ADRs reference zettels** for supporting research

### Decision Matrix - Create ADR When:

✅ Technology selection
✅ Architectural pattern
✅ Security model
✅ Infrastructure decision
✅ Affects multiple components

❌ Implementation detail (zettel instead)
❌ Easily reversible
❌ Still under discussion (Working Memory)

### Creating ADRs

1. Detect significant decision (decision matrix)
2. Find next number: `max(existing) + 1`
3. Load template: `docs/adrs/template.md`
4. Fill sections, link supporting zettels
5. Write file: `docs/adrs/NNNN-title.md`
6. Update index: `docs/adrs/index.md`

---

## Knowledge Promotion Workflow

```
Work → Working Memory (unvalidated)
  ↓
Validate → Working Memory (validated: true)
  ↓
UMB → Create Zettel/ADR → Git commit
```

**AI prompts:**
- After pattern works: "Mark validated for UMB?"
- After problem solved: "Create zettel?"
- After decision made: "Draft ADR?"
- Session end: "Run UMB?"

---

## Tag Strategy

**Suggest 2-4 tags:**
1. Primary category (#pattern, #problem-solution, #gotcha, #concept)
2. Domain tag if cluster exists (#topic-auth, #topic-k8s)
3. Context as needed (#debug, #source, #config)

**Examples:**
- `#pattern #redis #performance`
- `#problem-solution #debug #k8s`
- `#concept #rust #ownership`

---

## Files & Commits

**Never commit:** Working memory data (provider-specific)

**Always commit:** `docs/zettels/*.md`, `docs/adrs/*.md`, `.zflow/`

---

## Summary

| Tier | Purpose | Location | Mutability |
|------|---------|----------|------------|
| Working Memory | Session scratchpad | Provider-specific | Ephemeral |
| Zettels | Validated knowledge | `docs/zettels/` | Evolving |
| ADRs | Binding decisions | `docs/adrs/` | Immutable |

**Decision:**
- Validated knowledge → Zettel
- Significant decision → ADR (references zettels)
- Still exploring → Working Memory
