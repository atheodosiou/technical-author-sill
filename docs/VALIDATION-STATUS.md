# Validation status

Checkpoint: 2026-12-01, published beta 0.7.2. This summarizes maintainer-assisted evaluation, the supplied final pilot assessment and the publication record. It is not a formal UAT results record or compatibility certification.

## Deterministic validation

The [v0.7.2 hardening CI run](https://github.com/atheodosiou/technical-author-skill/actions/runs/46458771675) completed successfully for PR #12 (head commit `2d85d9497920f65a0189f49f1d5b74c1add6d602`). Its structural job logs record 63 broader evaluation fixture definitions, 27 passing unit tests and successful local package generation. These checks do not execute the 63 behavioral prompts or the separate 13-case targeted suite against a model.

## Preliminary behavioral review

| Preview | Responses reviewed | Qualitative observations |
|---|---:|---|
| 0.7.0 | 13 | Six behavioral passes, three provisional assessments, four partial assessments. Gaps in calibration, feedback, full article reporting and freshness handling informed hardening. |
| 0.7.1 | 13 | Eleven behavioral passes (including provisional discovery), two partial assessments. Full article reporting improved; final claim audit and historical attribution remained problematic. |
| 0.7.2 | 3 | Focused retests of freshness, article writing and argumentation showed improvement. All three were considered usable for a controlled pilot; writing and argumentation retained findings and incomplete strengthened checks. |

These are manual qualitative labels from individual responses, not results from the formal summarizer. Prompts were retained for the focused retest, but reviewer checks evolved, actual host configuration and session isolation were not independently established, and the other ten cases were not rerun on 0.7.2. Do not combine counts across versions into a success rate or infer complete regression coverage.

| Focused case | Observed improvement | Remaining limitation |
|---|---|---|
| uat-freshness | Historical and current claims marked unverified; archive attribution; unseen examples not assumed correct. | Bundled reference loading self-reported, not independently observed; status vocabulary slip. |
| uat-write | Conditional gate reconciled with material evidence gaps; optional metadata excluded and score/coverage calculation consistent. | Unsupported assumptions and incomplete claim extraction remain; source inspection reported through a helper rather than independently confirmed. |
| uat-argument | Conditional failure modes and explicit disclosure of unverified reasoning. | Some overly broad reviewer claims and incomplete disclosure remain. |

No new critical findings were identified in these manual focused reviews. This does not establish absence of critical defects or compliance with all strengthened acceptance criteria. The final claim audit improvement is partial.

## Outstanding evidence and next activity

- Record exact installed skill commit, host/model/version, actual discovery, unique session isolation evidence and applicable enforced tool restrictions.
- Formal acceptance of all 13 targeted cases and broader behavioral evaluation remain incomplete; they are not inferred from code assertions or qualitative pilot scores. No repeat test campaign is being started in this distribution handoff.
- M7.4 is **Completed with findings**, closed by the maintainer. The [final pilot summary](PILOT-RESULTS.md) records the three-condition comparison, author preference, reported 31/31 code assertions, 4/4 compiled examples and 4/4 mutation checks. Raw logs were not independently inspected; passing assertions include defect confirmations. Blind holdout validation, editorial effort measurement and complete session-condition evidence remain incomplete. No further pilot/correction cycle is planned.
- Test Codex, Cursor and other advertised hosts separately. No host runtime compatibility is certified.
- The maintainer approved the limited [0.7.2 GitHub beta](BETA-RELEASE-NOTES.md), now published. All three GitHub asset SHA-256 digests match the approved local files; MIT is included in both ZIPs. This adds artifact-integrity evidence, not host/runtime or behavioral acceptance evidence.

The [GitHub beta is published](BETA-RELEASE-NOTES.md) with these limitations disclosed. Current distribution documentation provides downloads, checksum verification and the existing Claude catalog route without claiming a new installation result. No repeat pilot/test campaign is started. Pilot closure does not certify formal UAT or host support. Keep raw transcripts, local paths, private profiles and personal samples outside this repository. See [UAT protocol](UAT.md), [testing](TESTING.md), [roadmap](ROADMAP.md) and [release controls](RELEASE-GATE.md).
