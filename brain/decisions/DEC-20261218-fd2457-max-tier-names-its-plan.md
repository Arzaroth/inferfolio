# DEC-20261218-fd2457 Name and weigh Claude Max tiers by the plan now sold

**Kind** Rule

**Status** active

**Who** Anthropic's plan rename is the external constraint. The maintainer landed the mapping in Selvedge 7b3be26 with an AI agent as co-author.

**When** 2026-11-01

**What** `max_plan` maps `default_claude_max_5x` to Max and `default_claude_max_20x`, or any tier containing the word `ultra`, to Ultra. `MaxPlan::weight` takes the weekly weight from the catalog, where Ultra is 10 Pros. Callers must rule out a Team plan first, because a premium Team seat can carry the same 5x tier.

**Why** Claude renamed Max 5x to Max and Max 20x to Ultra. The 20x described the 5-hour session, which Ultra no longer has, and its weekly allowance is 10 times a Pro's, so the tier multiplier cannot be used as the plan's weight in a pooled weekly meter.

**Where** `src/plans.rs#max_plan` `src/plans.rs#MaxPlan.weight` `src/plans.rs#MaxPlan.name`

**Tests** `src/plans.rs` covers the tier to plan mapping and the weekly weights of 5 and 10 Pros (a_max_tier_names_its_plan).

**Evidence** Selvedge commit 7b3be26 on branch feature/claude-ultra: "Claude renamed Max 5x to Max and Max 20x to Ultra. The 20x described the 5-hour session, which Ultra no longer has; its weekly allowance is 10x a Pro's." Carried into Inferfolio by 35a0352.

**Revisit** When Claude changes its plan names, tiers or weekly allowances again.
