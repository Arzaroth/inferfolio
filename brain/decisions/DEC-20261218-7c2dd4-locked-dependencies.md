# DEC-20261218-7c2dd4 Track the lockfile and leave build output untracked

**Kind** Rule

**Status** active

**Who** The maintainer committed both files in the initial extraction, 35a0352. Who chose to commit the lockfile for a library, and why, is unknown.

**When** 2026-12-13

**What** Commit `Cargo.lock` and run every CI and release cargo command with `--locked`. Ignore Cargo's `/target` build directory.

**Why** unknown. The commit gives no reason. What survives is the effect: with `--locked`, a dependency changes only through a reviewed lockfile edit, and the build directory is regenerated output.

**Where** `Cargo.lock` `.gitignore`

**Tests** No unit test. `.github/workflows/ci.yml` runs clippy and tests with --locked, `.github/workflows/release.yml` runs tests with it, and `.repo/lint` runs clippy with it locally. Each fails when the lockfile is missing or stale.

**Evidence** Both files date from 35a0352 without a commit body. The [README](../../README.md) development commands and the [release skill](../../.claude/skills/release/SKILL.md), which updates `Cargo.lock` with each version, rely on the committed lockfile.

**Revisit** If a consumer needs to resolve dependencies differently, or Cargo changes how libraries use lockfiles.
