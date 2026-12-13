# Inferfolio

Inferfolio is the Rust library that lets [Remuda](https://github.com/Arzaroth/remuda)
and [TokenGauge](https://github.com/Arzaroth/TokenGauge) agree on AI accounts,
subscriptions and usage. Remuda knows which login a request used. TokenGauge
knows what it cost. They exchange records even when installed at different
versions.

**Status** Local development. The library builds on its own. Both applications
currently use sibling checkouts of `inferfolio` and `selvedge`.

## Use from a sibling checkout

```toml
[dependencies]
inferfolio = { path = "../inferfolio" }
```

```rust
use inferfolio::plans::{pool, Share};

let plans = [
    Share { used: 50.0, weight: 10.0 },
    Share { used: 100.0, weight: 1.0 },
];
assert_eq!(pool(&plans).unwrap().label(), "60% of 110%");
```

## Moving from Selvedge

Replace the crate prefix on these five modules. Existing identifiers, file
paths and wire formats stay the same.

| Module | What it provides |
| --- | --- |
| `accounts` | Claude account and organization IDs, plus API key IDs |
| `brands` | Provider marks, foreground colours and accents |
| `catalog` | Subscription terms, prices and weights by effective date |
| `plans` | Seat classification, weighted totals and split bars |
| `usage` | Attribution ledger, proxy request log, token counts and priced exports |

The new `credentials` module lists login names in an open directory and
computes the digest of the bytes a caller read. Each app still picks the
directory, checks permissions and decides which login is trustworthy.
Inferfolio has no network client or dependency on either app or Selvedge.

## Development

```sh
cargo fmt --check
cargo clippy --locked --all-targets -- -D warnings
cargo test --locked
scripts/coverage.sh --check
```

The [toolchain](rust-toolchain.toml) includes LLVM tools. The coverage check
uses cargo-llvm-cov and requires 98% line coverage. See the [guide](brain/BRAIN.md)
and [roadmap](ROADMAP.md) for the formats and planned work.

## Licence

The initial code and catalog came from Selvedge v0.20.0. Choose the [MIT
License](LICENSE-MIT) or [WTFPL](LICENSE-WTFPL). Provider marks retain their
[original notices](assets/providers/NOTICE).
