# Decisions

Inferfolio takes its name from inference and portfolio. Both applications
describe the same collection of AI subscriptions. A separate library lets them
use the same definitions without either application depending on the other.

Selvedge keeps process and distribution infrastructure usable by unrelated
projects. Inferfolio owns provider data and portable record formats.
Remuda handles credential changes and switching. TokenGauge calculates spend.
Each app can read data from a different release of the other app, so tests
need to cover the bytes on disk as well as the Rust types.
