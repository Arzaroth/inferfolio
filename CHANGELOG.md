# Changelog

## [Unreleased]

- Proxy journals can carry alias, application and session attribution while remaining readable by older clients.

## [0.2.2] - 2026-12-24

### Added

- Mistral has a provider mark and an accent colour.

## [0.2.1] - 2026-12-23

### Added

- Inferfolio’s crystal stack logo now appears in the README.

### Fixed

- The catalog canary reports a plan whose price moved to an amount the pricing
  page already showed elsewhere. It used to call that page unchanged.

## [0.2.0] - 2026-12-14

### Added

- A usage export can say when each device it adds up last reported
  (`devices`, each with `reportedAt`), so a reader knows where the record
  may lack a device's usage. `UsageExport` gains the `devices` field.

## [0.1.0] - 2026-12-13

### Added

- Extracted account identities, provider artwork, dated subscription terms,
  plan arithmetic and usage records from Selvedge v0.20.0. The pricing
  canary follows the catalog.
- Shared the API key account ID, login filename filter and sidecar digest
  used by Remuda and TokenGauge.
- Added a read-only credential profile, Cursor user IDs and expiry parsing
  for decoded claims.
- Added readers for TokenGauge snapshots and history, including legacy files.
