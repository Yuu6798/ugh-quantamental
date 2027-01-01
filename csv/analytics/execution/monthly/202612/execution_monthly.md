# FX Execution Report — 2026-12-04 to 2026-12-31

Generated: 2027-01-01T08:43:00.613253+00:00
Current execution_version: x1
Rows in window: 108 (18 complete batches)

## Stratum execution_version=x1

Windows: 18 (2026-12-04T08:00:00+09:00 to 2026-12-30T08:00:00+09:00)

### Books

| Book | Decisions | Trades | Skips | Live cov | Hit rate | Capture (bp) | Live mean (bp) | Live sd | Live t | Bar mean (bp) | Bar sd | Bar t | P&L live (JPY) | P&L bar (JPY) | Equity live | Equity bar | Max DD live | Max DD bar | PF live | Cost live | Cost bar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ugh_x1 | 18 | 14 | flat=3;shock_filter=1 | 100.0% | 57.1% | 83.9 | 0.1 | 19.8 | 0.03 | 5.4 | 23.3 | 0.86 | 514 | 22,537 | 3,000,514 | 3,022,537 | 0.4% | 0.4% | 1.02 | 2,594 | 2,606 |
| ugh_beta_unit | 18 | 15 | flat=3 | 100.0% | 60.0% | 86.3 | 0.2 | 19.0 | 0.05 | 5.1 | 22.5 | 0.88 | 919 | 23,095 | 3,000,919 | 3,023,095 | 0.4% | 0.4% | 1.03 | 2,779 | 2,792 |
| ugh_consensus | 18 | 16 | no_consensus=2 | 100.0% | 56.2% | 65.8 | 0.2 | 18.4 | 0.05 | 4.2 | 22.1 | 0.75 | 1,079 | 19,896 | 3,001,079 | 3,019,896 | 0.4% | 0.4% | 1.04 | 2,872 | 2,883 |
| ugh_divergence | 18 | 0 | agree_with_technical=15;flat=3 | 100.0% | - | 0.0 | - | - | - | - | - | - | 0 | 0 | 3,000,000 | 3,000,000 | 0.0% | 0.0% | - | 0 | 0 |
| bench_gpt_m3 | 18 | 18 | - | 100.0% | 38.9% | -97.6 | -1.7 | 19.3 | -0.37 | -6.0 | 22.0 | -1.17 | -9,045 | -32,581 | 2,990,955 | 2,967,419 | 0.6% | 1.5% | 0.78 | 3,330 | 3,309 |
| bench_long | 18 | 18 | - | 100.0% | 61.1% | 102.5 | 2.9 | 18.9 | 0.65 | 5.1 | 21.9 | 0.98 | 15,536 | 27,399 | 3,015,536 | 3,027,399 | 0.3% | 0.4% | 1.56 | 3,349 | 3,354 |

### Benchmark deltas (ugh_x1 minus benchmark)

| Benchmark | P&L live delta (JPY) | Capture delta (bp) |
|---|---|---|
| bench_gpt_m3 | 9,559 | 181.5 |
| bench_long | -15,022 | -18.6 |

## Acceptance gate (execution_version=x1, cumulative live cohort)

Cohort: 2026-10-08T08:00:00+09:00 to 2026-12-30T08:00:00+09:00, 42 ugh_x1 trades, 57 windows, 83 calendar days, 2 excluded days

| Criterion | Current | Threshold | Met |
|---|---|---|---|
| 1. ugh_x1 trades and observation span | 42 trades, 83 calendar days | >= 100 trades and >= 182 calendar days | no |
| 2. t-statistic of live daily return | 0.77 | >= 2.00 | no |
| 3. max drawdown (live) | 0.6% | <= 10.0% | yes |
| 4. ugh_x1 live P&L beats both benchmarks | 29,727 | > bench_gpt_m3 -51,505, bench_long 34,843 | no |

Passed: no
Blocked reasons: missing_evaluations, missing_decisions, missing_live

## Archive inventory (blocking)

- incomplete_batches: 0
- missing_evaluations: 1: {"forecast_batch_id": "fb_USDJPY_20261231T080000_v1_556cc36ab038c0e5", "execution_version": "x1", "as_of_jst": "2026-12-31T08:00:00+09:00", "window_end_jst": "2027-01-01T08:00:00+09:00"}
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
