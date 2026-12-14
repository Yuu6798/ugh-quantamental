# FX Execution Report — 2026-12-08 to 2026-12-14

Generated: 2026-12-14T15:05:34.951119+00:00
Current execution_version: x1
Rows in window: 18 (3 complete batches)

## Stratum execution_version=x1

Windows: 3 (2026-12-08T08:00:00+09:00 to 2026-12-10T08:00:00+09:00)

### Books

| Book | Decisions | Trades | Skips | Live cov | Hit rate | Capture (bp) | Live mean (bp) | Live sd | Live t | Bar mean (bp) | Bar sd | Bar t | P&L live (JPY) | P&L bar (JPY) | Equity live | Equity bar | Max DD live | Max DD bar | PF live | Cost live | Cost bar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ugh_x1 | 3 | 2 | flat=1 | 100.0% | 100.0% | 56.6 | 3.1 | 52.5 | - | 27.7 | 8.3 | - | 1,824 | 16,616 | 3,001,824 | 3,016,616 | 0.3% | 0.0% | 1.18 | 371 | 373 |
| ugh_beta_unit | 3 | 2 | flat=1 | 100.0% | 100.0% | 56.6 | 3.1 | 52.5 | - | 27.7 | 8.3 | - | 1,824 | 16,616 | 3,001,824 | 3,016,616 | 0.3% | 0.0% | 1.18 | 371 | 373 |
| ugh_consensus | 3 | 2 | no_consensus=1 | 100.0% | 100.0% | 56.6 | 3.1 | 52.5 | - | 27.7 | 8.3 | - | 1,824 | 16,616 | 3,001,824 | 3,016,616 | 0.3% | 0.0% | 1.18 | 371 | 373 |
| ugh_divergence | 3 | 0 | agree_with_technical=2;flat=1 | 100.0% | - | 0.0 | - | - | - | - | - | - | 0 | 0 | 3,000,000 | 3,000,000 | 0.0% | 0.0% | - | 0 | 0 |
| bench_gpt_m3 | 3 | 3 | - | 100.0% | 0.0% | -79.6 | -12.8 | 39.9 | -0.55 | -27.2 | 6.6 | -7.13 | -11,533 | -24,383 | 2,988,467 | 2,975,617 | 0.4% | 0.8% | 0.46 | 559 | 559 |
| bench_long | 3 | 3 | - | 100.0% | 100.0% | 79.6 | 11.5 | 39.9 | 0.50 | 25.9 | 6.6 | 6.81 | 10,345 | 23,387 | 3,010,345 | 3,023,387 | 0.3% | 0.0% | 2.01 | 560 | 561 |

### Benchmark deltas (ugh_x1 minus benchmark)

| Benchmark | P&L live delta (JPY) | Capture delta (bp) |
|---|---|---|
| bench_gpt_m3 | 13,357 | 136.2 |
| bench_long | -8,521 | -23.1 |

## Acceptance gate (execution_version=x1, cumulative live cohort)

Cohort: 2026-10-08T08:00:00+09:00 to 2026-12-10T08:00:00+09:00, 31 ugh_x1 trades, 44 windows, 63 calendar days, 2 excluded days

| Criterion | Current | Threshold | Met |
|---|---|---|---|
| 1. ugh_x1 trades and observation span | 31 trades, 63 calendar days | >= 100 trades and >= 182 calendar days | no |
| 2. t-statistic of live daily return | 0.81 | >= 2.00 | no |
| 3. max drawdown (live) | 0.6% | <= 10.0% | yes |
| 4. ugh_x1 live P&L beats both benchmarks | 29,146 | > bench_gpt_m3 -55,496, bench_long 28,037 | yes |

Passed: no
Blocked reasons: missing_evaluations

## Archive inventory (blocking)

- incomplete_batches: 0
- missing_evaluations: 1: {"forecast_batch_id": "fb_USDJPY_20261211T080000_v1_b06e85a7035f7f31", "execution_version": "x1", "as_of_jst": "2026-12-11T08:00:00+09:00", "window_end_jst": "2026-12-14T08:00:00+09:00"}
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
