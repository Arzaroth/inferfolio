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
The spend export carries a schema version. An older reader rejects a newer
schema. Add compatible fields with defaults. Its `devices` say when each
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
