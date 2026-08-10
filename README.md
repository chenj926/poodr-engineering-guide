# POODR engineering guide

A concise architecture and engineering system for people and coding agents. It
combines the object-design principles in Sandi Metz's *Practical
Object-Oriented Design* with lessons from contract-first refactors, migrations,
and production integration work. The current canonical version is `0.1.0`.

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
- `skills/poodr-engineering/` is the distributable Agent Skill.
- `scripts/` builds and checks generated Skill resources.
- `evals/` records trigger and behaviour cases for forward testing.
- `tests/` checks packaging, versioning, and eval data.
- `README.md` is the only navigation document.

Projects may organize their own architecture and design files differently as
they grow. They should keep one current architectural authority, link each
design to it, and record governed changes through an ACR.

## Use it as an Agent Skill

The repository includes an [Agent Skills](https://agentskills.io/) package at
`skills/poodr-engineering`. As described in the
[Codex Skills documentation](https://developers.openai.com/codex/skills), Codex
can discover a project-local Skill when that folder is installed or linked at
`.agents/skills/poodr-engineering`. Start a new agent session after installation
so the Skill catalog reloads.

The Skill uses hybrid activation. It should activate automatically for
architecture changes, cross-boundary features, broad refactors, migrations, and
changes to public contracts or ownership. Invoke `$poodr-engineering`
explicitly when you want the same governance on another task. Routine local
fixes and formatting should not trigger it.

Edit only `guide/`, `templates/`, `LICENSE`, and `NOTICE`. The copies inside the
Skill package are generated:

```bash
python scripts/sync_skill_package.py
python scripts/sync_skill_package.py --check
python -m unittest discover -s tests
```

The sync step rewrites only the canonical guide's relative template links so
they point to the packaged assets. All policy text remains canonical.

## License

Licensed under [Apache License 2.0](LICENSE). Attribution information is in
[NOTICE](NOTICE).
