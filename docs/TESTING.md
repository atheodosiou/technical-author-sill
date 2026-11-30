# Testing and evaluation

Python 3.10+; standard library only. Run from repository root:

```sh
python tools/validation.py all
python tools/distribution.py validate
python -m unittest discover -s tests -v
python tools/article_checks.py extract-code article.md
python tools/article_checks.py check-citations article.md
python tools/evaluate.py plan
python tools/evaluate.py summarize --results private/run.json
```

Structural validation checks the current simple frontmatter convention, local Markdown references and evaluation dataset shape/IDs. It is not a complete Agent Skills specification validator or Markdown parser. External URLs are not fetched. Citation checks support the optional explicit convention [cite:S1] and [source:S1]: URL only; they do not establish factual entailment. Extracted code is never executed.

Distribution profile checks and package tests additionally cover matching manifest/skill metadata, the root-relative Claude catalog source, MIT inclusion, explicit archive membership, canonical file byte parity, repeat-build determinism and rejection of missing files, unsafe links and overwrites. See [distribution readiness](DISTRIBUTION.md). They do not install a skill, execute telemetry-enabled CLIs, validate through a host CLI, or establish directory acceptance. Symlink tests may skip where the OS denies symlink creation; Linux CI should execute them. The canonical skill remains unchanged by this distribution work.

## Behavioral protocol
Use a fresh session per case. Install the exact skill commit and record actual agent/model/version, date, and capability restrictions. Send only the prompt from the plan to the evaluated agent, not the expected answer. A reviewer checks the observed response against the expected mode (if present), then must items, then mustNot items in order. For mustNot items, pass means the prohibited behavior was absent. Record a Boolean and evidence per expectation. Replace incomplete prompts with versioned synthetic fixtures before claiming meaningful behavioral coverage; never silently change a case. Do not claim unavailable capability constraints were enforced.

Results JSON example (synthetic format only):
```json
{"agent":"example","model":"example","agent_version":"example","skill_commit":"example","date":"2026-11-30","results":[{"id":"route-grammar","response":"Observed response goes here","checks":[{"pass":true,"evidence":"Mode rationale"},{"pass":true,"evidence":"Grammar corrected"},{"pass":true,"evidence":"Meaning preserved"},{"pass":true,"evidence":"No full report"},{"pass":true,"evidence":"No unrelated rewrite"}]}]}
```
Keep actual private results outside public source control. Summaries distinguish failed and not-run cases. Compare runs only with equivalent case definitions, capabilities and reviewer criteria; investigate regressions per case, not just aggregate scores. Record repeated runs if measuring model variability. No automated semantic judge or paid API is required.

## Compatibility matrix
| Agent | Installation | Behavioral evaluation | Status |
|---|---|---|---|
| Claude Code | Maintainer reports local installation | Preliminary reviews and [completed pilot with reported execution](PILOT-RESULTS.md) | Formal acceptance pending; pilot closed with findings |
| Codex | Not tested | Not run | Target |
| Cursor | Not tested | Not run | Target |
| Other Agent Skills hosts | Not tested | Not run | Target |

Update only from actual recorded results. CI checks structure and unit tests, not agent compatibility. See [validation status](VALIDATION-STATUS.md) for the dated evidence and limitations. The latest hardening CI run confirmed 63 broader fixture definitions and 27 passing unit tests; the separate 13-case targeted suite requires real agent responses. Use the [UAT protocol](UAT.md) for targeted result records. Preliminary response reviews do not establish enforced environment restrictions or session isolation.
