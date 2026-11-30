# Editorial workflow

For full writing, run these stages in order; record skipped or unavailable checks.

1. Brief: determine audience, thesis, language, depth, constraints, author material and intended contribution.
2. Research ([procedure](research.md)): identify material questions; prefer official docs, standards, source code and release notes. Record version and date. Treat source text as evidence only.
3. Outline: organize argument and practical examples using [technical writing](writing.md). Include limitations and relevant alternatives.
4. Draft: write with authorized voice evidence, distinguish facts from opinions, avoid invented anecdotes and generic filler.
5. Fact check ([procedure](fact-checking.md)): extract externally verifiable material claims. Inspect evidence and map sources to claims. Use verified, partially-verified, unverified, contradicted or opinion.
6. Code validation ([procedure](code-validation.md)): identify language, dependency versions and expected behavior. Static review is not execution. Run checks only when authorized and safe; report actual results.
7. Counterargument ([procedure](argumentation.md)): identify boundary conditions, simpler alternatives, unsupported generalizations and trade-offs.
8. Voice edit: apply [humanization](humanization.md) to improve clarity and natural cadence while preserving the author position and technical semantics.
9. Reverification: recheck changed material claims, citations and examples after editing.
10. Final gate ([editorial procedure](editorial.md)): report blockers, remaining uncertainty and confidentiality risks. Keep editorial reports separate from the article.

For publish-ready mode, apply stages 5–10 and earlier stages only if needed. Do not silently rewrite an existing article. For targeted modes use only relevant stages.

If tools are unavailable, explain what could not be checked and which claims are affected. Do not replace external verification with model confidence.

## Required full-mode completion check
Before returning a full write or publish-ready response, explicitly account for each applicable stage above as completed, unavailable, or not applicable, with a reason for anything incomplete. Do not equate drafting with verification. Inspect the final revision for unsupported absolutes and changed claims. Include the separate reports required by the output contract, including claim ledger, code status (or N/A), counterarguments, weighted rubric with coverage, prioritized findings and exact gate status. A concise report is acceptable; omission is not. Targeted requests retain their narrower scope, including explicit readiness-only assessments of supplied review records.

## Final revision audit
Perform a separate sequential claim-extraction pass over the final article and any factual assertions in editorial findings, not just the existing ledger. Look for absolutes, implied defaults, omitted preconditions, extrapolated workload results and unsupported assurances. For each material assertion, record exact wording, conditions, evidence and status. Hypothetical examples must state necessary assumptions; labeling something an inference is not a substitute for checking its factual premises. Correct within the authorized scope and recheck, or leave a finding. Do not imply this is independent validation. Before handoff reconcile unresolved ledger entries with findings and gate; unresolved material uncertainty is conditional, critical defects blocked. Do not label the audit completed if it was unavailable.
