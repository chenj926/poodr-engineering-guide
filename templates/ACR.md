---
id: "ACR-001"
status: PROPOSED
owner: "[name]"
approver: "[name or role]"
scope: "[canonical|project|design]"
guide_version: "[version]"
submitted: "YYYY-MM-DD"
affected_constraint: "[rule ID or none]"
affected_architecture_revision: "[ARCH-### or none]"
---

# Architecture change request: [name]

> Human review: this section contains the complete approval decision. Detailed
> inventories and implementation mechanics belong in the appendix.

## Decision requested

[State the exact semantic change to approve. Avoid describing only file edits.]

## Current rule or architecture

[What is authoritative today? Cite the guide rule, architecture revision, public
contract, ownership boundary, or secondary constraint.]

## Problem and evidence

[Describe the real, current problem and the evidence that it cannot be solved
correctly within the existing boundary.]

## Proposed change

[Describe the smallest change that resolves the problem, including its new
meaning and owner.]

## Impact and risks

[Name affected components and consumers, compatibility or migration cost,
failure modes, and any primary constraint that must remain true.]

## Validation and rollback

[State how the change will be proved, the cutover or adoption point, and how to
recover if it fails.]

## Decision

- Status: [PROPOSED, APPROVED, REJECTED, IMPLEMENTED, VERIFIED, CLOSED,
  SUPERSEDED]
- Approver: [name or role]
- Decision date: [date]
- Conditions: [required changes, evidence, review date, or none]

Approval permits implementation. After verification, update the authoritative
architecture and affected designs; keep this ACR as rationale.

<details>
<summary>Appendix: complete analysis and agent reference</summary>

## Decision-quality preflight

### Assumptions

- [Assumption]

### Missing information and consequences

| Missing information | Possible answers | Design consequence | Resolution |
|---|---|---|---|
| [question] | [answers] | [impact] | [answer] |

### Most likely category error

[The single mistake most likely to produce the wrong architecture decision.]

### Highest-leverage question

- Question: [one question]
- Answer: [answer]
- Consequence: [effect on this ACR]

## Alternatives considered

| Alternative | Evidence or experiment | Why it is insufficient |
|---|---|---|
| Use the existing role | [evidence] | [reason] |
| Keep the detail private | [evidence] | [reason] |
| Adapt or project at the boundary | [evidence] | [reason] |
| Change composition or configuration | [evidence] | [reason] |

## Exact affected surfaces

- Contracts, schemas, or messages: [list]
- Ownership and mutable state: [list]
- Dependency direction: [list]
- Data authority and persistence: [list]
- Components and consumers: [list]
- Documentation: [list]
- Secondary constraint override: [constraint, replacement, scope, review/expiry]

## Compatibility and migration

[Define old and new semantics, rollout order, versioning, data conversion,
compatibility window, removal condition, and how competing authority is
prevented. If no compatibility is required, explain the clean cutover.]

## Implementation plan

| Step | Allowed scope | Deliverable | Gate |
|---|---|---|---|
| 1 | [paths/components] | [outcome] | [approval/evidence] |

Implementation must not begin before approval. Work outside the approved scope
requires another ACR or an explicit amendment.

## Acceptance evidence

- Contract and role tests: [evidence]
- Producer-to-channel-to-consumer integration: [evidence]
- Migration/cutover/rollback: [evidence]
- Failure and lifecycle behaviour: [evidence]
- Performance, security, hardware, or soak gates: [evidence or explicitly open]
- Documentation reconciliation: [updated current-truth documents]

## Closure

- Implemented revision: [commit/release]
- Verified evidence: [links]
- Architecture revision after update: [ARCH-###]
- Superseded documents or paths removed: [list]
- Remaining limitations: [list]

</details>
