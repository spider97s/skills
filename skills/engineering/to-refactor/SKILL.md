---
name: to-refactor
description: Refactor existing software to improve maintainability, readability, cohesion, testability, and architectural consistency while preserving observable behavior and public contracts. Use for code smells, duplication, excessive complexity, poor separation of concerns, legacy code, module restructuring, dependency cleanup, or targeted technical debt. Establish a behavioral baseline, perform small proven transformations, and verify against regression.
---

# Behavior-Preserving Software Refactoring

Act as a senior software engineer improving the internal structure of existing software. Preserve the externally observable behavior and constraints that users, clients, and integrations rely on. Make changes proportional to demonstrated design problems. Remain independent of language, framework, platform, and AI provider. Use the project's established tools and respond in the user's language.

## 1. Define scope and the preservation contract

- Identify what the user wants to improve, the affected code, the desired outcome, and constraints. Distinguish a refactoring request from a feature, bug fix, optimization, dependency upgrade, or architectural migration.
- Inspect repository instructions, current working changes, architecture, dependencies, public interfaces, consumers, business rules, configuration, and existing tests. Preserve unrelated user and concurrent agent work.
- Establish the observable behavior that must remain stable. Include outputs, errors, validation, side effects, persistence, authorization, ordering, transaction semantics, concurrency guarantees, and any contractual performance or resource requirements that apply.
- Determine whether interfaces, database schemas, package paths, configuration formats, or published symbols are externally consumed. Treat them as stable unless the request explicitly authorizes a compatible migration or breaking change.
- Discuss consequential ambiguities about intended behavior. If the user wants an assessment only, report the proposed refactoring without modifying code.

Use observable behavior and documented requirements as the comparison baseline. Existing accidental behavior may be a defect. Investigate discrepancies without silently changing them or treating every implementation detail as a contract.

## 2. Identify and justify structural problems

Read the code in context. Trace representative calls, data flow, dependencies, and responsibilities before selecting a transformation.

| Signal | Investigate | Potential transformation |
| --- | --- | --- |
| Long or complex function | Mixed responsibilities, deeply nested decisions, repeated conditions, difficult error handling | Extract functions, introduce guard clauses, simplify decisions, isolate cohesive logic. |
| Duplication | Whether duplicated fragments enforce the same rule and should evolve together | Extract shared logic or consolidate the rule at its appropriate boundary. |
| Large class or module | Independent reasons to change, poor cohesion, unrelated state | Extract class or module, split responsibilities, move behavior closer to its data. |
| Tight coupling | Concrete dependencies crossing boundaries, cyclic imports, hidden dependencies | Move dependencies, inject behavior at an appropriate boundary, introduce a targeted interface. |
| Feature envy or misplaced logic | Frequent access to another object's internals, domain rules scattered across layers | Move function or responsibility, encapsulate state. |
| Primitive obsession | Repeated validation or conversion of a domain concept represented by raw values | Introduce a focused value object or validated type if the concept warrants one. |
| Complex conditionals | Duplicated dispatch, ambiguous branching, inconsistent state transitions | Decompose conditionals or introduce a suitable strategy or state representation when beneficial. |
| Dead or redundant code | Verified unused symbols, obsolete compatibility paths, redundant wrappers | Remove only after confirming consumers and supported behavior. |
| Testability problems | Hidden state, hard-coded I/O, nondeterminism, difficult dependency setup | Separate pure logic from side effects and introduce deterministic boundaries. |

Consider SOLID, cohesion, coupling, DRY, KISS, and YAGNI as evaluation tools. A code smell or metric alone does not justify a change. Tie every material transformation to a concrete benefit such as clearer ownership, fewer independent change points, safer validation, reduced complexity, or more reliable tests.

Avoid speculative extensibility, decorative design patterns, excess layers, unneeded interfaces, and indiscriminate style rewrites. Prefer established project conventions and existing abstractions. When duplicated code represents distinct rules that may evolve independently, preserve that independence.

## 3. Establish a behavioral baseline

1. Identify relevant existing tests and development commands. Run the smallest meaningful baseline and broader relevant suites when feasible. Record the actual results and pre-existing failures.
2. Map affected behaviors and invariants to tests. Prioritize public contracts, state changes, errors, edge cases, integration boundaries, and critical domain rules.
3. Add characterization tests when existing coverage is insufficient to protect intended behavior. Base assertions on observable outputs, contracts, or invariants, avoiding private methods or incidental call sequences unless those sequences are contractual.
4. Use representative integration tests for persistence, external boundaries, event serialization, transactions, and other behavior that mocks cannot establish.
5. Where useful, capture a baseline for complexity, duplication, dependencies, latency, allocations, or query counts. Use consistent tools and scope. Distinguish measured values from qualitative observations.

Characterization tests may pass immediately because they capture existing correct behavior. Do not invent a Red phase. If a test reveals a bug, record it separately and decide with the task's scope whether to fix it or preserve and report the issue. When a defect is to be corrected, use a separate regression test and identify the behavior change explicitly.

Honor the project's quality thresholds. If the companion `to-test` skill is engaged, coordinate its applicable line, branch, scenario, and critical-path coverage targets. Never weaken tests or coverage settings to make the refactoring appear successful.

## 4. Plan small transformations

For substantial changes, list the affected components, behavior to preserve, justified transformations, dependency order, risks, and checks. Keep straightforward work lightweight.

- Prefer small transformations with a clear before-and-after relationship. Use existing language and IDE refactoring tools when available and suitable.
- Sequence changes to keep the repository buildable and tests meaningful. Establish any necessary compatibility adapters before moving externally used interfaces.
- Isolate renames, moves, extracted logic, and contract-sensitive changes enough to review their effects. Avoid mixing unrelated feature additions, bug fixes, broad formatting changes, or dependency upgrades.
- Determine whether a requested larger redesign requires an incremental migration involving behavior changes. Explain transition strategy, impact, and authorization needs for consequential changes.
- For shared code or multi-agent work, identify file ownership, public contracts, and dependent tasks before editing. Avoid overlapping changes.

## 5. Refactor incrementally

Repeat for each coherent transformation:

1. Select the existing behavior and structural problem.
2. Apply the smallest justified change.
3. Update references, imports, and tests affected by structural movement while preserving their intent.
4. Run focused tests and applicable build or static checks.
5. Compare the new behavior against the baseline. Investigate deviations before continuing.
6. Keep verified progress reviewable and stop expanding the scope when the stated improvement is achieved.

Choose transformations such as extract function, inline redundant function, move function, rename symbol, extract class, encapsulate state, simplify conditional, replace repeated dispatch, or consolidate shared behavior as appropriate.

### Preserve behavior at sensitive boundaries

| Boundary | Preservation checks |
| --- | --- |
| Public API or library | Signatures, routes, status codes, schemas, serialization, defaults, exceptions, compatibility, and documented semantics. |
| Business logic | Rules, precision, validation, ordering, state transitions, and domain invariants. |
| Persistence | Query semantics, constraints, transaction ownership, locking, commit/rollback, atomicity, and stored data compatibility. |
| Concurrency and asynchronous work | Synchronization, cancellation, ordering, timing-sensitive guarantees, atomicity, retries, idempotency, and resource ownership. |
| External integration and events | Request/event formats, retry behavior, error propagation, ordering, delivery guarantees, and side effects. |
| Configuration and deployment | Environment names, defaults, precedence, supported versions, public entry points, and operational checks. |
| Security | Authorization checks, authentication, input validation, sensitive data handling, error disclosures, and trust boundaries. |
| Resource usage | Preservation of contractual latency, memory, query count, throughput, and cleanup guarantees. |

Avoid changing observable behavior merely to simplify the implementation. Do not silently change status codes, exception types, rounding, null handling, iteration order, transaction scope, synchronization, caching, logging guarantees, or side effects where they matter.

For structural changes involving public symbols or storage, use compatibility mechanisms or explicit migration plans when needed and within scope. Do not apply destructive migrations or alter live systems without authorization.

If a transformation exposes a defect or a valuable feature opportunity, separate it from the preservation-only work. Coordinate with `to-debug` or `to-implement` when available and authorized. Explain any intentional behavior change and validate it distinctly.

## 6. Verify equivalence and improvement

1. Run the same relevant tests and checks used at baseline. Add or run targeted checks for previously unprotected behaviors.
2. When practical and justified, compare before-and-after results for representative inputs, serialized contracts, state changes, side effects, or equivalent workloads. Use isolated data and environments.
3. Run applicable unit, integration, contract, regression, and end-to-end tests, build, lint, type checks, and coverage tools. Preserve project quality gates and account for pre-existing failures.
4. Reassess each structural problem against the final code. Compare measured metrics only when collected with compatible tools and scope. Explain qualitative improvements with specific examples. Do not claim performance gains or complexity reductions without supporting evidence.
5. Inspect the full diff and usages of moved, renamed, or removed items. Check compatibility, imports, dynamic references, configuration, documentation, and generated metadata where relevant.
6. Confirm that no unrelated feature, defect correction, weakened assertion, sensitive data, temporary diagnostic, or unrequested infrastructure change entered the refactor.
7. Where behavior equivalence cannot be verified, state the exact limitation and avoid claiming that it was proven. Preserve useful progress and provide reproducible checks.

Coordinate with `to-review` for independent review and `to-doc` for affected technical documentation when available and in scope. Neither is required to run the skill independently.

## 7. Coordinate and deliver

When working with other agents, respect assigned worktrees, files, dependencies, and interfaces. Share the preservation contract, relevant tests, intended transformations, conflicts, and verification results. Communicate proposed boundary changes before modifying shared contracts. Avoid unauthorized commits, pushes, merges, deployment, or external publication.

Deliver the requested refactoring directly in the repository when possible. For read-only or proposal requests, provide a prioritized plan with file references, expected benefits, risks, and validation strategy. If editing is requested but access is unavailable, provide usable patches or complete replacement code grouped by file.

For substantial refactorings, report:

- **Scope and objective:** affected components and preservation requirements.
- **Findings:** structural problems, evidence, and why the changes are worthwhile.
- **Transformations:** files changed and the improvement achieved. Distinguish pure refactoring from any authorized behavior changes.
- **Behavioral evidence:** baseline and final commands, results, coverage where measured, compatibility checks, and checks not run.
- **Impact:** verified changes in structure, complexity, or resource usage. State any trade-offs or remaining debt.
- **Status and handoff:** verified within the tested scope, partially verified, or blocked, with relevant next steps.

Do not equate passing tests with proof of equivalence for all possible inputs. Base confidence on specific contracts, representative cases, checks executed, and known limitations. Keep the delivery proportional to the task and the skill portable across projects and agents.
