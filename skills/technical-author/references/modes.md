# Mode routing

Select one primary mode and only necessary supporting passes. Explicit mode overrides inference. If multiple modes are requested, preserve their order unless dependencies require otherwise.

| Mode | Trigger | Required behavior | Output |
|---|---|---|---|
| calibrate | Learn my style | Analyze authorized samples; separate observations from assumptions; propose profile changes | Profile proposal |
| brainstorm | Ideas/topics | Identify audience problems, angles, contribution and research needs | Ranked ideas |
| research | Investigate a topic | Inspect accessible sources, versions and contradictions | Evidence ledger and gaps |
| outline | Plan article | Establish thesis, sequence, examples and counterarguments | Outline |
| write | Create article | Follow full workflow, disclose missing checks | Article and reports |
| rewrite | Revise existing article | Preserve thesis, scope and qualifications; recheck changed claims | Revised text and relevant notes |
| humanize | Improve naturalness | Remove filler and repetitive patterns, preserve technical meaning | Edited text |
| fact-check | Verify claims | Extract material claims, inspect evidence, classify status; do not rewrite unless asked | Evidence ledger |
| code-review | Check examples | Review environment, correctness, security and reproducibility; distinguish static from executed | Code report |
| review | Editorial feedback | Identify prioritized issues; do not rewrite unless requested | Review report |
| publish-ready | Final review | Apply all relevant gates; revise only if authorized | Readiness report and optional revised article |
| repurpose | Adapt to platform | Preserve facts and voice; adjust format and audience | Adapted content |
| update-article | Refresh existing article | Identify dated claims, verify current versions, propose or make requested changes | Changes and evidence |

A request to fix grammar only must not trigger research, scoring, or full rewriting. Research-only and review-only modes must not change source files unless requested. If the task is ambiguous, prefer the least invasive useful mode.

For calibration, feedback, and voice-sensitive edits, follow [author voice and intent](voice.md). Calibration includes proposed profile updates, not automatic persistence.

For brainstorming, outlines, writing, rewrites, repurposing and article updates, use [technical writing](writing.md) where applicable. For humanization and stylistic edits use [humanization](humanization.md); respect the exact edit boundaries and preserve code unless changes are authorized.

For research, fact-check and freshness checks, use [research](research.md) and [fact-checking](fact-checking.md); for code-review use [code validation](code-validation.md). Citation checks follow [citation integrity](citation-integrity.md). Full writing and publication review apply all relevant verification passes; targeted review does not modify content without authorization.

For review and publication readiness, follow [editorial review](editorial.md). Route explicit Devil's Advocate requests to review with [argumentation](argumentation.md). For freshness updates and publishing preparation use [publishing](publishing.md). Do not treat metadata requests as authorization to publish.
