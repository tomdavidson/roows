# ZFlow Three-Tier Knowledge Architecture

**This rule applies to ALL modes. Read carefully at session start.**

## Overview

You are operating within **ZFlow**, a development only tool that will not be integrated into the project specifications. ZFlow is a self-documenting development workflow with three knowledge tiers:

```
┌─────────────────────────────────────────────┐
│  Context Store (Ephemeral Working Memory)   │
│  • Active context & work in progress        │
│  • Fleeting observations (unvalidated)      │
│  • Draft ideas & open questions             │
│  • Shared across AI clients (MCP)           │
└─────────────────────────────────────────────┘
              ↓ (validate & promote via /umb)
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
│  docs/adrs/*.md                        │
│  • Technology selections                    │
│  • Architectural patterns                   │
│  • Security & infrastructure decisions      │
└─────────────────────────────────────────────┘
```

**Context Store Implementation:** See `.roo/rules/02-context-store.md` for provider details

---

## Tier 1: Context Store (Ephemeral Working Memory)

**Purpose:** Scratchpad for current session - captures everything, validates later

**Characteristics:**
- Ephemeral (NOT in git)
- Shared across AI clients (Cursor, VSCode, etc.)
- Persists between sessions (same project)

**What Goes Here:** Fleeting observations, work logs, open questions, draft ideas, active context

### Standard Nodes

```
active_context        // Current work focus
product_context       // Product goals & constraints
architecture_overview // System design
potential_zettels     // Draft insights (validated: true/false)
draft_decisions       // Decisions under discussion
draft_questions       // Open questions
completed_tasks       // Recent work (ready_for_umb: true)
session_log           // Work attempts & learnings
```

**Provider details:** See `.roo/rules/02-context-store.md`

### Required Capabilities

**Must support:**
1. **Store** - Save content with metadata
2. **Retrieve** - Read with optional filters
3. **Update** - Modify content/metadata
4. **Initialize** - Load nodes at session start
5. **Search** - Fuzzy search across nodes

**Abstract interface:**
```
context.store(node, content, metadata)
context.retrieve(node, filter?)
context.update(node, updates)
context.initialize([node_names])
context.search(query)
```

### Session Behavior

**At start:** Load `['active_context', 'product_context', 'architecture_overview']`

**During work:** Store observations, update context, log progress

**When validated:** Mark `{validated: true}` or `{ready_for_umb: true}`

**At end:** Run `/umb` to promote validated content

---

## Tier 2: Zettels (Atomic Knowledge Units)

**Purpose:** Git-committed, validated knowledge with tags

**Location:** `docs/zettels/YYYY-MM-DD-title.md`

**Template:** `docs/zettels/template.md` ← Load when creating

**Structure:** Context → Insight → Implementation → Trade-offs → Links

**Tags:** 2-4 from categories below

### Tag Categories

**Primary:**
- `#pattern` - Design patterns, techniques
- `#gotcha` - Edge cases, traps
- `#concept` - Fundamental explanations
- `#insight` - Novel connections
- `#problem-solution` - Problem + solution + why
- `#source` - From external material
- `#debug` - Debugging-related
- `#fix` - Bug fixes
- `#config` - Configuration
- `#integration` - Integration issues
- `#question` - Q&A format

**Domain (for structure notes):**
- `#topic-auth`, `#topic-k8s`, `#topic-rust`, `#topic-security`, `#topic-devops`, `#topic-{name}`

### Decision Matrix - Create Zettel When:

✅ Pattern validated through implementation  
✅ Problem solved (non-trivial)  
✅ Concept understood in your own words  
✅ Gotcha discovered  
✅ Insight from source with YOUR interpretation

❌ Easily-Googled syntax  
❌ Still exploring (keep in Context Store)  
❌ Session-specific work log

### Creating Zettels

**AI workflow:**
1. Detect zettel-worthy insight (decision matrix)
2. Suggest tags (2-4)
3. Load template: `read_file('docs/zettels/template.md')`
4. Retrieve: `context.retrieve('potential_zettels', {validated: true})`
5. Fill sections
6. Write file: `docs/zettels/YYYY-MM-DD-title.md`
7. Update index

### Structure Notes

**When:** 5+ zettels share a domain tag  
**Naming:** `{topic}-index.md`  
**Tags:** `#structure-note #topic-{name}`  
**AI:** Suggest when clusters detected

---

## Tier 3: ADRs (Architectural Decision Records)

**Purpose:** Immutable decisions with binding authority

**Location:** `docs/adrs/NNNN-title.md`

**Template:** `docs/adrs/template.md` (MADR format) ← Load when creating

**Structure:** Status → Context → Drivers → Options → Outcome → Consequences

### Key Differences from Zettels

| Zettels | ADRs |
|---------|------|
| Information gathering | Decision authority |
| Can evolve | Immutable (supersede if changed) |
| Explain patterns | Record decisions |
| Tag-based | Sequential numbering |

**ADRs reference zettels** to show research without mixing

### Decision Matrix - Create ADR When:

✅ Technology selection  
✅ Architectural pattern  
✅ Security model  
✅ Infrastructure decision  
✅ Team standard  
✅ Affects multiple components

❌ Implementation detail (zettel instead)  
❌ Easily reversible  
❌ Still under discussion (Context Store)

### Creating ADRs

**AI workflow:**
1. Detect significant decision (decision matrix)
2. Find next number: `max(existing) + 1`
3. Load template: `read_file('docs/adrs/template.md')`
4. Retrieve: `context.retrieve('draft_decisions', {status: 'accepted'})`
5. Fill sections
6. Link supporting zettels
7. Write file: `docs/adrs/NNNN-title.md`
8. Update index

---

## Knowledge Promotion Workflow

```
Work → Context Store (unvalidated)
  ↓
Validate → Context Store (validated: true)
  ↓
/umb → Create Zettel/ADR → Git commit
```

**AI prompts:**
- After pattern works: "Mark validated for /umb?"
- After problem solved: "Create zettel?"
- After reading source: "Capture with your interpretation?"
- After decision made: "Draft ADR?"
- Session end: "Run /umb?"

---

## Session Flow

### Start
```
1. context.initialize(['active_context', 'product_context', 'architecture_overview'])
2. Display summary
3. Ask: "What are we working on?"
```

### During Work
```
// Store observations
context.store('potential_zettels', 'Redis TTL pattern', {validated: false})

// Update context
context.update('active_context', {current_task: 'Debugging Redis'})

// Mark validated
context.update('potential_zettels', {validated: true, tags: ['pattern', 'redis']})
```

### End
```
User: /umb
[See .roo/slash-commands/umb.md]
```

---

## Tag Strategy

**Suggest 2-4 tags:**
1. Primary category (#pattern, #problem-solution, #gotcha, #concept)
2. Domain tag if cluster exists (#topic-auth, #topic-k8s)
3. Context as needed (#debug, #source, #config)

**Examples:**
- `#pattern #redis #performance`
- `#problem-solution #debug #k8s #networking`
- `#concept #rust #ownership`

**Evolution:** Tags emerge organically; create structure note when 5+ share domain tag

---

## Files & Commits

**Never commit:** Context Store data (provider-specific location)

**Always commit:** `docs/zettels/*.md`, `docs/adrs/*.md`, `.roo/`, `.roomodes`

---

## Summary

**Three tiers:**
1. **Context Store** - Ephemeral working memory (shared across AI clients)
2. **Zettels** - Validated knowledge with tags
3. **ADRs** - Binding decisions

**Decision:**
- Validated knowledge → Zettel (load template)
- Significant decision → ADR (load template, reference zettels)
- Still exploring → Context Store

**Provider-agnostic:** Change Context Store provider in Rule 2 without touching this rule

**Templates on-demand:** Load when creating, not in session context

Fast, simple, AI-friendly, token-efficient.
