# Editorial review and publication gate

Apply only relevant checks for targeted review. For full writing and publish-ready mode, assess the latest revision, not an earlier draft. Use [argumentation](argumentation.md), [fact checking](fact-checking.md), [code validation](code-validation.md), [author voice](voice.md), [humanization](humanization.md) and [publishing](publishing.md) as applicable.

## Review sequence
1. Confirm brief, audience, intended contribution, thesis and author intent.
2. Inspect material claims, source entailment, version scope and code checks. Identify changes since prior verification and recheck affected evidence.
3. Challenge arguments and assess alternatives and limitations.
4. Review structure, practical value, clarity, information density, voice and attribution.
5. Check confidentiality, accessibility, freshness and publishing metadata where relevant.
6. Classify issues, apply the rubric and gate, then return a prioritized report. Do not edit or publish without authorization.

## Severity
- Critical: fabricated evidence, material factual error, dangerous or critical code defect, unauthorized sensitive disclosure, or other issue making publication unacceptable.
- Major: material uncertainty, unsupported thesis, missing necessary check, significant semantic drift, or substantial usability problem.
- Minor: nonmaterial wording, formatting, optional metadata or polish.

Severity depends on consequences and context. Identify the exact location, evidence and remediation for each finding. Do not downgrade an issue to improve the score.

## Weighted rubric
Rate each applicable criterion from 0 to 4 using actual observations: 0 unacceptable; 1 substantial deficiencies; 2 mixed/incomplete; 3 sound with minor improvements; 4 strong and supported. Give a brief rationale and cite finding/evidence IDs.

| Criterion | Weight | Assessment |
|---|---:|---|
| Technical accuracy | 25 | Correct, scoped claims and reasoning |
| Author voice | 20 | Alignment with authorized profile and intent |
| Code correctness | 15 | Applicable static/executed checks and reproducibility |
| Practical value | 10 | Useful contribution and actionable insight |
| Readability and flow | 10 | Coherence, density and accessibility |
| Source credibility | 10 | Relevant, inspected and attributable evidence |
| Originality | 5 | Meaningful contribution and proper attribution |
| SEO and metadata | 5 | Relevant, accurate publishing metadata |

Mark a criterion N/A only when genuinely inapplicable (e.g. no code). Mark unknown/unassessed when applicable but evidence is missing (e.g. no author samples for requested voice matching). Do not silently exclude unknowns or assign full credit. Calculate assessed score as 100 * sum(weight * rating / 4) / sum(assessed weights). Report assessed coverage as sum(assessed weights) / sum(applicable weights) * 100. If none assessed, report no score. Show unknown and N/A separately; do not compare scores across different coverage without qualification. This is a subjective editorial rubric, not a measured probability or certification.

## Gate (score never overrides blockers)
- blocked: any unresolved critical finding.
- conditional: material uncertainty, required check unavailable, significant unresolved issue, or author decision needed before readiness.
- draft: incomplete artifact or review not requested/completed; identify missing stages.
- ready-for-author-review: complete artifact, all material applicable checks completed to the required scope, no unresolved material blockers, and remaining minor issues disclosed.

Apply blocked before conditional, then draft/readiness as appropriate. A targeted edit is not a full publication review. A high score cannot establish readiness; optional SEO or lack of private voice samples need not block an otherwise sound article unless necessary to the agreed brief. Human approval is always required. Never claim publication occurred.

Use the [editorial report](../assets/templates/editorial-report.md) and [publishing checklist](../assets/templates/publishing-checklist.md).

## Gate reconciliation and measurement discipline
Before declaring ready-for-author-review, reconcile every material partially-verified, unverified or contradicted claim against its final wording, evidence and findings. An inference or hypothetical label does not excuse a material unsupported factual premise. Record the disposition (corrected and rechecked, removed, nonmaterial with rationale, or unresolved). An unresolved material item makes the gate at least conditional; an unresolved critical issue makes it blocked. Do not elevate readiness because a checklist is populated or a score is high.

For prose-only requests with no publishing metadata requirement, mark SEO and metadata N/A unless a relevant assessment is explicitly within scope; do not penalize absent optional tags. Show assessed numerator, denominator and applicable weight, and round only final results. Do not claim exact word counts or other measurements without actually counting; state method or label estimates. Keep observations scoped to evidence (e.g. no humor observed in two samples, not an author trait).
