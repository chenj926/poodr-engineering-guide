---
id: "DESIGN-001"
status: DRAFT
scope_type: "[project|subsystem|feature|component|refactor|migration]"
owner: "[name]"
guide_version: "[version]"
architecture_revision: "[ARCH-###]"
governing_acrs: []
affected_components: []
affected_paths: []
testing: "project-default"
---

# Design: [name]

> Human review: explain enough to approve the direction, scope, trade-offs, and
> risks. Keep task inventories, exact APIs, and agent instructions in the
> appendix.

## Problem and outcome

[What is wrong, missing, or newly required? Describe the observable outcome of
the work, not only the code to be written.]

## Scope and non-goals

In scope:

- [responsibility or behaviour]

Not in scope:

- [adjacent responsibility or deferred work]

## Current behaviour

[For existing systems, record the behaviour, callers, owners, and important
failures that must be preserved or intentionally changed. For greenfield work,
state that no legacy behaviour exists.]

## Proposed design

[Explain the main responsibility, authoritative state owner, public messages,
and dataflow. A short diagram is useful when it replaces several paragraphs.]

## Architecture fit

- Architecture revision: [revision]
- Existing boundaries used: [roles or components]
- ACR required: [no, or ACR link and reason]
- Intentional behaviour changes: [list]

## Trade-offs and risks

[State the rejected alternatives, material risks, and why this design is the
best fit. Do not hide a decision-changing limitation in the appendix.]

## Approval

- Decision needed: [approve, reject, or request a named change]
- Approver: [name or role]
- Status: [DRAFT, READY_FOR_REVIEW, APPROVED]

<details>
<summary>Appendix: implementation and agent reference</summary>

## Decision-quality preflight

### Assumptions

- [Assumption currently treated as true]

### Missing information and impact

| Missing information | How different answers change the design | Resolution |
|---|---|---|
| [question] | [impact] | [answer or pending] |

### Most likely category error

[Name one mistake that could invalidate the design, such as confusing a declared
interface with a wired production path or treating a cache as authority.]

### Highest-leverage question

- Question: [one question]
- Answer: [decision]
- Consequence: [how the design changed]

## Responsibility and ownership detail

| Responsibility | Owner | Mutable state/resources | Reason to change | Test seam |
|---|---|---|---|---|
| [responsibility] | [component] | [state] | [reason] | [role/fake] |

## Contracts and dataflow

| Direction | Message or contract | Validation | Failure semantics |
|---|---|---|---|
| [producer to consumer] | [name] | [boundary checks] | [outcome] |

[Describe ordering, correlation, identity, timestamps, units, versions, and
immutability when they affect correctness.]

## Folder and file impact

| Path | Change | Why this owner is correct |
|---|---|---|
| [path] | [add/modify/delete] | [reason] |

Allowed paths: [paths]

Read-only or forbidden paths: [paths]

## Lifecycle, concurrency, and failures

- Construction and startup: [behaviour]
- Admission and backpressure: [behaviour]
- State mutation and publication: [behaviour]
- Retry, idempotency, and stale work: [behaviour]
- Shutdown and accepted-work settlement: [behaviour]
- Business failure versus component failure: [behaviour]

## Persistence, configuration, and observability

- Data authority and retention: [details]
- Configuration and provenance: [details]
- Health, logs, metrics, and artifacts: [details]
- Security or privacy considerations: [details]

## Migration, cutover, and rollback

[Required for refactors and migrations. State the source and target semantics,
compatibility period if any, exact switch, deletion set, data handling, rollback
point, and how dual authority is prevented.]

## Implementation plan

| Step | Deliverable | Validation | Gate/status |
|---|---|---|---|
| 1 | [bounded outcome] | [evidence] | [status] |

Each step must end in a reviewable state. A later step does not retroactively
satisfy an earlier gate.

## Testing and acceptance

- Test strategy: [project default or link to a feature-specific testing file]
- Success paths: [cases]
- Edge and failure paths: [cases]
- Integration path: [producer to channel to consumer]
- Performance, hardware, security, or soak gates: [required, not required, or
  explicitly open]
- Acceptance evidence: [commands, artifacts, metrics, or pending work]

## Documentation and readability

- Public or important APIs needing docstrings: [list]
- Complex algorithms and invariants needing comments: [list]
- Examples or docs that must execute: [list]
- Architecture, operator, or migration docs to update: [list]

## Limitations and open decisions

[Record unresolved facts honestly. Do not label an unrun gate as passed.]

</details>
