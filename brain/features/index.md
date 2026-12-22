# Accounts and plans

A Claude account can belong to several organizations. Keep each organization
in the login ID and accept the bare account for legacy records. API key IDs
use the first 16 hex digits of the trimmed key's SHA-256 with a `key-` prefix.
Sidecars instead use all 64 digits of the digest of the original file bytes.

The read-only `verified_profile` reader accepts legacy files without a digest
and compares hex case-insensitively. A mismatch returns no profile. Readers
get the ID, label and seat tiers. They must check permissions before reading.
The writer checks canonical lowercase hex with `Meta::matches`.

Use `catalog::plan` and `Plan::on` for historical terms. The catalog canary
compares dollar figures on server-rendered pricing pages with recorded values:
every amount on the page (`figures`), and the amounts that follow each plan's
name as the page spells it (`planFigures`), so a price moving to an amount
already shown elsewhere is reported. A plan name that no longer has a price
after it is reported as changed.
A change needs review before editing the catalog.

For comparable plans, `plans::pool` expresses usage in units of the largest
plan and rounds ties to even. For example, an exhausted Pro alongside an
exhausted Ultra reads 110% of 110%. Clients choose how to render the result.
A brand can specify an accent while keeping its mark in the foreground colour.

## Sources

- [Identities](../../src/accounts.rs) and [credential files](../../src/credentials.rs)
- [Plans](../../src/plans.rs) and [catalog](../../src/catalog.rs)
- [Catalog data](../../src/catalog.json) and [canary](../../scripts/catalog-canary.py) with its [tests](../../scripts/test_catalog_canary.py)
- [Marks](../../src/brands.rs) and [licences](../../assets/providers/NOTICE)
