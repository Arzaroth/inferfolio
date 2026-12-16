# Testing

## Branch checks

Run `mise run check` during development. Run `mise run gate` on committed
changes after fetching the target branch. Set `BASE_REF` for a non-default
target. Coverage must reach 98% of Rust lines. The gate also validates the usage export specification. Run the compatibility tests when changing the wire format.

PRs check mapped contracts and compare security findings with the merge base.
`mise run audit` checks the full history for secrets and the current tree for
security issues. It also lists source changes since each mapped page was edited.
Review those candidates against the tests before changing the documentation.

## Sources

[Gate](../../mise-tasks/gate), [project tests](../../.repo/test),
[coverage](../../scripts/coverage.sh), [security workflow](../../.github/workflows/baseline.yml),
[documentation checks](../../.repo/brain.py)

[Native jobs](../../.github/workflows/ci.yml)
