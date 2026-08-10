---
status: DRAFT
owner: "[name]"
mode: "[project-default|design-specific]"
design: "[DESIGN-### or none]"
guide_version: "[version]"
architecture_revision: "[ARCH-###]"
last_reviewed: "YYYY-MM-DD"
---

# Testing strategy: [project or design]

> This file is optional for a feature when the project default already covers
> its risks. Testing is never optional: the design must still name the default
> strategy and its feature-specific cases.

## Claim and scope

[What behaviour or property must the evidence establish? State what is outside
this plan.]

## Acceptance

| Claim | Evidence required | Pass condition |
|---|---|---|
| [claim] | [test, artifact, measurement, review] | [condition] |

## Environments and evidence limits

[Name the environments, devices, services, fixtures, datasets, and versions.
State which conclusions they cannot support.]

## Material risks

[List the failure modes that deserve focused testing and any gate that may remain
open.]

## Approval

- Reviewer: [name or role]
- Status: [DRAFT, READY_FOR_REVIEW, APPROVED, VERIFIED]

<details>
<summary>Appendix: detailed test plan and agent reference</summary>

## Test matrix

| Layer | Behaviour or risk | Setup | Command/tool | Expected result | Evidence location |
|---|---|---|---|---|---|
| Unit/role | [case] | [fixture] | [command] | [result] | [path/link] |
| Contract/adapter | [case] | [fixture] | [command] | [result] | [path/link] |
| Integration | [producer-channel-consumer path] | [setup] | [command] | [result] | [path/link] |
| Failure/lifecycle | [case] | [barrier/fault] | [command] | [result] | [path/link] |
| End-to-end | [workflow] | [environment] | [command] | [result] | [path/link] |

Add performance, security, hardware, migration, replay, or soak rows only when
the design makes those claims.

## Data and fixture integrity

- Source authority: [location/version/hash]
- Mutability policy: [immutable, copied workspace, generated]
- Selection/window rule: [rule]
- Expected completeness and rejection cases: [conditions]
- Cleanup and retention: [policy]

## Concurrency and lifecycle controls

[Describe deterministic barriers, timeouts, retries, cancellation, partial
startup, shutdown, and accepted-work settlement. Avoid flaky sleep-based proof
when a controlled signal is possible.]

## Performance method

[When applicable, define matched workload, warmup, repetitions, order control,
quality guardrails, resource measurements, and statistical summary. A faster run
with changed behaviour or configuration is not an accepted optimization.]

## Evidence record

| Date | Revision | Command/environment | Result | Limitations |
|---|---|---|---|---|
| [date] | [commit] | [exact command] | [result] | [open gates] |

Raw logs may live in CI or artifact storage. Keep this record short and link the
durable evidence.

</details>
