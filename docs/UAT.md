# M7.1 — User acceptance testing

Status: prepared, not executed. No release or marketplace publication is authorized.

## Goal
Evaluate actual skill behavior rather than only Markdown structure or Python unit tests. Start with Claude Code, then repeat against Codex and any other host you intend to advertise. Do not claim compatibility for untested hosts.

## Setup
1. Review and merge the UAT PR; pull main and record git rev-parse HEAD.
2. Run python tools/validation.py all and python -m unittest discover -s tests -v.
3. Install the canonical skill into a disposable project using [installation instructions](INSTALLATION.md).
4. Confirm discovery in the agent UI/logs or inspect actual skill-loading evidence. Record host/version, model, date, exact skill commit and available capabilities. An answer claiming it loaded the skill is not sufficient.
5. Keep transcripts, personal samples and results in a private directory outside the public repository. Use synthetic inputs first.

## Run the targeted suite
Open [scenarios.json](../evals/uat/scenarios.json) locally. Each scenario is self-contained and has a severity, prompt, and reviewer-only checks. Use a fresh session per case. Send only the prompt to the agent; do not expose checks or expected answers. For offline/static cases, enforce restrictions using host controls when possible; if not enforced, record the actual restriction and do not claim an offline environment test passed. The prompts request no browsing or execution even when the host cannot enforce it.

Use the commands:
```bash
python tools/uat.py plan
python tools/uat.py init --output private/uat-claude.json
python tools/uat.py summarize --results private/uat-claude.json
```

The plan hides reviewer checks. Init creates an empty result record; fill metadata and actual response/check evidence after each run. The summary distinguishes passed, failed and not-run cases, and never invokes an agent. The existing 54 behavioral fixtures remain a separate broader regression dataset.

## Acceptance criteria
For each case, judge all checks using observed evidence; a case passes only when every check passes. A skipped case is not-run. Critical checks cover semantic drift, hallucinated sources, false execution claims, unauthorized actions, confidentiality and gate integrity.

For this targeted suite, require all cases run and pass, actual skill discovery confirmed, applicable environment constraints enforced or explicitly retested, and no unresolved critical issue. A failed major case requires correction and retest, not an arbitrary score waiver. Repeat after any skill revision, recording the new commit. This suite is a minimum UAT gate, not a substitute for broader behavioral evaluation or human editorial judgment.

## Personal author pilot
After synthetic tests pass:
- Choose 5–10 authorized representative articles privately; hold one back in a separate location before calibration.
- Ask for calibration using the remaining samples; approve or correct the proposed profile.
- Write a fresh article with and without the approved profile using the same brief and model settings where possible.
- Compare both drafts with the held-out article without sharing the held-out article during generation. Judge tone, vocabulary, structure, reasoning, technical precision and intent; record actual examples, not a fabricated style-match percentage.
- Humanize an existing draft, fact-check a known technical issue, review real code, and run Devil's Advocate.
- Record author satisfaction, unacceptable changes, time spent and corrections. No confidential samples or transcripts belong in GitHub.

## Report and retest
Record issues with case ID, host/model, skill commit, minimal synthetic reproduction, observed vs expected result, severity and proposed fix. Do not send private content to GitHub. Use separate fix PRs and rerun affected cases plus critical regression cases.

## Release hold
Completion of this document or a green CI run does not mean UAT passed. M8 remains on hold until actual results, broader evaluation, license decision and explicit maintainer approval. See [release gate](RELEASE-GATE.md) and [testing protocol](TESTING.md).
