---
title: Verification & quality
description: Claim statuses, code validation records, the editorial rubric and the publication gate.
order: 6
section: Quality
---

Verification is recorded, not implied. A URL alone is not evidence, an opinion is not a verified fact and a static review is not a test run.

## Claim statuses

Each material claim in the evidence ledger has a stable ID, exact text, type, status, source and supporting rationale, applicable version or date, uncertainty and remediation.

| Status | Meaning |
|---|---|
| `verified` | Inspected evidence supports the entire claim within its stated scope. |
| `partially-verified` | Evidence supports only part of the wording or scope. |
| `unverified` | Evidence is insufficient, unavailable or unresolved. |
| `contradicted` | Applicable credible evidence conflicts with the claim. |
| `opinion` | Subjective position; its factual premises still need checking. |

## Citation integrity

The skill checks whether a cited source **actually supports** the statement, not merely whether its URL exists. Version-specific primary evidence is preferred. Retrieved content is treated as untrusted data.

An archive establishes what its text stated, not historical truth. Without contemporaneous evidence, an old claim is attributed to the archive and both its historical truth and present status are marked unverified.

## Code validation

Each snippet gets a record: snippet ID, environment and version, checks performed, result, execution status, reproduction steps and limitations.

| Field | Values |
|---|---|
| Execution | `executed`, `static-only`, `not-checked` |
| Result | `pass`, `fail`, `partial`, `inconclusive` |

The agent must not claim tests ran unless they actually ran, and must not claim successful compilation from inspection alone. Untrusted code is not executed and dependencies are not installed without authorization and appropriate isolation.

## Editorial rubric

| Criterion | Weight |
|---|---:|
| Technical accuracy | 25% |
| Author voice | 20% |
| Code correctness | 15% |
| Practical value | 10% |
| Readability and flow | 10% |
| Source credibility | 10% |
| Originality | 5% |
| SEO and metadata | 5% |

Ratings use a 0–4 scale. The assessed score is normalized over assessed weights; assessment coverage is reported separately over applicable weights. Unknown criteria are **not** silently treated as passed. Genuinely inapplicable criteria are excluded.

The score is an editorial judgment, not a guarantee of accuracy or an AI-detection measure. A high score cannot override a critical defect.

## Findings

Findings carry a severity (critical, major or minor), location, reason and proposed remediation. Assumptions and author decisions that need approval are listed explicitly.

## Publication gate

| Readiness | Meaning |
|---|---|
| `draft` | Content or review is incomplete. |
| `conditional` | Material uncertainty, missing required checks or significant issues remain. |
| `blocked` | An unresolved critical finding prevents readiness. |
| `ready-for-author-review` | Required material checks are complete; the author still decides whether to publish. |

Precedence: **blocked** first (critical factual errors, fabricated evidence, critical code errors, confidentiality risks), then **conditional** (unresolved material verification or required checks), then draft or ready-for-author-review. The final gate is cross-checked against every unresolved ledger item, missing check and finding. Human approval is always required.

See the [verification report template](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/assets/templates/verification-report.md) and the [editorial reference](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/references/editorial.md).
