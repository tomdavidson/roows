# UMB - Update Memory Bank

**Trigger:** "UMB", "/umb", "sync knowledge", or end-of-session prompt
**Purpose:** Promote validated Working Memory content → Zettels/ADRs → Git commit

---

## Workflow

```
1. Query Working Memory for validated content
2. Create zettels with tags
3. Create ADRs if significant decisions
4. Suggest structure notes if clusters (≥5)
5. Update indices
6. Git commit
7. Archive promoted content
```

---

## Phase 1: Query Working Memory

```
insights  = memory.recall({type: 'Learning', validated: true})
decisions = memory.recall({type: 'Decision', status: 'accepted'})
errors    = memory.recall({type: 'Error', worth_documenting: true})
```

**If empty:**
```
[ZFLOW: NO CHANGES]
No validated content to promote.
Continue working or mark observations as validated.
```

**If found:**
```
[ZFLOW: FOUND PROMOTABLE CONTENT]

Validated Insights (3):
  • Redis TTL pattern (#pattern #redis)
  • JWT refresh rotation (#pattern #security)
  • K8s TLS gotcha (#gotcha #k8s)

Accepted Decisions (1):
  • Use Shodh over KnowledgeGraph MCP

Proceeding to create docs...
```

---

## Phase 2: Create Zettels

**For each insight/learning/error:**

1. Extract: title, context, insight, implementation, tradeoffs, tags
2. Generate filename: `YYYY-MM-DD-slugified-title.md`
3. Load template: `docs/zettels/template.md`
4. Fill sections
5. Write file: `docs/zettels/{filename}`

**Display:**
```
[ZFLOW: CREATING ZETTELS]

✅ docs/zettels/2026-01-24-redis-ttl-rate-limiting.md
✅ docs/zettels/2026-01-24-jwt-refresh-rotation.md
```

---

## Phase 3: Check Structure Notes

**Detect clusters:**
```
Count zettels by #topic-* tag
If ≥5 share same domain tag AND no index exists → suggest structure note
```

**If threshold met:**
```
[ZFLOW: STRUCTURE NOTES]

⚠️  6 zettels with #topic-auth
    Suggest: docs/zettels/authentication-index.md

Create structure note? [Y/n]
```

---

## Phase 4: Create ADRs

**For each accepted decision:**

1. Find next number: `max(existing ADR numbers) + 1`
2. Load template: `docs/adrs/template.md`
3. Fill MADR sections
4. Link supporting zettels in Links section
5. Write file: `docs/adrs/NNNN-title.md`

**Display:**
```
[ZFLOW: CREATING ADRs]

✅ docs/adrs/0009-shodh-memory-backend.md
```

---

## Phase 5: Update Indices

**Update both indices:**

1. `docs/zettels/index.md` - Add new entries under date header
2. `docs/adrs/index.md` - Add new entries, update "next number" hint

**Display:**
```
[ZFLOW: UPDATING INDICES]

✅ docs/zettels/index.md (added 2 entries)
✅ docs/adrs/index.md (added 1 entry, next: 0010)
```

---

## Phase 6: Git Commit

**Auto-generate message:**
```
Knowledge sync: {N} zettels ({tags}) + {M} ADRs
```

**Commands:**
```bash
git add docs/zettels/ docs/adrs/
git commit -m "{message}"
```

**Display:**
```
[ZFLOW: GIT COMMIT]

✅ Staged: 4 files
✅ Commit: "Knowledge sync: 2 zettels (pattern, redis, security) + 1 ADR"
```

**If not in git repo:**
```
[ZFLOW: WARNING] Not in git repo
Created files but skipped commit.
Commit manually when ready.
```

---

## Phase 7: Archive Promoted Content

**Mark promoted memories as archived:**
```
For each promoted item:
  memory.update(id, {archived: true, promoted_to: 'zettel|adr', file_path: '...'})
```

This prevents re-promoting the same content.

---

## Final Report

```
[ZFLOW: SYNC COMPLETE] ✅

📊 Promoted:
  • 2 zettels (#pattern #redis #security)
  • 1 ADR (Shodh backend)

📋 Files created:
  • docs/zettels/2026-01-24-redis-ttl-rate-limiting.md
  • docs/zettels/2026-01-24-jwt-refresh-rotation.md
  • docs/adrs/0009-shodh-memory-backend.md

🔧 Next steps:
  1. Review: git diff HEAD~1
  2. Push: git push
  3. Continue working

[ZFLOW: READY]
```

---

## Tag Inference

**AI analyzes content to suggest 2-4 tags:**

1. **Primary category** from content type:
   - Code + solution → #problem-solution
   - Explains concept → #concept
   - Documents pattern → #pattern
   - Warns about trap → #gotcha

2. **Domain tag** if cluster exists or emerging

3. **Context tags** from keywords in content

---

## When to Suggest UMB

**Prompt user after:**
- Feature complete
- Design finalized
- Bug root cause found
- Decision accepted
- Session wrapping up
- User says "done for now"

**Prompts:**
```
"Feature complete. Run UMB to capture patterns?"
"Decision finalized. Create ADR via UMB?"
"Wrapping up? Sync knowledge with UMB?"
```

---

## Error Handling

| Condition | Response |
|-----------|----------|
| No validated content | Report "No changes", suggest marking content validated |
| Memory unavailable | Report error, suggest manual zettel creation |
| Git not available | Create files, skip commit, report warning |
| Template missing | Use inline defaults, report warning |
| Index missing | Create index file first |
