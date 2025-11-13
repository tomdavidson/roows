# UMB (Update Memory Bank) Sync Pattern

**Date:** 2025-11-11
**Tags:** #umb #sync #pattern

## Context

Need consistent end-of-session ritual to sync AI working memory with permanent documentation

## Insight

UMB command triggers automated workflow: AI reviews KnowledgeGraph → identifies promotable knowledge → creates/updates markdown → commits to git. Single command for knowledge hygiene.

## Implementation

**UMB Workflow:**

1. **Review Phase**
   ```
   AI: Reviewing KnowledgeGraph for completed work...
   - 3 completed tasks in active_context
   - 2 validated insights in potential_zettels
   - 1 architectural decision in draft_decisions
   ```

2. **Promotion Phase**
   ```
   AI: Promoting knowledge...
   ✅ Created zettel: JWT refresh rotation pattern
   ✅ Created zettel: Rate limiting with Redis
   ✅ Drafted ADR: Use Redis for distributed rate limiting
   ```

3. **Update Phase**
   ```
   AI: Updating structure notes...
   ✅ Added to docs/zettels/authentication-index.md
   ✅ Updated docs/decisions/README.md
   ```

4. **Commit Phase**
   ```
   git add docs/
   git commit -m "Knowledge sync: JWT patterns and rate limiting decision"

   AI: ✅ UMB complete. Review commit before pushing.
   ```

**Manual Review:**
- Check `git diff` before pushing
- Verify zettel atomicity
- Ensure ADR follows template
- Confirm links are correct

## Trade-offs

**Pros:**
- Consistent sync ritual (like "git commit")
- Batches related knowledge in single commit
- AI-guided decisions reduce manual effort
- Never forget to document insights

**Cons:**
- Can be forgotten at end of long sessions
- Requires manual review before push (extra step)
- Batch commits less granular than incremental

## Links

- Zettel: [Knowledge Promotion Workflow](2025-11-11-knowledge-promotion-workflow.md)
- Zettel: [AI Working Memory Strategy](2025-11-11-ai-working-memory-strategy.md)
