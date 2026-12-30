---
name: backup-integrity-review
description: Verify scheduled backups with privacy-preserving aggregate evidence.
---
# Backup integrity review

Read existing scheduled integrity report first; avoid repeating heavy tests. Check recency, expected categories, media completeness, file existence, sizes and hashes as permitted. Distinguish backup, restore, and cross-store consistency. Check service health separately. Report stale or failed status without reading private records or modifying backups.
Acceptance: aggregate verification and clear limits; restore claims only when a real authorized drill passed.
