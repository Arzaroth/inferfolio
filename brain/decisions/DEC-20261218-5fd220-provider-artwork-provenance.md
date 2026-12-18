# DEC-20261218-5fd220 Take provider marks from MIT-licensed sources and keep their notice beside them

**Kind** Rule

**Status** active

**Who** The maintainer added the notice in Selvedge 2ba3afd and extended it as marks were added, through f3884b8. Several of those commits name an AI agent co-author.

**When** 2026-10-22

**What** Copy each mark from an MIT-licensed source, CodexBar, lobe-icons, Omarchy or the provider's own MIT-licensed favicon, recolour it to `currentColor`, and record its origin, version and licence text in `assets/providers/NOTICE`. The marks themselves remain their owners' property and are used only to identify the provider.

**Why** Redistributing third-party artwork requires its licence notice to travel with it. Using the mark only to identify the matching provider is what the notice relies on as nominative fair use.

**Where** `assets/providers/NOTICE` `assets/providers/*.svg`

**Tests** No automated test checks provenance or the notice. `src/brands.rs` compiles every mark in with include_str! and checks each is an SVG with a viewBox, so a missing file fails the build, and [AGENTS.md](../../AGENTS.md) asks reviewers to keep notices with the assets.

**Evidence** Selvedge commits 2ba3afd and 81beeb9 created the notice, 1a76e8a added the current Codex and OpenRouter marks, 30c4f18 and f42458f added the Omarchy marks, and f3884b8 carried Omarchy's copyright and MIT notice. Carried into Inferfolio by 35a0352. The [README](../../README.md) points to the notice.

**Revisit** When a mark comes from a source under another licence, or a provider objects to its use.
