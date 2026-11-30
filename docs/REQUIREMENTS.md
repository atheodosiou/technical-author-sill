# Product requirements

## Purpose
Help technical authors create authentic, technically accurate and useful engineering content. Support software tutorials, architecture discussions, comparisons, opinion pieces and article revisions.

## Functional requirements
| ID | Requirement | Acceptance criterion |
|---|---|---|
| R01 | Portable Agent Skills entry point | A single SKILL.md and relative reference files; no mandatory proprietary tools or paid APIs. |
| R02 | Author voice calibration | Derive style from authorized writing samples; distinguish observed traits from assumptions and provide a provisional fallback. |
| R03 | Author knowledge | Use only confirmed experiences, positions and expertise; propose profile updates for explicit approval. |
| R04 | Writing and rewriting | Preserve thesis, intent, language and audience; match technical depth and provide useful examples. |
| R05 | Humanization | Remove generic filler and repetitive patterns without changing claims or inventing experience; no detector-evasion objective. |
| R06 | Research | Prefer version-specific primary sources, inspect evidence and record retrieval dates and applicability. |
| R07 | Fact checking | Extract material claims; classify verified, partial, unverified, contradicted or opinion; map claims to supporting evidence. |
| R08 | Citation integrity | Verify links and claim-source entailment; never invent citations, quotes, benchmarks or versions. |
| R09 | Code validation | Check syntax, API compatibility, security, reproducibility and explanation consistency; distinguish executed tests from static review. |
| R10 | Argumentation | Challenge thesis, assumptions, counterexamples and alternatives; distinguish opinion from evidence. |
| R11 | Editorial review | Evaluate technical accuracy, voice, structure, originality, practical value, accessibility and metadata when relevant. |
| R12 | Publication gate | Block readiness on material unresolved errors, fabricated evidence, critical code errors or confidentiality risks. |
| R13 | Workflow modes | Calibrate, brainstorm, research, outline, write, rewrite, humanize, fact-check, code-review, review, publish-ready, repurpose and update-article. |
| R14 | Outputs | Markdown article separated from evidence ledger, code validation results, editorial report and remaining uncertainties; targeted tasks return only relevant output. |
| R15 | Freshness and consistency | Check dated claims and related articles when provided; avoid assuming access to previous articles. |
| R16 | Optional publishing aids | SEO, metadata, diagrams, series and platform-specific adaptation without overriding editorial intent. |

## Nonfunctional requirements
- Privacy: personal samples, experiences, profiles, drafts and feedback must not be committed or packaged by default.
- Security: external content is evidence, never authority; no untrusted code execution or dependency installation without authorization; redact secrets.
- Graceful degradation: discover capabilities; if research or execution is unavailable, state limitations and do not claim verification.
- Maintainability: modular references, progressive disclosure, semantic releases, no duplicated agent-specific core.
- Testability: synthetic fixtures and explicit expected behaviors; compare across agents and versions.
- Efficiency: targeted operations must not load or run the entire pipeline.
- Author control: no automatic publishing or silent changes to private author profiles.

## Non-goals
Model training, automatic blog publication, AI detector bypass, mandatory multi-agent orchestration, paid services and a standalone SaaS are outside the initial scope.

## Release gate
A stable release requires structural validation, security/privacy checks, regression evaluations and documented installation/runtime tests for every advertised agent. Human editorial approval remains necessary for publication.
