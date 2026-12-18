# DEC-20261218-5a70ff Read a Claude Team seat from its rate-limit tiers first

**Kind** Rule

**Status** active

**Who** The maintainer landed it in Selvedge 221028d with an AI agent as co-author. The history does not separate the report from the agent's choices.

**When** 2026-10-12

**What** `team_seat` returns Premium when any rate-limit tier the login carries names a multiplier or says `premium`, whatever the `seat_tier` is called. Without such a tier, `team_premium` and `team_standard` decide, and anything else is `None`. Seat weights come from the catalog in Pros.

**Why** A rate-limit tier is the seat's own allowance. A premium seat has been reported as `team_tier_1` beside a user tier of `default_claude_max_5x`, and a token issued to a premium seat can still carry the organization's `default_raven`, so every tier the login carries must be checked before trusting the seat name.

**Where** `src/plans.rs#team_seat` `src/plans.rs#Seat.weight` `src/plans.rs#tier_multiplier`

**Tests** `src/plans.rs` covers a premium tier overriding the seat name (a_premium_seat_reads_from_its_tier_whatever_the_seat_is_called), the seat tier deciding without one (without_a_tier_the_seat_tier_decides, which also pins the weights of 1.25 and 6.25 Pros) and multiplier parsing (a_tier_names_its_multiplier_or_none).

**Evidence** Selvedge commit 221028d on branch fix/team-premium-seat, "the seat a Claude Team login holds, read off its tiers", carried into Inferfolio by 35a0352. The function comment records the observed premium seat.

**Revisit** If Claude publishes seat tiers that name the seat consistently.
