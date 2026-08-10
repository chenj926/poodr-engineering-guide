---
name: poodr-quick
description: Implement isolated, low-risk changes inside an existing approved architecture with focused validation. Use only when the user explicitly invokes $poodr-quick for a local bug fix, private implementation step, focused test or source-documentation improvement, or configuration correction within an existing schema. Do not use for greenfield work, cross-owner features, broad refactors, migrations, public contracts or schemas, ownership, dependency direction, data authority, lifecycle, concurrency, persistence, security boundaries, new dependencies, or uncertain scope; use $poodr-engineering for those changes.
---

# POODR quick

Apply the same engineering constraints as the canonical POODR guide through a
short path for low-risk implementation. Shorten the process, never the quality
bar.

## Confirm the quick lane

Read the repository instructions and inspect the relevant working tree before
editing. Proceed only when every statement is true:

- the change has one clear existing owner and responsibility;
- the requested behaviour is already defined by current code, tests, or an
  approved design;
- public contracts, schemas, wire formats, and configuration semantics stay
  unchanged;
- ownership, dependency direction, data authority, lifecycle, concurrency,
  persistence, recovery, and security boundaries stay unchanged;
- no external dependency, data migration, compatibility path, dual authority,
  cutover, or hardware acceptance is introduced;
- focused validation can exercise the changed success and failure behaviour.

Judge risk by semantic impact, not by line or file count. If any statement is
false or materially uncertain, stop only the affected scope and reclassify it
under `$poodr-engineering`. Do not continue by declaring the change local.

## Inspect narrowly

Identify the active implementation, direct callers, nearby tests, and current
failure semantics. Preserve unrelated user changes. State the intended outcome
and unchanged boundary in one or two sentences; do not run the full
decision-quality preflight for a confirmed quick change.

Do not create Architecture, Design, Testing, or ACR documents. If such a
document is required, the work is not in the quick lane.

## Implement the complete local change

Follow the existing architecture, naming, dependency direction, and public
messages. Make the smallest complete fix, including relevant error paths and
tests. Do not add silent fallbacks, dummy defaults, compatibility wrappers, or
unrelated cleanup.

Add concise NumPy/Napoleon-style docstrings to public or independently used
Python APIs. Comment non-obvious algorithms, invariants, units, coordinate
transforms, ordering, concurrency, persistence, and fail-closed behaviour.
Avoid comments that merely narrate syntax.

## Validate proportionately

Run the smallest relevant formatter, linter, type check, unit test, contract
test, or integration test available. Include an error or edge path when the
change affects one. Inspect the final diff for scope drift and documentation
accuracy.

Match evidence to the claim. Focused software checks do not prove hardware,
performance, provider, migration, security, or soak behaviour. If validation
reveals a governed-boundary change, stop that scope and escalate it.

## Report briefly

Lead with the outcome. Name the changed scope, exact validation performed, and
any remaining limitation. Do not emit architecture paperwork or a large
checklist for a completed local change.
