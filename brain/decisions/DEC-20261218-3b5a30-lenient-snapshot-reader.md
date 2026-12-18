# DEC-20261218-3b5a30 Read older TokenGauge snapshots and history leniently

**Kind** Rule

**Status** active

**Who** The maintainer set the milestone and implemented it in cdcf326. No agent co-author is recorded.

**When** 2026-12-13

**What** `Snapshot::read` accepts both the current object with `payloads`, `errors` and `meta.updatedAtMs` and the older bare list, and keeps provider payloads as untyped JSON. History keys are provider, optional credential and window. `samples` skips malformed points and caps usage at 100 percent. Callers handle timestamps and file I/O.

**Why** The roadmap required the common snapshot and window history fields to stay compatible with older installations. Older caches were bare lists without a timestamp or errors, and each application may read files written by a different release of TokenGauge, so unknown provider fields are preserved rather than dropped.

**Where** `src/snapshot.rs#Snapshot.read` `src/snapshot.rs#key` `src/snapshot.rs#samples`

**Tests** `src/snapshot.rs` reads an old bare list and a current snapshot (old_and_new_snapshots) and history with malformed and over-100 samples (compatible_history).

**Evidence** [Roadmap](../../ROADMAP.md) M2 and commit cdcf326 with its 0.1.0 [changelog](../../CHANGELOG.md) entry "readers for TokenGauge snapshots and history, including legacy files". The module and `read` comments state the legacy shape. Why samples are capped at 100 rather than rejected is not recorded.

**Revisit** When TokenGauge stops writing or keeping the bare list format.
