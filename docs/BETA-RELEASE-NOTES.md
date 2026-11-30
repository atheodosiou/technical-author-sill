# Technical Author 0.7.2 — Beta

Published as a [GitHub pre-release](https://github.com/atheodosiou/technical-author-skill/releases/tag/v0.7.2)
on **2026-12-01 (Europe/Athens)**, tag `v0.7.2`, after explicit maintainer approval.
The two approved ZIPs and `SHA256SUMS` are available on the release page.
See [installation](INSTALLATION.md) for downloads and checksum verification.

## Included

- One canonical Agent Skills workflow for technical writing, author voice,
  research, fact-checking, code review and editorial preparation.
- A standalone skill ZIP and a portable/Claude plugin ZIP containing the same
  canonical skill, references and templates.
- MIT license in both archives; local Claude marketplace catalog in the repository.
- Offline structural, distribution and packaging tools with explicit allowlists.

## Evidence and known limitations

The Real Author Pilot is **completed with findings**. The supplied Claude report
describes four compiled examples, 31 passing assertions and four mutation checks
in a mocked Angular test harness. Some passing assertions confirm defects,
including an autosave race across component recreation. The separately tested
correction was not applied to the article. Raw execution logs were not independently
inspected during distribution preparation.

The author preferred the personalized result in this pilot. Provisional editorial
scores are qualitative judgments, not a validated benchmark. Independent blind
holdout validation, measured editorial effort and full session-condition evidence
were incomplete. Privacy/scope enforcement has known findings; no general safety,
privacy-compliance or factual-accuracy guarantee is made.

Formal targeted UAT acceptance and cross-agent runtime compatibility are not
established. Treat this as an early beta for reviewed local use. Independently
review sources, code, confidential content and every publication decision. The
skill does not substitute for technical review or author approval.

See [pilot results](PILOT-RESULTS.md), [validation status](VALIDATION-STATUS.md),
[installation](INSTALLATION.md) and [distribution details](DISTRIBUTION.md).
Marketplace-directory acceptance is not claimed. No directory submission or
telemetry-enabled installation is part of this beta preparation.
