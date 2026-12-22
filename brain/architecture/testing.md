# Testing

## Branch checks

Run `mise run check` during development. Run `mise run gate` on committed
changes after fetching the target branch. If `origin/HEAD` is missing or points to the wrong target,
set `BASE_REF` to the remote-tracking ref for the PR target branch. For a PR
that targets `master` on `origin`, run
`BASE_REF=origin/master mise run gate`. The gate enforces 98% Rust line coverage
even if the shell sets `INFERFOLIO_COVERAGE_FLOOR`. Run `scripts/coverage.sh --check`
directly to experiment with another threshold. The local gate and CI coverage job both run
[the same test script](../../.repo/test) for the catalog canary's offline tests,
coverage and strict OpenSpec validation of the usage export specification. Run the compatibility tests when changing the wire format.

The gate fails if the branch has no commits beyond the comparison base.
It also fails if the branch exceeds a file limit in
[reviewers.json](../../.repo/reviewers.json). See
[DEC-20261222-12e355](../decisions/DEC-20261222-12e355-reviewer-file-limits.md).
On a fork, fetch the upstream target and set `BASE_REF` to that ref.
For a full scan without a branch diff, use `mise run audit`.

PRs check mapped contracts and compare security findings with the merge base.
`mise run audit` checks the full history for secrets and the current tree for
security issues. It also lists source changes since each mapped page was edited.
Review those candidates against the tests before changing the documentation.

## PR comparison

The read-only evidence job runs on relevant changes, including drafts.
The workload is **Catalog initialization and 500,000 plan and current-term lookups**.
This library has no visual surface.
The driver compares the unique merge base with the PR head. The artifact keeps
the original base and head IDs and records the merge base as `measured_base`.
Each timed sample has 60 seconds before the driver stops its process group.
This Rust workload runs without Node.

Both revisions run with the same driver. After warm-up, eleven alternating
runs per revision give median and p95 elapsed time and peak resident memory.
Use the CI summary and the bot's `ci-comparison` artifact for investigation.
These measurements neither approve changes nor trigger OCR.

## Sources

- [Workflow](../../.github/workflows/evidence.yml), [paired measurements](../../.repo/evidence.py) and [workload](../../.repo/scenario.py)

[Gate](../../mise-tasks/gate), [project tests](../../.repo/test),
[coverage](../../scripts/coverage.sh), [canary tests](../../scripts/test_catalog_canary.py), [security workflow](../../.github/workflows/baseline.yml),
[documentation checks](../../.repo/brain.py)

[Native jobs](../../.github/workflows/ci.yml)
