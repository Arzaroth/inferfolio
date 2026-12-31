# DEC-20261231-89f4b4 Proxy attribution

**Kind** ADR

**Status** active

**Who** The maintainer requested alias and application attribution with cross-client deduplication. The agent chose the optional envelope and session digest.

**When** 2026-12-31

**What** Keep the flat request and add optional attribution containing the selected scoped alias, application label and a domain-separated digest of the client session.

**Why** The resolved model alone cannot identify a route or relate a Codex rollout to a proxied response.

**Where** `src/usage/requests.rs#Entry` `src/usage/requests.rs#session_digest`

**Tests** `src/usage/requests.rs#mixed_journals_preserve_the_old_request_shape`

**Evidence** Remuda and TokenGauge share the journal. Both consumers construct Request directly.

**Revisit** Revisit when clients expose stable response identifiers in usage events.

**Alternatives** Changing Request itself breaks existing struct literals. A second file risks losing the link during rotation.

**Consequences** Old readers ignore the extension. The digest permits correlation without recording a raw session header.
