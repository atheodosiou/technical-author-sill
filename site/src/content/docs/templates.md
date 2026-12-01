---
title: Templates
description: The nine briefs, scaffolds and report formats bundled with the skill, and when to use each.
order: 4.5
section: Use
---

The skill ships its templates in `skills/technical-author/assets/templates/`. The agent loads only the ones a request needs. You can also open them yourself to prepare a brief or to know what a report will contain.

## Planning

| Template | Use it to |
|---|---|
| [Article brief](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/assets/templates/article-brief.md) | State topic, audience, language, purpose, thesis, depth (beginner to architect), scope, target versions and authorized samples before writing. |
| [Author profile](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/assets/templates/author-profile.md) | Start a private voice profile. Copy it outside the repository and installed skill; unknown fields stay unknown. |

## Article scaffolds

| Template | Structure it suggests |
|---|---|
| [Tutorial](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/assets/templates/tutorial.md) | Reader outcome, prerequisites and versions, mental model, steps with minimal examples, expected results, common errors, alternatives. |
| [Architecture](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/assets/templates/architecture.md) | Context and constraints, decision, boundaries, design rationale, alternatives on consistent criteria, failure modes and costs, when to revisit. |
| [Comparison](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/assets/templates/comparison.md) | The reader's decision, scope and versions, criteria, options on the same basis, evidence and limits, context-dependent recommendation. |
| [Opinion](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/assets/templates/opinion.md) | Thesis and context, why it matters, reasoning and evidence, strongest counterargument, qualified conclusion. |

Each scaffold carries its own guardrails, for example: no hypothetical designs presented as production experience, no fabricated benchmarks, no invented personal opinions.

## Reports

| Template | Contains |
|---|---|
| [Verification report](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/assets/templates/verification-report.md) | Scope and capabilities, claim ledger, source records, code validation table, editorial findings and gate. |
| [Editorial report](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/assets/templates/editorial-report.md) | Mode and scope, passes completed or skipped, findings by severity with status, rubric and readiness. |
| [Publishing checklist](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/assets/templates/publishing-checklist.md) | Items marked pass, fail, unknown or N/A with evidence: thesis, claims, versions, code, counterarguments, voice, no fabrication, confidentiality. |

See [Example output](/docs/example-output/) for what a filled verification report looks like.
