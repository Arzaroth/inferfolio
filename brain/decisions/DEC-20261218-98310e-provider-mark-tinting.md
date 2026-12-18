# DEC-20261218-98310e Draw provider marks in currentColor and keep accents separate

**Kind** Rule

**Status** active

**Who** The maintainer landed it in Selvedge 2ba3afd and extended it in 75c13fd and b81d1a7, each with an AI agent as co-author. The history does not separate the request from the agent's choices.

**When** 2026-10-22

**What** Every mark is a complete SVG in `currentColor` for the caller to tint, with a fixed fill only for a part of the brand never drawn any other way, Kimi's blue dot. A black and white brand has no colour and draws in the caller's foreground. A brand whose mark is black and white but which callers still give an accent, Codex, Cursor and OpenRouter, keeps the colour and sets `foreground_mark`. Brands are ordered by the provider IDs TokenGauge and Remuda use.

**Why** TokenGauge and Remuda must draw each provider the same way. Drawing black and white marks in the caller's foreground is what keeps them visible on a dark panel and a light page alike.

**Where** `src/brands.rs#Brand.mark_color` `src/brands.rs#BRANDS` `src/brands.rs#brand` `assets/providers/*.svg`

**Tests** `src/brands.rs` checks sorted unique IDs, that every mark is an SVG with a viewBox the caller can tint, hex colours, lookup by ID, and the foreground and accent cases for Kimi, Claude and the black and white marks.

**Evidence** Selvedge commits 2ba3afd "each provider's mark and colour, shared by TokenGauge and remuda", 75c13fd "a mark can take the foreground while its brand keeps a colour, as Kimi's does" and b81d1a7 "Codex, Cursor and OpenRouter draw their mark in the foreground". Carried into Inferfolio by 35a0352. The module comment states the rule.

**Revisit** When a provider's brand needs more than one fixed colour, or a caller needs a variant mark.
