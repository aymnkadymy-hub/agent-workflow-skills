---
name: evidence-based-qa
description: Classify ordinary software QA from fixed fixtures and independent typed expectations.
---
# Evidence based qa

1. Define fixed fixtures and expected typed values before testing. Record ID, observed value, run state and receipt. Do not execute arbitrary input.
2. PASS is a completed evidenced match; FAIL a mismatch; INCONCLUSIVE missing/ambiguous/timeout evidence; NOT_TESTED not run.
3. Require a deliberately failing control. Invalid control invalidates success. Reject duplicate IDs.
4. Aggregate nonempty required fixtures. Mismatch fails; missing evidence is insufficient; otherwise verified only for those fixtures.
5. Record source, schema, counts and limits. A receipt reference alone is not proof of authenticity.
Acceptance: negative control, wrong type, missing evidence, timeout, duplicates and empty suite correctly classified.
