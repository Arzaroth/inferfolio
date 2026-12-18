# DEC-20261218-47185f Record subscription prices and weights as dated terms

**Kind** Rule

**Status** active

**Who** The maintainer landed it in Selvedge 83b36bb. The commit names no co-author and does not say who chose the format.

**When** 2026-11-03

**What** Each plan in the compiled-in `catalog.json` is a list of terms, each in force from its `from` day (UTC) until the next one's, with only the first allowed to be open-ended. A figure about a past week reads the term of that week with `Plan::on`. A weight is the plan's allowance in multiples of the provider's base plan. A missing price or weight means nobody has verified it, never a guess, and a sourced term records when its source was read.

**Why** Prices and allowances change on a date, for example OpenAI doubled every Pro tier on 2026-10-29, so a single current figure would misprice history. Pooled meters need weights in one unit per provider, and an unverified figure must stay visibly absent.

**Where** `src/catalog.json` `src/catalog.rs#Plan.on` `src/catalog.rs#Plan.current` `src/catalog.rs#Term` `src/catalog.rs#weight` `src/catalog.rs#day`

**Tests** `src/catalog.rs` checks that terms are dated in order with only the first open-ended, that sourced terms say when they were read, that a week reads the term in force that day, that a millisecond falls on its UTC day, that a seat with no stated allowance is priced and unweighed, and pins provider-specific weights.

**Evidence** Selvedge commit 83b36bb, "what each subscription costs and weighs, and since when", and 7572d62 which listed prices for every provider. Carried into Inferfolio by 35a0352. The module comment states the rules, and [AGENTS.md](../../AGENTS.md) asks to keep catalog history with dated terms and source attribution.

**Revisit** If a provider bills in a way one monthly price and one weight per term cannot express.
