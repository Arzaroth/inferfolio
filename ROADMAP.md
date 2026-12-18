# Roadmap

The shared formats come first. See the [glossary](brain/glossary.md) and
[boundary decision](brain/decisions/DEC-20261218-c2a250-shared-provider-library.md) for the boundary between the apps.

## M0 - Foundation

- [x] Move the five provider modules, tests, notices and catalog canary.
- [x] Use the same credential names and digest rules in both applications.
- [x] Build both applications against sibling checkouts.

## M1 - Credential readers

- [x] Compare offline identity and expiry rules using synthetic provider files.
- [x] Share parsing where the same inputs must give the same answer.
      Keep permission checks, fallback order and refresh decisions explicit.

## M2 - Snapshot compatibility

- [x] Define the common fields of the usage snapshot and window history with
      compatibility tests for older installations.

## Not planned

- [ ] Running a proxy, rotating credentials, fetching quotas or pricing transcripts.
