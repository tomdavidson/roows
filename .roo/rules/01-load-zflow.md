# Load zflow Knowledge System

**Priority: FIRST** - Load before other rules

## Required Reading

At session start, read these files in order:

1. `.zflow/core/architecture.md` - Knowledge hierarchy & decision matrices
2. `.zflow/core/session-protocol.md` - Session behaviors (start, end, memory)
3. `.zflow/providers/shodh.md` - Memory backend tool mappings

## On /umb Command

Read and execute: `.zflow/core/umb-workflow.md`

## Project-Specific Additions

After loading core, also read:
- `docs/adrs/` - Project decisions (especially ADR-0007 on Shodh migration)
- `docs/zettels/` - Existing knowledge base
- `AGENTS.md` - Codex-specific conventions

## Memory Provider

This project uses **Shodh** (per ADR-0007).

Tool prefix: `shodh_*`
Working Memory: `shodh_query` with `memory_type: "working"`
Permanent: zettels/ADRs in git
