---
title: Project & contributing
description: Repository layout, every project document, how to give feedback and the license.
order: 10
section: Project
---

## Repository layout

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
├── site/                     # This website (Astro), not part of the skill package
├── plugin.json               # Portable plugin metadata
├── .claude-plugin/           # Claude manifest and local catalog
├── .github/workflows/        # Validation, site build and Pages deploy
├── LICENSE                   # MIT notice, included in the ZIPs
├── CONTRIBUTING.md
└── SECURITY.md
```

## Development

```bash
# Skill checks (optional, Python 3.10+)
python tools/validation.py all
python -m unittest discover -s tests -v

# Website (Node.js)
cd site && npm ci && npm run dev
```

The website reads the release version from `skills/technical-author/SKILL.md` at build time. Pull requests that touch the site are checked with `astro check` and a full build; merges to `main` deploy it to GitHub Pages.

## Project documents

| Document | What it records |
|---|---|
| [Requirements](https://github.com/atheodosiou/technical-author-skill/blob/main/docs/REQUIREMENTS.md) | What the skill must and must not do. |
| [Architecture](https://github.com/atheodosiou/technical-author-skill/blob/main/docs/ARCHITECTURE.md) | Layout, pipeline, contracts, capability negotiation and quality model. |
| [Roadmap](https://github.com/atheodosiou/technical-author-skill/blob/main/docs/ROADMAP.md) | Milestones M0–M8 and their exit criteria. |
| [Installation](https://github.com/atheodosiou/technical-author-skill/blob/main/docs/INSTALLATION.md) | The repository copy of the install guide, including checksums. |
| [Distribution readiness](https://github.com/atheodosiou/technical-author-skill/blob/main/docs/DISTRIBUTION.md) | Verified formats, archive layouts, channel checklist and submission decisions. |
| [Release controls](https://github.com/atheodosiou/technical-author-skill/blob/main/docs/RELEASE-GATE.md) | What was approved for publication and what still needs approval. |
| [Beta release notes](https://github.com/atheodosiou/technical-author-skill/blob/main/docs/BETA-RELEASE-NOTES.md) | What the 0.7.2 beta includes and its known limits. |
| [Validation status](https://github.com/atheodosiou/technical-author-skill/blob/main/docs/VALIDATION-STATUS.md) | CI results and preliminary behavioral reviews. |
| [Testing](https://github.com/atheodosiou/technical-author-skill/blob/main/docs/TESTING.md) and [UAT](https://github.com/atheodosiou/technical-author-skill/blob/main/docs/UAT.md) | Result format, compatibility matrix and acceptance protocol. |
| [Pilot results](https://github.com/atheodosiou/technical-author-skill/blob/main/docs/PILOT-RESULTS.md) and [pilot protocol](https://github.com/atheodosiou/technical-author-skill/blob/main/docs/AUTHOR-PILOT.md) | The Real Author Pilot findings and the reference protocol. |
| [Changelog](https://github.com/atheodosiou/technical-author-skill/blob/main/CHANGELOG.md) | Published beta and earlier development checkpoints. |
| [Full reference README](https://github.com/atheodosiou/technical-author-skill/blob/main/README-REFERENCE.md) | The previous long-form README, kept for reference. |

## Feedback

Reproducible issues and suggestions are welcome through [GitHub issues](https://github.com/atheodosiou/technical-author-skill/issues). Include the skill commit, agent and model version, a minimal synthetic prompt, the expected behavior and the actual behavior. Do not include private drafts, credentials or sensitive profiles.

## Contributing

Keep changes focused. Describe the problem, the resulting behavior, the validation you actually ran and its limits. See the [contribution guide](https://github.com/atheodosiou/technical-author-skill/blob/main/CONTRIBUTING.md). Further releases and directory submissions require separate maintainer authorization; see the [release controls](https://github.com/atheodosiou/technical-author-skill/blob/main/docs/RELEASE-GATE.md).

## License

Technical Author is licensed under the [MIT license](https://github.com/atheodosiou/technical-author-skill/blob/main/LICENSE). Contributions are intended for this MIT-licensed project; do not include third-party material with incompatible terms.
