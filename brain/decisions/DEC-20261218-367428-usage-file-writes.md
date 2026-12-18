# DEC-20261218-367428 Write usage files privately under a lock and skip unreadable lines

**Kind** Rule

**Status** active

**Who** The maintainer landed it in Selvedge e3bcd21 with an AI agent as co-author. The history does not separate the request from the agent's choices.

**When** 2026-11-01

**What** Every writer of a usage file holds `<store>/<name>.lock` exclusively, appends one JSON line, and creates files with mode 0600 on Unix. Pruning rewrites through a temporary file and a rename. Readers treat a missing file as no lines and skip a line that does not parse instead of failing the whole file.

**Why** The lock keeps an append from landing in a file being replaced. A line may fail to parse because a newer writer added a kind or a full disk cut it short, and neither should cost the rest of the file. The reason for 0600 specifically is unknown.

**Where** `src/usage/mod.rs#lock` `src/usage/mod.rs#private` `src/usage/mod.rs#append_line` `src/usage/mod.rs#read_lines` `src/usage/mod.rs#replace_lines`

**Tests** `src/usage/ledger.rs` checks read back, a bad line costing only itself and the 0600 mode (appended_lines_read_back_and_a_bad_line_costs_only_itself), a missing file (no_file_is_no_ledger) and pruning that keeps a newer writer's line (pruning_keeps_a_line_a_newer_writer_added). `src/usage/requests.rs` checks a store with no log (a_store_nothing_was_ever_logged_to_has_no_requests).

**Evidence** Selvedge commit e3bcd21, "the attribution ledger", introduced the lock, private mode and tolerant reader. Carried into Inferfolio by 35a0352. The comments on `lock` and `read_lines` give the reasons above. No commit or comment explains the 0600 mode.

**Revisit** If a usage file must be shared with another local user, or Windows needs equivalent protection.
