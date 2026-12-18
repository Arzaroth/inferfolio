# DEC-20261218-b04d2f Pool plans in units of the largest and round halves to even

**Kind** Rule

**Status** active

**Who** The maintainer moved the arithmetic out of TokenGauge in Selvedge bd31e8c with an AI agent as co-author. Who chose the 0.1 minimum segment width is unknown.

**When** 2026-10-10

**What** `pool` counts every share with a finite positive weight in units of the largest plan: used is `Σ used × weight ÷ largest`, capacity is the same sum at 100%, and the bar fill is `Σ used × weight ÷ Σ weight`. Percentages round half to even. A split bar gives each plan at least `MIN_SEGMENT_WIDTH` (0.1) and shares the rest by weight, or splits evenly from ten plans up. The numbers are the library's, the words around them the caller's.

**Why** TokenGauge's panel and Remuda's page both draw the sum, and each carried its own copy of the arithmetic, Remuda's in TypeScript, so they agreed only by accident. Weighting by the largest plan stops an idle small plan from making busy large ones look free. Rounding half to even matches Rust's `{:.0}`, so a figure reads the same wherever it is drawn. The minimum width keeps small plans from becoming slivers next to one bar that reads as pooled.

**Where** `src/plans.rs#pool` `src/plans.rs#Pooled.label` `src/plans.rs#whole_percent` `src/plans.rs#segment_widths` `src/plans.rs#MIN_SEGMENT_WIDTH`

**Tests** `src/plans.rs` covers units of the largest plan, idle small plans, equal and fractional weights, excluded shares, half to even rounding, per-segment fill, the minimum width and the even split at ten plans.

**Evidence** Selvedge commit bd31e8c: "TokenGauge's panel and remuda's page both draw it, and each carried the arithmetic, remuda's in TypeScript. Moved here from TokenGauge's panel.rs with its tests; weights may now be fractional." Carried into Inferfolio by 35a0352. The module comment gives the worked examples.

**Revisit** If a caller needs a different pooling rule, or a vendor sells plans whose allowances cannot be expressed as one weight.
