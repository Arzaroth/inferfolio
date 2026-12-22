# DEC-20261218-f4b478 Watch pricing pages daily and open an issue instead of editing the catalog

**Kind** Rule

**Status** active

**Who** The maintainer landed the canary in Selvedge cb8ba2e and carried it into Inferfolio in 609c200. Neither commit names a co-author or the person who chose the schedule.

**When** 2026-11-03

**What** A scheduled workflow compares the dollar figures on each server-rendered pricing page with the figures `catalog.json` last recorded under `pricing`. DEC-20261222-3c2ac0 also compares each plan's own prices. A moved figure opens or updates one issue for a person to review. A page that renders prices with a script is listed as unchecked, and a page that refuses the fetch is reported as unread, never as changed.

**Why** Prices change without notice, and a catalog edit needs a reviewer to read the page and decide whether a price or allowance really changed. Reporting unread pages separately keeps a blocked fetch from looking like a price change.

**Where** `scripts/catalog-canary.py` `.github/workflows/catalog-canary.yml` `src/catalog.rs#Pricing`

**Tests** `scripts/test_catalog_canary.py` covers the script offline. `.github/workflows/catalog-canary.yml` runs it daily and on demand, and only its report reaches the issue.

**Evidence** Selvedge commit cb8ba2e, "a daily canary opens an issue when a pricing page's figures move", and Inferfolio commit 609c200, "carry over the catalog canary". The script docstring and the [features page](../features/index.md) state that a change needs review before editing the catalog.

**Revisit** If a provider moves its prices behind client-side rendering for every plan, or the issue becomes noise.
