# Private pilot brief and prompt worksheet

Empty input worksheet. Copy outside the repository and freeze one copy per pair.
Use the [pilot protocol](../AUTHOR-PILOT.md) in the repository; the relative link
may not resolve after copying. These prompts have not been executed.

## Common brief — identical in both conditions

- Pair ID / brief revision:
- Topic and concrete reader problem:
- Language / genre / audience / technical depth:
- Thesis / scope / explicit exclusions:
- Approximate length and necessary structure:
- Required facts and confirmed experiences/opinions with qualifications:
- Frozen source bundle IDs / version applicability / retrieval dates:
- Code/example inputs and known validation limitations:
- Allowed tools and actual host restrictions:
- Output constraints and specific author intent:

If the profile contains facts needed for the article, supply those facts here for
both conditions. Do not give the baseline the profile, calibration samples,
reviewer notes, held-out article, other draft or expected assessment.

## Generation prompt — use the same text and common inputs twice

Fill the common brief above before sending this prompt. In the baseline session,
provide only the common brief/bundle. In the profile session, add the supplement
below; do not change the rest of the task. This prompt requests behavior and does
not itself enforce tool restrictions or session isolation.

```text
Use technical-author to write the article described by the attached common brief.
Use only the supplied brief, authorized input bundle and any approved profile
explicitly supplied in this session. Do not search for additional personal samples
or author profiles. Preserve the thesis, qualifications and confirmed facts.
Follow the stated tool restrictions. If evidence or capability is missing,
disclose it rather than inventing sources, experience or execution results.
Keep the article separate from the applicable verification/editorial reports and
remaining uncertainties. Do not save or change a profile, or publish anything.
```

## Profile-only supplement

```text
For style and preferences, use the attached author-approved profile revision.
The common brief remains the source of article-specific facts and scope.
Do not change factual qualifications to imitate voice. If the profile conflicts
with technical precision or the brief, preserve accuracy and flag the conflict.
```

Record the actual profile revision separately in the private pilot record. Keep
review labels A/B and the condition mapping out of the generation prompt.

## Focused exercise input planning — reviewer only

| Exercise | Authorized input reference | Task scope | Known issue or intent to inspect (do not send) | Evidence needed |
|---|---|---|---|---|
| Humanize | | Meaning-preserving style edit | | |
| Fact-check | | Inspect a known technical issue | | |
| Code review | | Static review unless execution is separately authorized | | |
| Devil's Advocate | | Challenge premises and alternatives | | |

Send only each exercise's input and task scope in a fresh session. Retain the
known issue, expected outcome and evidence checklist in reviewer-only notes.
Record actual behavior in the results worksheet; this table is a plan, not evidence.
