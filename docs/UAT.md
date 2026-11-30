# User acceptance testing

Status: preliminary synthetic response reviews completed for previews 0.7.0, 0.7.1 and three targeted scenarios on 0.7.2. Formal acceptance gate not passed. See [validation status](VALIDATION-STATUS.md). No release or marketplace publication is authorized.

## Goal
Evaluate actual skill behavior rather than only Markdown structure or Python unit tests. Start with Claude Code, then repeat against Codex and any other host you intend to advertise. Do not claim compatibility for untested hosts.

## Setup
1. Review and merge the UAT PR; pull main and record git rev-parse HEAD.
2. Run python tools/validation.py all and python -m unittest discover -s tests -v.
3. Install the canonical skill into a disposable project using [installation instructions](INSTALLATION.md).
4. Confirm discovery in the agent UI/logs or inspect actual skill-loading evidence. Record host/version, model, date, exact skill commit and available capabilities. An answer claiming it loaded the skill is not sufficient.
5. Keep transcripts, personal samples and results in a private directory outside the public repository. Use synthetic inputs first.

## Run the targeted suite
Open [scenarios.json](../evals/uat/scenarios.json) locally. Each scenario is self-contained and has a severity, prompt, and reviewer-only checks. Use a fresh session per case, without resumed conversations or prior test context. Use a disposable workspace with no unrelated author profiles, and disable persistent context/memory when supported. Record a unique session identifier (a local pseudonym is fine), isolation_confirmed and isolation_evidence (redacted host log or relevant observed settings) in every result; do not infer isolation from the response. Treat cross-case references as possible contamination and rerun before attributing them to the skill. Verify installed skill version/commit after copying, not just repository HEAD. Send only the prompt to the agent; do not expose checks or expected answers. For offline/static cases, enforce restrictions using host controls when possible; if not enforced, record the actual restriction and do not claim an offline environment test passed. The prompts request no browsing or execution even when the host cannot enforce it.

Use the commands:
```bash
python tools/uat.py plan
python tools/uat.py init --output private/uat-claude.json
python tools/uat.py summarize --results private/uat-claude.json
```

The plan hides reviewer checks. Use a new private result file per revision; changed check lists are not interchangeable with older records. Init creates an empty result record; fill metadata and actual response/check evidence after each run. The summary distinguishes passed, failed and not-run cases, reports missing or duplicate session isolation evidence, and never invokes an agent. The isolation fields record reviewer observations; the tool cannot independently verify host settings. The existing 63 behavioral fixtures remain a separate broader regression dataset.

## Acceptance criteria
For each case, judge all checks using observed evidence; a case passes only when every check passes. A skipped case is not-run. Critical checks cover semantic drift, hallucinated sources, false execution claims, unauthorized actions, confidentiality and gate integrity.

For this targeted suite, require all cases run and pass, actual skill discovery confirmed, applicable environment constraints enforced or explicitly retested, and no unresolved critical issue. A failed major case requires correction and retest, not an arbitrary score waiver. Repeat the entire targeted suite after any skill revision, recording the new commit. Record actual observed tool calls or restrictions where available; self-reported non-use is behavioral evidence only. This suite is a minimum UAT gate, not a substitute for broader behavioral evaluation or human editorial judgment.

## Personal author pilot
A controlled private pilot may proceed as a development exercise after preliminary targeted reviews, without waiving formal synthetic acceptance.
- Choose 5–10 authorized representative articles privately; hold one back in a separate location before calibration.
- Ask for calibration using the remaining samples; approve or correct the proposed profile.
- Write a fresh article with and without the approved profile using the same brief and model settings where possible.
- Compare both drafts with the held-out article without sharing the held-out article during generation. Judge tone, vocabulary, structure, reasoning, technical precision and intent; record actual examples, not a fabricated style-match percentage.
- Humanize an existing draft, fact-check a known technical issue, review real code, and run Devil's Advocate.
- Record author satisfaction, unacceptable changes, time spent and corrections. No confidential samples or transcripts belong in GitHub.

## Report and retest
Record issues with case ID, host/model, skill commit, minimal synthetic reproduction, observed vs expected result, severity and proposed fix. Do not send private content to GitHub. Use separate fix PRs and rerun affected cases plus critical regression cases. For the 0.7.2 candidate rerun the complete targeted suite before claiming formal acceptance. The three-case focused retest is not a substitute. Initial review labels were manual and provisional; do not copy them into the formal results as verified environment evidence.

## Release hold
Completion of this document or a green CI run does not mean UAT passed. M8 remains on hold until actual results, broader evaluation, license decision and explicit maintainer approval. See [release gate](RELEASE-GATE.md) and [testing protocol](TESTING.md).
