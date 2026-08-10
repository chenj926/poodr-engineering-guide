---
status: DRAFT
owner: "[name]"
guide_version: "[version]"
revision: "ARCH-001"
last_reviewed: "YYYY-MM-DD"
governing_acrs: []
---

# Project architecture

> Human review: keep this section short enough to judge in one sitting. Move
> implementation detail to the appendix, but keep any decision-changing risk
> here.

## Purpose and scope

[What the project does, who or what it serves, and what this architecture
covers. State important exclusions.]

## System at a glance

[Describe the main runtime or data path in a short paragraph or one small
diagram. A reader should understand where input enters, where authoritative
state changes, and where output leaves.]

## Boundaries and ownership

| Responsibility or invariant | Authority | Consumers | Must not own it |
|---|---|---|---|
| [fact or capability] | [component] | [components] | [components] |

[Call out any deliberately shared infrastructure and explain why it does not
become shared domain authority.]

## Contracts and dependency direction

[Name the important public messages, APIs, protocols, schemas, or ports. State
the allowed dependency direction and where concrete implementations are
selected.]

## Lifecycle and data authority

[State who starts and stops the system, how accepted work settles, and where
source data, mutable state, cache, workspace, and published evidence live.]

## Decisions, trade-offs, and risks

[List only the decisions and risks a reviewer needs in order to accept the
architecture. Link governing ACRs.]

## Approval

- Decision needed: [approve, reject, or request a named change]
- Approver: [name or role]
- Status: [DRAFT, READY_FOR_REVIEW, APPROVED, SUPERSEDED]

<details>
<summary>Appendix: implementation and agent reference</summary>

## Component map

| Component | Responsibility | Owned state/resources | Incoming messages | Outgoing messages | Dependencies |
|---|---|---|---|---|---|
| [name] | [one reason to change] | [state/resources] | [messages] | [messages] | [narrow roles] |

## Detailed dependency rules

- Allowed imports or calls: [rules]
- Forbidden direction or reach-through: [rules]
- Composition boundary: [location and selection mechanism]
- Optional dependencies and isolation: [rules]

## State, consistency, and concurrency

- Authoritative writers: [owners]
- Snapshot, event, transaction, or replication semantics: [semantics]
- Queue and retained-state bounds: [bounds and overload outcomes]
- Ordering, idempotency, retry, and deduplication: [rules]
- Shutdown and partial-start failure: [rules]

## Data and configuration

- Source definitions: [authority]
- Mutable durable state: [authority]
- Cache and generated artifacts: [authority]
- Secrets and sensitive data: [handling]
- Configuration loading and validation: [owner and failure behaviour]
- Schema or protocol versioning: [rules]

## Operations and security

- Health and diagnostics: [signals]
- Observability boundaries: [logs, metrics, traces]
- Trust boundaries and threat assumptions: [summary]
- Deployment and rollback: [mechanism]

## Folder and file implications

[Describe only structure that enforces ownership or dependency direction. Do not
invent folders merely to mirror this template.]

## Architectural validation

[List architecture, contract, dependency, import-isolation, lifecycle, and
end-to-end checks that keep this document true.]

## Open decisions

| Decision | Why it matters | Owner | Due before |
|---|---|---|---|
| [question] | [impact] | [name] | [gate] |

</details>
