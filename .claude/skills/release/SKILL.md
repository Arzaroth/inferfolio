---
name: release
description: Prepare a tagged Inferfolio library release when requested.
---

Check the guide, notices and Unreleased entries. Review any incompatible
formats with both consumers. On a clean master, promote the changelog section
to the chosen version and update Cargo.toml and Cargo.lock, in a commit whose
body carries `Decision: DEC-20261219-417503`
([the release bump record](../../../brain/decisions/DEC-20261219-417503-release-bump-files.md),
which a file that starts carrying the version joins). Run the full
gate in AGENTS.md and verify the tag matches the package version.
For an authorized release to configured hosts, push the release commit and
annotated vX.Y.Z tag. Verify the Release workflow and tag are available before
switching consumers to that tag. This library uses Git tags for distribution.
