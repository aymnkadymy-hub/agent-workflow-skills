# Agent Workflow Skills

A collection of 23 reusable, tool-agnostic [Agent Skills](https://agentskills.io/specification) for software engineering, research, learning, cloud computing, reliability, and communication.

These Markdown playbooks focus on practical decisions and verifiable evidence: what to check, how to recognize failure, and what a result does **not** establish. No installation script, credentials, private conversations, data, model weights, or historical project artifacts are included.

## Use

Each skill lives at `skills/<name>/SKILL.md` with standard name and description frontmatter. Read the relevant file before applying it. If your agent supports the Agent Skills format, copy an individual skill directory to the agent's documented skill location. Review the content first. Otherwise, use the Markdown as a task-specific checklist.

Skills are guidance, not executables or grants of access. They do not automatically provision resources, invoke models, send data, install packages, or authorize changes.

## Skills

### Research and learning

| Skill | Purpose |
| --- | --- |
| [academic-source-grounded-study](skills/academic-source-grounded-study/SKILL.md) | Build traceable study guides and paced tutoring from assigned sources. |
| [research-reading-and-critique](skills/research-reading-and-critique/SKILL.md) | Analyze research and technical proposals from assumptions to evidence. |
| [research-reproducibility](skills/research-reproducibility/SKILL.md) | Make benign academic experiments, claims and results reviewable from documented evidence. |
| [offline-arabic-learning-software](skills/offline-arabic-learning-software/SKILL.md) | Review Arabic educational retrieval and offline learning for provenance and usability. |
| [bilingual-communication](skills/bilingual-communication/SKILL.md) | Draft natural Arabic and English messages, translation and language practice. |

### Engineering and assurance

| Skill | Purpose |
| --- | --- |
| [formal-engineering](skills/formal-engineering/SKILL.md) | Apply evidence-driven engineering, formal verification, standards-aware ordinary software quality review, and independent counterexample testing when designing or verifying important software. |
| [evidence-based-qa](skills/evidence-based-qa/SKILL.md) | Classify ordinary software QA from fixed fixtures and independent typed expectations. |
| [human-reviewable-repositories](skills/human-reviewable-repositories/SKILL.md) | Maintain software repositories whose code, documentation, evidence, and commits are understandable to a real reviewer, especially before public release. |
| [repository-presentation-review](skills/repository-presentation-review/SKILL.md) | Improve repository first-minute reading experience. |
| [verified-software-release](skills/verified-software-release/SKILL.md) | Prepare reviewable releases using exact source provenance and verified handoff. |
| [collaborative-engineering](skills/collaborative-engineering/SKILL.md) | Coordinate independent software implementation and review tasks when several authorized workers or models can contribute without interfering with one another. |
| [review-council](skills/review-council/SKILL.md) | Reconcile independent evidence-based reviews for important decisions. |
| [independent-judgment](skills/independent-judgment/SKILL.md) | Make evidence-based technical or practical decisions without automatic agreement, unsupported certainty, or needless adversarial critique. |

### Infrastructure and operations

| Skill | Purpose |
| --- | --- |
| [cloud-gpu-computing](skills/cloud-gpu-computing/SKILL.md) | Plan and safely use rented cloud GPUs, especially NVIDIA A100, from a Linux laptop for ordinary ML research, GPU-supported scientific simulation, rendering, and heavy software workloads. Use for provider and VRAM selection, remote SSH/IDE access, CUDA/PyTorch verification, reproducible jobs, data transfer, checkpoints, and cost-controlled teardown. Choose CPU cloud for CPU-bound tasks; do not assume paid capacity or authorization. |
| [active-work-protection](skills/active-work-protection/SKILL.md) | Prepare separate software updates without disturbing an ongoing job. |
| [backup-integrity-review](skills/backup-integrity-review/SKILL.md) | Verify scheduled backups with privacy-preserving aggregate evidence. |
| [reversible-workspace-care](skills/reversible-workspace-care/SKILL.md) | Organize files and address disk pressure without disrupting projects. |
| [browser-routing](skills/browser-routing/SKILL.md) | Choose proportionate web research and browser interaction methods for public documentation, ordinary website QA, and authorized interactive tasks. |
| [terminal-catalog-usability](skills/terminal-catalog-usability/SKILL.md) | Design accessible searchable terminal menus for large ordinary software catalogs. |

### Communication and media

| Skill | Purpose |
| --- | --- |
| [human-readable-technical-writing](skills/human-readable-technical-writing/SKILL.md) | Write reader-oriented technical explanations and instructions. |
| [application-profile-writing](skills/application-profile-writing/SKILL.md) | Draft honest applications, profiles and short spoken introductions. |
| [creative-audio-validation](skills/creative-audio-validation/SKILL.md) | Validate original sound and authorized edits for intelligibility, continuity, sync and delivery. |
| [visual-presentation-and-delivery](skills/visual-presentation-and-delivery/SKILL.md) | Prepare academic presentations and project demos from an audience-centered narrative. |

## Examples

- "Review this ordinary software change against its requirements and identify counterexamples." → formal-engineering and evidence-based-qa.
- "Plan a reproducible A100 experiment with a fixed budget, restore test and verified storage." → cloud-gpu-computing.
- "Make this repository understandable to a newcomer without changing its research claims." → human-reviewable-repositories and repository-presentation-review.
- "Prepare an update without disturbing a running job." → active-work-protection and verified-software-release.

## Validate and contribute

Run `python3 scripts/check_skills.py` from the repository root to check skill structure and index links. A structure check is not a behavioral, privacy, legal, or security certification. See [Contributing](CONTRIBUTING.md) for review and scope.

## License

Original text and repository scripts in this collection are available under the [MIT License](LICENSE). Linked third-party standards, software, and documentation retain their own licenses; they are not included or relicensed here.
