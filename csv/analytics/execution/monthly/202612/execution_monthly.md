# FX Execution Report — 2026-11-04 to 2026-12-01

Generated: 2026-12-01T17:47:26.752132+00:00
Current execution_version: x1
Rows in window: 108 (18 complete batches)

## Stratum execution_version=x1

Windows: 18 (2026-11-04T08:00:00+09:00 to 2026-11-30T08:00:00+09:00)

### Books

| Book | Decisions | Trades | Skips | Live cov | Hit rate | Capture (bp) | Live mean (bp) | Live sd | Live t | Bar mean (bp) | Bar sd | Bar t | P&L live (JPY) | P&L bar (JPY) | Equity live | Equity bar | Max DD live | Max DD bar | PF live | Cost live | Cost bar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ugh_x1 | 18 | 15 | flat=3 | 100.0% | 33.3% | -139.4 | -3.3 | 14.3 | -0.88 | -9.9 | 33.2 | -1.16 | -14,669 | -44,577 | 2,985,331 | 2,955,423 | 0.6% | 1.6% | 0.54 | 2,824 | 2,802 |
| ugh_beta_unit | 18 | 15 | flat=3 | 100.0% | 33.3% | -139.4 | -3.3 | 14.3 | -0.88 | -9.9 | 33.2 | -1.16 | -14,669 | -44,577 | 2,985,331 | 2,955,423 | 0.6% | 1.6% | 0.54 | 2,824 | 2,802 |
| ugh_consensus | 18 | 12 | no_consensus=6 | 100.0% | 41.7% | -22.3 | -2.2 | 14.5 | -0.53 | -2.5 | 32.0 | -0.27 | -7,999 | -9,095 | 2,992,001 | 2,990,905 | 0.6% | 0.9% | 0.65 | 2,260 | 2,260 |
| ugh_divergence | 18 | 3 | agree_with_technical=12;flat=3 | 100.0% | 0.0% | -117.2 | -7.4 | 15.3 | -0.84 | -39.7 | 20.8 | -3.31 | -6,687 | -35,589 | 2,993,313 | 2,964,411 | 0.3% | 1.2% | 0.28 | 569 | 568 |
| bench_gpt_m3 | 18 | 18 | - | 100.0% | 44.4% | -64.4 | -7.8 | 18.1 | -1.83 | -4.2 | 33.8 | -0.53 | -42,093 | -22,929 | 2,957,907 | 2,977,071 | 1.5% | 1.6% | 0.27 | 3,365 | 3,370 |
| bench_long | 18 | 18 | - | 100.0% | 50.0% | 48.8 | -4.0 | 19.3 | -0.88 | 2.1 | 33.8 | 0.26 | -21,523 | 10,975 | 2,978,477 | 3,010,975 | 0.9% | 0.9% | 0.55 | 3,385 | 3,404 |

### Benchmark deltas (ugh_x1 minus benchmark)

| Benchmark | P&L live delta (JPY) | Capture delta (bp) |
|---|---|---|
| bench_gpt_m3 | 27,424 | -75.0 |
| bench_long | 6,854 | -188.2 |

## Acceptance gate (execution_version=x1, cumulative live cohort)

Cohort: 2026-10-08T08:00:00+09:00 to 2026-11-30T08:00:00+09:00, 26 ugh_x1 trades, 36 windows, 53 calendar days, 2 excluded days

| Criterion | Current | Threshold | Met |
|---|---|---|---|
| 1. ugh_x1 trades and observation span | 26 trades, 53 calendar days | >= 100 trades and >= 182 calendar days | no |
| 2. t-statistic of live daily return | 0.34 | >= 2.00 | no |
| 3. max drawdown (live) | 0.6% | <= 10.0% | yes |
| 4. ugh_x1 live P&L beats both benchmarks | 7,551 | > bench_gpt_m3 -64,409, bench_long -3,069 | yes |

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
