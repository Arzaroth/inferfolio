# DEC-20261218-718ee6 Distribute the library as a tagged Git dependency

**Kind** ADR

**Status** active

**Who** The maintainer, who switched both applications from sibling checkouts to the public repository in 1034c6f. No agent co-author is recorded. Who first set `publish = false` and why is unknown.

**When** 2026-12-13

**What** Consumers depend on the public Git repository at a release tag. The crate is never published to crates.io (`publish = false`). A `v*` tag triggers a workflow that refuses a tag that disagrees with the `Cargo.toml` version, runs the tests and publishes a GitHub release with the changelog section as notes.

**Why** A library is consumed by tag, so the tag is the artifact and there is nothing to upload. A tag whose `Cargo.toml` says another version would show every caller the wrong name, and nothing else checks this. Why tags were preferred to sibling checkouts or a branch is unknown: the commit gives no reason.

**Where** `Cargo.toml#publish` `Cargo.toml#repository` `.github/workflows/release.yml`

**Tests** No unit test covers distribution. `.github/workflows/release.yml` enforces the tag and manifest agreement and runs cargo test --locked before publishing.

**Evidence** Commit 1034c6f, "identify the public repository and distribution method", changed the README status from sibling checkouts to "Git dependency. Both applications pin a release tag." and added `repository`. `publish = false` dates from 35a0352 without a stated reason. The release workflow came from 609c200 and its comment gives the reasons above. The [release skill](../../.claude/skills/release/SKILL.md) describes cutting a tag.

**Revisit** If a third consumer outside these two applications needs the crate, or crates.io publishing becomes desirable.

**Alternatives** Sibling checkouts of `inferfolio` and `selvedge` were the arrangement before 1034c6f. Why crates.io was not chosen is unknown.

**Consequences** Tag changes must be coordinated with both consumers, as [AGENTS.md](../../AGENTS.md) requires. Every release needs a matching `Cargo.toml` version and changelog section.
