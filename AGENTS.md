# AGENTS.md — flext-target-ldap

Law: `~/.agents/rules/law.md`. Workspace contract: the branch-matched
[FLEXT root](https://github.com/flext-sh/flext/blob/0.12.0-dev/AGENTS.md)
(`../AGENTS.md` inside the workspace). This file holds only this package's facts.

**Package:** `flext_target_ldap` · deps: `flext-cli`, `flext-core`, `flext-ldap`,
`flext-meltano`

## Overview

Singer **target** (loader) for LDAP directory loading. Thin driver over `flext-meltano`
(ADR-006, amended 2026-10-25): `FlextTargetLdap` subclasses
`FlextMeltanoTargetServiceBase` and declares only `target_name` and `sink_factory`.
Writes are delegated to `flext-ldap` through an injected directory capability.

## Structure

```text
src/flext_target_ldap/
├── api.py               # FlextTargetLdap: composition root (target_name, sink_factory)
├── cli.py               # console entry point: main() -> FlextTargetLdap().cli_main()
├── config/target-ldap.yaml   # stream entry profiles (business rules)
├── services/client.py   # FlextTargetLdapClient: concrete flext-ldap directory adapter
├── services/sinks.py    # FlextTargetLdapSinks: one profile-driven sink + create_sink
├── constants.py typings.py protocols.py models.py utilities.py   # AUTO-GENERATED
└── _constants/ _models/ _protocols/ _typings/ _utilities/
```

## Code Map

| Symbol                            | Kind  | Location                | Role                                                 |
| --------------------------------- | ----- | ----------------------- | ---------------------------------------------------- |
| `FlextTargetLdap`                 | class | `api.py`                | binds `sink_factory` and the concrete directory      |
| `FlextTargetLdapSinks`            | class | `services/sinks.py`     | profile-driven stream sink and `create_sink`         |
| `FlextTargetLdapClient`           | class | `services/client.py`    | add, modify, delete, search through `flext-ldap`     |
| `p.TargetLdap.Directory`          | proto | `_protocols/base.py`    | the add/modify/delete capability a sink consumes     |
| `FlextTargetLdapUtilitiesEntries` | class | `_utilities/entries.py` | stateless `u.TargetLdap` profile and entry mapping   |
| `main`                            | code  | `cli.py`                | the single console entry point                       |

## Singer contract

- stdin is routed only by `u.Meltano.process_stdin` through the base `cli_main`.
  The target owns no message parsing.
- SCHEMA registers the stream sink built by `sink_factory`.
- One sink class serves every stream. The stream's entry profile in
  `config/target-ldap.yaml` declares its RDN attribute, identity fields, object
  classes and field mapping; a stream without a declared profile uses the declared
  default profile.
- RECORD is written immediately: an explicit `dn` wins, otherwise the DN is derived
  from the profile. The sink adds the entry, modifies it when the DN was already
  written in this run, and deletes it when `_sdc_deleted_at` is set. When an add fails
  and `update_existing_entries` is true, the sink modifies the entry; any other
  failure fails the record.
- STATE flushes every registered sink.

### Failure behavior (changed 2026-10-25, bead `flext-pawp5`)

- A RECORD without `stream` fails validation; there is no stream default.
- A line that is not valid JSON fails; a RECORD whose `record` is not a mapping fails.
- Blank lines and JSON lines that are not objects are skipped by the `flext-meltano`
  router, not by this target.
- Failures surface as `r.fail` through the base drain, and `cli_main` exits with
  status 1.
- The console script reads no configuration-file argument: the base `cli_main` ignores
  its arguments, and `sink_factory` receives the service `settings_overrides`.

## Anti-Patterns / Gotchas

- **`api.py` is a pure MRO facade** (ADR-028): no method or function definitions.
  Stateful behavior belongs in `services/`; stateless behavior belongs in
  `u.TargetLdap` (`_utilities/`, static methods only).
- **Directory access is injected, never looked up** (operator order 2026-10-25,
  tracker key `operator-order-2026-10-25-servers-di-never-registry`). Sinks and `u`
  consume `p.TargetLdap.Directory` and never name a concrete client, server, or
  registry. `api.py` is the only place that binds `FlextTargetLdapClient`.
- **No stream-to-class registry.** Stream behavior is data in
  `config/target-ldap.yaml`; adding a stream adds a profile, never a sink class.

### ADR-028 Decision 16: CA/DI and quality

The injected `p.TargetLdap.Directory` and the `api.py` composition root above are this
member's declaration for [FLEXT ADR-028 Decision 16](https://github.com/flext-sh/flext/blob/0.12.0-dev/docs/architecture/adr/028-facade-boundary-orchestrators-declarative-enforcement.md#decision-16).
Current implementation and gate evidence is tracked in Bead `flext-pawp5`.

## Conventions (specific to this package)

- Config/settings canonical pattern: ADR-005 (SSOT) and ADR-024 (DI config contract).
- Codemod governance (ast-grep + make mod): ADR-014.

## Commands

Run standard verbs from the active workspace root without project or file selectors:

```bash
make setup
make check
make tests
```
