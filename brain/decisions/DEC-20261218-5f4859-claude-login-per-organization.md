# DEC-20261218-5f4859 Identify a Claude login by account and organization

**Kind** ADR

**Status** active

**Who** The maintainer landed it in Selvedge be318da with an AI agent as co-author. The history does not separate the request from the agent's choices.

**When** 2026-12-09

**What** A Claude login ID is `<accountUuid>__<organizationUuid>`. An `oauthAccount` naming no organization, or a blank one, keeps the bare account ID, and `claude_account` recovers the account from either form.

**Why** One account can be both a personal plan and a seat on a Team. Those are separate logins that share the `accountUuid` and differ only in `organizationUuid`, so the account alone would merge them. Remuda files logins under this ID and TokenGauge finds the live one among them, so both must derive the same string from the same fields.

**Where** `src/accounts.rs#claude` `src/accounts.rs#claude_account`

**Tests** `src/accounts.rs` covers two organizations giving two logins (one_account_in_two_organizations_is_two_logins), missing or blank organizations keeping the bare ID (no_organization_keeps_the_account_id) and the round trip (the_account_comes_back_out).

**Evidence** Selvedge commit be318da, "a Claude login is one account in one organization", carried into Inferfolio by 35a0352 on 2026-12-13. The module and function comments state the reason. The [features page](../features/index.md) says legacy bare records stay accepted.

**Revisit** If Claude exposes a stable per-membership ID, or a login can span organizations.

**Alternatives** Keying by `accountUuid` alone, the earlier form that legacy records still carry, cannot tell a personal plan from a Team seat on the same account.

**Consequences** Persisted IDs are a contract across releases: changing the separator or the fallback strands every stored login. Readers must keep accepting bare account IDs from older records.
