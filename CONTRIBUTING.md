# Contributing

Contributions should solve a recurring task and be useful to a human reader as well as an agent.

- Put one skill in a directory under `skills/`, with a concise, lowercase hyphenated `name` and clear `description` in its `SKILL.md` frontmatter. Keep supporting materials only when necessary.
- Include concrete decision criteria and an acceptance check. Separate examples from instructions and proposals from actual test results.
- Link to authoritative sources for changing facts or technical constraints. Do not copy third-party documentation into the project without checking the license and preserving required notices.
- Do not include personal information, credentials, raw logs, private project data, restricted materials, or instructions for unauthorized access, surveillance, or offensive activity. Use fictional ordinary software fixtures.
- Prefer reviewable diffs and original text. Never fabricate attribution, historical outcomes, or verification.
- Run `python3 scripts/check_skills.py`. Explain meaningful examples or tests, known limitations, and why your changes improve the skill. Review any new side effects before publishing.

By submitting a contribution intended for inclusion, you agree to license your original contribution under the repository's MIT license; disclose any applicable third-party license before inclusion.
