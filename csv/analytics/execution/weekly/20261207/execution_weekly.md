# FX Execution Report — 2026-11-30 to 2026-12-04

Generated: 2026-12-07T09:17:03.994534+00:00
Current execution_version: x1
Rows in window: 24 (4 complete batches)

## Stratum execution_version=x1

Windows: 4 (2026-11-30T08:00:00+09:00 to 2026-12-03T08:00:00+09:00)

### Books

| Book | Decisions | Trades | Skips | Live cov | Hit rate | Capture (bp) | Live mean (bp) | Live sd | Live t | Bar mean (bp) | Bar sd | Bar t | P&L live (JPY) | P&L bar (JPY) | Equity live | Equity bar | Max DD live | Max DD bar | PF live | Cost live | Cost bar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ugh_x1 | 4 | 3 | shock_filter=1 | 100.0% | 100.0% | 78.3 | 21.5 | 48.3 | 0.77 | 25.5 | 42.5 | 1.04 | 19,352 | 22,932 | 3,019,352 | 3,022,932 | 0.1% | 0.0% | 6.08 | 563 | 564 |
| ugh_beta_unit | 4 | 4 | - | 100.0% | 75.0% | 78.3 | 16.7 | 40.6 | 0.82 | 19.0 | 37.1 | 1.02 | 20,047 | 22,744 | 3,020,047 | 3,022,744 | 0.1% | 0.0% | 6.26 | 751 | 752 |
| ugh_consensus | 4 | 4 | - | 100.0% | 75.0% | 78.3 | 16.7 | 40.6 | 0.82 | 19.0 | 37.1 | 1.02 | 20,047 | 22,744 | 3,020,047 | 3,022,744 | 0.1% | 0.0% | 6.26 | 751 | 752 |
| ugh_divergence | 4 | 0 | agree_with_technical=4 | 100.0% | - | 0.0 | - | - | - | - | - | - | 0 | 0 | 3,000,000 | 3,000,000 | 0.0% | 0.0% | - | 0 | 0 |
| bench_gpt_m3 | 4 | 4 | - | 100.0% | 75.0% | 78.3 | 16.7 | 40.6 | 0.82 | 19.0 | 37.1 | 1.02 | 20,047 | 22,744 | 3,020,047 | 3,022,744 | 0.1% | 0.0% | 6.26 | 751 | 752 |
| bench_long | 4 | 4 | - | 100.0% | 75.0% | 78.3 | 16.7 | 40.6 | 0.82 | 19.0 | 37.1 | 1.02 | 20,047 | 22,744 | 3,020,047 | 3,022,744 | 0.1% | 0.0% | 6.26 | 751 | 752 |

### Benchmark deltas (ugh_x1 minus benchmark)

| Benchmark | P&L live delta (JPY) | Capture delta (bp) |
|---|---|---|
| bench_gpt_m3 | -695 | 0.0 |
| bench_long | -695 | 0.0 |

## Acceptance gate (execution_version=x1, cumulative live cohort)

Cohort: 2026-10-08T08:00:00+09:00 to 2026-12-03T08:00:00+09:00, 28 ugh_x1 trades, 39 windows, 56 calendar days, 2 excluded days

| Criterion | Current | Threshold | Met |
|---|---|---|---|
| 1. ugh_x1 trades and observation span | 28 trades, 56 calendar days | >= 100 trades and >= 182 calendar days | no |
| 2. t-statistic of live daily return | 0.91 | >= 2.00 | no |
| 3. max drawdown (live) | 0.6% | <= 10.0% | yes |
| 4. ugh_x1 live P&L beats both benchmarks | 29,209 | > bench_gpt_m3 -42,588, bench_long 19,208 | yes |

Passed: no
Blocked reasons: missing_evaluations

## Archive inventory (blocking)

- incomplete_batches: 0
- missing_evaluations: 1: {"forecast_batch_id": "fb_USDJPY_20261204T080000_v1_ed171eeaede747e8", "execution_version": "x1", "as_of_jst": "2026-12-04T08:00:00+09:00", "window_end_jst": "2026-12-07T08:00:00+09:00"}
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
