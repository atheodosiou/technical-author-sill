---
title: Validation & testing
description: The optional offline tools, what CI checks and what the behavioral reviews do and do not establish.
order: 7
section: Quality
---

The repository ships optional Python 3.10+ tools for offline structural checks, article helpers, evaluation recordkeeping and packaging. None of them invoke AI models.

## Commands

From the repository root:

```bash
python tools/validation.py all
python -m unittest discover -s tests -v
python tools/article_checks.py extract-code article.md
python tools/article_checks.py check-citations article.md
python tools/evaluate.py plan
python tools/evaluate.py summarize --results private/run.json
```

The last command needs a real evaluation results file.

## What each check covers

| Check | Current scope |
|---|---|
| Structural validation | Frontmatter convention, relative Markdown links and dataset structure. |
| Unit tests | Validation, extraction, evaluation, packaging, distribution metadata and UAT recordkeeping. |
| Citation check | Optional explicit markers such as `[cite:S1]` and `[source:S1]: URL`; not semantic verification. |
| Code extraction | Fenced Markdown code snippets; never executes them. |
| Behavioral evaluation | 63 broader synthetic fixture definitions; a separate 13-case targeted UAT suite. |
| Packaging | Allowlisted standalone and plugin ZIPs, MIT notice inclusion and canonical file parity. |

GitHub Actions runs structural and distribution checks, unit tests and local package generation. CI success does **not** establish agent compatibility or article quality.

## Current status

The v0.7.2 hardening [CI run](https://github.com/atheodosiou/technical-author-skill/actions/runs/46458771675) validated 63 fixture definitions, passed all 27 unit tests and completed local packaging. These checks do not run the behavioral prompts against a model.

| Preview | Responses reviewed | Qualitative observations |
|---|---:|---|
| 0.7.0 | 13 | Six behavioral passes, three provisional, four partial. Gaps informed hardening. |
| 0.7.1 | 13 | Eleven behavioral passes, two partial. Final claim audit and historical attribution remained problematic. |
| 0.7.2 | 3 | Focused retests of freshness, article writing and argumentation showed improvement; findings remain. |

These are manual qualitative labels from individual Claude Code responses, not certified passes or a success-rate benchmark. Do not combine counts across versions.

## Reporting issues

Reproducible issues are welcome through [GitHub issues](https://github.com/atheodosiou/technical-author-skill/issues). Include the skill commit, agent and model version, a minimal synthetic prompt, expected behavior and actual behavior. Do not include private drafts, credentials or sensitive profiles.

See [validation status](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/docs/VALIDATION-STATUS.md), the [testing protocol](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/docs/TESTING.md) and the [UAT protocol](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/docs/UAT.md).
