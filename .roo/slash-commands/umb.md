# /umb - Update Memory Bank

**Trigger:** `/umb`, `/UMB`, "UMB"

## Workflow

Read and execute: `.zflow/core/umb-workflow.md`

That file contains:
1. Query Working Memory for validated content
2. Create zettels with tags
3. Create ADRs if significant decisions
4. Suggest structure notes if clusters (≥5)
5. Update indices
6. Git commit
7. Archive promoted content

## Quick Reference

```
Validated Learning → Zettel (docs/zettels/)
Accepted Decision → ADR (docs/adrs/)
≥5 shared tag → Structure Note suggestion
```

## See Also

- `.zflow/core/architecture.md` - Decision matrices
- `.zflow/providers/shodh.md` - Memory tool mappings
