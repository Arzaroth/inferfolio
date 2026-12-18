# DEC-20261218-7f2a31 Share credential parsing but leave policy to each application

**Kind** ADR

**Status** active

**Who** The maintainer set the milestone and implemented it in cdcf326. No agent co-author is recorded.

**When** 2026-12-13

**What** Share only parsing whose answer must match in both applications: `verified_profile` returns the account ID, label and seat tiers of a sidecar whose digest matches the supplied bytes, `expiry_seconds` reads `exp` from already decoded claims, and `cursor_user` takes the second component of a Cursor token subject. The reader accepts legacy sidecars without a digest and compares hex case-insensitively. Callers choose the directory and enforce permissions, fallback order and refresh decisions themselves.

**Why** The roadmap asked to share parsing where the same inputs must give the same answer while keeping permission checks, fallback order and refresh decisions explicit in each application. The profile leaves out `email`, which stays on the machine and out of every file TokenGauge writes, and reads `oauthAccount` only for its tiers because restoring it is Remuda's job.

**Where** `src/credentials.rs#verified_profile` `src/credentials.rs#Profile` `src/credentials.rs#expiry_seconds` `src/accounts.rs#cursor_user`

**Tests** `src/credentials.rs` covers a matching, mismatched and legacy sidecar (writer_and_reader_agree_on_the_original_file) and integer expiry claims (jwt_expiry_is_an_integer). `src/accounts.rs` covers Cursor subjects (cursor_subjects).

**Evidence** [Roadmap](../../ROADMAP.md) M1, commit cdcf326 and its 0.1.0 [changelog](../../CHANGELOG.md) entry "a read-only credential profile, Cursor user IDs and expiry parsing for decoded claims". The doc comments on `verified_profile` and `expiry_seconds` state that neither authenticates anything.

**Revisit** If both applications converge on the same permission or refresh policy, or a provider changes its token subject format.

**Alternatives** Sharing permission checks, fallback order and refresh was left out on purpose by the same roadmap item. The history records no other option.

**Consequences** A caller that skips its permission check before reading gets no protection from this module. `expiry_seconds` must only receive claims the caller has already decoded and trusts as much as it needs to.
