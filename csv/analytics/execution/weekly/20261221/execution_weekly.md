# FX Execution Report — 2026-12-14 to 2026-12-18

Generated: 2026-12-21T06:41:33.690073+00:00
Current execution_version: x1
Rows in window: 18 (3 complete batches)

## Stratum execution_version=x1

Windows: 3 (2026-12-15T08:00:00+09:00 to 2026-12-17T08:00:00+09:00)

### Books

| Book | Decisions | Trades | Skips | Live cov | Hit rate | Capture (bp) | Live mean (bp) | Live sd | Live t | Bar mean (bp) | Bar sd | Bar t | P&L live (JPY) | P&L bar (JPY) | Equity live | Equity bar | Max DD live | Max DD bar | PF live | Cost live | Cost bar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ugh_x1 | 3 | 3 | - | 100.0% | 33.3% | -13.5 | 1.9 | 28.5 | 0.12 | -5.1 | 30.9 | -0.29 | 1,730 | -4,641 | 3,001,730 | 2,995,359 | 0.3% | 0.4% | 1.22 | 557 | 556 |
| ugh_beta_unit | 3 | 3 | - | 100.0% | 33.3% | -13.5 | 1.9 | 28.5 | 0.12 | -5.1 | 30.9 | -0.29 | 1,730 | -4,641 | 3,001,730 | 2,995,359 | 0.3% | 0.4% | 1.22 | 557 | 556 |
| ugh_consensus | 3 | 3 | - | 100.0% | 33.3% | -13.5 | 1.9 | 28.5 | 0.12 | -5.1 | 30.9 | -0.29 | 1,730 | -4,641 | 3,001,730 | 2,995,359 | 0.3% | 0.4% | 1.22 | 557 | 556 |
| ugh_divergence | 3 | 0 | agree_with_technical=3 | 100.0% | - | 0.0 | - | - | - | - | - | - | 0 | 0 | 3,000,000 | 3,000,000 | 0.0% | 0.0% | - | 0 | 0 |
| bench_gpt_m3 | 3 | 3 | - | 100.0% | 33.3% | -13.5 | 1.9 | 28.5 | 0.12 | -5.1 | 30.9 | -0.29 | 1,730 | -4,641 | 3,001,730 | 2,995,359 | 0.3% | 0.4% | 1.22 | 557 | 556 |
| bench_long | 3 | 3 | - | 100.0% | 33.3% | -13.5 | 1.9 | 28.5 | 0.12 | -5.1 | 30.9 | -0.29 | 1,730 | -4,641 | 3,001,730 | 2,995,359 | 0.3% | 0.4% | 1.22 | 557 | 556 |

### Benchmark deltas (ugh_x1 minus benchmark)

| Benchmark | P&L live delta (JPY) | Capture delta (bp) |
|---|---|---|
| bench_gpt_m3 | 0 | 0.0 |
| bench_long | 0 | 0.0 |

## Acceptance gate (execution_version=x1, cumulative live cohort)

Cohort: 2026-10-08T08:00:00+09:00 to 2026-12-17T08:00:00+09:00, 35 ugh_x1 trades, 48 windows, 70 calendar days, 2 excluded days

| Criterion | Current | Threshold | Met |
|---|---|---|---|
| 1. ugh_x1 trades and observation span | 35 trades, 70 calendar days | >= 100 trades and >= 182 calendar days | no |
| 2. t-statistic of live daily return | 0.65 | >= 2.00 | no |
| 3. max drawdown (live) | 0.6% | <= 10.0% | yes |
| 4. ugh_x1 live P&L beats both benchmarks | 24,801 | > bench_gpt_m3 -59,719, bench_long 23,694 | yes |

Passed: no
Blocked reasons: missing_evaluations, missing_decisions, missing_live

## Archive inventory (blocking)

- incomplete_batches: 0
- missing_evaluations: 1: {"forecast_batch_id": "fb_USDJPY_20261218T080000_v1_c3ef4d3607d643a5", "execution_version": "x1", "as_of_jst": "2026-12-18T08:00:00+09:00", "window_end_jst": "2026-12-21T08:00:00+09:00"}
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
