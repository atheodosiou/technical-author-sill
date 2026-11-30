# Editorial feedback and profile evolution

Compare the original draft with an author-approved final revision or explicit feedback. Do not treat every difference as a permanent preference: distinguish one-off factual corrections, content decisions, genre-specific choices and recurring stylistic preferences.

For each candidate update record:
- profile field and old value;
- proposed value and rationale;
- feedback/sample IDs, applicable language and genre;
- confidence and contradictions;
- whether the change is a preference, observed trait or confirmed personal knowledge.

Return a proposed diff with additions, replacements and removals. Never silently overwrite or merge profile data. Require explicit approval of the proposed changes and destination before persisting; if no file access exists, return the diff for manual application. Preserve unrelated fields. Increment the profile revision only when an approved update is applied; record date and a minimal change summary without private excerpts.

Do not modify the public skill to encode an individual author's preferences. Keep the profile outside the distributed skill and public repository. If a preference would weaken factual accuracy or violate a publication gate, explain the conflict and retain the evidence-based requirement.

For author intent review, compare thesis, stance, qualifications, scope, personal claims and code semantics before and after revision. Flag semantic drift and propose repairs rather than approving a polished but inaccurate revision.

## Single-revision and provenance guard
First classify each change as factual/content correction, technical position, stylistic signal, or ambiguous. A revised engineering recommendation establishes the approved wording for that passage, not a durable author preference. A single synthetic or ambiguous revision supports only a low-confidence candidate scoped to its context unless the author explicitly confirms a broader preference. Do not infer permanent rules from it. Identify any baseline profile and prior samples actually supplied or explicitly authorized for this task; if absent, propose additions against an unspecified baseline rather than inventing existing traits. If prior context is visible but the task specifies a single example, do not use prior samples to strengthen confidence. Show a proposed diff with provenance and request approval before persistence.
