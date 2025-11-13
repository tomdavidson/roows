# ZFlow

**Extensible AI Development Platform with Cross-Tool Intelligence**

ZFlow is an AI-powered development workflow that coordinates multiple tools through shared context. The Context Store (MCP-based) persists sessions across VSCodium, LibreChat, and other MCP clients for seamless cross-tool collaboration. Knowledge solidifies into Zettels and ADRs for permanent retention. Built on SPARC orchestration and Boomerang delegation with 14+ specialized modes—and designed for extensibility with custom modes and rules.

## Specialized AI Modes

ZFlow provides 14 specialized SPARC modes for different development phases:

**Core Development:**
- 🏗️ **Architect** - System design, API boundaries
- 🧠 **Code** - Implementation with best practices
- 🧪 **TDD** - Test-first development
- 🐛 **Debug** - Troubleshooting and fixes

**Quality & Operations:**
- 🛡️ **Security** - Vulnerability audits
- 🚀 **DevOps** - CI/CD, infrastructure
- 📈 **Monitor** - Observability
- 🧹 **Optimizer** - Performance tuning

**Documentation:**
- 📚 **Docs Writer** - Technical documentation
- 🔗 **Integrator** - Component integration
- 📋 **Spec Writer** - Requirements, pseudocode

**Orchestration:**
- ⚡ **SPARC** - Methodology-driven breakdown
- 🪃 **Boomerang** - Complex task delegation
- ❓ **Ask** - Task formulation
- 📘 **Tutorial** - SPARC learning

#
## SPARC Workflow Modes

ZFlow is centered on a SPARC methodology that guides development from specification to completion. Each mode is mapped to a distinct SPARC phase:

| Phase           | Recommended Modes                                              |
|-----------------|---------------------------------------------------------------|
| Specification   | ❓ Ask, 📋 Spec Writer                                         |
| Pseudocode      | 📋 Spec Writer, 🏗️ Architect                                   |
| Architecture    | 🏗️ Architect, 🛡️ Security Reviewer                            |
| Refinement      | 🧠 Auto-Coder, 🧪 TDD, 🪲 Debugger, 🧹 Optimizer                |
| Completion      | 🔗 Integrator, 🚀 DevOps, 📈 Monitor, ⚡ SPARC, 🪃 Boomerang     |

Each mode enforces least-privilege permissions using the new `groups` property. For example, only development modes can edit code and run commands; architects and ask/tutorial are read-only.

## Using Boomerang Mode

For complex tasks, Boomerang orchestrates multiple specialist modes:

```
You: "Implement JWT-based authentication"

Boomerang: [ANALYZING TASK]
1. Architect: Design token structure
2. Code: Implement middleware
3. TDD: Write tests
4. Security: Audit for vulnerabilities

[TASK COMPLETE]
✅ Authentication system live
✅ 3 Zettels created
✅ 1 ADR drafted
✅ Test coverage 99%
```

## Decision Matrix: When to Use What

| Situation | Zettel | ADR | KnowledgeGraph |
|-----------|--------|-----|----------------|
| Implementation gotcha | ✅ | ❌ | ✅ (initially) |
| JWT vs OAuth decision | ✅ (details) | ✅ (decision) | ✅ (working notes) |
| Current sprint tasks | ❌ | ❌ | ✅ |
| Rate limiting pattern | ✅ | ⚠️ (if significant) | ✅ (exploration) |
| Database choice | ✅ (analysis) | ✅ (decision) | ✅ (evaluation) |
| Quick coding idea | ❌ (not yet) | ❌ | ✅ |
| K8s ingress config | ✅ | ❌ | ❌ |
| Microservices decision | ✅ (trade-offs) | ✅ (decision) | ✅ (discussion) |

**Legend:**
- ✅ Primary home
- ⚠️ Depends on significance
- ❌ Not appropriate

## Project Structure

```
project/
├── .roomodes/              # 14 SPARC mode definitions
├── .roo/
│   └── mcp.json   # MCP configuration
├── docs/
│   ├── adrs/          # ADRs (immutable)
│   │   ├── index.md
│   │   ├── template.md
│   │   ├── 0001-*.md
│   │   └── 0002-*.md
│   ├── zettels/            # Atomic insights (evolving)
│   │   ├── index.md
│   │   ├── YYYY-MM-DD.md
│   │   └── topic-index.md
│   └── architecture/       # System overviews
├── .gitignore
└── README.md
```

**Committed to git:**
- ✅ `.roomodes` - Shared AI capabilities
- ✅ `.roo/mcp.json` - Including the live context store
- ✅ `docs/*` - Project knowledge base

**Local only:**
- ❌ `~/.knowledge-graph/knowledgegraph.db` - Personal AI memory

## Key Commands

### Initialization
```
"Initialize ZFlow knowledge graph for this project"
```

### Knowledge Sync
```
"UMB" or "Sync knowledge"
```
Promotes validated insights to zettels/ADRs and commits.

### Manual Creation
```
"Create zettel about [topic]"
"Draft ADR for [decision]"
```

### Context Query
```
"What was I working on last session?"
"Show me all decisions about authentication"
```

## Knowledge Capture Patterns

### Pattern 1: Feature Development

```
1. Start: "Implement rate limiting"
2. AI loads context from KnowledgeGraph
3. During work: AI suggests zettel creation for insights
4. Decision point: AI drafts ADR if architecturally significant
5. End: "UMB" to sync and commit
```


### Pattern 2: Debugging

```
1. AI queries relevant zettels and ADRs
2. Logs investigation to KnowledgeGraph
3. Solution found: Create zettel with root cause
4. Link to related architecture decisions
```


### Pattern 3: Onboarding

```
1. New developer reads docs/zettels/index.md
2. AI loads project context and suggests relevant zettels
3. New developer asks questions, AI answers using knowledge base
4. As they learn, AI suggests adding missing links
```


## Mode Selection Quick Reference

- Need to clarify or break down a problem? → ❓ Ask, ⚡ SPARC
- Need to design overall architecture or boundaries? → 🏗️ Architect
- Need to write specifications or pseudocode? → 📋 Spec Writer
- Need to write or refactor code? → 🧠 Auto-Coder
- Need to test features? → 🧪 TDD
- Need to debug or troubleshoot? → 🪲 Debugger
- Need to document or draft guides? → 📚 Docs Writer
- Need to optimize or improve? → 🧹 Optimizer
- Need to integrate components? → 🔗 Integrator
- Need to deploy or monitor? → 🚀 DevOps, 📈 Monitor
- Need a focused learning session? → 📘 Tutorial
- Complex, multi-phase work? → 🪃 Boomerang


## Documentation

> "The best documentation is the documentation you never have to write."

ZFlow makes this real by treating documentation as a **byproduct** of development. Your knowledge base stays current because it's generated from the same process that builds the code.

- **[ADR Index](docs/adrs/index.md)** - Architectural decisions
- **[Zettel Index](docs/zettels/index.md)** - Knowledge graph navigation
- **[ADR Genesis](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)** - 
Michael Nygard's original article.
- **[Zettelkasten Method](https://zettelkasten.de/overview/)** - An introduction.


## Mode Permissions

All roomodes enforce access control using the new `groups` property. This defines which tools and actions each mode may use (e.g., `read`, `edit`, `browser`, `mcp`, `command`). Modes default to least-privilege according to their SPARC role, improving both security and reliability.


## Credits

Built on RooFlow, roocode-modes, and KnowledgeGraph MCP. Special thanks to the open-source community.