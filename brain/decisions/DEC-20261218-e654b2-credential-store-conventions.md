# DEC-20261218-e654b2 Use one set of credential file names and digests in both applications

**Kind** ADR

**Status** active

**Who** The maintainer listed it as a foundation milestone and implemented it in 01b345a. No agent co-author is recorded.

**When** 2026-12-13

**What** A login is a `<name>.json` file in its provider directory, listed in sorted order while skipping hidden files and `.meta.json` sidecars. The sidecar `Meta` records `credsDigest`, the full SHA-256 hex of the exact credential bytes written beside it, and the writer accepts a sidecar only when that canonical digest matches or is absent in a legacy file. An API key login is `key-` followed by the first 16 hex digits of the SHA-256 of the trimmed key.

**Why** The roadmap required the same credential names and digest rules in both applications. The sidecar and credential are written by two separate renames, so a digest of the original bytes, whitespace included, is what catches a sidecar that describes other tokens than the ones beside it. An API key has no account ID of its own, so both the store and the live login derive one from the key without writing the key down.

**Where** `src/credentials.rs#names` `src/credentials.rs#digest` `src/credentials.rs#Meta` `src/credentials.rs#Meta.matches` `src/accounts.rs#api_key`

**Tests** `src/credentials.rs` covers the name filter (only_login_names_count), the digest over original bytes (digest_covers_the_original_bytes) and writer and reader agreement (writer_and_reader_agree_on_the_original_file). `src/accounts.rs` pins the key ID and whitespace trimming (a_key_ignores_surrounding_whitespace).

**Evidence** [Roadmap](../../ROADMAP.md) M0 item "Use the same credential names and digest rules in both applications", commit 01b345a, the 0.1.0 [changelog](../../CHANGELOG.md) entry, and the field comment on `Meta`. The [features page](../features/index.md) describes the two digest lengths.

**Revisit** When either application changes its store layout, or a provider supplies a stable account ID for API keys.

**Alternatives** Before this commit each application spelled these rules itself, which is what the milestone replaced. The history records no other option.

**Consequences** Names, digest length and key ID format are persisted contracts. Changing any of them needs old input and exact output tests and a coordinated release of both applications. A digest detects mismatched writes, not malicious replacement.
