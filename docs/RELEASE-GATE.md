# Release gate — publication on hold

The maintainer explicitly requires testing before public distribution. This milestone prepares local installation only.

Do not create Git tags, GitHub Releases, registry uploads, marketplace listings, submissions, or automated publishing workflows until the maintainer explicitly authorizes publication after reviewing results. Ordinary development PRs in the existing public repository are not release approval.

Before proposing a release:
- Complete structural checks and package tests.
- Inspect archive contents for private data and verify the approved MIT notice is included.
- Run installation smoke tests on each advertised agent/version.
- Execute meaningful behavioral evaluations using synthetic fixtures and authorized private samples; record failures, not-run cases and limitations.
- Resolve critical defects and review compatibility claims.
- Obtain explicit maintainer approval for version, artifacts and destination.

No official marketplace acceptance or agent compatibility is implied. Packaging is local only; no release workflow is installed.

## Current checkpoint (preview 0.7.2)

Distribution readiness and MIT are in place; the existing distribution CI passed 39 tests and both local package builds. The maintainer has closed [M7.4 as Completed with findings](PILOT-RESULTS.md), with no further pilot/correction cycle requested. Its qualitative judgments and supplied execution report do not certify formal targeted UAT or cross-agent compatibility. Those evidence gaps remain disclosed; closing the pilot does not mark them passed. [Beta release notes](BETA-RELEASE-NOTES.md) are prepared for a separate, explicit decision on version, artifacts, source and destination, including acknowledgment of known limitations. No release approval has been granted and the hold remains active.
