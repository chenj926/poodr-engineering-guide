# POODR engineering guide

A concise architecture and engineering system for people and coding agents. It
combines the object-design principles in Sandi Metz's *Practical
Object-Oriented Design* with lessons from contract-first refactors, migrations,
and production integration work.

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
- `README.md` is the only navigation document.

Projects may organize their own architecture and design files differently as
they grow. They should keep one current architectural authority, link each
design to it, and record governed changes through an ACR.

## License

Licensed under [Apache License 2.0](LICENSE). Attribution information is in
[NOTICE](NOTICE).
