# Output contract

For full writing return Markdown article, followed separately by evidence ledger, code validation (if applicable), editorial findings and readiness status. Optional publishing metadata only when useful. For targeted requests return only the requested artifact and relevant findings.

## Evidence ledger
Use [report template](../assets/templates/verification-report.md). Each material claim has a stable ID, exact text, type, status, source and supporting rationale, applicable version/date, uncertainty and remediation. A URL alone is not evidence. Opinion is not a verified fact.

## Code validation
Record snippet ID, environment/version, checks performed, result, execution status (executed, static-only, not-checked), reproduction steps and limitations. Do not claim successful compilation from inspection alone.

## Editorial findings
Use the [editorial report](../assets/templates/editorial-report.md) for a full review. Follow [editorial review](editorial.md) for scoring, assessed coverage, severity and gate precedence. A targeted edit does not require the full rubric.

Record severity (critical, major, minor), location, reason and proposed remediation. Identify assumptions and author decisions requiring approval. Do not present subjective scores as objective measurements.

## Gate status
- draft: incomplete writing or review.
- conditional: material verification or required checks unavailable, or major issues unresolved.
- blocked: critical error, fabricated evidence, critical code defect or confidentiality risk.
- ready-for-author-review: relevant checks complete, no unresolved material blockers; not automatically approved or published.

Never put confidential review notes inside a public article. Do not create or overwrite files without user authorization.
