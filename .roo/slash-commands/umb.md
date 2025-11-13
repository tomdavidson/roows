# /umb - Update Memory Bank (Knowledge Sync)

**Trigger:** `/umb`, `/UMB`  
**Purpose:** Promote validated Context Store content → Zettels/ADRs → Git commit

---

## Workflow

**Simple:**
1. Query Context Store for validated content
2. Create zettels with tags
3. Create ADRs if significant
4. Suggest structure notes if clusters (≥5 zettels)
5. Git commit
6. Archive promoted content

---

## Execution Phases

### Phase 1: Query Context Store

```javascript
const insights = context.retrieve('potential_zettels', {validated: true})
const decisions = context.retrieve('draft_decisions', {status: 'accepted'})
const completed = context.retrieve('completed_tasks', {ready_for_umb: true})
```

**If empty:**
```
[ZFLOW: NO CHANGES]
No validated content. Continue working or mark observations validated.
```

**If found:**
```
[ZFLOW: FOUND PROMOTABLE CONTENT]

Validated Insights (3):
  • Redis TTL pattern (#pattern #redis)
  • JWT refresh rotation (#pattern #security)
  • K8s TLS gotcha (#gotcha #k8s)

Proceeding to create docs...
```

### Phase 2: Create Zettels

**For each insight:**
1. Extract: title, context, insight, implementation, tradeoffs, tags
2. Generate filename: `YYYY-MM-DD-slugified-title.md`
3. Load template: `read_file('docs/zettels/template.md')`
4. Fill sections
5. Write file: `docs/zettels/${filename}`
6. Update index: `docs/zettels/index.md`

**Display:**
```
[ZFLOW: CREATING ZETTELS]

✅ docs/zettels/2025-11-12-redis-ttl-rate-limiting.md
✅ docs/zettels/2025-11-12-jwt-refresh-rotation.md
✅ Updated docs/zettels/index.md
```

### Phase 3: Check Structure Notes

**Detect clusters:**
```javascript
const topic_counts = count_by_tag_prefix('topic-')
// Suggest if ≥5 zettels share domain tag and no index exists
```

**If threshold met:**
```
[ZFLOW: STRUCTURE NOTES]

⚠️  6 zettels with #topic-auth
    Create docs/zettels/authentication-index.md?

✅ Created authentication-index.md with 6 related zettels
```

### Phase 4: Create ADRs

**For each decision:**
1. Find next number: `max(existing) + 1`
2. Load template: `read_file('docs/adrs/template.md')`
3. Fill MADR sections
4. Link supporting zettels
5. Write file: `docs/adrs/NNNN-title.md`
6. Update index: `docs/adrs/index.md`

**Display:**
```
[ZFLOW: CREATING ADRs]

✅ docs/adrs/0008-redis-distributed-state.md
✅ Updated docs/adrs/README.md
```

### Phase 5: Git Commit

**Auto-generate message:**
```javascript
// "Knowledge sync: 3 zettels (pattern, redis, k8s) + 1 ADR (Redis)"
const msg = `Knowledge sync: ${zettels.length} zettels (${tags}) + ${adrs.length} ADR`
```

**Commit:**
```bash
git add docs/zettels/ docs/adrs/
git commit -m "${msg}"
```

**Display:**
```
[ZFLOW: GIT COMMIT]

✅ Staged: 4 files (3 zettels, 1 ADR)
✅ Commit: b7f4a1d "Knowledge sync: 3 zettels + 1 ADR"
```

### Phase 6: Archive Promoted Content

```javascript
for (const insight of promoted) {
  context.store('archived_context', insight.content, {
    archived_at: now(),
    promoted_to: 'zettel',
    file_path: insight.file
  })
  context.remove('potential_zettels', insight.id)
}

context.clear('completed_tasks')
context.update('active_context', `Synced ${promoted.length} items at ${now()}`)
```

### Phase 7: Report

```
[ZFLOW: SYNC COMPLETE] ✅

📊 Promoted:
  • 3 zettels (#pattern #redis #k8s)
  • 1 ADR (Redis)

📋 Next:
  1. Review: git diff HEAD~1
  2. Push: git push origin main
  3. Continue working

[ZFLOW: READY]
```

---

## Tag Inference

**AI analyzes content to suggest 2-4 tags:**

1. **Primary category:**
   - Code + solution → #problem-solution
   - Explains concept → #concept
   - Documents pattern → #pattern
   - Warns about trap → #gotcha
   - Novel connection → #insight

2. **Domain tag** if cluster exists (≥5): #topic-auth, #topic-k8s

3. **Context tags** from keywords: #redis, #debug, #config

**Example:**
```javascript
Observation: "Redis pool exhausting. Increased from 10 to 50. Default too low."

Inferred: #problem-solution #redis #debug #performance
```

---

## Error Handling

**No git:**
```
[ZFLOW: WARNING] Not in git repo
Created files but skipped commit.
Commit manually: git add docs/ && git commit -m "..."
```

**Context Store unavailable:**
```
[ZFLOW: ERROR] Context Store not connected
Check: .vscode/mcp_settings.json
```

**No validated content:**
```
[ZFLOW: NO CHANGES]
Mark observations validated: {validated: true}
```

---

## Mode Integration

**Suggest /umb after:**
- Feature complete (Code mode)
- Design finalized (Architect mode)
- Root cause found (Debug mode)
- Audit complete (Security mode)
- Infra deployed (DevOps mode)

**Prompts:**
```
"Feature complete. Run /umb to capture patterns?"
"Decision finalized. Draft ADR via /umb?"
"Session wrapping up. Sync knowledge?"
```

---

## Summary

**What /umb does:**
1. Query validated observations
2. Create zettels (2-4 tags)
3. Create ADRs if significant
4. Suggest structure notes (≥5 cluster)
5. Git commit with auto message
6. Archive promoted content

**Simple decision:**
- Validated → Zettel
- Significant → ADR
- Cluster (≥5) → Structure note

Fast, simple, AI-friendly.
