# DEC-20261218-d731c3 Log each proxy request and join it on the IDs the client received

**Kind** ADR

**Status** active

**Who** The maintainer landed it in Selvedge e73d3e6 with an AI agent as co-author. Who chose the 8 MiB rotation size is unknown.

**When** 2026-11-01

**What** Remuda's proxy appends one line per answered request to `.proxy-requests.jsonl` with the login, key ID, outcome, timing, tokens and the message and request IDs the client received. Readers join a request to a transcript on `Request::dedup_parts`. At `ROTATE_AT`, 8 MiB, the file moves to `.proxy-requests.1.jsonl`, and `read` reads both under a shared lock so a rotation cannot land between the two reads.

**Why** The proxy is the one place a request is seen whole. When the client is Claude Code its transcript has the tokens too, and the IDs the client received are what it wrote down, so they are the only safe join key. The reason for 8 MiB is unknown.

**Where** `src/usage/requests.rs#FILE` `src/usage/requests.rs#ROTATED` `src/usage/requests.rs#ROTATE_AT` `src/usage/requests.rs#Request` `src/usage/requests.rs#Request.dedup_parts` `src/usage/requests.rs#append` `src/usage/requests.rs#read`

**Tests** `src/usage/requests.rs` pins the line format (a_line_is_spelled_as_the_module_says), the join key (the_dedup_parts_are_the_ids_the_client_got) and rotation with both halves read (a_full_file_rotates_and_both_halves_are_read).

**Evidence** Selvedge commit e73d3e6: "One line per request remuda's proxy answers: login, key id, outcome, timing, tokens, and the ids the client got, which is what a reader joins it to a transcript on." Carried into Inferfolio by 35a0352. The module comment states the reason. No commit explains the rotation size.

**Revisit** If clients stop recording the IDs they receive, or the log needs more than one rotated copy.

**Alternatives** None recorded in the history.

**Consequences** The file names, rotation and field names are a contract with both applications. Only one rotated copy is kept, so older requests drop out once the active file rotates twice.
