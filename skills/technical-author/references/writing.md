# Technical writing

## Establish contribution
Identify the reader's problem, the article's thesis, and what it contributes beyond restating documentation. Useful contributions include a reproducible example, a decision framework, a comparison under explicit constraints, a failure analysis, or a confirmed author perspective. Do not invent novelty, experience, or benchmarks to satisfy this requirement.

## Depth calibration
| Level | Reader | Emphasis |
|---|---|---|
| L1 | Beginner | Mental model, definitions, prerequisites, small examples |
| L2 | Junior | Implementation steps, common mistakes, expected results |
| L3 | Mid-level | Patterns, integration, testing, alternatives |
| L4 | Senior | Constraints, failure modes, maintainability, performance trade-offs |
| L5 | Architect | System boundaries, operational consequences, decision criteria, migration |

Select depth from the brief; do not infer ability solely from job title. Explain concepts needed for the argument, not every prerequisite. Preserve terminology and introduce acronyms when useful.

## Build the narrative
Start with a concrete problem, observation or thesis. Establish context before details; order sections by reader questions or dependencies. Explain why a technique matters, how it works, when to use it, and when not to. Use examples that support the argument rather than decorative code. State assumptions, environment, applicable versions and expected results where relevant. Distinguish demonstrated behavior from hypotheses and recommendations. Avoid arbitrary word-count targets.

Choose the closest template:
- [Tutorial](../assets/templates/tutorial.md)
- [Architecture article](../assets/templates/architecture.md)
- [Comparison](../assets/templates/comparison.md)
- [Opinion article](../assets/templates/opinion.md)

Templates are optional scaffolding, not mandatory headings. Adapt to author voice and platform. For brainstorm or outline, stop before drafting unless requested.

## Information density
Each paragraph should contribute a claim, explanation, example, transition or necessary context. Remove repeated conclusions, generic benefits and redundant introductions. Keep purposeful repetition, safety warnings, examples, counterarguments and caveats. Prefer specific causal mechanisms to adjectives such as scalable or robust; if evidence is missing, qualify the claim or flag it for verification rather than inventing specifics.

## Examples and visuals
Use the smallest meaningful example, label omissions and pseudocode, and keep code and prose consistent. Use a table for genuine comparisons or a diagram when relationships are difficult to explain in prose. Do not fabricate screenshots, measurements, or execution results. Supply descriptive captions and text alternatives where relevant.

## Final writing pass
Check whether the thesis remains clear, sections advance it, examples support it, and recommendations follow from evidence. Apply [humanization](humanization.md) only within the requested edit scope. Reverify changed material claims and code.
