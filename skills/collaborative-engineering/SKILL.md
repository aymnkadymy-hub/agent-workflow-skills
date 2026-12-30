---
name: collaborative-engineering
description: Coordinate independent software implementation and review tasks when several authorized workers or models can contribute without interfering with one another.
---

# Collaborative engineering

Divide genuinely independent work by artifact or acceptance criterion, not artificially by worker count. Keep each assignment scoped, identify inputs and permitted destinations, and assign non-overlapping write areas. Use separate worktrees or fixtures; never let workers race over an active user's files. Share minimal authorized context, not credentials or raw private conversations.

Independent reviewers should examine requirements, counterexamples, source compatibility and evidence from different angles. Require exact tool outputs, test status, limits, and changed paths. Distinguish a synthetic local worker test from real provider/model verification. Merge only after comparing source bases, checking overlapping changes and resolving disagreements explicitly. Check cancellation and timeout semantics; do not confuse a caller timeout with worker termination.

Keep deployment and access changes outside independent review until authorized. Release a coherent verified patch with rollback, not a collection of speculative ideas. Do not claim that a named worker reviewed something unless it actually responded.

Acceptance: attributable results, isolated changes, reconciled evidence, actual tests and no unnoticed interference.
