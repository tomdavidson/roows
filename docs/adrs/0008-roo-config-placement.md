# ADR-0008: Roo Configuration Placement

## Status
Accepted

## Date
2025-12-28

## Context

ZFlow configures AI behavior through multiple Roo mechanisms:
- `.roomodes` with `roleDefinition` and `customInstructions`
- `.roo/rules/` (auto-loaded, all modes)
- `.roo/rules-{mode}/` (auto-loaded, specific mode)
- On-demand files via `read_file` or `fetch_url`

Roo concatenates all sources into one system prompt—the AI sees no runtime distinction. However, `customInstructions` is a JSON string with escaped newlines, making complex content unreadable and hard to diff. Rules files are clean markdown.

## Decision

Adopt a four-layer semantic model. Layers 2-3 physically reside in rules files for editability.

### Layer 1: Identity (Who)

| Aspect | Value |
|--------|-------|
| Purpose | Mode persona |
| Location | `.roomodes` roleDefinition |
| Managed by | User |
| Size | < 200 chars |

**Test**: "I am a [role]" is grammatically valid.

### Layer 2: Behavioral (How)

| Aspect | Value |
|--------|-------|
| Purpose | Procedures, tool usage, commands |
| Location | `rules-{mode}/01-workflow.md` |
| Managed by | ZFlow |
| Size | < 1000 chars |

**Contents**: Roo tools (`new_task`, `attempt_completion`, `ask_followup_question`, `switch_mode`), slash commands, workflows, on-demand loading instructions.

**Test**: References Roo tools or defines procedures.

### Layer 3: Standards (What)

| Aspect | Value |
|--------|-------|
| Purpose | Principles always applied |
| Location | `rules/` and `rules-{mode}/02-*.md` |
| Managed by | ZFlow |
| Size | < 800 chars per mode |

**Contents**: Coding standards, design principles, checklists.

**Test**: Declarative standard, always needed for this mode.

### Layer 4: On-Demand (Context)

| Aspect | Value |
|--------|-------|
| Purpose | Situational reference |
| Location | `patterns/`, `docs/`, external URLs |
| Managed by | Varies |
| Size | No limit |

**Contents**: Language patterns, framework patterns, project specs, external docs.

**Test**: Only sometimes needed, context-specific.

## File Structure

```
.roo/
├── rules/                        # Layer 3: All modes
│   └── *.md
├── rules-{mode}/
│   ├── 01-workflow.md            # Layer 2: Behavioral
│   └── 02-*.md                   # Layer 3: Standards
└── patterns/                     # Layer 4: On-demand
    └── *.md
```

## Decision Matrix

| Content Type | Layer | Location |
|--------------|-------|----------|
| Mode identity | 1 | `roleDefinition` |
| Roo tool usage | 2 | `01-workflow.md` |
| Slash commands | 2 | `01-workflow.md` |
| Coding standards | 3 | `02-*.md` |
| Language patterns | 4 | `patterns/` |
| External docs | 4 | URL |

## Ownership

| Layer | Managed By | Update Strategy |
|-------|------------|-----------------|
| 1 | User | Protected |
| 2-3 | ZFlow | Overwritten by `zflow update` |
| 4 | Varies | ZFlow patterns updated; external varies |

## Consequences

**Positive**: Editable markdown, clean diffs, clear ownership, predictable updates.

**Negative**: Must understand file naming convention (`01-` = behavioral, `02-` = standards).

## Compliance

1. Identity statement? → Layer 1 → `roleDefinition`
2. References Roo tools? → Layer 2 → `01-workflow.md`
3. Always-needed standard? → Layer 3 → `02-*.md`
4. Situational? → Layer 4 → `patterns/` or external

## Related Decisions

- ADR-0005: Consolidated Mode Structure
- ADR-0006: Clean Code Standards
- ADR-0007: Prompt-Command Conventions
