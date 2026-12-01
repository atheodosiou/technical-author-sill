---
title: Modes
description: The 13 request types the skill routes to, what each one does and example prompts you can adapt.
order: 3
section: Use
---

Use natural-language requests. Mode names describe routing instructions, **not** a standalone CLI or guaranteed host slash commands. An explicit mode overrides inference. When a task is ambiguous, the skill prefers the least invasive useful mode.

## All modes

| Mode | Trigger | Required behavior | Output |
|---|---|---|---|
| `calibrate` | Learn my style | Analyze authorized samples; separate observations from assumptions; propose profile changes | Profile proposal |
| `brainstorm` | Ideas or topics | Identify audience problems, angles, contribution and research needs | Ranked ideas |
| `research` | Investigate a topic | Inspect accessible sources, versions and contradictions | Evidence ledger and gaps |
| `outline` | Plan an article | Establish thesis, sequence, examples and counterarguments | Outline |
| `write` | Create an article | Follow the full workflow, disclose missing checks | Article and reports |
| `rewrite` | Revise an existing article | Preserve thesis, scope and qualifications; recheck changed claims | Revised text and notes |
| `humanize` | Improve naturalness | Remove filler and repetitive patterns, preserve technical meaning | Edited text |
| `fact-check` | Verify claims | Extract material claims, inspect evidence, classify status; no rewrite unless asked | Evidence ledger |
| `code-review` | Check examples | Review environment, correctness, security and reproducibility; static vs executed | Code report |
| `review` | Editorial feedback | Prioritized issues; no rewrite unless requested | Review report |
| `publish-ready` | Final review | Apply all relevant gates; revise only if authorized | Readiness report |
| `repurpose` | Adapt to a platform | Preserve facts and voice; adjust format and audience | Adapted content |
| `update-article` | Refresh an article | Identify dated claims, verify current versions, propose or make requested changes | Changes and evidence |

## Scope stays narrow

- A request to fix grammar only must not trigger research, scoring or a full rewrite.
- Research-only and review-only modes must not change source files unless asked.
- Metadata requests are not authorization to publish.
- Explicit Devil's Advocate requests route to `review` with the argumentation procedure.

## Example prompts

### Write a new technical article

```text
Use technical-author in write mode.

Topic: Choosing between Angular Signals and RxJS for application state
Audience: experienced Angular engineers
Depth: L4 (senior)
Language: English
Thesis: Select reactive primitives according to the problem rather than
        replacing an existing approach indiscriminately.
Target version: Angular 19.2

Use my authorized author profile if available.
Research version-specific primary sources, explain trade-offs and provide
small practical examples. Do not invent benchmarks or personal experience.
Return the Markdown article and separate verification and editorial reports.
```

### Fact-check an existing article

```text
Use technical-author in fact-check mode.
Review the attached article against the applicable framework versions.
Extract material claims, inspect primary evidence and report source
support, contradictions and unresolved claims. Do not rewrite the article.
```

### Humanize without changing your position

```text
Use technical-author in humanize mode.
Improve the supplied draft's readability and match my approved profile.
Remove generic introductions and filler. Preserve technical terminology,
qualifications, quotations, links and code. Flag factual concerns separately.
Do not add personal anecdotes or change my thesis.
```

### Validate code examples

```text
Use technical-author in code-review mode.
Review the TypeScript examples in the supplied article.
Check imports, API compatibility, expected behavior and security.
Use static review only; do not execute code or install dependencies.
Report each snippet's status and limitations.
```

### Challenge an architectural argument

```text
Use technical-author in review mode, focusing on Devil's Advocate.
Challenge my preference for a modular monolith in a small engineering team.
Identify the strongest relevant counterargument, hidden assumptions,
alternative designs and conditions that would change the recommendation.
Return findings only; do not rewrite my position.
```

### Prepare a final editorial review

```text
Use technical-author in publish-ready mode.
Review the latest revision, recheck changed claims and code, evaluate
the editorial rubric, and report any publication blockers.
Keep review notes separate from the article. Do not publish or upload it.
```

## Article brief

For larger pieces, start from the [article brief template](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/assets/templates/article-brief.md): topic, audience, language, purpose, technical depth, thesis and constraints. The skill asks only for missing information that would materially change the result; otherwise it states its assumptions.

The full behavior contract is in [references/modes.md](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/references/modes.md).
