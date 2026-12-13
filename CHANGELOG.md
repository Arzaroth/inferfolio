# Changelog

## [Unreleased]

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
