---
version: "0.1.1"
---

# General engineering guide

This guide is a small operating system for software design. It applies the
practical object-design ideas in Sandi Metz's *Practical Object-Oriented Design*
and adds lessons learned from a large, contract-first refactor.

The aim is simple: a person should be able to judge a design without reading an
implementation diary, while an engineer or coding agent can still find the
details needed to build and test it.

## Use the smallest useful document set

This repository keeps one canonical guide and four standalone templates:

- [`architecture.md`](../templates/architecture.md) records the current
  architecture of a project.
- [`design.md`](../templates/design.md) describes one project, subsystem,
  feature, component, refactor slice, or migration.
- [`testing.md`](../templates/testing.md) is optional when a design needs more
  than the project's normal test strategy.
- [`ACR.md`](../templates/ACR.md) proposes a change to an approved architecture
  or engineering constraint.

A project does not need a documentation tree or another README for this system.
It may keep one `architecture.md`, create one design file per meaningful scope,
and add testing or ACR files only when they are needed. Teams may split files
later if the content develops independent reasons to change; this guide does not
prescribe that structure.

## Keep the human review short

Every architecture, design, test plan, and ACR starts with a human review. It
should normally take no more than five minutes to read. It contains the decision,
scope, ownership, main flow, trade-offs, material risks, and evidence needed to
approve or reject the work.

Implementation detail belongs in a clearly marked appendix. The appendix is
authoritative for implementers and coding agents, but a reviewer should not need
to read it to discover the real decision. If a detail can change the decision,
it belongs in the human review instead.

## Know which document is authoritative

- This guide defines how projects design and change software.
- `architecture.md` describes the project's current architectural truth.
- A design describes one proposed or approved piece of work against a named
  architecture revision.
- An ACR explains why a change to architecture or policy is allowed.
- Test evidence proves what the implementation actually satisfies.

An approved ACR is not a substitute for current documentation. When the change
is implemented, update `architecture.md` and affected designs. Keep the ACR as
the historical reason.

## Primary architecture constraints

Projects may choose different languages, frameworks, and deployment models, but
they must preserve these properties:

1. **P1 — Cohesive responsibility.** Split by reasons to change, not by line
   count or fashionable layer names.
2. **P2 — Explicit authority.** Each business invariant has one authoritative
   owner. Replicas and caches are allowed; competing writers with different
   semantics are not.
3. **P3 — Small messages.** Collaborators communicate through narrow, stable
   roles and values. Consumers do not reach through a role to manipulate its
   internals.
4. **P4 — Directed dependencies.** Concrete dependencies are selected at a
   composition boundary and passed explicitly. Domain code does not hide a
   service locator.
5. **P5 — Owned state and lifecycle.** Mutable state, I/O, startup, shutdown,
   concurrency, and failures have named owners.
6. **P6 — Behaviour-focused tests.** Tests exercise public messages and
   observable outcomes. They do not freeze an arbitrary private class layout.
7. **P7 — No pattern theatre.** A factory, adapter, repository, event, or
   abstraction exists only when a real boundary or source of variation
   justifies it.

A project-level ACR may change the mechanism used to satisfy a primary
constraint. It may not waive the property itself. Changing a primary constraint
requires a new version of this canonical guide.

## Secondary engineering constraints

These are strong defaults distilled from refactor and integration work. A project
may replace one through an approved, scoped ACR that preserves the primary
constraints.

- **S1 — Characterize before change.** Characterize working behaviour, callers,
  ownership, and failure semantics before changing an existing system.
- **S2 — Architecture before slices.** Approve the target architecture before
  component designs begin a broad
  refactor.
- **S3 — Preserve behaviour, not confused ownership.** Preserve useful behaviour
  without copying mixed legacy ownership.
- **S4 — Prove the live path.** Prove real producer-to-channel-to-consumer paths;
  declarations alone do not
  establish integration.
- **S5 — Expose degraded operation.** Make fallback and degraded operation
  explicit, observable, and tested. Never
  fabricate success or silently choose between competing authorities.
- **S6 — Bound live work and state.** Bound live work, retries, caches, and
  retained state. Define overload and
  terminal outcomes for accepted work.
- **S7 — Separate data roles.** Separate source data, mutable state, cache,
  workspace, and published evidence.
- **S8 — Match evidence to the claim.** Unit, integration, hardware,
  performance, and soak evidence are not interchangeable.
- **S9 — Measure matched workloads.** Profile before optimizing. Compare matched
  workloads and reject speedups that
  cross an approved quality or decision boundary.
- **S10 — Cut over one authority.** Cut over at an explicit authority boundary.
  Record rollback, then remove the
  obsolete path once callers have moved.

## Choose the workflow before writing the design

| Work | Required order |
|---|---|
| Greenfield | Establish the minimum viable architecture, then design and build one runnable vertical slice. |
| Feature in an existing project | Read the current architecture, then write the feature design. Use an ACR first only if a boundary changes. |
| Refactor | Characterize current behaviour, approve the target architecture, then create scoped designs that cite its revision. |
| Migration | Define source and target semantics, compatibility, cutover, and rollback before implementation. |

For agent-assisted work, use two entry points against this same guide:

- `$poodr-quick` is an explicit-only lane for a confirmed `local-change`. It
  shortens planning and reporting, but does not relax architecture, code
  quality, or evidence requirements.
- `$poodr-engineering` governs features, greenfield work, broad refactors,
  migrations, architecture changes, ACRs, and any work whose boundary is
  materially uncertain.

Routine formatting and test-only commands need neither lane. A quick task must
move to `$poodr-engineering` before implementation when inspection reveals a
public contract, owner, dependency direction, data authority, lifecycle,
concurrency, persistence, security, migration, or cross-owner change. Judge the
lane by semantic impact, not by line or file count.

If implementation reveals an architectural mismatch, stop the affected scope.
Submit an ACR, update the architecture revision after approval, reconcile the
design, and then resume. Do not let code become an undocumented architecture
decision.

## Change architecture before code

An ACR is required when work changes a public contract, ownership, dependency
direction, data authority, cross-owner scope, or an approved secondary
constraint. The ACR must state the current rule, observed problem, evidence,
alternatives, exact semantic change, affected consumers, migration, validation,
and rollback.

`APPROVED` means implementation is permitted. It does not mean the change has
been implemented or verified.

## Treat readability as part of correctness

Public and independently used APIs need accurate docstrings. In Python, use the
NumPy/Napoleon structure and include only the sections that carry information:
`Parameters`, `Returns` or `Yields`, `Raises`, `Attributes`, `Notes`, and
`Examples`. Document constructor parameters once on the class, not again on
`__init__`. Examples should show a real observable value, state transition, or
failure and should run without hidden fixtures.

Small helpers and obvious protocol methods should stay concise. Do not inflate
them to satisfy a template.

Comments explain why code is correct when the reason is not visible from the
statements themselves. Add them for algorithmic invariants, numerical
assumptions, units and coordinate transforms, ordering, concurrency, retry,
persistence, and fail-closed behaviour. Do not narrate the next line. A long
docstring or comment is not a substitute for separating mixed responsibilities.

## Definition of done

Work is done when its responsibility and authority are clear, its public
messages match the approved architecture, relevant success and failure paths are
tested, operational limits are explicit, current documentation is truthful, and
the evidence supports every acceptance claim. Unrun hardware, performance,
security, or end-to-end gates remain open.

<details>
<summary>Appendix A: decision-quality preflight</summary>

Use this preflight before architecture work, broad features, refactors,
migrations, or any request whose ambiguity may change scope, ownership,
contracts, data safety, or rollout.

1. State the assumptions that are already being treated as true.
2. Identify missing information and explain how different answers would change
   the design.
3. Name the single most common or dangerous category error for this work.
4. Ask one highest-leverage question.
5. Wait for the answer when it can materially change the design. For a small,
   low-risk task, record reasonable assumptions and continue.

Record the resolution in the architecture, design, or ACR. Do not leave the
answer only in chat history.

</details>

<details>
<summary>Appendix B: coding-agent operating contract</summary>

Coding agents follow the same architecture as engineers. Metadata exists to
help them locate authority; it does not create a second, machine-only design.

Before editing, an agent must resolve:

- the canonical guide version;
- the approved architecture revision;
- the design status and exact scope;
- governing ACRs;
- allowed and forbidden paths;
- owned mutable state and dependency direction;
- required validation and still-open gates.

An agent must stop before changing an unapproved public contract, owner,
architecture boundary, or secondary constraint. It reports assumptions,
conflicts, test limits, and evidence without inventing approval or success.

Recommended document states are `DRAFT`, `READY_FOR_REVIEW`, `APPROVED`,
`IMPLEMENTING`, `VALIDATING`, `VERIFIED`, and `SUPERSEDED`. State changes are
recorded explicitly; passing one test command does not advance a document by
itself.

</details>

<details>
<summary>Appendix C: documentation and comment quality</summary>

Use two levels of source documentation:

1. Every public API and non-obvious internal owner has a concise contract that
   names its purpose and important semantics.
2. Important APIs and workflows add applicable NumPy/Napoleon sections, a
   realistic example, lifecycle or failure notes, and ownership or concurrency
   invariants.

Examples are teaching tools, not a coverage counter. Reject examples that depend
on undefined fixtures, only inspect a type or name, end with a meaningless bare
boolean, or show assignment without an observable result. Run retained examples
when practical.

For a complex algorithm, document the inputs, outputs, invariants, tie-breaking
or determinism, numerical assumptions, expected complexity when material, and
the conditions that cause rejection or failure. Place comments next to the
owner of the invariant. Remove comments that are stale, duplicated, or merely
translate syntax into English.

Documentation-only changes should not quietly change behaviour. When risk
justifies it, compare tests, generated interfaces, or normalized syntax trees
before and after the documentation pass.

</details>

<details>
<summary>Appendix D: canonical versioning and local overrides</summary>

Projects pin an exact guide version in their architecture and design metadata.

- A major version changes a primary or governance constraint.
- A minor version adds or materially changes a secondary constraint or template.
- A patch clarifies wording without changing required behaviour.

A local secondary-constraint override records the constraint ID, governing ACR,
scope, replacement rule, evidence, owner, and review or expiry condition. The
project does not edit a private copy of the canonical guide. A generally useful
local improvement may be proposed upstream through a canonical ACR; other
projects adopt the resulting version deliberately rather than changing
silently.

</details>
