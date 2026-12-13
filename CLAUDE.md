# Inferfolio

Start at [brain/BRAIN.md](brain/BRAIN.md). Keep the relevant guide and source
links current with each change. Planned work lives in [ROADMAP.md](ROADMAP.md).

- Treat persisted account IDs and field names as contracts across releases.
  Test old input and exact serialized output. Never put real credentials in tests.
- Keep catalog history. Add dated terms and preserve source attribution.
- Keep provider artwork notices with the assets.
- Check both callers when a public type, provider ID or output changes.
- Record changes under Unreleased. Run `cargo fmt --check`,
  `cargo clippy --locked --all-targets -- -D warnings`, `cargo test --locked`
  and `scripts/coverage.sh --check` (98% line coverage).
- The release skill covers tag-based distribution.
