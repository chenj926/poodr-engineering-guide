# POODR engineering guide

A concise architecture and engineering system for people and coding agents. It
combines the object-design principles in Sandi Metz's *Practical
Object-Oriented Design* with lessons from contract-first refactors, migrations,
and production integration work. The current canonical version is `0.1.1`.

The guide keeps architectural authority separate from feature detail. Humans
get the decision, scope, ownership, trade-offs, and evidence first. Engineers
and agents can then use the appendices and structured fields without forcing
every reviewer through implementation detail.

## Start here

1. Read the [general engineering guide](guide/general-engineering.md).
2. Copy the [architecture template](templates/architecture.md) into a project
   and record its current or intended architecture.
3. Copy the [design template](templates/design.md) for each meaningful feature,
   subsystem, refactor slice, or migration.
4. Add a [testing strategy](templates/testing.md) only when the project's
   default test approach is not enough.
5. Submit an [architecture change request](templates/ACR.md) before changing an
   approved boundary, authority, contract, or engineering constraint.

For a broad refactor, approve the target architecture first. Each later design
should cite that architecture revision and remain within its approved scope.

## Repository map

- `guide/` contains the canonical engineering rules.
- `templates/` contains the four documents projects copy and adapt.
- `skills/poodr-engineering/` is the high-risk governance Agent Skill.
- `skills/poodr-quick/` is the explicit low-risk implementation Agent Skill.
- `scripts/` builds and checks generated Skill resources.
- `evals/` records trigger and behaviour cases for forward testing.
- `tests/` checks packaging, versioning, and eval data.
- `README.md` is the only navigation document.

Projects may organize their own architecture and design files differently as
they grow. They should keep one current architectural authority, link each
design to it, and record governed changes through an ACR.

## Use it as an Agent Skill

The repository includes two [Agent Skills](https://agentskills.io/) packages.
As described in the
[Codex Skills documentation](https://developers.openai.com/codex/skills), Codex
can discover a project-local Skill when its folder is installed or linked under
`.agents/skills/`. Start a new agent session after installation so the Skill
catalog reloads.

`$poodr-engineering` uses hybrid activation. It should activate automatically
for architecture changes, cross-boundary features, broad refactors, migrations,
and changes to public contracts or ownership. Invoke it explicitly when you
want the same governance on another task.

`$poodr-quick` is explicit-only. Invoke it for a confirmed local change inside
an approved boundary. It performs a short risk gate, implements the smallest
complete change, and runs focused validation without creating architecture
paperwork. If the boundary is uncertain or governed semantics change, it stops
that scope and routes the work to `$poodr-engineering`. Routine formatting and
test-only commands need neither Skill.

Edit the canonical `guide/`, `templates/`, `LICENSE`, and `NOTICE` files rather
than their generated package copies. The Skill instructions and agent metadata
are maintained directly under `skills/`. Build and check shared package
resources with:

```bash
python scripts/sync_skill_package.py
python scripts/sync_skill_package.py --check
python -m unittest discover -s tests
```

When packaging the canonical guide, the sync step changes only its relative
template links so they point to the packaged assets. It copies shared legal
files unchanged, and all policy text remains canonical.

## License

Licensed under [Apache License 2.0](LICENSE). Attribution information is in
[NOTICE](NOTICE).
