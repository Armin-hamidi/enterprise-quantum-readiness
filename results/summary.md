# Computed scenario results

Synthetic model output, not measured enterprise risk.

| Scenario (years) | Critical | High | Medium | Low | Symmetric review |
|---|---:|---:|---:|---:|---:|
| 5 | 5 | 16 | 4 | 0 | 5 |
| 10 | 5 | 5 | 12 | 3 | 5 |
| 15 | 2 | 5 | 14 | 4 | 5 |

## Highest ranked uses (10-year scenario)

| Asset | Service | Score | Readiness |
|---|---|---:|---|
| A12 | TLS termination platform | 100 | pilot |
| A13 | Hardware security module | 88 | blocked |
| A01 | Internet banking edge | 85 | pilot |
| A02 | Mobile banking gateway | 85 | pilot |
| A04 | Partner payment link | 85 | blocked |
| A14 | Customer records archive | 77 | blocked |
| A18 | Secure email | 74 | unknown |
| A23 | EDR cloud connector | 74 | unknown |

## Shared providers

| Asset | Service | Transitive consumers |
|---|---|---:|
| A20 | Offline root CA | 26 |
| A13 | Hardware security module | 24 |
| A11 | Internal issuing CA | 16 |
| A12 | TLS termination platform | 8 |
| A17 | Software signing | 2 |

Ranking does not override dependency order. See raw CSVs for all assets.
