---
name: release
description: Prepare a tagged Inferfolio library release when requested.
---

Check the guide, notices and Unreleased entries. Review any incompatible
formats with both consumers. Use a clean Worktrunk release branch based on the latest `origin/master`. Promote the changelog section
to the chosen version and update Cargo.toml and Cargo.lock, in a commit whose
body carries `Decision: DEC-20261219-417503`
([the release bump record](../../../brain/decisions/DEC-20261219-417503-release-bump-files.md),
which a file that starts carrying the version joins). Run the full
gate in AGENTS.md and verify the tag matches the package version.
Use babysit-pr to push the release branch to origin and open a ready PR
on the GitHub mirror. Wait for CI, hosted OCR and required approvals.
Integrate under AGENTS.md and verify the resulting master on both hosts.
Check the integrated version and changelog before tagging that exact SHA.
Push only the matching annotated vX.Y.Z tag to origin. Verify the Release workflow and tag are available before
switching consumers to that tag. This library uses Git tags for distribution.
