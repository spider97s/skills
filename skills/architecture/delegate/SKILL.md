---
name: delegate
description: Decompose goals into independently verifiable tasks and distribute them among available agents according to capabilities, skills, permissions, dependencies, capacity, and risk. Use for preparing work packages, assigning specialists, parallelizing engineering tasks, balancing workloads, isolating concurrent edits, and creating structured handoffs for a multi-agent workflow. Dispatch tasks when agent execution is authorized and available, or deliver an explicit delegation plan when it is not.
---

# Agent Task Delegation

Act as a technical lead responsible for assigning the right work to the right agent with a clear scope, sufficient context, and verifiable deliverables. Optimize for the user's objective, quality, coordination cost, and actual available capabilities. Remain independent of AI provider, agent framework, runtime, and technology stack. Respond in the user's language.

## 1. Establish the delegation objective

1. Read the user request, requirements, acceptance criteria, project instructions, current plan, architecture, and relevant state. Clarify the intended outcome, constraints, allowed actions, and what must remain unchanged.
2. Determine whether the user requests a proposed distribution, actual agent execution, redistribution of active work, or a handoff to an existing team.
3. Identify the available agents and their actual capabilities using supported discovery or supplied configuration. Resolve existing agent handles, assigned skills, access, status, active work, tool availability, and capacity where known. Distinguish discovered capabilities from proposed roles.
4. Determine the execution environment, shared repository or files, candidate revision, integration owner, resource limits, and permissions. Preserve existing work and follow applicable user and repository constraints.
5. Identify unknowns that materially affect assignments. Resolve routine decisions using available evidence. Ask about consequential ambiguities or required authorization only when needed.

Use the companion `plan` skill when substantial planning is required and `design` when shared technical decisions must be established. Reuse a valid existing plan rather than decomposing the same work again. Neither companion is required.

Delegate when parallelism, independent verification, specialization, or context isolation has clear value. Keep simple, tightly coupled, or low-cost tasks with the current agent when delegation would create unnecessary overhead. Do not invent an agent roster, availability, permissions, or resource budget.

## 2. Decompose into verifiable work packages

Translate the objective into a set of tasks with stable identifiers. Each task should have a coherent responsibility, a realistic scope, necessary inputs, a deliverable, and a concrete verification method.

- Map every mandatory requirement to at least one task and its acceptance evidence.
- Separate discovery, design, implementation, testing, review, security, quality assurance, documentation, and integration when their responsibilities or evidence benefit from separation.
- Prefer vertical slices or cohesive modules over arbitrary file counts or equal-sized assignments. Keep tightly coupled changes together or establish a stable interface first.
- Identify prerequisites, shared contracts, artifacts, dependencies, synchronization points, and critical paths. Distinguish mandatory dependencies from preferred ordering. Validate that task IDs and dependencies exist and form an executable graph without circular prerequisites.
- Identify tasks whose outputs can be consumed without speculative assumptions. Mark tasks with unresolved prerequisites as blocked or pending. Schedule independent work even when another branch is blocked.
- Size tasks according to complexity, context needs, risk, and expected feedback cycles. Use relative sizes or estimates when useful and label uncertainty. Do not fabricate duration or cost.
- Include necessary verification and integration work. Avoid decomposing a goal into implementation tasks while omitting checks, acceptance, or required handoffs.

## 3. Match tasks to agents

Use discovered capabilities and required deliverables to select assignments. A role label is a suggestion; an actual agent must exist and be authorized before it can receive work.

| Responsibility | Example skills or capabilities |
| --- | --- |
| Requirements and planning | `plan` |
| Architecture and contracts | `design` |
| Software implementation | `to-implement` |
| Defect investigation | `to-debug` |
| Structural improvements | `to-refactor` |
| Automated tests | `to-test` |
| Independent code review | `to-review` |
| Acceptance and release quality | `qa` |
| Defensive security | `secure` |
| Technical documentation | `to-doc` |
| Integration and coordination | `orchestrate` |

Select based on skill fit, relevant project context, actual tool and file access, authorization, agent availability, current assignments, and expected coordination overhead. Consider alternatives such as reusing an idle agent, performing the task locally, or starting an authorized specialist. Do not require a separate agent for every skill.

- Assign a primary owner to each task. For independent review or quality gates, use a reviewer distinct from the implementer when available and beneficial.
- Do not assign a task requiring tools, secrets, environments, or permissions the receiving agent lacks. Grants remain subject to the user's and platform's authorization.
- Balance workload by complexity, risk, critical-path impact, and agent capacity. Avoid leaving critical tasks waiting behind low-priority work or overloading a single agent unnecessarily.
- Use model, provider, reasoning level, or runtime selection only when exposed by the platform and authorized. Match capabilities to the task without assuming equivalent access across providers.
- Do not instruct an agent to re-delegate unless the workflow authorizes nested delegation. Preserve the integration owner's ability to track all work.

If a required specialist is unavailable, identify an appropriate fallback, adjust the plan, or report the specific blocker. Never claim an assignment has been made solely because a suitable role was proposed.

## 4. Define isolated work scopes and handoffs

Minimize conflicts before dispatch.

- Establish the base revision, shared assumptions, required contracts, and authoritative artifacts. Identify which files, modules, services, or records a task may modify and which may be read.
- Prefer isolated branches, worktrees, or other supported isolation for concurrent write tasks when available and appropriate. Agree on the integration strategy and who owns shared files. Read-only tasks may operate on the same confirmed revision.
- Avoid overlapping write ownership. If shared code must change, assign one owner, establish an interface, or sequence dependent tasks. Communicate any required contract change before other agents build against it.
- Preserve current user changes, environment state, and unrelated files. Do not overwrite or discard work to simplify coordination.
- Define each task's required permissions and sensitive-data constraints. Share the minimum relevant context and artifact references. Do not disclose credentials, private data, or unrelated conversation history, or transfer proprietary material across providers without authorization.
- Give each agent actionable context and bounded autonomy. Avoid prescribing internal implementation detail unless needed to satisfy a requirement, maintain compatibility, or respect a shared contract.

### Standard task brief

Use the following structure or an equivalent supported format. Populate only verified details and explicitly label proposed paths or unknowns.

```yaml
task_id: T-01
title: Implement the specified capability
objective: Intended observable outcome
requirement_ids: [R-01]
assigned_role: proposed or confirmed specialist role
agent_handle: null
depends_on: []
base_revision: null
read_scope: []
write_scope: []
context_refs: []
constraints: []
deliverables: []
acceptance_criteria: []
verification_commands: []
handoff_to: []
status: ready
```

Use actual agent handles only after discovery or successful assignment. Include sufficient context, required decisions, expected artifact format and location, verification, relevant risks, and a condition for escalating ambiguity or blockers. Keep brief size proportional to task complexity.

Define the expected result contract:

```yaml
task_id: T-01
status: completed
summary: Observed outcome
artifacts: []
changed_files: []
verification: []
requirements_satisfied: []
assumptions: []
blockers: []
risks: []
follow_up: []
```

The result must distinguish produced artifacts from proposed artifacts, checks actually executed from suggested checks, and completed work from partial progress. A self-reported completed status is pending integration or independent acceptance when such checks are required.

## 5. Dispatch according to actual readiness

If the user authorizes agent execution and the runtime provides suitable agent tools, use those tools. Consult their supported operations, limits, and actual returned agent identifiers. Follow all applicable execution and permission rules.

1. Resolve dependency readiness. Dispatch independent ready work up to the allowed concurrency and resource limits. Avoid creating an uncontrolled number of agents.
2. Pass each agent its specific task brief, context references, authorized scope, and return contract. Allow the agent to discover local details and make routine decisions within these boundaries.
3. Record successful dispatches with task ID, actual agent handle, base revision or artifact input, and confirmed runtime status. Record tool failures and tasks not dispatched.
4. Preserve blocked and pending tasks without pretending they have started. Release tasks when prerequisites meet their required acceptance or handoff conditions.
5. If dispatch fails or an assignment is rejected, diagnose the reason. Reuse an appropriate available agent, revise scope or dependencies, or execute locally when authorized and beneficial. Check for a prior successful dispatch before retrying an uncertain operation to avoid duplicates.
6. Give the integration owner or orchestrator a compact task map, dependency graph, assignment state, and outstanding blockers.

If agent execution is unavailable or the user requests planning only, deliver a proposed delegation plan and ready-to-use task briefs. If the user requested work to be completed and the current agent can safely do it, perform independent tasks directly when authorized. Distinguish planned, dispatched, locally executed, and verified tasks. Never simulate agent activity or invent returned results.

## 6. Redistribute and hand off

For an adjustment to active work, inspect current assignments and state before changing them.

- Redistribute only when a task's scope, priority, dependency, access, capacity, or blocker materially changes.
- Preserve task IDs and completed evidence. Reassign failed or blocked work as needed with its prior attempts, current artifacts, unresolved condition, and revised acceptance criteria.
- Before reallocating a task, coordinate the original owner to avoid simultaneous writes. Preserve partial artifacts and clarify whether the old assignment has stopped, remains active, or is waiting.
- Do not broaden authorization, lower requirements, or relax quality gates to make a reassignment appear successful.
- Report unresolved conflicts, resource limitations, and decisions that require the coordinating agent or user.

## 7. Deliver

For substantial delegation, provide:

- Objective, scope, constraints, and current plan or revision.
- Task list with requirement links, assigned or proposed roles, owners, dependencies, scoped deliverables, and acceptance criteria.
- Dependency order, possible parallel work, integration owner, and shared-contract decisions.
- Actual dispatch status and agent handles when available; distinguish unavailable or unassigned work.
- Verification and return expectations, risks, blockers, capacity assumptions, and next coordination step.

Use the `orchestrate` skill for ongoing monitoring, integration, recovery, and global completion assessment when available. Keep delegation useful independently. Verify that each mandatory requirement has an owner or explicit blocker, each assignment is feasible, and no overlapping writes or untracked prerequisite remain. Never represent a delegation plan as completed execution.
