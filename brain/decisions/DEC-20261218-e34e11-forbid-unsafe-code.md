# DEC-20261218-e34e11 Forbid unsafe code in the library

**Kind** Rule

**Status** active

**Who** unknown. The maintainer added the attribute in the initial extraction, 35a0352, with no commit body.

**When** 2026-12-13

**What** The crate root declares `#![forbid(unsafe_code)]`, so no module can use `unsafe` or allow it locally.

**Why** unknown. Neither the commit nor the code states a reason. Selvedge v0.20.0 had no such attribute in the modules that moved, so it was added during extraction.

**Where** `src/lib.rs`

**Tests** No test. The compiler enforces the attribute on every build, including `.repo/lint` and `.github/workflows/ci.yml`.

**Evidence** The attribute first appears in 35a0352. A search of Selvedge history up to v0.20.0 finds no `forbid(unsafe_code)` under its `src` directory.

**Revisit** If a module needs platform calls that the standard library does not wrap safely.
