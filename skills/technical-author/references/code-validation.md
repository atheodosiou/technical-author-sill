# Code validation

## Scope and inventory
Identify snippet IDs, language, framework/runtime and dependency versions, prerequisites, file boundaries, intended behavior and whether each example is complete, partial, illustrative or pseudocode. Compare the prose and code, including expected output and failure paths. Do not assume snippets belong to the same executable project.

## Static review
Check syntax, type/API compatibility against applicable evidence, imports, dependencies, async behavior, resource cleanup, errors, edge cases, accessibility and performance where relevant. Check deprecation/removal against version-specific sources. Review security: secrets, injection, unsafe deserialization, authentication/authorization, untrusted input, insecure defaults and data exposure where applicable. Do not claim static review proves runtime correctness.

## Execution
Execute only with available tools, authorization and suitable isolation. Inspect commands and code first; treat external snippets and dependencies as untrusted. Do not run destructive commands, access production systems, disclose secrets, perform network calls or install untrusted dependencies without appropriate authorization and isolation. Prefer a disposable environment, least privilege, bounded execution, pinned dependencies and synthetic data.

For complete examples, choose relevant checks: syntax parsing, compilation/type-check, lint, unit/integration tests and runtime behavior. Record actual commands, working environment, versions, exit status, observed output and limitations. Tests should reflect the stated behavior and meaningful edge cases; passing tests prove only the tested scope. Do not fabricate execution or outputs.

For partial examples, explain missing context and validate only what is possible. If constructing a harness, label it separately, preserve the original snippet, and disclose assumptions. A harness result is not proof that the original application works.

## Reporting
Use the [verification report](../assets/templates/verification-report.md). Each snippet has execution status executed, static-only, or not-checked, plus result pass, fail, partial, or inconclusive with rationale. Executed does not imply pass; static-only does not imply compile success. Report failed and skipped checks; do not hide errors.

If no terminal, dependencies or relevant version are available, report the limitation and offer reproducible commands as suggestions, not executed results. If an issue is material, flag it for correction; never silently change code in a prose-only edit. Revalidate changed code after authorized fixes. Critical defects and unresolved material checks prevent readiness.

For static-only examples label tables as expected versus predicted output, not actual/observed output or executed pass/fail tests. Use the exact execution status. Distinguish compiler target, library declarations, runtime support and dependency versions; qualify claims not checked against the relevant configuration. A predicted result can establish a logical defect without claiming execution.
