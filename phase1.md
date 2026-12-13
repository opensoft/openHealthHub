# Phase 1 qualification record

Local Windows run on 2026-12-13 with synthetic records, Python 3.14.0, Rust 1.93.0 and OpenSpec 1.2.0. These results qualify a reference harness. No live traffic was routed through the checker.

## Inputs

| Project | Assembly | Application | Specification |
| --- | --- | --- | --- |
| openChart | [25b8bf0](https://github.com/opensoft/openChart/commit/25b8bf0bd4185c34fce1134cec398df9fec76ad5) | [0af3754](https://github.com/opensoft/openChart-code/commit/0af37544cf4693e14d4d125ede91d295331ae0b1) | [2470818](https://github.com/opensoft/openChart-spec/commit/247081808cea58ba73f2051447c33f8705b9d0e2) |
| openPractice | [5532cfc](https://github.com/opensoft/openPractice/commit/5532cfc629667b687b9283f42ec11f482b4a1ec7) | [289feef](https://github.com/opensoft/openPractice-code/commit/289feef43b8cd2b1bad3820eb3e674711e6081a0) | [4521f33](https://github.com/opensoft/openPractice-spec/commit/4521f33c48172670c310558501281127a07097c9) |

Use the assembly pins even when the application default branches have moved. Both application packages matched the canonical clinical-facts 2.0 and patient-link 1.0 schemas byte for byte.

## Results

| Check | Result |
| --- | --- |
| Strict OpenSpec proposal validation | Passed |
| Rust profile tests | 4 passed |
| Unmodified openPractice and openChart interoperability suite | 45 passed |
| Synthetic profile and comparison tests | 8 passed |

The baseline and comparison pairs each produced three native receipts and zero pending deliveries after replay. The synthetic initial diagnosis was E11.9. The correction to Z23 held the old review and required a fresh read. Submitted evidence required human correction or void review. Withdrawal held the second revision and prevented a stale read. The test also checked rejected bindings and extra content, independent link revocation schema, unknown authority and nonterminal outcomes.

## What remains

The projection observes native messages and acknowledgements in disposable test pairs. It does not carry live traffic. The next milestone is a separately approved Rust service with persistence, authenticated delivery and administration, then proof through a running hub. OpenEMR admission, real patient data, claim processing, new site permissions, performance claims and routing changes are outside this evidence.
