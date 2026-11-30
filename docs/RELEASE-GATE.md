# Release gate — publication on hold

The maintainer explicitly requires testing before public distribution. This milestone prepares local installation only.

Do not create Git tags, GitHub Releases, registry uploads, marketplace listings, submissions, or automated publishing workflows until the maintainer explicitly authorizes publication after reviewing results. Ordinary development PRs in the existing public repository are not release approval.

Before proposing a release:
- Complete structural checks and package tests.
- Inspect archive contents for private data and verify the license decision.
- Run installation smoke tests on each advertised agent/version.
- Execute meaningful behavioral evaluations using synthetic fixtures and authorized private samples; record failures, not-run cases and limitations.
- Resolve critical defects and review compatibility claims.
- Obtain explicit maintainer approval for version, artifacts and destination.

No official marketplace acceptance or agent compatibility is implied. Packaging is local only; no release workflow is installed.

## Current checkpoint (preview 0.7.2)

The hardening PR CI passed structural checks, 27 unit tests and local package generation. Preliminary Claude Code response reviews have been performed; complete formal targeted UAT, private author effectiveness evaluation, host-specific compatibility evidence, archive/privacy inspection and license decision remain release requirements. See [validation status](VALIDATION-STATUS.md). Development may continue with a controlled private author pilot without waiving any acceptance requirement. No release approval has been granted.
