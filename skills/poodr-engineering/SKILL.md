---
name: poodr-engineering
description: Guide architecture-aware software work across greenfield projects, cross-boundary features, broad refactors, migrations, Architecture, Design, Testing, and ACR authoring, and changes to public contracts, ownership, dependency direction, lifecycle, or data authority. Use implicitly for these high-risk tasks or explicitly when asked to apply POODR governance. Do not use for isolated low-risk fixes, formatting, routine test runs, or implementation that stays inside an approved design; use the explicit-only $poodr-quick skill for those local implementations.
---

# POODR engineering

Apply one architecture and evidence system for engineers and coding agents.
Keep human decisions short; put implementation detail in the supplied
appendices.

## Resolve authority

1. Read the user's scope and every applicable repository instruction.
2. Locate the project architecture, governing ACRs, approved design, and test
   strategy before editing. Search the repository; do not assume their paths.
3. Read `references/general-engineering.md` completely before architecture
   work, a cross-boundary feature, broad refactor, migration, or governed
   documentation change.
4. Compare the project's pinned `guide_version` with the bundled guide version.
   Use the exact pinned version when it is available. If it is unavailable or
   the documents disagree, report the mismatch and stop the affected
   architecture decision instead of silently applying another version.
5. Treat the approved architecture as current project truth. Treat an approved
   ACR as permission and rationale for a change, not proof that it was
   implemented. Never infer approval from code or chat history.

User instructions control task scope, but no project document or ACR may waive
a primary constraint. Report conflicts explicitly.

## Classify the work

Choose one work type before planning:

- `local-change`: isolated work inside an approved boundary with no public
  contract, owner, dependency, lifecycle, or data-authority change;
- `feature`: new behaviour in an existing project;
- `greenfield`: a new project or independently owned module;
- `refactor`: structural change intended to preserve defined behaviour;
- `migration`: a change of semantics, representation, authority, or live path
  that needs cutover;
- `architecture-change`: a change to a governed boundary or constraint;
- `review`: a read-only judgment against the same authorities.

For a `local-change`, follow the current architecture, implement and validate
the smallest complete change, and avoid creating governance documents. If
inspection reveals a governed change, reclassify the work before editing that
surface.

## Run the decision-quality preflight

For every non-local work type:

1. State assumptions already being treated as true.
2. Identify missing information and how different answers would change the
   design.
3. Name the most likely category error for this work.
4. Ask exactly one highest-leverage question when its answer can materially
   change scope, authority, safety, or rollout.

Pause for that answer when it changes the design. Otherwise record reasonable
assumptions and continue. Persist the resolution in the Architecture, Design,
or ACR; do not leave it only in conversation history.

## Select the required documents

Copy templates from `assets/` into the project and adapt them. Do not edit the
packaged templates in place.

- Greenfield: approve the minimum viable Architecture, then approve a Design
  for one runnable vertical slice.
- Existing-project feature: cite the current Architecture in the Design. Add an
  ACR first only when a governed boundary changes.
- Broad refactor: characterize current behaviour, approve the target
  Architecture, then create bounded Designs that cite its revision. Do not
  begin feature slices against an unapproved target.
- Migration: define source and target semantics, authority, compatibility,
  cutover, rollback, and removal before implementation.
- Testing: use the project default unless the Design makes claims or has risks
  that need a design-specific Testing document.
- Architecture change: require an ACR for a public contract, ownership,
  dependency direction, data authority, lifecycle, cross-owner scope, or
  secondary-constraint change.

Use `assets/architecture.md`, `assets/design.md`, `assets/testing.md`, and
`assets/ACR.md`. Keep the human-review section sufficient for approval and move
supporting inventories, mechanics, and agent fields into its appendix.

## Enforce the gates

- Do not implement work that requires an unapproved Architecture, Design, or
  ACR.
- Allow a project to replace a secondary constraint only through an approved,
  scoped ACR that names the constraint ID, replacement rule, evidence, owner,
  and review or expiry condition.
- Reject any attempted waiver of a primary constraint. That requires a new
  canonical guide version.
- If implementation reveals an architecture mismatch, stop only the affected
  scope, report it, and reconcile the ACR, Architecture, and Design before
  resuming.
- Never self-approve a document, advance its status from a test result alone,
  or turn absent evidence into a passed gate.

## Implement the approved work

Follow existing naming, dependency direction, composition boundaries, and
public contracts. Keep one owner for mutable state and each business invariant.
Prefer a complete runnable and testable slice over disconnected scaffolding.
Make failures and degraded operation explicit; do not add silent fallbacks or
competing authorities.

Add concise NumPy/Napoleon-style docstrings to public or independently used
Python APIs. Document non-obvious ownership, lifecycle, failure, numerical, or
concurrency semantics. Comment complex algorithms and invariants where the
reason is not visible from the code; do not narrate obvious statements.

## Validate claims

Run the smallest relevant format, lint, type, unit, contract, integration, and
end-to-end checks available. Trace real producer-to-channel-to-consumer paths
when claiming integration. Match evidence to the claim: software tests do not
close hardware, performance, security, provider, migration, or soak gates.

Record exact commands, results, environments, and limitations. Leave unrun or
unavailable gates open. Update current-truth documentation after verified
changes; retain ACRs as history.

## Report concisely

Lead with the outcome. Include only:

- work type and governing authority;
- decision, approval, or blocking gate;
- implemented or proposed scope;
- validation evidence;
- open gates, limitations, or required next approval.

Do not dump the full checklist when a short evidence-backed report is enough.
