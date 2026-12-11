# FX Execution Report — 2026-12-07 to 2026-12-11

Generated: 2026-12-11T04:31:04.511080+00:00
Current execution_version: x1
Rows in window: 24 (4 complete batches)

## Stratum execution_version=x1

Windows: 4 (2026-12-07T08:00:00+09:00 to 2026-12-10T08:00:00+09:00)

### Books

| Book | Decisions | Trades | Skips | Live cov | Hit rate | Capture (bp) | Live mean (bp) | Live sd | Live t | Bar mean (bp) | Bar sd | Bar t | P&L live (JPY) | P&L bar (JPY) | Equity live | Equity bar | Max DD live | Max DD bar | PF live | Cost live | Cost bar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ugh_x1 | 4 | 2 | flat=2 | 100.0% | 100.0% | 56.6 | 3.1 | 52.5 | - | 27.7 | 8.3 | - | 1,824 | 16,616 | 3,001,824 | 3,016,616 | 0.3% | 0.0% | 1.18 | 371 | 373 |
| ugh_beta_unit | 4 | 2 | flat=2 | 100.0% | 100.0% | 56.6 | 3.1 | 52.5 | - | 27.7 | 8.3 | - | 1,824 | 16,616 | 3,001,824 | 3,016,616 | 0.3% | 0.0% | 1.18 | 371 | 373 |
| ugh_consensus | 4 | 3 | no_consensus=1 | 100.0% | 66.7% | 36.0 | 2.2 | 37.2 | 0.10 | 14.9 | 22.8 | 1.13 | 1,983 | 13,424 | 3,001,983 | 3,013,424 | 0.3% | 0.1% | 1.19 | 465 | 466 |
| ugh_divergence | 4 | 0 | agree_with_technical=2;flat=2 | 100.0% | - | 0.0 | - | - | - | - | - | - | 0 | 0 | 3,000,000 | 3,000,000 | 0.0% | 0.0% | - | 0 | 0 |
| bench_gpt_m3 | 4 | 4 | - | 100.0% | 0.0% | -100.2 | -9.3 | 33.3 | -0.56 | -25.7 | 6.2 | -8.33 | -11,216 | -30,679 | 2,988,784 | 2,969,321 | 0.4% | 1.0% | 0.47 | 746 | 744 |
| bench_long | 4 | 4 | - | 100.0% | 75.0% | 59.1 | 8.9 | 33.0 | 0.54 | 14.1 | 24.1 | 1.17 | 10,665 | 16,990 | 3,010,665 | 3,016,990 | 0.3% | 0.2% | 2.04 | 747 | 747 |

### Benchmark deltas (ugh_x1 minus benchmark)

| Benchmark | P&L live delta (JPY) | Capture delta (bp) |
|---|---|---|
| bench_gpt_m3 | 13,040 | 156.7 |
| bench_long | -8,840 | -2.5 |

## Acceptance gate (execution_version=x1, cumulative live cohort)

Cohort: 2026-10-08T08:00:00+09:00 to 2026-12-10T08:00:00+09:00, 31 ugh_x1 trades, 44 windows, 63 calendar days, 2 excluded days

| Criterion | Current | Threshold | Met |
|---|---|---|---|
| 1. ugh_x1 trades and observation span | 31 trades, 63 calendar days | >= 100 trades and >= 182 calendar days | no |
| 2. t-statistic of live daily return | 0.81 | >= 2.00 | no |
| 3. max drawdown (live) | 0.6% | <= 10.0% | yes |
| 4. ugh_x1 live P&L beats both benchmarks | 29,146 | > bench_gpt_m3 -55,496, bench_long 28,037 | yes |

Passed: no
Blocked reasons: none

## Archive inventory (blocking)

- incomplete_batches: 0
- missing_evaluations: 0
- incomplete_decision_batches: 0
- missing_decisions: 0
- missing_live: 0
- duplicate_batches: 0

### Archive defects (report only, never block)

- incomplete_batches: 0
- missing_evaluations: 0
- incomplete_decision_batches: 0
- missing_decisions: 0
- missing_live: 0
- duplicate_batches: 0

## Notes

- Generated from persisted execution_evaluation.csv archives only.
- Live series: entry_status == live rows; bar series: every row incl. backfill.
- Gate cohort: current execution_version, live rows, complete batches, all history.
