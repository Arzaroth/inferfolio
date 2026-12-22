# DEC-20261222-3c2ac0 Compare the prices after each plan's name, not only the page's set of amounts

**Kind** Rule

**Status** active

**Who** The maintainer allowed a canary fix if an agent judged one was needed. Claude found the misses while handling Selvedge issue 18 and chose this method.

**When** 2026-12-22

**What** `pricing.planFigures` records, for each server-rendered page, the amounts that follow each plan's name up to the next plan's name. The name is the page's own label and must be a whole text node. The canary compares these runs beside the page's set of `figures`. The first amount must be within five text nodes of the name, otherwise the name is a mention and is skipped. Every amount within those nodes is compared, even beyond the recorded number, so a discount beside the old price is reported. A plan with no priced name left on a page that was read is reported as changed.

**Why** A set of amounts cannot tell which plan an amount belongs to. The recorded sets include token prices and model allowances, so a plan could move to an amount already on the page while its old amount also remained, and the page read as unchanged. Counting amounts would catch this but would also open an issue for every model a provider adds. Reporting a lost plan name keeps a renamed plan or a new layout from silently ending the check.

**Where** `scripts/catalog-canary.py#plan_figures` `src/catalog.json`

**Tests** `scripts/test_catalog_canary.py` `.repo/test`

**Evidence** On the pages fetched on 2026-12-22 the set comparison missed Claude Pro at $25, Max at $125 and Ultra at $500, ChatGPT Plus at $25 and opencode Go at $15. With plan prices recorded, moving any one recorded price to any other amount on its page was reported. The unmodified pages read the same with a limit of three to eight text nodes.

**Revisit** If a provider stops putting plan names in their own text nodes, or label changes make the issue noise.
