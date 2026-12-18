# DEC-20261218-e3fc94 Share token counts in TokenGauge's wire shape and name logins by digest

**Kind** ADR

**Status** active

**Who** The maintainer landed it in Selvedge 08fd61e with an AI agent as co-author. The history does not separate the request from the agent's choices.

**When** 2026-11-01

**What** `TokenCounts` holds fresh input, output, 5-minute and 1-hour cache writes and cache reads under the wire names `i`, `o`, `cw5`, `cw1h` and `cr`, omitting zeros. Every reader normalises onto Anthropic's shape, where cached tokens sit beside input rather than inside it. Anywhere an account ID must not be written down, a login is named by `account_digest`, the first 16 hex digits of the ID's SHA-256.

**Why** Remuda's records and TokenGauge's buckets must share one shape. The field names are TokenGauge's sync wire format, which repeats them once per bucket on every upload, hence the short names. TokenGauge's synced store carries the digest, and Remuda maps it back through the `accountId` in its sidecars, so the raw account ID stays on the machine.

**Where** `src/usage/mod.rs#TokenCounts` `src/usage/mod.rs#account_digest`

**Tests** `src/usage/mod.rs` pins the wire names and zero omission (token_counts_keep_their_wire_names_and_drop_zeros) and the digest length and value (a_digest_is_sixteen_hex_digits_of_the_sha256).

**Evidence** Selvedge commit 08fd61e: "TokenGauge's token counts, wire names and all, and the digest it names a login by, so remuda's records and TokenGauge's buckets share one shape." Carried into Inferfolio by 35a0352. The type and function comments state the normalisation and the digest's purpose.

**Revisit** If TokenGauge changes its sync format, or a provider bills a token category these fields cannot hold.

**Alternatives** Before 08fd61e the counts lived only in TokenGauge, in the same shape. Keeping a copy per application is what the shared type replaced. The history records no other option.

**Consequences** Renaming a field silently drops it for older readers, so the names are frozen. A new token category needs a new field that older readers ignore.
