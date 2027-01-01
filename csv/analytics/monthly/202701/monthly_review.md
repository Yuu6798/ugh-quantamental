# FX Monthly Review v1 — USDJPY

Generated: 2027-01-01T08:00:00+09:00
Window: 20 business days requested, 19 included, 1 missing

## Monthly Summary

> All monthly metrics are within acceptable thresholds. Recommend keeping current logic unchanged for next period.

## Review Flags

- **keep_current_logic**: No review flags triggered. Current logic performance is within acceptable thresholds.

## Strategy Performance

| Strategy | N | Dir Hit | Dir Rate | Dir Rate (excl_flat) | Range Rate | State Persist | State Correct | Mean Err | Med Err | Mean Mag | Med Mag |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ugh | 0 | 0 | - | - | - | - | - | - | - | - | - |
| ugh_v2_alpha | 19 | 11 | 57.9% | 61.1% | 100.0% | 52.6% | 21.1% | 18.9 | 15.4 | 14.4 | 11.2 |
| ugh_v2_beta | 19 | 9 | 47.4% | 60.0% | 100.0% | 52.6% | 21.1% | 19.1 | 14.9 | 15.2 | 12.9 |
| ugh_v2_gamma | 19 | 10 | 52.6% | 58.8% | 100.0% | 52.6% | 21.1% | 19.0 | 15.1 | 14.7 | 11.4 |
| ugh_v2_delta | 19 | 9 | 47.4% | 56.2% | 100.0% | 52.6% | 21.1% | 19.2 | 14.6 | 14.9 | 13.4 |
| baseline_random_walk | 19 | 0 | 0.0% | - | - | - | - | 17.9 | 16.1 | 17.9 | 16.1 |
| baseline_prev_day_direction | 19 | 8 | 42.1% | 42.1% | - | - | - | 27.2 | 22.7 | 16.5 | 13.0 |
| baseline_simple_technical | 19 | 12 | 63.2% | 63.2% | - | - | - | 20.0 | 17.2 | 11.1 | 9.6 |

## Baseline Comparisons (delta vs UGH)

| Baseline | Dir Acc Delta | Dir Acc Delta (excl_flat) | Close Err Delta | Mag Err Delta | State Delta |
|---|---|---|---|---|---|
| baseline_random_walk | -0.58 | -0.61 | -1.09 bp | +3.44 bp | - |
| baseline_prev_day_direction | -0.16 | -0.17 | +8.28 bp | +2.05 bp | - |
| baseline_simple_technical | +0.05 | 0.00 | +1.09 bp | -3.29 bp | - |

## State Metrics (UGH)

| State | N | Dir Rate | Mean Err |
|---|---|---|---|
| failure | 8 | 25.0% | 17.3 |
| fire | 20 | 40.0% | 25.7 |
| setup | 48 | 60.4% | 16.6 |

## Regime Analysis (UGH, confirmed annotations)

| Regime | N | Dir Rate | Mean Err |
|---|---|---|---|
| choppy | 8 | 0.0% | 23.7 |
| trending | 68 | 57.4% | 18.5 |

## Volatility Analysis (UGH, confirmed annotations)

| Volatility | N | Dir Rate | Mean Err |
|---|---|---|---|
| high | 12 | 33.3% | 41.1 |
| low | 20 | 80.0% | 7.4 |
| normal | 44 | 43.2% | 18.4 |

## Intervention Risk Analysis (UGH, confirmed annotations)

| Intervention Risk | N | Dir Rate | Mean Err |
|---|---|---|---|
| low | 72 | 48.6% | 17.4 |
| medium | 4 | 100.0% | 48.7 |

## Provider Health Summary

- **Total runs**: 60
- **Success**: 20
- **Failed**: 0
- **Skipped**: 40
- **Fallback adjustments**: 2
- **Lagged snapshots**: 2
- **Providers**: alpha_vantage (60)

## Annotation Coverage

- **Total observations**: 133
- **Confirmed**: 133
- **Pending**: 0
- **Unlabeled**: 0
- **Coverage rate**: 100.0%

## Representative Successes

1. **2026-12-22T08:00:00+09:00** — Predicted up (5.182569592821336 bp), Realized up (4.950801410977418 bp), Error: 0.2 bp
2. **2026-12-22T08:00:00+09:00** — Predicted up (4.613911306277894 bp), Realized up (4.950801410977418 bp), Error: 0.3 bp
3. **2026-12-22T08:00:00+09:00** — Predicted up (5.43372930602802 bp), Realized up (4.950801410977418 bp), Error: 0.5 bp

## Representative Failures

1. **2026-12-17T08:00:00+09:00** — Predicted up (13.13646670092326 bp), Realized down (-36.39728562615691 bp), Error: 49.5 bp
2. **2026-12-17T08:00:00+09:00** — Predicted up (13.01018718784906 bp), Realized down (-36.39728562615691 bp), Error: 49.4 bp
3. **2026-12-17T08:00:00+09:00** — Predicted up (12.466865013379405 bp), Realized down (-36.39728562615691 bp), Error: 48.9 bp

## Recommendation Summary

All monthly metrics are within acceptable thresholds. Recommend keeping current logic unchanged for next period.

---

*This report is generated from persisted CSV artifacts only. No forecast logic was re-executed. Internal UGH/baseline/engine logic is unchanged.*
