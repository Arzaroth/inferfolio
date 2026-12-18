# DEC-20261218-c2a250 Share provider data through a separate library

**Kind** ADR

**Status** active

**Who** The maintainer, who extracted the library from Selvedge and wrote this boundary into the original register. Neither commit names an agent co-author.

**When** 2026-12-13

**What** Keep provider data and the portable record formats in Inferfolio, a library that Remuda and TokenGauge both depend on and that depends on neither of them nor on Selvedge. Selvedge keeps process and distribution infrastructure usable by unrelated projects, Remuda handles credential changes and switching, and TokenGauge calculates spend.

**Why** Both applications describe the same collection of AI subscriptions. A separate library lets them use the same definitions without either application depending on the other. Each app can read data from a different release of the other app, so tests need to cover the bytes on disk as well as the Rust types.

**Where** `src/lib.rs` `Cargo.toml#dependencies`

**Tests** `src/usage/ledger.rs` (the_lines_are_spelled_as_the_module_says), `src/usage/requests.rs` (a_line_is_spelled_as_the_module_says) and `src/usage/export.rs` (the_document_is_spelled_as_the_module_says) compare exact serialized lines, and `src/snapshot.rs` (old_and_new_snapshots, compatible_history) reads legacy file shapes.

**Evidence** The boundary was the introductory text of the retired brain/decisions.md, added in cb97792 on 2026-12-13 with no numbered entries. The code moved out of Selvedge v0.20.0 in 35a0352 the same day, and the [README](../../README.md) lists the moved modules. The name's origin now lives in the [glossary](../glossary.md).

**Revisit** When a third application needs these formats, or when one application stops reading the other's files.

**Alternatives** The modules previously lived in Selvedge beside infrastructure meant for unrelated projects. Letting one application depend on the other is what the separate library avoids.

**Consequences** A public type, provider ID or output change must be checked against both callers, and tag changes are coordinated with both consumers, as [AGENTS.md](../../AGENTS.md) requires. Compatibility tests pin the serialized bytes, not only the Rust types.
