# Usage export specification

## Purpose

TokenGauge prices usage once and Remuda consumes the result. Both applications
can upgrade independently. The [wire types and regression tests](../../../src/usage/export.rs)
define the version 1 spelling and exercise these scenarios.

## Requirements

### Requirement: Compatible usage exports

The reader SHALL reject a newer schema version before attempting to interpret
its rows. Compatible additions SHALL preserve old exports.

#### Scenario: An older reader sees a newer schema
- **WHEN** schemaVersion exceeds the supported version
- **THEN** parsing returns ParseError::Newer with that version

#### Scenario: A writer predates device reporting
- **WHEN** the devices field is absent
- **THEN** parsing yields an empty device list without assuming freshness

### Requirement: Missing spend and attribution

Writers SHALL distinguish unavailable costs from zero and unknown logins from
identified accounts.

#### Scenario: A model has no price for the month
- **WHEN** a row has no applicable price
- **THEN** usd is null

#### Scenario: No account matches a request
- **WHEN** the writer cannot attribute a row
- **THEN** login is null
