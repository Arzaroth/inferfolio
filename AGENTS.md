# Inferfolio

Start at [brain/BRAIN.md](brain/BRAIN.md) and follow the relevant topic.
Use `mise run why -- <path-or-symbol>` before changing a rule. Record who
decided what, when, where and why in the [register](brain/decisions/README.md).
Distinguish agent defaults from user requirements. Use an ADR for architecture
or costly reversals. Follow the [brain skill](.claude/skills/brain/SKILL.md)
and use `mise run decision new <slug>` for a rule or append `--adr` for an ADR.
Keep existing IDs. List records with `mise run decision index` without editing the index.

## Contracts

- Treat persisted account IDs and field names as contracts across releases.
  Test old input and exact serialized output. Never put real credentials in tests.
- Keep catalog history. Add dated terms and preserve source attribution.
- Keep provider artwork notices with the assets.
- Check both callers when a public type, provider ID or output changes.

## Completion

- Preserve layered commits with bracketed branch subjects and at most 149 files per branch.
- Correct affected brain pages in the same branch. Cite implementation and tests.
  Maintain [contract paths](brain/impact.json). For an unchanged mapped page,
  explain why in a commit body with `Brain-unchanged: path.md | reason`.
- Update [Unreleased](CHANGELOG.md) for user-visible changes.
- Run `mise run check` while editing and `mise run gate` on committed work.
  Keep the 98% line coverage gate green.
  Use `mise run audit` for full history, dependency and documentation checks.
- Use the shared `babysit-pr` skill for branch preparation and hosted OCR.
  Drafts skip review unless a maintainer requests that exact head. Check the
  bot's `OCR / review` verdict. Baseline and CI comparisons give no review approval.
  Stop after the initial review and one delta review. Coordinate the shared slot and batch fixes.
  Only push to origin. Use [release](.claude/skills/release/SKILL.md) for releases.

Exercise Remuda and TokenGauge against this checkout for public contract
changes. Validate the [usage export spec](openspec/specs/usage-export/spec.md)
with the pinned OpenSpec CLI. Coordinate tag changes with both consumers.
