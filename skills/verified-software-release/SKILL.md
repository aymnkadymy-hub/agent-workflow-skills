---
name: verified-software-release
description: Prepare reviewable releases using exact source provenance and verified handoff.
---
# Verified software release

1. Record exact target branch and base commit. Distinguish candidate, installed and deployed state.
2. Work in isolation; preserve originals and dirty local work; keep the diff scoped.
3. Verify changed paths and patch applicability. Run suitable tests; distinguish passed, failed, skipped and not run.
4. Record artifact hashes, revision, limits and rollback point. Obtain authorization before publication or installation.
5. After authorized release verify the actual deployed/installed state independently.
Acceptance: correct base and scope, readable evidence, recoverable rollback, no unverified claims.
