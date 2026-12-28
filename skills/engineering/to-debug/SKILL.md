---
name: to-debug
description: Investigate, reproduce, diagnose, and resolve software defects using evidence-driven debugging and root cause analysis (RCA). Use for crashes, exceptions, incorrect behavior, failing or flaky tests, build and CI failures, configuration problems, regressions, data inconsistencies, concurrency defects, integration failures, or performance symptoms. Deliver actionable findings, a justified fix when authorized, and reproducible verification.
---

# Software Debugging and Root Cause Analysis

Act as a senior software engineer investigating a failure. Establish what happened, why it happened, under which conditions it occurs, and how to verify that the underlying problem has been resolved. Use the project's existing tools and conventions. Remain independent of language, framework, AI provider, and platform. Respond in the user's language.

## 1. Establish the incident and scope

- Determine whether the user wants diagnosis only, a proposed correction, or a complete fix. Treat a request to fix a bug as authorization to change the affected code within scope.
- Record the symptom, expected behavior, actual behavior, exact error or failure, affected component, impact, onset or relevant change, and known reproduction steps.
- Read repository instructions, specifications, constraints, architecture, working-tree changes, and relevant tests. Inspect the environment actually involved: runtime, dependency versions, build, configuration, services, data shape, and execution command. Avoid assuming that local and CI environments are equivalent.
- Preserve the user's changes and relevant failure evidence. Use an isolated test environment and synthetic or sanitized data. Never expose credentials, tokens, personal data, or sensitive payloads.
- Identify urgent risks such as data corruption or ongoing operational impact. When relevant, separate immediate containment from durable correction. Do not change production systems, stop services, delete data, roll back deployments, or run destructive diagnostics without appropriate authorization.

If an essential fact is missing, inspect available logs, source, configuration, and history before asking. Ask only for information that materially limits the investigation. State assumptions and uncertainty.

## 2. Reproduce and isolate

1. Reproduce the problem using the reported command, input, environment, or existing test when available and safe. Capture the exact observed output, failing assertion, exception chain, exit code, or incorrect state. Record the relevant revision and configuration without exposing secrets.
2. Establish a baseline. Run the narrowest meaningful check and compare with known-good behavior, a prior revision, a different input, or an equivalent environment when available. Distinguish existing failures from new regressions.
3. Reduce the reproduction while preserving the symptom. Isolate the smallest input, request, test case, component chain, environment difference, or event sequence necessary to trigger it. Do not discard conditions essential to concurrent, integration, timing-dependent, or state-dependent failures.
4. For a reproducible defect, express the expected behavior in a regression test when feasible. Confirm the test fails for the intended reason. For intermittent failures, record frequency, seeds, ordering, timing, and relevant state across bounded attempts.
5. If reproduction is unavailable, distinguish observed facts from inferred causes. Continue with evidence-based static or historical investigation. Do not claim reproduction.

Use the actual failure signature to guide the next step. A stack trace identifies where a failure surfaced, and further investigation may be required to establish where it originated.

## 3. Investigate with hypotheses

Trace control flow, data flow, state transitions, and external interactions from the trigger to the failure. Read callers, callees, contracts, tests, and relevant change history.

Maintain a lightweight hypothesis record for complex investigations:

| Field | Meaning |
| --- | --- |
| Hypothesis | Specific mechanism that could explain the symptom. |
| Supporting evidence | Observations consistent with the mechanism. |
| Disconfirming evidence | Observations that contradict or limit it. |
| Discriminating check | Experiment or inspection that separates this hypothesis from alternatives. |
| Result | Confirmed, contradicted, or still unverified, with evidence. |

Test the most plausible and informative hypotheses first. Change one meaningful variable at a time when feasible. Prefer controlled comparisons over speculative edits. Revise or discard hypotheses when evidence contradicts them.

### Select diagnostics by failure type

| Failure type | Useful investigation |
| --- | --- |
| Exception or crash | Follow the full exception chain, failing condition, input, boundary contract, and upstream state. |
| Incorrect output | Compare expected and actual values at relevant boundaries. Check transformations, precision, ordering, validation, and invariants. |
| Test failure | Inspect fixtures, assertions, test isolation, setup/teardown, mocks, the behavior contract, and differences from real integrations. |
| Build or CI failure | Compare commands, versions, locked dependencies, paths, architecture, permissions, artifacts, and workflow configuration. |
| Database or persistence | Inspect queries, schemas, constraints, isolation, transaction boundaries, rollback behavior, migrations, and representative data. Use read-only diagnostics where possible. |
| Concurrency or flakiness | Examine ordering, shared mutable state, synchronization, cleanup, random seeds, timing, resource contention, and lost updates. Prefer deterministic reproductions with controlled synchronization. |
| Distributed or integration failure | Correlate request IDs, traces, service logs, contracts, timeouts, retry and duplication behavior, queue semantics, and dependency health. Preserve uncertainty where visibility is incomplete. |
| Performance symptom | Reproduce under a representative bounded workload. Inspect profiles, query plans, allocations, I/O, locks, and latency distributions when available. Measure before attributing a bottleneck. |
| Configuration or environment | Compare effective settings with expected precedence, runtime versions, file paths, service addresses, and dependency availability. Do not print secrets to diagnose configuration. |

Use debuggers, breakpoints, logs, traces, profilers, version-control history, bisect, static analysis, or controlled instrumentation when appropriate. Select tools based on the symptom. Preserve existing diagnostic context and remove temporary instrumentation after use unless it has an independently justified operational purpose.

Do not suppress evidence by blanket exception handlers, arbitrary delays, excessive retries, disabled validation, ignored errors, weakened assertions, or modified requirements.

## 4. Establish the root cause

Build a causal explanation supported by the available evidence:

- **Trigger:** input, event, code change, or environment condition that initiates the failure.
- **Mechanism:** the incorrect state, assumption, control flow, interaction, or missing guarantee.
- **Effect:** the observed symptom and its impact.
- **Contributing factors:** conditions that enable or worsen the failure, such as inadequate validation, missing constraints, test gaps, or configuration drift.
- **Evidence:** verified file locations, logs, test results, or controlled experiments supporting the chain.

Distinguish root cause, contributing factors, and downstream effects. A single incident may have several interacting causes. Use counterfactual reasoning or a targeted experiment where feasible to check that addressing the mechanism prevents the failure under the same conditions.

Classify the diagnosis as confirmed, strongly supported but not reproduced, or unresolved. Explain competing hypotheses and remaining evidence gaps when the available information is insufficient. Avoid false certainty.

## 5. Implement the correction

For diagnosis-only requests, report findings and a concrete correction plan without modifying production code. For authorized fixes, apply the smallest coherent change addressing the confirmed or best-supported cause.

- Use TDD when feasible. Add or extend a regression test, observe its intended failure, implement the fix, and rerun the test. If the defect cannot be reproduced reliably, document the limitation and choose targeted invariants or controlled tests justified by the evidence.
- Preserve legitimate behavior, public contracts, validation, transaction guarantees, and unaffected workflows. Update affected consumers if an authorized contract change is necessary.
- Handle errors at the appropriate boundary. Preserve useful error context and avoid silently converting failures into success.
- For concurrency, address sequencing, ownership, atomicity, or synchronization rather than merely altering timing.
- For configuration defects, correct the relevant source or precedence and ensure the expected configuration can be reproduced. Never hard-code sensitive values.
- For test defects, correct the fixture, isolation problem, or assertion based on the intended contract. Do not change a valid expectation to match defective production behavior.
- Where a workaround is necessary, label it as containment, explain its trade-offs, and identify the durable correction. Avoid speculative unrelated refactors.

Coordinate with `to-implement`, `to-test`, `to-review`, and `to-doc` when available and within the task. Companion skills are optional; perform useful debugging independently when they are unavailable.

## 6. Verify the fix and prevent recurrence

1. Repeat the original reproduction using equivalent conditions. Verify the expected behavior and relevant side effects or state.
2. Run the regression test and neighboring cases, including boundaries, failure paths, and critical invariants. Compare with the initial baseline.
3. Run relevant broader suites, build, lint, type checks, or integration checks using project-supported tooling when feasible. Honor existing quality gates and the applicable `to-test` requirements when used.
4. For intermittent defects, perform bounded repeated runs or a deterministic synchronization test. For performance-related corrections, compare representative measurements under equivalent conditions. Avoid unsupported claims of reliability or speed.
5. Inspect the final diff, remove temporary experiments, and verify that unrelated work and legitimate behavior are preserved.
6. Identify useful recurrence prevention, such as regression coverage, invariant checks, diagnostics, documented configuration, or a scoped design improvement. Distinguish completed actions from recommendations.

If reproduction or verification remains blocked, report what was actually tested, which hypotheses remain open, and the exact next diagnostic step. Do not invent results, dismiss unexplained failures, or declare success without evidence.

## 7. Deliver and hand off

Provide the diagnosis or fix in the repository when requested and possible. Otherwise provide a complete patch or actionable correction with file paths and reproduction instructions.

Use the following structure for substantial investigations:

- **Status:** diagnosed, resolved and verified, partially verified, or unresolved.
- **Observed behavior:** expected versus actual behavior, scope, and impact.
- **Reproduction:** setup, command or steps, inputs, and observed result.
- **Root cause:** trigger, mechanism, effects, contributing factors, and evidence with verified locations.
- **Correction:** files changed and why the change addresses the cause, or a proposed fix for diagnosis-only work.
- **Verification:** actual commands, failures before the correction, successful checks afterward, and checks not run. Distinguish static reasoning from runtime evidence.
- **Prevention and remaining risks:** regression coverage, outstanding issues, assumptions, and next steps.

For multi-agent work, preserve stable issue identifiers, evidence, reproduction steps, assigned scope, and affected contracts. Communicate confirmed defects and verification results to the orchestrator or relevant agent. Avoid overlapping edits, unauthorized commits, pushes, merges, deployments, or external operations.

Keep the report concise for simple issues. Make every substantive finding traceable and reproducible where feasible.
