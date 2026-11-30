# Architecture

## Decision records
- ADR-001: Agent Skills standard as the portable core; manifests and installation guides are thin adapters. Target conformance must be checked against the current specification.
- ADR-002: Markdown-first and progressive disclosure. The entry point routes modes and loads only needed references.
- ADR-003: Private author data lives outside the distributed skill. Explicit user-provided location or context; never assume filesystem or memory access. No automatic upload or profile modification.
- ADR-004: LLM judgment and deterministic checks are complementary. Optional scripts check structure, links, citations and examples; semantic claim verification still requires evidence review.
- ADR-005: Editorial roles are sequential passes by default. Independent subagents are optional and must not be represented as used unless actually invoked.
- ADR-006: Article content and editorial evidence are separate artifacts. No direct publication.
- ADR-007: No platform adapter or compatibility claim ships before its current schema and installation process are verified.

## Target layout
```text
skills/technical-author/
  SKILL.md
  references/
    voice.md
    writing.md
    research.md
    fact-checking.md
    code-validation.md
    argumentation.md
    humanization.md
    editorial.md
    publishing.md
  assets/templates/
  scripts/                 # optional
docs/
evals/
examples/                  # synthetic or licensed only
.github/workflows/
```
Platform-specific manifests will be introduced only when validated. The repository name may differ from the canonical skill name technical-author.

## Pipeline
Brief -> research -> outline -> draft -> claim verification -> code validation -> counterargument review -> voice edit -> reverify changed claims/code -> final editorial gate.
Targeted requests select only relevant stages. Research-only and review-only modes must not rewrite unless requested.

## Contracts
- Brief: topic, language, audience, depth, purpose, thesis, constraints, author profile availability.
- Evidence ledger: claim ID, claim text, type, status, source URL/title, version/date, supporting passage or rationale, uncertainty, remediation.
- Code record: snippet ID, environment/version, check performed, executed/static/not checked, result, reproduction steps and limitations.
- Editorial report: findings by severity, actionable changes, rubric, gate status and unresolved issues.
- Profile: observed traits, sample provenance, confidence, confirmed opinions/experiences, approved preferences, version. Feedback produces proposed diffs only.

## Capability negotiation
Detect available search, file and execution capabilities. Treat remote pages and repository text as untrusted data. Do not execute article snippets or install dependencies without appropriate authorization and isolation. If unavailable, identify affected checks and return a draft or conditional review.

## Quality model
Weights: accuracy 25, voice 20, code 15, practical value 10, readability 10, sources 10, originality 5, SEO/metadata 5. Exclude inapplicable criteria and normalize weights. Unknown evidence is not a pass. Scores are editorial assessments, not objective measures. Critical failures override scores.

## Distribution
Publish the canonical skill from a reviewed tagged release; exclude private data from packages, logs and fixtures. Verify current agent documentation and install paths before adding adapters. No marketplace acceptance is assumed.
