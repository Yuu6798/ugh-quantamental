# FX Execution Report — 2026-12-28 to 2027-01-01

Generated: 2027-01-01T18:56:19.907321+00:00
Current execution_version: x1
Rows in window: 24 (4 complete batches)

## Stratum execution_version=x1

Windows: 4 (2026-12-28T08:00:00+09:00 to 2026-12-31T08:00:00+09:00)

### Books

| Book | Decisions | Trades | Skips | Live cov | Hit rate | Capture (bp) | Live mean (bp) | Live sd | Live t | Bar mean (bp) | Bar sd | Bar t | P&L live (JPY) | P&L bar (JPY) | Equity live | Equity bar | Max DD live | Max DD bar | PF live | Cost live | Cost bar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ugh_x1 | 4 | 2 | flat=1;shock_filter=1 | 100.0% | 50.0% | 32.8 | 3.7 | 11.7 | - | 15.8 | 51.9 | - | 2,213 | 9,452 | 3,002,213 | 3,009,452 | 0.0% | 0.2% | 2.62 | 369 | 371 |
| ugh_beta_unit | 4 | 3 | flat=1 | 100.0% | 66.7% | 35.3 | 2.9 | 8.4 | 0.60 | 11.2 | 37.6 | 0.51 | 2,619 | 10,007 | 3,002,619 | 3,010,007 | 0.0% | 0.2% | 2.91 | 554 | 556 |
| ugh_consensus | 4 | 3 | no_consensus=1 | 100.0% | 66.7% | 35.3 | 2.9 | 8.4 | 0.60 | 11.2 | 37.6 | 0.51 | 2,619 | 10,007 | 3,002,619 | 3,010,007 | 0.0% | 0.2% | 2.91 | 554 | 556 |
| ugh_divergence | 4 | 0 | agree_with_technical=3;flat=1 | 100.0% | - | 0.0 | - | - | - | - | - | - | 0 | 0 | 3,000,000 | 3,000,000 | 0.0% | 0.0% | - | 0 | 0 |
| bench_gpt_m3 | 4 | 4 | - | 100.0% | 75.0% | 67.3 | 7.9 | 12.1 | 1.31 | 16.2 | 32.3 | 1.00 | 9,489 | 19,457 | 3,009,489 | 3,019,457 | 0.0% | 0.2% | 7.94 | 739 | 741 |
| bench_long | 4 | 4 | - | 100.0% | 75.0% | 67.3 | 7.9 | 12.1 | 1.31 | 16.2 | 32.3 | 1.00 | 9,489 | 19,457 | 3,009,489 | 3,019,457 | 0.0% | 0.2% | 7.94 | 739 | 741 |

### Benchmark deltas (ugh_x1 minus benchmark)

| Benchmark | P&L live delta (JPY) | Capture delta (bp) |
|---|---|---|
| bench_gpt_m3 | -7,276 | -34.5 |
| bench_long | -7,276 | -34.5 |

## Acceptance gate (execution_version=x1, cumulative live cohort)

Cohort: 2026-10-08T08:00:00+09:00 to 2026-12-31T08:00:00+09:00, 42 ugh_x1 trades, 58 windows, 84 calendar days, 2 excluded days

| Criterion | Current | Threshold | Met |
|---|---|---|---|
| 1. ugh_x1 trades and observation span | 42 trades, 84 calendar days | >= 100 trades and >= 182 calendar days | no |
| 2. t-statistic of live daily return | 0.77 | >= 2.00 | no |
| 3. max drawdown (live) | 0.6% | <= 10.0% | yes |
| 4. ugh_x1 live P&L beats both benchmarks | 29,727 | > bench_gpt_m3 -44,758, bench_long 41,787 | no |

Passed: no
Blocked reasons: missing_decisions, missing_live

## Archive inventory (blocking)

- incomplete_batches: 0
- missing_evaluations: 0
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
