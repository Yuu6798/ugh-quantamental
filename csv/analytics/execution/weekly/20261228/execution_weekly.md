# FX Execution Report — 2026-12-21 to 2026-12-25

Generated: 2026-12-28T07:37:41.291483+00:00
Current execution_version: x1
Rows in window: 24 (4 complete batches)

## Stratum execution_version=x1

Windows: 4 (2026-12-21T08:00:00+09:00 to 2026-12-24T08:00:00+09:00)

### Books

| Book | Decisions | Trades | Skips | Live cov | Hit rate | Capture (bp) | Live mean (bp) | Live sd | Live t | Bar mean (bp) | Bar sd | Bar t | P&L live (JPY) | P&L bar (JPY) | Equity live | Equity bar | Max DD live | Max DD bar | PF live | Cost live | Cost bar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ugh_x1 | 4 | 4 | - | 100.0% | 75.0% | 30.9 | 0.5 | 0.9 | 1.14 | 7.1 | 7.2 | 1.98 | 631 | 8,544 | 3,000,631 | 3,008,544 | 0.0% | 0.0% | 5.26 | 742 | 743 |
| ugh_beta_unit | 4 | 4 | - | 100.0% | 75.0% | 30.9 | 0.5 | 0.9 | 1.14 | 7.1 | 7.2 | 1.98 | 631 | 8,544 | 3,000,631 | 3,008,544 | 0.0% | 0.0% | 5.26 | 742 | 743 |
| ugh_consensus | 4 | 4 | - | 100.0% | 75.0% | 30.9 | 0.5 | 0.9 | 1.14 | 7.1 | 7.2 | 1.98 | 631 | 8,544 | 3,000,631 | 3,008,544 | 0.0% | 0.0% | 5.26 | 742 | 743 |
| ugh_divergence | 4 | 0 | agree_with_technical=4 | 100.0% | - | 0.0 | - | - | - | - | - | - | 0 | 0 | 3,000,000 | 3,000,000 | 0.0% | 0.0% | - | 0 | 0 |
| bench_gpt_m3 | 4 | 4 | - | 100.0% | 50.0% | -9.9 | -1.7 | 1.0 | -3.35 | -3.1 | 11.1 | -0.56 | -2,040 | -3,721 | 2,997,960 | 2,996,279 | 0.1% | 0.2% | 0.00 | 742 | 742 |
| bench_long | 4 | 4 | - | 100.0% | 75.0% | 30.9 | 0.5 | 0.9 | 1.14 | 7.1 | 7.2 | 1.98 | 631 | 8,544 | 3,000,631 | 3,008,544 | 0.0% | 0.0% | 5.26 | 742 | 743 |

### Benchmark deltas (ugh_x1 minus benchmark)

| Benchmark | P&L live delta (JPY) | Capture delta (bp) |
|---|---|---|
| bench_gpt_m3 | 2,671 | 40.8 |
| bench_long | 0 | 0.0 |

## Acceptance gate (execution_version=x1, cumulative live cohort)

Cohort: 2026-10-08T08:00:00+09:00 to 2026-12-24T08:00:00+09:00, 39 ugh_x1 trades, 53 windows, 77 calendar days, 2 excluded days

| Criterion | Current | Threshold | Met |
|---|---|---|---|
| 1. ugh_x1 trades and observation span | 39 trades, 77 calendar days | >= 100 trades and >= 182 calendar days | no |
| 2. t-statistic of live daily return | 0.66 | >= 2.00 | no |
| 3. max drawdown (live) | 0.6% | <= 10.0% | yes |
| 4. ugh_x1 live P&L beats both benchmarks | 25,437 | > bench_gpt_m3 -56,077, bench_long 30,136 | no |

Passed: no
Blocked reasons: missing_evaluations, missing_decisions, missing_live

## Archive inventory (blocking)

- incomplete_batches: 0
- missing_evaluations: 1: {"forecast_batch_id": "fb_USDJPY_20261225T080000_v1_151c0561a190e3bc", "execution_version": "x1", "as_of_jst": "2026-12-25T08:00:00+09:00", "window_end_jst": "2026-12-28T08:00:00+09:00"}
- incomplete_decision_batches: 0
- missing_decisions: 1: {"as_of_jst": "2026-12-14T08:00:00+09:00", "forecast_batch_id": "fb_USDJPY_20261214T080000_v1_7de6553110bc0d9d"}
- missing_live: 1: 2026-12-14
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
