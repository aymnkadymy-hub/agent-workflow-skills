---
name: human-reviewable-repositories
description: Maintain software repositories whose code, documentation, evidence, and commits are understandable to a real reviewer, especially before public release.
---

# Human-reviewable repositories

The goal is genuine reviewability, not hiding assistance, changing attribution, or fabricating development history.

## During development

- Identify authoritative branch, intended audience, existing entry points and relevant constraints. Preserve local edits and historical research records.
- Keep a change coherent and small enough to understand. Prefer direct names, simple interfaces and comments that explain non-obvious decisions rather than narrating every line.
- Document the actual source path, one representative flow, prerequisites, known limitations, and how to reproduce an ordinary result. Distinguish implemented, experimental, candidate, deployed and archive states.
- Review claimed results against actual evidence. For research separate samples, statistical claims, bounded models and real-world validation. Never describe a passing test as a universal proof.
- Use commit messages that say what changed and why. Include verification and exceptions when valuable; do not create false milestones, dates or authorship.

## Focused codebase review

Inventory tracked files and test entry points before judging maintainability; generated data and large source files are not defects by themselves. Reproduce one concrete problem with a disposable fixture, keep the fix cohesive, and test both normal behavior and the negative case. For research utility refactors, capture original output and compare against the revised output; preserve published records and disclose genuine numerical changes. Verify the exact branch or pull request and relevant job steps, distinguishing skipped checks from passed checks and an unmerged review branch from a deployed release. Report what was actually inspected and what was not.

## Before publishing

Open as a fresh reader: clear project purpose, first useful action, readable source layout, working examples and navigable architecture. Make the hierarchy concise. Include figures only when informative. Correct broken references and redundant prose; use consistent typography and punctuation without substituting cosmetic signals for substantive quality. Check secrets, personally identifying details, licenses, copied material, hidden history, and deployment triggers. Publish only the approved revision to the intended visibility and verify its actual remote state.

Acceptance: a reviewer can locate a real code path, understand the change, inspect evidence and limitations, and know what remains unverified.
