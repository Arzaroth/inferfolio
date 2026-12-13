---
name: feature-treatment
description: Review and verify an Inferfolio feature branch before integration.
---

Review the diff against master for stable account IDs, old record compatibility,
credential exposure, retained pricing history and provider licences. Add
regression tests for changed behaviour. Update the guide and changelog.
Run the checks in CLAUDE.md, including the 98% coverage gate. Exercise the
Remuda and TokenGauge consumers against this checkout before integration.
