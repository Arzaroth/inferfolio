# DEC-20261218-0af793 Attribute usage from Remuda's ledger, never by guessing

**Kind** ADR

**Status** active

**Who** The maintainer landed it in Selvedge e3bcd21 with an AI agent as co-author. The history does not separate the request from the agent's choices.

**When** 2026-11-01

**What** Remuda appends `live` lines to `.attribution.jsonl` on every switch and when it finds the CLI's files changed under it, and `run` lines for sessions started with `remuda run`. `Ledger::login_at` gives a billed request the run session's login, else the login live at that time, else none. Usage before the first line stays unattributed. Pruning keeps each provider's last `live` line still in force and any line this build cannot read.

**Why** A transcript names no login, and only Remuda knows which one a CLI spent, so it writes down what it knows as it happens. Nothing in the file is a guess, so a reader that finds no line leaves usage unattributed rather than charging the wrong login. The live line still in force is what everything after it is read against, so pruning it would misattribute later usage.

**Where** `src/usage/ledger.rs#FILE` `src/usage/ledger.rs#Entry` `src/usage/ledger.rs#Ledger.login_at` `src/usage/ledger.rs#prune`

**Tests** `src/usage/ledger.rs` pins the line format (the_lines_are_spelled_as_the_module_says), live attribution at billing time (a_request_spends_the_login_live_when_it_was_billed), run sessions beating the live login (a_run_session_beats_whatever_was_live) and pruning that keeps the live line in force (pruning_keeps_the_live_line_still_in_force).

**Evidence** Selvedge commit e3bcd21: "Ledger::login_at is the rule a reader applies to a billed request: the run's login, else the live one then, else nobody." Carried into Inferfolio by 35a0352. The [architecture page](../architecture/index.md) describes the resolution order.

**Revisit** If providers start naming the login in transcripts, or Remuda stops being the only switcher.

**Alternatives** None recorded in the history.

**Consequences** The line format is a contract between Remuda as writer and both applications as readers. A new kind of line must be ignorable by older readers, which skip lines they cannot parse.
