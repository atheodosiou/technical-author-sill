---
title: Author voice
description: Calibrate a private profile from your own writing, apply it safely and evolve it through approved feedback.
order: 4
section: Use
---

The public skill contains **no** personal author profile. Each author supplies their own material. Calibration is instruction-based personalization, not model fine-tuning. Without representative samples, voice matching stays provisional.

## Set up your profile

1. Copy the empty [author profile template](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/assets/templates/author-profile.md) to a private location **outside** the repository and the installed skill.
2. Select representative writing samples you own or are authorized to use. Five to ten is a useful starting point, not a requirement. Include examples in the language and genre you want to produce.
3. Explicitly authorize the agent to access those files. Exclude confidential employer or customer information.
4. Ask for calibration, inspect the proposed profile and approve only the changes you agree with.
5. Supply the approved profile when writing or editing. Reserve a representative sample for evaluation where possible.

```text
Use technical-author in calibrate mode.

Analyze the writing samples I have explicitly supplied.
Identify recurring tone, vocabulary, sentence rhythm, paragraph structure,
technical depth, reasoning and formatting preferences.
Separate observed traits from inferences and confirmed opinions.
Return a proposed author profile with evidence IDs and confidence levels.
Do not save or overwrite any files until I approve the content and location.
```

## What calibration examines

- Register, directness, warmth, humor, certainty and first-person usage.
- Sentence rhythm, clause complexity, paragraph length and transitions.
- Terminology, contractions, punctuation, formatting and headings.
- Opening and closing patterns, examples, analogies and explanatory sequence.
- Argumentation, caveats, counterarguments, technical depth and assumptions about readers.
- Recurring unwanted patterns and context-dependent differences.

Each proposed trait is labeled **observed**, **inferred** or **confirmed**, with low, medium or high confidence and the sample IDs behind it. One sample supports only tentative observations. Contradictions are treated as context-specific traits or uncertainty, not forced into an average.

## How the voice is applied

The agent matches register, rhythm, terminology, argumentation, example style and formatting for the target language, genre, audience and platform. When revising, it:

1. identifies thesis, stance, qualifications, scope, technical assertions and intentional wording;
2. respects the requested edit boundaries;
3. edits for voice and readability **without** strengthening or weakening claims, removing caveats or changing certainty;
4. compares the revised meaning with the original and flags substantive changes separately;
5. reverifies changed factual claims and code where capabilities allow.

It never manufactures anecdotes, achievements, affiliations, opinions or first-person claims, and it does not copy distinctive passages verbatim unless authorized. Priority order: current explicit request, then confirmed preferences, then context-matched observations, then provisional defaults.

## Validating a profile

A sample visible during calibration is not a blind holdout. A true evaluation reserves a sample outside the generation context, freezes the proposed profile, generates fresh text from a comparable brief and compares afterwards. If that did not happen, validation is labeled *not performed*. The skill never reports a numerical style-match score without a defined method.

## Evolving the profile

```text
Compare this original draft with my approved final version.
Propose scoped profile changes from recurring editorial feedback.
Separate factual corrections from stylistic preferences.
Show the proposed diff; do not apply it without approval.
```

Not every difference becomes a permanent preference. The feedback procedure separates one-off factual corrections, content decisions, genre-specific choices and recurring stylistic preferences. It returns a proposed diff with provenance and confidence. Nothing is persisted without your explicit approval of the content and destination, and a preference never overrides an evidence-based requirement.

Read the full [voice procedure](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/references/voice.md), [calibration](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/references/voice-calibration.md) and [feedback](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/references/voice-feedback.md) references.
