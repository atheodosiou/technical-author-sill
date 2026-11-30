# Claim-by-claim verification

Use [research methodology](research.md) and [citation integrity](citation-integrity.md). Do not alter the article in fact-check-only mode unless explicitly asked.

## Extract claims
Read the entire relevant draft, including headings, captions, tables, code comments and conclusions. Split compound statements into independently checkable claims; keep original text, location and stable IDs. Include API availability, defaults, semantics, security, performance, compatibility, dates, quotations and comparisons. Prioritize claims that affect the thesis, reader decisions, reproducibility or safety. Avoid classifying every rhetorical transition as a factual claim.

Classify claim type: normative behavior, implementation behavior, version/lifecycle, empirical/benchmark, historical, attribution, recommendation, inference, or personal opinion/experience. Check the factual premises of opinions separately. An author-confirmed experience is not automatically independent empirical evidence.

## Verify
For each material claim, determine applicable environment and version, inspect relevant evidence, test entailment (does it actually support the exact wording?), record limitations and assign one status:
- verified: inspected evidence directly supports the whole claim within its stated scope.
- partially-verified: evidence supports only part of the wording or scope; specify what remains.
- unverified: insufficient, inaccessible or conflicting evidence prevents a determination.
- contradicted: applicable credible evidence directly conflicts with the claim.
- opinion: explicitly subjective position; factual premises still need verification.

Do not mark a claim contradicted solely because a search failed. Do not mark verified based on model confidence, source popularity, a working URL, or a test of a different version. If evidence supports only a narrower statement, propose a qualified correction and verify the revised statement separately.

## Technical versions
Check the target release, package/framework/runtime, relevant feature flags and operating environment. Distinguish introduced, experimental, stable, deprecated and removed; verify migration guidance and breaking changes where material. Use release-tagged source or versioned docs when current docs differ. Do not assume latest versions or imply all versions behave alike.

## Benchmarks
Inspect original methodology: workload, sample size, hardware/software versions, configuration, warmup, metrics, baseline, variance, measurement date and known confounders as applicable. Separate throughput, latency, memory and other metrics. Do not generalize a narrow result or compare incompatible environments as if controlled. If no measured result exists, describe a hypothesis or mechanism without numbers and flag the limitation.

## Remediation and gate
Report exact claim, status, evidence, scope, uncertainty and proposed action using the [verification report](../assets/templates/verification-report.md). Preserve source attribution and author stance. For writing or authorized revisions, remove, qualify or correct unsupported material claims; recheck changed claims and code. Do not silently downgrade an essential thesis into a different argument.

Material unresolved verification prevents readiness; fabricated evidence and critical errors block it. Report counts as ledger summaries, not as a guarantee of completeness or factual accuracy.

Use the exact status labels above, not supported/unsupported as substitutes. A citation mismatch without contradictory evidence is unverified, not contradicted. Material unresolved verification is conditional unless the evidence establishes a critical error or another critical blocker. Scrutinize absolute terms (every, always, guarantees, constant), implementation-specific behavior and omitted assumptions even in the agent's own draft. Distinguish historical attribution from proof of historical truth.
