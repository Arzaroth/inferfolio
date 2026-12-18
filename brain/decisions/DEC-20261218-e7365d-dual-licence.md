# DEC-20261218-e7365d License the library under MIT or WTFPL

**Kind** Rule

**Status** active

**Who** The maintainer, the sole author of the code, chose the dual licence for Selvedge in its PR #4 with an AI agent as co-author, and kept it when extracting Inferfolio.

**When** 2026-09-16

**What** Offer the code under the MIT License or the WTFPL version 2, at the user's choice, with `LICENSE` naming both and SPDX `MIT OR WTFPL` in `Cargo.toml`. Provider marks keep their own notices.

**Why** The calling applications should not have to reason about two permissive licences, and WTFPL costs nothing to add beside MIT. The code came from Selvedge v0.20.0, which was already licensed this way, matching TokenGauge.

**Where** `LICENSE` `LICENSE-MIT` `LICENSE-WTFPL` `Cargo.toml#license`

**Tests** No automated check. Review keeps the SPDX expression in `Cargo.toml` and the choice in `LICENSE` in step.

**Evidence** Selvedge PR #4 (16cb010), "dual-licensed MIT OR WTFPL, matching TokenGauge": "Both callers should not have to reason about two permissive licences, and WTFPL costs nothing to add beside MIT." Inferfolio copied the three files in 35a0352, and the [README](../../README.md) states the choice and the Selvedge origin.

**Revisit** If a contribution from another author arrives under different terms, or a consumer changes licence.
