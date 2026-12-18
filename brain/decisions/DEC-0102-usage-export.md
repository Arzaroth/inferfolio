# DEC-0102 Reject unsupported usage schemas before reading rows

**Kind** ADR

**Status** active

**Who** Original decision maker unknown. Codex recorded the surviving evidence on 2026-12-18.

**When** unknown

**What** Return ParseError::Newer for a newer schemaVersion before interpreting its rows.

**Why** TokenGauge prices usage and Remuda consumes the result. They upgrade independently, so an older reader cannot assume the new rows have the same meaning.

**Where** `src/usage/export.rs` `openspec/specs/usage-export/spec.md`

**Tests** `src/usage/export.rs`

**Evidence** [Usage export compatibility scenario](../../openspec/specs/usage-export/spec.md)

**Revisit** When a new schema version includes an explicit compatibility negotiation mechanism.

**Alternatives** Best-effort decoding could silently interpret differently priced rows.

**Consequences** An older consumer must handle a newer export explicitly.
