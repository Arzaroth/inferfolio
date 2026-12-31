# Records exchanged by the applications

| Record | Writer | Reader |
| --- | --- | --- |
| Snapshot and window history | TokenGauge | Both apps |
| Credential and matching `.meta.json` | Remuda | Both apps |
| `.attribution.jsonl` | Remuda | TokenGauge and Remuda |
| `.proxy-requests.jsonl` and its rotated copy | Remuda | Both apps |
| `tokengauge --usage-json` on stdout | TokenGauge | Remuda |

The ledger resolves a session first, then the active login at the time of
the request. Earlier usage stays unattributed. Proxy request IDs match what
the client received, so TokenGauge can recognise a request in a transcript.
The optional `attribution` in [journal entries](../../src/usage/requests.rs)
keeps the selected alias and application separate from the served model.
Only a digest of a client session is recorded. The mixed journal test in
the same module exercises old and new readers across both line shapes.
The [usage export specification](../../openspec/specs/usage-export/spec.md)
records compatibility and missing values. Its `devices` say when each
device the record adds up last reported: usage since then is missing, and
how long a silent device still counts is the reader's call.

Token counts use fresh input and separate cache reads and writes. Unknown
prices stay absent. A zero is a known amount.

## Sources

- [Snapshot and window history](../../src/snapshot.rs)
- [Ledger](../../src/usage/ledger.rs)
- [Request log](../../src/usage/requests.rs)
- [Export](../../src/usage/export.rs)
- [Token counts](../../src/usage/mod.rs)
