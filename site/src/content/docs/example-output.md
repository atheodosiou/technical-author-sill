---
title: Example output
description: An illustrative, synthetic report showing the format the skill returns for a fact-check and code review.
order: 6.5
section: Quality
---

> **Illustrative example, not a recorded run.** This page was written by hand to show the *format* of the reports. The library `acme-cache`, its versions and the sources S1–S3 are fictional. It does not show how any particular agent or model performed.

## The request

```text
Use technical-author in fact-check mode, then code-review mode.
Review the supplied draft against acme-cache 2.1. Static review only.
Report claim status, code status and the publication gate. Do not rewrite.
```

## The draft excerpt

> acme-cache **guarantees** constant memory use. Since version 2.0 it accepts JSON configuration, and it is the fastest cache for Node.js.
>
> ```ts
> const first = cache.entries()[1];
> ```

## Claim ledger

| ID | Exact claim | Status | Source and rationale | Remediation |
|---|---|---|---|---|
| C1 | "guarantees constant memory use" | `contradicted` | S1 (2.1 docs, Memory section) states memory grows with the number of keys up to a configurable limit. | Replace with the documented bounded-memory behavior and its condition. |
| C2 | "accepts JSON configuration since version 2.0" | `partially-verified` | S2 (2.0 release notes) confirms JSON support; S3 (2.1 docs) shows YAML is also accepted. The claim is true but incomplete. | Optional: mention both formats. |
| C3 | "the fastest cache for Node.js" | `unverified` | No benchmark was supplied or inspected. An absolute claim needs a defined workload and measurement. | Qualify, cite a reproducible benchmark, or remove. |

## Code validation

| Snippet | Environment | Check | Execution | Result | Limitations |
|---|---|---|---|---|---|
| K1 | acme-cache 2.1, TypeScript (version not supplied) | Static review of indexing | `static-only` | `fail` | Index `[1]` returns the second entry while the prose says "first". Not executed; no compiler run. |

## Findings and gate

| Severity | Location | Finding |
|---|---|---|
| critical | C1 | Factual claim contradicted by the applicable documentation. |
| major | C3 | Absolute performance claim without evidence. |
| major | K1 | Off-by-one error in the example. |

**Gate:** `blocked`. C1 is a critical factual error. After C1 and K1 are fixed, the gate would still be `conditional` until C3 is resolved. The author decides whether to publish.

Compare this with the [verification report template](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/skills/technical-author/assets/templates/verification-report.md) and the status definitions in [Verification & quality](/docs/verification/).
