# Contributing

Technical Author is a development preview. Read the [release gate](docs/RELEASE-GATE.md)
and [validation status](docs/VALIDATION-STATUS.md) before proposing compatibility
or readiness claims. A development PR is not release authorization.

## Issues and changes

Use the issue templates for a reproducible bug or a focused improvement. Provide
the commit, host/version, model, minimal synthetic input, expected behavior and
observed behavior. Distinguish tool execution from static review and unrun tests.
For vulnerabilities, follow [SECURITY.md](SECURITY.md); avoid public sensitive details.

Keep private writing samples, author profiles, drafts, credentials and raw private
evaluation transcripts outside this public repository. Share only material you
have permission to contribute. Review staged files as well as ignored files.

`skills/technical-author/` is the canonical instruction tree. Keep host adapters
outside it. Documentation/distribution-only PRs should leave it unchanged. Propose
behavior changes separately with the user-facing reason and relevant evaluation
evidence; do not duplicate instructions per host.

## Local validation

Use Python 3.10+; these tools use the standard library only:

```sh
python tools/validation.py all
python tools/distribution.py validate
python -m unittest discover -s tests -v
python tools/package_skill.py
python tools/distribution.py package
python tools/uat.py validate
```

Builders refuse existing ZIP destinations; use `--output` with fresh paths on
repeat runs. Inspect each ZIP with `python -m zipfile -l <path>` and inspect its
actual contents. See [distribution](docs/DISTRIBUTION.md) for layouts and validation
limits. Tests cover structure and packaging, not agent reasoning quality.

Record behavioral results using the [testing](docs/TESTING.md) and [UAT](docs/UAT.md)
protocols. Report failures, skipped checks and cases not run. Do not infer host
compatibility from structural checks.

## Pull requests and licensing

Keep changes focused. Describe the trigger/problem, resulting behavior, actual
validation and limitations. Keep preview versions consistent across manifests and
skill metadata only when a separately scoped version change is intended. Do not
add publishing workflows, tags, releases, marketplace submissions or installation
telemetry as part of routine validation. Maintainer approval is required to lift
the release hold.

The project is licensed under [MIT](LICENSE). Contributions are intended for this
MIT-licensed project; do not include third-party material with incompatible terms.
No contributor agreement or additional assignment of rights is introduced here.
