# FX Execution Report — 2026-11-23 to 2026-11-27

Generated: 2026-11-30T09:18:02.277273+00:00
Current execution_version: x1
Rows in window: 18 (3 complete batches)

## Stratum execution_version=x1

Windows: 3 (2026-11-23T08:00:00+09:00 to 2026-11-25T08:00:00+09:00)

### Books

| Book | Decisions | Trades | Skips | Live cov | Hit rate | Capture (bp) | Live mean (bp) | Live sd | Live t | Bar mean (bp) | Bar sd | Bar t | P&L live (JPY) | P&L bar (JPY) | Equity live | Equity bar | Max DD live | Max DD bar | PF live | Cost live | Cost bar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ugh_x1 | 3 | 2 | flat=1 | 100.0% | 50.0% | 15.1 | 3.9 | 6.6 | - | 6.9 | 17.8 | - | 2,319 | 4,153 | 3,002,319 | 3,004,153 | 0.0% | 0.1% | 10.46 | 377 | 378 |
| ugh_beta_unit | 3 | 2 | flat=1 | 100.0% | 50.0% | 15.1 | 3.9 | 6.6 | - | 6.9 | 17.8 | - | 2,319 | 4,153 | 3,002,319 | 3,004,153 | 0.0% | 0.1% | 10.46 | 377 | 378 |
| ugh_consensus | 3 | 2 | no_consensus=1 | 100.0% | 50.0% | 15.1 | 3.9 | 6.6 | - | 6.9 | 17.8 | - | 2,319 | 4,153 | 3,002,319 | 3,004,153 | 0.0% | 0.1% | 10.46 | 377 | 378 |
| ugh_divergence | 3 | 0 | agree_with_technical=2;flat=1 | 100.0% | - | 0.0 | - | - | - | - | - | - | 0 | 0 | 3,000,000 | 3,000,000 | 0.0% | 0.0% | - | 0 | 0 |
| bench_gpt_m3 | 3 | 3 | - | 100.0% | 66.7% | 12.0 | -13.4 | 15.0 | -1.54 | 3.4 | 23.6 | 0.25 | -12,019 | 3,020 | 2,987,981 | 3,003,020 | 0.4% | 0.2% | 0.00 | 564 | 567 |
| bench_long | 3 | 3 | - | 100.0% | 66.7% | 42.2 | -7.4 | 20.0 | -0.64 | 13.4 | 16.9 | 1.38 | -6,643 | 12,110 | 2,993,357 | 3,012,110 | 0.3% | 0.1% | 0.28 | 564 | 568 |

### Benchmark deltas (ugh_x1 minus benchmark)

| Benchmark | P&L live delta (JPY) | Capture delta (bp) |
|---|---|---|
| bench_gpt_m3 | 14,338 | 3.1 |
| bench_long | 8,962 | -27.1 |

## Acceptance gate (execution_version=x1, cumulative live cohort)

Cohort: 2026-10-08T08:00:00+09:00 to 2026-11-25T08:00:00+09:00, 25 ugh_x1 trades, 34 windows, 48 calendar days, 2 excluded days

| Criterion | Current | Threshold | Met |
|---|---|---|---|
| 1. ugh_x1 trades and observation span | 25 trades, 48 calendar days | >= 100 trades and >= 182 calendar days | no |
| 2. t-statistic of live daily return | 0.44 | >= 2.00 | no |
| 3. max drawdown (live) | 0.6% | <= 10.0% | yes |
| 4. ugh_x1 live P&L beats both benchmarks | 9,793 | > bench_gpt_m3 -61,758, bench_long -928 | yes |

Passed: no
Blocked reasons: missing_evaluations

## Archive inventory (blocking)

- incomplete_batches: 0
- missing_evaluations: 1: {"forecast_batch_id": "fb_USDJPY_20261126T080000_v1_a26b9233bdeeaee2", "execution_version": "x1", "as_of_jst": "2026-11-26T08:00:00+09:00", "window_end_jst": "2026-11-27T08:00:00+09:00"}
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
