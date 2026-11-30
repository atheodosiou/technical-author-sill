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
