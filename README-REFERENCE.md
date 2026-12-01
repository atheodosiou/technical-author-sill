# Technical Author Skill — full reference README

> **Reference copy.** This is the previous long-form README, kept unchanged for reference. The current overview is the short [README](README.md), and the maintained documentation is the [website](https://atheodosiou.github.io/technical-author-skill/). Status statements below reflect the time they were written; for example, the Claude Directory submission (in review) happened after this text.

**Your voice. Verified evidence. Better technical writing.**

**Website and docs:** [atheodosiou.github.io/technical-author-skill](https://atheodosiou.github.io/technical-author-skill/) · [Install](https://atheodosiou.github.io/technical-author-skill/#install) · [Documentation](https://atheodosiou.github.io/technical-author-skill/docs/)

<p align="center">
  <img src="docs/social-preview.png"
       alt="Technical Author — Agent-agnostic skill for technical writing, fact-checking, code review and publication readiness"
       width="1000" />
</p>

An agent-agnostic skill for software engineers, technical leads, architects, developer advocates and other technical authors who want to produce useful, evidence-based engineering content without losing their personal writing style.

![Beta 0.7.2](https://img.shields.io/badge/status-beta%200.7.2-orange)
![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-blue)
![Python 3.10+ optional](https://img.shields.io/badge/Python-3.10%2B%20(optional)-blue)
[![Validation](https://github.com/atheodosiou/technical-author-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/atheodosiou/technical-author-skill/actions/workflows/validate.yml)
[![Website](https://img.shields.io/badge/website-docs%20%26%20install-a63a22)](https://atheodosiou.github.io/technical-author-skill/#install)

> **Beta 0.7.2 is available:** [download the GitHub pre-release](https://github.com/atheodosiou/technical-author-skill/releases/tag/v0.7.2). The [Real Author Pilot is completed with findings](docs/PILOT-RESULTS.md), including qualitative author preference and reported code execution. General author-effectiveness gains, formal UAT acceptance and cross-agent compatibility are not established. This is an early beta; no stable release or official directory acceptance is claimed. See the [release controls](docs/RELEASE-GATE.md).

## Contents

- [Why Technical Author?](#why-technical-author)
- [Features](#features)
- [Quick start](#quick-start)
- [Installation](#installation)
- [Distribution readiness](docs/DISTRIBUTION.md)
- [Usage](#usage)
- [Personalize your author voice](#personalize-your-author-voice)
- [Editorial workflow](#editorial-workflow)
- [Verification and quality](#verification-and-quality)
- [Validation and testing](#validation-and-testing)
- [Project structure](#project-structure)
- [Privacy and security](#privacy-and-security)
- [Limitations and roadmap](#limitations-and-roadmap)

## Why Technical Author?

A generic writing assistant can produce fluent prose, but fluency alone does not establish technical correctness, preserve a nuanced engineering argument, or make an example reproducible.

Technical Author defines a structured editorial process: learn the author's voice from authorized samples, establish a meaningful thesis, research applicable evidence, review code, challenge assumptions and improve the writing without inventing personal experience.

The skill is Markdown-first and follows the [Agent Skills](https://agentskills.io/specification) format. A single canonical skill serves compatible hosts; optional Python tools support offline structural validation and evaluation recordkeeping. No dedicated service, external API key or Python runtime is required to read the skill instructions. Your agent may have its own costs and requirements.

## Features

| Capability | What the skill instructs the agent to do |
|---|---|
| Author voice | Calibrate tone, vocabulary, rhythm and argumentation from authorized samples; adapt by genre and language. |
| Technical writing | Plan tutorials, architecture articles, comparisons and opinion pieces at five levels of technical depth. |
| Humanization | Remove generic filler and repetitive patterns while retaining meaning, scope and qualifications. |
| Research and fact-checking | Inspect relevant primary evidence, extract claims and document uncertainty. |
| Citation integrity | Check whether a cited source actually supports the statement, not merely whether its URL exists. |
| Code validation | Review syntax, API versions, security and reproducibility; distinguish static review from actual execution. |
| Devil's Advocate | Challenge assumptions, consider alternatives and identify trade-offs without changing the author's position. |
| Editorial review | Prioritize findings, assess quality and coverage, and apply publication blockers. |
| Publishing preparation | Review confidentiality, accessibility, freshness and optional metadata. |
| Feedback loop | Propose profile improvements from approved editorial corrections without silently modifying personal data. |

These are instruction-driven capabilities, not independently guaranteed results. Their effectiveness depends on the host agent, model, tools and available evidence.

## Quick start

The quickest path is the [install section of the website](https://atheodosiou.github.io/technical-author-skill/#install), which links the downloads, checksums and per-agent paths below.

The skill is also listed on [skills.sh](https://www.skills.sh/atheodosiou/technical-author-skill/technical-author). Install it with the [skills CLI](https://skills.sh/docs):

```bash
npx skills add https://github.com/atheodosiou/technical-author-skill --skill technical-author
```

See [Install with skills.sh](#install-with-skillssh) for what this installs and its limits.

Alternatively, download the [standalone skill ZIP](https://github.com/atheodosiou/technical-author-skill/releases/download/v0.7.2/technical-author-0.7.2-beta-skill.zip) and [SHA256SUMS](https://github.com/atheodosiou/technical-author-skill/releases/download/v0.7.2/SHA256SUMS) from the beta release. Follow the [checksum and installation guide](docs/INSTALLATION.md), then copy the extracted `technical-author/` folder, including its MIT license, into your agent's skill directory.

For source development instead, clone the repository at the released tag:

```bash
git clone --branch v0.7.2 https://github.com/atheodosiou/technical-author-skill.git
cd technical-author-skill
```

For a source checkout, copy the complete `skills/technical-author/` directory plus the repository `LICENSE` into an appropriate agent skill directory (see below). Start a fresh session and try:

```text
Use the technical-author skill in humanize mode.
Edit only this sentence:
"This pattern may reduce allocations in some workloads."
Preserve uncertainty and technical meaning.
```

Expected behavior: a concise edit, if needed, that retains the conditional claim. The agent should not invent measurements, guarantee improvement or run a full editorial audit. This is a smoke-test expectation, not a recorded agent result.

## Installation

### Requirements

- An agent that supports the Agent Skills format or can read the complete skill instructions and relative references.
- A downloaded beta ZIP, or Git for a source checkout/custom Git-hosted catalog.
- Python 3.10+ only for optional validation, packaging and evaluation tools.
- Research and execution capabilities if you want external fact-checking or executed code validation.

### Install with skills.sh

Technical Author is listed on [skills.sh](https://www.skills.sh/atheodosiou/technical-author-skill/technical-author), the open directory for Agent Skills. The listing gives this command (requires Node.js for `npx`):

```bash
npx skills add https://github.com/atheodosiou/technical-author-skill --skill technical-author
```

- The CLI fetches the skill from this GitHub repository, not from the v0.7.2 release ZIP, so it is not pinned to the release tag or covered by `SHA256SUMS`. Use the standalone ZIP below if you need the exact checksummed release.
- skills.sh is a third-party directory. Its [documentation](https://skills.sh/docs) describes installation telemetry used for rankings. A skills.sh listing is not an official Anthropic, OpenAI or Cursor directory listing.
- Installing through skills.sh does not add a runtime-compatibility result; the per-agent status in the table below still applies.
- Do not also install the standalone copy or the plugin in the same scope, to avoid duplicate discovery.

### Standalone skill

Copy the extracted standalone `technical-author/` folder into an empty destination. For a source checkout, use the entire canonical `skills/technical-author/` directory plus `LICENSE`, not just `SKILL.md`:

| Target agent | Project-local path | User-local path | Runtime status |
|---|---|---|---|
| Claude Code | `.claude/skills/technical-author` | `~/.claude/skills/technical-author` | Preliminary manual testing; formal acceptance pending |
| OpenAI Codex | `.agents/skills/technical-author` | `~/.agents/skills/technical-author` | Not tested |
| Cursor | `.cursor/skills/technical-author` | `~/.cursor/skills/technical-author` | Not tested |

Paths are relative to the intended project or user home directory. Prefer a disposable project for initial testing. Host versions and discovery rules may vary.

**macOS / Linux — project-local Claude Code example**

Run from the cloned repository; replace the test-project path with an existing disposable project:

```bash
target="/path/to/test-project/.claude/skills/technical-author"
if [ -e "$target" ] || [ -L "$target" ]; then
  echo "Destination already exists; inspect it first."
else
  mkdir -p "$(dirname "$target")" &&
    cp -R skills/technical-author "$target" &&
    cp LICENSE "$target/LICENSE"
fi
```

**Windows PowerShell — project-local Claude Code example**

```powershell
$dest = Join-Path "C:\path\to\test-project" ".claude\skills\technical-author"
if (Test-Path $dest) { throw "Destination already exists" }
New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
Copy-Item -Recurse ./skills/technical-author $dest
Copy-Item ./LICENSE (Join-Path $dest "LICENSE")
```

For Codex or Cursor, substitute the corresponding destination. Open a new agent session in the test project and check that the skill is discovered. Explicitly request `technical-author` in your prompt; use the host's skill invocation UI or command if available.

For the [portable/Claude plugin ZIP](https://github.com/atheodosiou/technical-author-skill/releases/download/v0.7.2/technical-author-0.7.2-beta-plugin.zip) and the existing Claude custom catalog, see the [plugin installation options](docs/INSTALLATION.md#claude-code-plugin-options). These are documented installation paths, not a new runtime-validation claim or official directory listing.

### Local ZIP package (optional)

```bash
python tools/validation.py all
python tools/distribution.py validate
python -m unittest discover -s tests -v
python tools/package_skill.py
python -m zipfile -l dist/technical-author-preview.zip
```

The archive contains a single `technical-author/` directory. Extract and inspect it locally before copying it into the selected skill destination. The builder uses an explicit allowlist, refuses overwriting an existing archive and prints a SHA-256 checksum. Use a new `--output` path to build another archive. It does not publish or upload files.

A Claude Code local plugin manifest is also included for experimentation. Do not load both the standalone copy and local plugin at the same time. See the [installation guide](docs/INSTALLATION.md) for additional details and upstream documentation.

### Updating and removing

Review incoming changes before updating. Record the tested commit with `git rev-parse HEAD`. Replace only the installed skill directory after backing up or moving the previous version; keep the private author profile separate. To uninstall, remove only the installed copy from the chosen skill directory and start a fresh session. Do not delete the source repository or private profile.

## Usage

Use natural-language requests. The following mode names describe routing instructions, not a standalone CLI or guaranteed host slash commands.

| Mode | Purpose |
|---|---|
| `calibrate` | Learn the author's voice and propose a private profile. |
| `brainstorm` | Find article ideas and meaningful angles. |
| `research` | Collect evidence without drafting an article. |
| `outline` | Plan thesis, structure and examples. |
| `write` | Draft a complete article and relevant editorial reports. |
| `rewrite` | Revise existing content within the requested scope. |
| `humanize` | Improve naturalness without semantic drift. |
| `fact-check` | Verify material claims and citations. |
| `code-review` | Review code examples and report validation limits. |
| `review` | Return prioritized editorial findings, including Devil's Advocate when requested. |
| `publish-ready` | Assess the final revision against publication gates; does not publish. |
| `repurpose` | Adapt content to another platform or format. |
| `update-article` | Identify stale claims and refresh authorized content. |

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

### Humanize without changing the author's position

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

See [mode routing](skills/technical-author/references/modes.md) for the complete behavior contract and [article brief](skills/technical-author/assets/templates/article-brief.md) for a reusable starting point.

## Personalize your author voice

The public skill does not contain a personal author profile. Each author supplies their own material.

1. Copy the empty [author profile template](skills/technical-author/assets/templates/author-profile.md) to a private location outside the repository and installed skill.
2. Select representative writing samples you own or are authorized to use. Five to ten is a useful starting point, not a requirement. Include examples matching the language and genre you want to produce.
3. Explicitly authorize the agent to access those files. Exclude confidential employer or customer information.
4. Ask for calibration, inspect the proposed profile and approve only the changes you agree with.
5. Supply the approved profile when writing or editing future articles. Reserve a representative sample for evaluation where possible.

```text
Use technical-author in calibrate mode.

Analyze the writing samples I have explicitly supplied.
Identify recurring tone, vocabulary, sentence rhythm, paragraph structure,
technical depth, reasoning and formatting preferences.
Separate observed traits from inferences and confirmed opinions.
Return a proposed author profile with evidence IDs and confidence levels.
Do not save or overwrite any files until I approve the content and location.
```

For later revisions:

```text
Compare this original draft with my approved final version.
Propose scoped profile changes from recurring editorial feedback.
Separate factual corrections from stylistic preferences.
Show the proposed diff; do not apply it without approval.
```

Calibration is instruction-based personalization, not model fine-tuning. Without representative samples, voice matching remains provisional. Read the [voice procedure](skills/technical-author/references/voice.md) and [feedback procedure](skills/technical-author/references/voice-feedback.md) for details.

## Editorial workflow

```mermaid
flowchart TD
    A[Author brief] --> B[Research]
    B --> C[Outline]
    C --> D[Draft]
    D --> E[Fact check]
    E --> F[Code validation]
    F --> G[Counterargument review]
    G --> H[Voice edit and humanization]
    H --> I[Reverify changed claims and code]
    I --> J[Final editorial gate]
    J --> K[Author review]
```

Full article creation follows these stages, including a final claim audit and reconciliation of the evidence ledger with the readiness gate. Scoped mode execution requires the relevant bundled references; inability to read them must be disclosed. Targeted requests load only the relevant procedures. A small grammar edit should not trigger a complete research and editorial pipeline.

Typical deliverables for full writing are the Markdown article, evidence ledger, code validation report when applicable, editorial findings, readiness status and remaining uncertainties. Publishing metadata is optional. Private reports remain separate from public-facing text.

## Verification and quality

### Evidence and code

| Claim status | Meaning |
|---|---|
| `verified` | Inspected evidence supports the entire claim within its stated scope. |
| `partially-verified` | Evidence supports only part of the wording or scope. |
| `unverified` | Evidence is insufficient, unavailable or unresolved. |
| `contradicted` | Applicable credible evidence conflicts with the claim. |
| `opinion` | Subjective position; its factual premises still need checking. |

Code validation records execution separately as `executed`, `static-only` or `not-checked`, with a result of pass, fail, partial or inconclusive. The agent must not claim tests ran unless they actually ran. If the necessary sources or tools are unavailable, it must disclose the limitation.

### Editorial rubric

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

Ratings use a 0–4 scale. The assessed score is normalized over assessed weights; assessment coverage is reported separately over applicable weights. Unknown criteria are not silently treated as passed. Genuinely inapplicable criteria are excluded.

The score is an editorial judgment, not a guarantee of accuracy or an AI-detection measure. A high score cannot override a critical defect.

| Readiness | Meaning |
|---|---|
| `draft` | Content or review is incomplete. |
| `conditional` | Material uncertainty, missing required checks or significant issues remain. |
| `blocked` | An unresolved critical finding prevents readiness. |
| `ready-for-author-review` | Required material checks are complete; the author still decides whether to publish. |

See the [verification report template](skills/technical-author/assets/templates/verification-report.md) and [editorial rubric](skills/technical-author/references/editorial.md).

## Validation and testing

From the repository root:

```bash
python tools/validation.py all
python -m unittest discover -s tests -v
python tools/article_checks.py extract-code article.md
python tools/article_checks.py check-citations article.md
python tools/evaluate.py plan
python tools/evaluate.py summarize --results private/run.json
```

The last command requires a real evaluation results file; it does not invoke AI models.

| Check | Current scope |
|---|---|
| Structural validation | Current frontmatter convention, relative Markdown links and dataset structure. |
| Unit tests | Validation, extraction, evaluation, packaging, distribution metadata and UAT recordkeeping; see the current CI run for counts and skips. |
| Citation check | Optional explicit markers such as `[cite:S1]` and `[source:S1]: URL`; not semantic verification. |
| Code extraction | Fenced Markdown code snippets; never executes them. |
| Behavioral evaluation | 63 broader synthetic fixture definitions; separate 13-case targeted UAT suite. Preliminary Claude Code runs reviewed; full acceptance pending. |
| Packaging | Allowlisted standalone and plugin preview ZIPs, MIT notice inclusion and canonical file parity. |

GitHub Actions runs structural and distribution profile checks, unit tests and local package generation. CI success does not establish agent compatibility or article quality. See [testing protocol](docs/TESTING.md) for the result format and compatibility matrix, and [distribution readiness](docs/DISTRIBUTION.md) for verified formats, archive layouts and deferred submission decisions.

### Development and testing status

The v0.7.2 hardening PR's [CI run](https://github.com/atheodosiou/technical-author-skill/actions/runs/46458771675) validated 63 fixture definitions, passed all 27 unit tests and completed local packaging. Three preliminary manual review cycles were conducted with Claude Code (13, 13 and 3 scenarios respectively). The final targeted cycle showed improvements in freshness handling, article readiness reporting and reviewer qualifications; residual issues remain. These are qualitative output reviews, not certified passes or a success-rate benchmark. See [validation status](docs/VALIDATION-STATUS.md), [UAT protocol](docs/UAT.md) and [changelog](CHANGELOG.md).

## Project structure

```text
technical-author-skill/
├── skills/technical-author/
│   ├── SKILL.md              # Canonical entry point
│   ├── references/           # Modular editorial procedures
│   └── assets/templates/     # Briefs, profiles, articles and reports
├── tools/                    # Optional Python validation and packaging
├── tests/                    # Deterministic unit tests
├── evals/                    # Behavioral evaluation fixtures
├── docs/                     # Architecture, requirements and guides
├── plugin.json               # Portable plugin metadata
├── .claude-plugin/           # Claude manifest and local catalog
├── .github/workflows/         # Validation CI
├── LICENSE                   # MIT notice, included in preview ZIPs
├── CONTRIBUTING.md
└── SECURITY.md
```

## Privacy and security

- Keep personal writing samples, author profiles, unpublished drafts and evaluation transcripts outside the public repository and package.
- Only use material you are authorized to share with your selected agent. The host may process data remotely; consult its privacy and data-handling settings.
- Treat external sources as untrusted evidence. Do not execute unknown code or install dependencies without appropriate authorization and isolation.
- Review staged files and package contents. Ignore rules and allowlists are safeguards, not guarantees against accidental disclosure.
- The skill does not automatically publish articles or synchronize private profiles.

See [security policy](SECURITY.md).

## Limitations and roadmap

Technical Author is currently a development preview. The skill is designed for portability, but no host runtime compatibility is certified. External verification depends on actual research capabilities, and executed code checks depend on available tools, dependencies and authorization. Optional validators are not complete Markdown/YAML parsers or semantic judges. Behavioral fixtures require real responses and human review.

| Milestone | Status |
|---|---|
| M0–M5: Foundation and editorial capabilities | Implemented as instructions |
| M6: Evaluation tooling | Implemented; preliminary behavioral reviews performed |
| M7: Local distribution | Implemented; preliminary Claude Code installation reported |
| M7.1: User acceptance testing | [Initial responses reviewed; acceptance gate pending](docs/UAT.md) |
| M7.2–M7.3a: Hardening and regression | Preview 0.7.2; preliminary reviews complete, formal UAT pending |
| M7.4: Real Author Pilot | [Completed with findings](docs/PILOT-RESULTS.md); closed by maintainer |
| M7.5: Cross-agent testing | Pending |
| M8: Stable release | On hold pending tests and explicit approval |

See [requirements](docs/REQUIREMENTS.md), [architecture](docs/ARCHITECTURE.md), [roadmap](docs/ROADMAP.md) and [release gate](docs/RELEASE-GATE.md).

## Feedback and licensing

Reproducible issues and suggestions are welcome through GitHub issues. Include the skill commit, agent/model version, a minimal synthetic prompt, expected behavior and actual behavior. Do not include private drafts, credentials or sensitive profiles.

Licensed under [MIT](LICENSE). See [contribution guidance](CONTRIBUTING.md) for focused changes and synthetic bug reports. The [release controls](docs/RELEASE-GATE.md) record approval for the published GitHub beta; further releases and directory submissions require separate authorization.
