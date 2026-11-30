# Real Author Pilot — completed with findings

Maintainer closeout: **2026-11-30**, preview **0.7.2**. The maintainer has closed
M7.4.1–M7.4.9 and requested distribution preparation without another pilot,
correction cycle or repetition of its tests. This is a sanitized account of the
supplied final assessment and Claude execution report. Raw logs and test source
were **not independently inspected** for this closeout.

## Reported execution evidence

| Check | Reported result | Scope |
|---|---|---|
| Code examples | 4/4 compile | Four illustrative Angular examples with supporting harness code. |
| Test assertions | 31/31 pass | 28 original tests plus 3 tests for a separately proposed correction. Some assertions confirm defects; this is not a defect-free result. |
| Mutation checks | 4/4 detect deliberate defects | Four deliberate changes were reported to fail relevant assertions. |
| Builds | Pass | Development, production, TypeScript strict and Angular strict-template checks. |

Reported environment: Angular **22.3.0**, TypeScript **6.0.3**, RxJS **7.8.2**,
Node.js **26.0.0**, Vitest **5.1.2**, jsdom **30.1.3**. These identify the reported
harness, not an independently verified support matrix. HTTP was mocked and timers
were faked; no real backend, browser end-to-end, SSR or RxJS 6 result is claimed.

The report describes an observed client-side autosave race: destroying and
recreating a component during an in-flight save allows overlapping requests to the
same draft because each service instance owns its own queue. Server-side lost
updates remain a prediction, not an observed result. A root-scoped alternative was
tested separately and reportedly serializes saves across recreation; it was not
applied to the article. Its longer-lived groups/deduplication state introduce a
memory trade-off. The article's reported publication gate remained **conditional**.

Other reported findings include redundant saves after recreation, silently dropped
edits queued after destruction, and selection resetting on sort changes. The last
behavior was disclosed and is an author decision. These are findings about the
pilot article/examples, not evidence that every skill output has those defects.
No article or canonical skill correction is introduced by this closeout.

## Comparative editorial assessment

| Condition | Provisional judgment |
|---|---:|
| Without skill | 54.2/100 |
| With skill | 69.4/100 |
| With skill and author profile | 75.0/100 |

These are qualitative pilot judgments with **90% rubric coverage**, not a
statistically validated benchmark, percentage of voice match, or general effect
size. The author preferred the personalized article (Article C) in this experiment.
The actual reported comparison used three conditions; do not describe it as a
completed execution of every control in the separately prepared two-condition
[reference protocol](AUTHOR-PILOT.md).

| Capability | Maintainer's final qualitative assessment |
|---|---|
| Technical writing and research workflow | Validated qualitatively in this pilot. |
| Fact-checking and citation integrity | Validated with limitations. |
| Code validation | Execution demonstrated according to the supplied report. |
| Voice calibration | Demonstrated; independent blind holdout validation incomplete. |
| Personalized writing | Preferred by the author in this experiment. |
| Editorial feedback loop | Validated with findings. |
| Publication readiness gates | Demonstrated; conditional article status retained. |
| Privacy and scope enforcement | Partial, with known findings; no compliance claim. |
| Cross-agent compatibility | Not formally validated. |

## Closeout and distribution implications

All nine pilot activities are closed by the maintainer: sample collection, voice
calibration, baseline generation, skill-assisted generation, personalized
generation, comparative evaluation, editorial feedback, real-world verification
and final assessment. Final status: **Completed with findings**.

Independent blind holdout validation, measured editorial effort and complete
confirmation of all session conditions were not completed. The installed skill
commit, discovery/isolation details and underlying evidence are not independently
established by this summary. Do not invent missing timings, approvals, controlled
conditions or formal UAT results. Existing private records remain private.

The maintainer's decision closes the pilot with these limitations; it does not
turn them into additional development work in this handoff. No new pilot tests or
article-fix cycle are planned. The broader synthetic/formal UAT evidence gaps and
untested hosts remain disclosed rather than marked passed.

The maintainer subsequently approved the [0.7.2 GitHub beta publication](BETA-RELEASE-NOTES.md)
with these limits and the partial privacy/scope assessment disclosed. It does not
advertise stable reliability, formal cross-agent support or general effectiveness
gains. The [release controls](RELEASE-GATE.md) retain separate authorization for
further publication actions. Pilot closure, skill distribution and article
publication approval are separate decisions.
