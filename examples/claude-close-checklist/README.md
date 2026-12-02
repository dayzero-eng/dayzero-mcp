# Claude Day-3 Close Checklist (`claude-close-checklist`)

Drop `CLAUDE.md` into your finance operations repo and run Claude Code with DayZero MCP enabled to execute an auditable Business Day 3 close review.

## Safety Guarantees

- Every mutation tool in DayZero MCP supports `dry_run=true` first.
- High-impact journal entries return an `approval_required` URL that must be approved by a human controller before posting.
- Database-level double-entry checks reject any unbalanced entry (`SUM(debits) != SUM(credits)`).
