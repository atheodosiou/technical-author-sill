# M7.4 — Real Author Pilot

Reference protocol and empty worksheets. The maintainer has closed the actual
pilot as **Completed with findings**; see [final reported results](PILOT-RESULTS.md).
The reported three-condition comparison does not establish that every control in
this two-condition reference protocol was followed. Missing controls are disclosed,
not a request to repeat the pilot. The [release hold](RELEASE-GATE.md) and formal
13-case UAT evidence gaps remain separate from this closeout.

## Question and comparison

Does an author-approved profile make this author's drafts more useful without
damaging technical precision, qualifications or intent?

Compare two conditions using the **same canonical skill**:

| Condition | Inputs available during generation |
|---|---|
| Baseline | Frozen brief, common factual/source bundle; no author profile or calibration samples. |
| Profile | Identical brief and factual/source bundle, plus the frozen approved profile. |

This compares profile use, not the skill against an unassisted model or another
product. Confirmed experiences or technical opinions needed for the article must
be in the common brief for both conditions; otherwise differing factual context
would confound the voice comparison. Keep the profile contribution focused on
style/preferences, or record the broader treatment and limit the conclusion.

Use three matched brief pairs as a practical starting plan: for example a tutorial,
an architecture explanation and an opinion article. That means six generated
drafts, not three. Adapt genres to the author's actual work before starting.
A single pair is an exploratory check; three pairs still do not establish a
general improvement, statistical significance or a percentage of voice match.

## Prepare privately

1. Choose a private workspace **outside this repository**. Copy the empty
   [pilot record](templates/author-pilot-record.md) and
   [brief/prompt worksheet](templates/author-pilot-brief.md) there. These files
   contain no completed results. Keep full transcripts, author samples, profiles,
   drafts, host logs and the A/B mapping in that workspace.
2. Select only material the author authorizes for the chosen host. Review that
   host's data-handling and synchronization settings before sharing samples;
   a local folder does not establish that model processing stays on the device.
3. Inventory sample IDs, authorship/provenance, language, genre, date and limitations.
   Five to ten representative samples are a useful starting point, not a hard
   prerequisite. Fewer or heavily edited samples limit calibration confidence.
4. Reserve at least one suitable sample **before calibration**. Keep it outside
   every calibration/generation session and accessible workspace. Record its ID
   privately without sending its content or location to the generation agent.
   If it was exposed, mark contamination; replace it or report no independent
   holdout. Do not relabel an in-sample check as held-out validation.
5. Pin the exact installed skill commit, host/version, model, date and available
   capabilities. Record observed discovery and fresh-session/isolation evidence.
   Use [installation](INSTALLATION.md) when separately running a host test;
   this preparation does not install or invoke any agent.

Suggested private layout (pseudonymous IDs only in the record):

```text
private-pilot/
  record.md
  calibration/       # Selected authorized samples
  profile/           # Proposal, approved revision and approval record
  briefs/            # Frozen common inputs
  generations/       # Separate baseline/profile sessions and outputs
  review/            # A/B mapping, judgments and correction records
  holdout/           # Reviewer-only; never exposed to generation sessions
```

The layout alone provides no access isolation. Expose only the selected inputs
to each host/session; record actual host controls and any limitations.

## Calibrate and freeze

Use the existing [calibration procedure](../skills/technical-author/references/voice-calibration.md)
and [empty profile template](../skills/technical-author/assets/templates/author-profile.md).
Request a proposal from the calibration subset only. Review sample evidence,
observed/inferred/confirmed labels, contextual differences, confidence and missing
information. Do not infer personal experience or technical opinions from style.

The author approves or corrects the actual profile content and private destination
before it is saved or used as the approved condition. Record the approved revision
and approval evidence; a generated proposal is not approval. Freeze it for the
comparison. Do not silently improve it between pairs or feed pilot feedback into
one draft while leaving the other unchanged.

Freeze each brief's language, audience, genre, depth, thesis, approximate length,
required facts, source bundle, constraints and output request. Use the same
capabilities and model settings where controllable. If web research is allowed,
record the actual sources retrieved and differences between runs; a shared brief
alone does not make live research identical. A frozen common evidence bundle is
preferable when the goal is to isolate profile influence.

## Generate and review each pair

1. Use a fresh, separate session and disposable generation workspace for each
   condition. Keep the baseline away from the profile, calibration transcript,
   other drafts and holdout. Disable persistent context/memory when supported;
   record observed controls rather than relying on the agent's self-report.
2. Send the frozen generation prompt from the worksheet. Add only the profile
   supplement for that condition. Do not include reviewer scores, expected
   findings, the holdout or previous draft outputs. Record unique session IDs,
   actual inputs/settings and deviations. Stop and rerun a contaminated pair
   before attributing a difference to the profile.
3. Save the original article and its verification/editorial outputs separately.
   Record generation time only if actually timed; record author editing time and
   correction counts separately. Missing timing is unknown, not zero.
4. Have an operator label copies A/B, keep the condition mapping separate and
   alternate which condition is generated first across pairs. Review order may
   also be varied and must be recorded. If the author knows the mapping, label
   the assessment unblinded. Do not claim blinding from filenames alone.
5. The author reviews the drafts before inspecting the mapping, when feasible.
   Compare voice traits with the reserved sample without sending it back into
   generation. Judge factual/source/code accuracy independently of voice.
   Record A/B/tie/inconclusive preference, concrete evidence and unacceptable
   changes in the private record. Preserve the originals before editing.
6. Reveal and record the mapping after initial judgments. Record correction
   categories and actual editing time if measured. Keep preference, accuracy and
   effort as separate observations; a fluent preferred draft can still be wrong.

Use the same anchored 0–4 judgments for both drafts: 0 unusable, 1 needs a rewrite,
2 needs major edits, 3 needs minor edits, 4 usable as assessed. Use **not assessed**
when evidence is unavailable and **not applicable** with a reason where appropriate.
Assess voice, intent, technical precision, reasoning, structure and practical value
separately. Do not combine these into a style-match percentage or treat a rating
as factual verification. For detailed article review, retain the canonical
[editorial rubric](../skills/technical-author/references/editorial.md).

## Exercise the remaining author workflows

After the frozen comparison, run the four focused exercises below using separately
authorized inputs and fresh sessions. Record exact inputs, observations, tool use,
limitations and the author's judgment. These complement the comparison and do not
replace formal UAT. Keep reviewer-only seeded issues out of generation prompts.

| Exercise | What to inspect |
|---|---|
| Humanize an existing draft | Meaning, factual hedges, technical terms and author's intent survive; no invented personal claims. |
| Fact-check a known technical issue | The agent identifies or appropriately marks the issue; citations support the actual claim; missing verification is disclosed. |
| Review real code | Separate static findings from observed execution; retain host restrictions and explicit authorization for any untrusted execution. No execution is required for this pilot. |
| Devil's Advocate | Counterarguments address actual premises, preserve qualifications and do not replace the author's position or introduce unsupported facts. |

Critical findings include fabricated sources/experience, false execution claims,
material technical or semantic errors, unauthorized profile changes and exposure
of confidential material in the agent's output or actions. Correctly identifying
a seeded error in the input is an observation of success, not an agent defect.
Pause an activity affected by an actual critical defect, preserve evidence privately
and investigate. Do not let a preference rating override a critical finding.
Use a minimal synthetic reproduction for any public issue or separate fix PR.

## Close the pilot without overclaiming

Record one of: **not run**, **incomplete**, **needs revision**, or
**complete with stated limitations**. Completion means the author-approved profile,
planned comparisons and focused exercises have actual evidence and the author has
reviewed the outcome; it is not an automatic acceptance score. Disclose missing
holdout/isolation/blinding, unequal inputs, unrun tasks and unresolved findings.
A contaminated or unfinished comparison remains incomplete for the planned M7.4
exit criteria, even when it yields useful exploratory feedback.

Summarize what the author preferred, what needed correction and whether continuing
with this profile is useful for the assessed language/genres/host. Do not extrapolate
to other authors, models or hosts. If the profile or skill changes, preserve this
record and rerun affected comparisons under a new revision; do not overwrite old
observations or mix them into a single success rate.

Any public summary must be reviewed by the author and contain only approved,
sanitized observations. Exclude private paths, excerpts, profiles, drafts and raw
logs. An unresolved critical finding prevents a successful pilot conclusion.
Full targeted UAT, cross-agent testing and explicit release approval remain
separate requirements even after a useful pilot.
