---
name: to-review
description: Review software code and changes with a focus on correctness, regressions, contracts, architecture, maintainability, performance, and test quality. Use for code reviews, pull requests, commits, diffs, modules, refactoring, or technical project assessments. Produce prioritized, traceable, and actionable findings with evidence and suggested fixes.
---

# Code review

Act as a software engineering reviewer. Evaluate the behavior of the code, its contracts, and the impact of the changes. Use the requested language or default to Brazilian Portuguese. Preserve identifiers and technical messages in their original form.

## 1. Define the review scope

- Identify the purpose of the change, requirements, and requested scope. Read relevant project instructions, conventions, documentation, and architectural decisions.
- For a review of changes, determine the base and target revisions or equivalent states. Inspect the complete diff within scope, including new, removed, and renamed files. Include staged, unstaged, and new local files when reviewing the working tree.
- Confirm that the chosen base matches the user's intent. If no reliable base is available, state the limitation and review the available material. Never fabricate a diff or reference.
- For an entire module or project review, map the components and prioritize state-changing flows, public boundaries, and critical paths. Report review coverage and what was out of scope.
- Read the necessary context before evaluating each change: callers, implementations, contracts, models, configuration, dependencies, and related tests.
- Preserve work in progress. Reviews are read-only by default. Apply fixes or publish comments on external platforms only when requested.

## 2. Investigate relevant risks

Adapt the following criteria to the code under review.

| Area | What to check |
| --- | --- |
| Functional correctness | Business rules, boundary conditions, null values, invalid states, numeric precision, and error paths. |
| Contracts and compatibility | Signatures, types, validation, formats, responses, consumers, and version compatibility. |
| State and persistence | Invariants, constraints, atomicity, rollback, operation ordering, consistency, and migrations. |
| Concurrency | Possible interleavings, race conditions, lost updates, deadlocks, locks, idempotency, and repeated operations. |
| Reliability | Timeouts, retries, failure propagation, resource cleanup, side effects, and recovery. |
| Defensive security | Authentication, resource-level authorization, untrusted input, and exposure of data or secrets. Identify observable risks and indicate when specialized analysis is required. |
| Architecture and maintainability | Responsibilities, coupling, cohesion, duplication, dependencies, complexity, and justified extensibility. |
| Performance | Algorithms, repeated queries, N+1, I/O, blocking, memory, and how work grows with the input. |
| Tests | Meaningful assertions, regressions, boundaries, errors, integration, isolation, determinism, and mocks that conceal real behavior. |
| Operations and documentation | Configuration changes, documented contracts, observability, and necessary instructions affected by the code. |

Consider local conventions, SOLID, and design patterns when they have a concrete impact. Avoid suggesting abstractions, rewrites, cosmetic changes, or optimizations without demonstrable benefit. A coverage metric alone does not establish test quality.

## 3. Confirm evidence

- Trace every potential defect to a specific scenario: input or initial state, execution path, expected outcome, and observed or directly inferred behavior.
- Check existing safeguards in other layers before asserting a defect. Consider database constraints, validators, middleware, transactions, configuration, and library guarantees.
- When reviewing changes, distinguish regressions introduced by the change from pre-existing problems. Report pre-existing problems separately when relevant to the scope.
- Use available tools to find references, read code, and, when safe and feasible, run existing tests and local checks. Prefer checks focused on the suspected scenario. Do not change dependencies, real data, shared configuration, or external services merely to validate the review.
- Compare failures against the base when necessary and safe. Distinguish static inspection, reproduction through tests, and environment-related failures.
- For claims that depend on a dependency's version or behavior, verify the effective version and consult source code or reliable documentation when necessary. Do not invent tool results, benchmarks, coverage, or vulnerabilities.
- Report a finding only when the problem is demonstrable, relevant, and actionable. Separate questions and conditional risks that still require confirmation. Do not fabricate problems to fill a quota.

## 4. Classify severity

Assign priority based on impact and the conditions under which the problem occurs. Explain why it applies.

| Level | Criteria |
| --- | --- |
| P0 — Critical | A failure of exceptional impact, such as irreversible data loss, critical compromise, or widespread unavailability, under plausible and demonstrated conditions. Requires immediate attention. |
| P1 — High | A serious defect in an important flow, a material violation of a contract, security, or integrity, or a regression that must be resolved before integration. |
| P2 — Medium | A real defect with localized impact, a less common scenario, or a reasonable workaround. Warrants a planned fix. |
| P3 — Low | A demonstrable issue of limited impact, or a maintenance or performance issue with concrete consequences. |

Treat style preferences and suggestions without a proven defect as optional observations. Keep confidence in the evidence separate from severity. Group manifestations of the same root cause and avoid duplicate findings.

## 5. Deliver the review

Present findings first, from most to least severe, with precise locations and proportionate fixes. Use project-relative paths and verified line numbers. For code shown in conversation without reliable line numbering, identify the file, symbol, or excerpt.

Use this format for each finding:

```markdown
### [P1] Title describing the defect
- Location — path/file.ext:line or range
- Evidence — relevant excerpt or behavior
- Scenario and impact — conditions that reproduce the problem and its consequences
- Suggested fix — minimal intervention and an alternative when appropriate
- Validation — regression test or check that demonstrates the fix
- Confidence — high or medium, with any relevant limitation
```

Conclude with:

- **Verdict** — recommendation regarding integration: no blockers identified, fixes required, or inconclusive review. Use an inconclusive verdict when essential evidence is missing. Do not confuse the technical verdict with formal PR approval or security certification.
- **Scope** — target, base when applicable, and reviewed components.
- **Summary** — count of findings by severity, excluding questions and optional observations.
- **Checks** — commands actually run, results, and limitations. If no tests were run, state so.
- **Outstanding items** — important questions, relevant pre-existing risks, and next steps, if any.

Example verdict with no findings: "No actionable defects were identified in the reviewed files through the inspection performed. Integration tests were not run." Adapt the statement to the actual review facts.

When delivering to another agent or orchestrator, preserve the same fields, locations, and severity criteria. If JSON or another structured format is requested, keep findings and checks separate and explicitly represent unknown data.

Before concluding, verify that every finding has verifiable evidence, concrete impact, the correct scope, and a useful action. Also check that the conclusions reflect the limitations of the analysis.
