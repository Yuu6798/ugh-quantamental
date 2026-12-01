# FX Monthly Review v1 — USDJPY

Generated: 2026-12-02T08:00:00+09:00
Window: 20 business days requested, 18 included, 2 missing

## Monthly Summary

> Review direction logic per regime — a confirmed regime slice collapsed despite an acceptable blended metric. Review direction logic per volatility regime — a confirmed volatility slice collapsed despite an acceptable blended metric.

## Review Flags

- **regime_direction_collapse**: UGH direction rate collapsed below 40% in confirmed regime slice(s): trending (33%). Blended metrics mask this per-regime failure; direction logic needs regime-specific review.
- **volatility_direction_collapse**: UGH direction rate collapsed below 40% in confirmed volatility slice(s): normal (23%). Blended metrics mask this per-volatility failure; direction logic needs volatility-specific review.

## Strategy Performance

| Strategy | N | Dir Hit | Dir Rate | Dir Rate (excl_flat) | Range Rate | State Persist | State Correct | Mean Err | Med Err | Mean Mag | Med Mag |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ugh | 0 | 0 | - | - | - | - | - | - | - | - | - |
| ugh_v2_alpha | 18 | 6 | 33.3% | 46.2% | 94.4% | 88.2% | 50.0% | 26.3 | 17.9 | 21.0 | 11.4 |
| ugh_v2_beta | 18 | 5 | 27.8% | 33.3% | 94.4% | 88.2% | 50.0% | 26.8 | 17.8 | 20.6 | 10.4 |
| ugh_v2_gamma | 18 | 5 | 27.8% | 41.7% | 94.4% | 88.2% | 50.0% | 26.3 | 17.7 | 21.2 | 12.1 |
| ugh_v2_delta | 18 | 5 | 27.8% | 38.5% | 94.4% | 88.2% | 50.0% | 26.5 | 18.9 | 20.9 | 11.1 |
| baseline_random_walk | 18 | 0 | 0.0% | - | - | - | - | 24.4 | 17.6 | 24.4 | 17.6 |
| baseline_prev_day_direction | 18 | 8 | 44.4% | 44.4% | - | - | - | 39.8 | 24.2 | 20.4 | 16.4 |
| baseline_simple_technical | 18 | 10 | 55.6% | 55.6% | - | - | - | 32.0 | 28.6 | 20.0 | 23.3 |

## Baseline Comparisons (delta vs UGH)

| Baseline | Dir Acc Delta | Dir Acc Delta (excl_flat) | Close Err Delta | Mag Err Delta | State Delta |
|---|---|---|---|---|---|
| baseline_random_walk | -0.33 | -0.46 | -1.85 bp | +3.43 bp | - |
| baseline_prev_day_direction | +0.11 | +0.08 | +13.55 bp | -0.65 bp | - |
| baseline_simple_technical | +0.22 | 0.00 | +5.74 bp | -0.98 bp | - |

## State Metrics (UGH)

| State | N | Dir Rate | Mean Err |
|---|---|---|---|
| failure | 4 | 0.0% | 27.1 |
| setup | 68 | 30.9% | 26.4 |

## Regime Analysis (UGH, confirmed annotations)

| Regime | N | Dir Rate | Mean Err |
|---|---|---|---|
| trending | 72 | 29.2% | 26.5 |

## Volatility Analysis (UGH, confirmed annotations)

| Volatility | N | Dir Rate | Mean Err |
|---|---|---|---|
| high | 8 | 0.0% | 51.2 |
| low | 12 | 75.0% | 4.4 |
| normal | 52 | 23.1% | 27.8 |

## Intervention Risk Analysis (UGH, confirmed annotations)

| Intervention Risk | N | Dir Rate | Mean Err |
|---|---|---|---|
| low | 60 | 28.3% | 18.7 |
| medium | 12 | 33.3% | 65.3 |

## Event Tag Analysis (UGH, confirmed annotations)

| Event Tag | N | Dir Rate | Mean Err |
|---|---|---|---|
| month_end | 4 | 100.0% | 6.1 |

## Provider Health Summary

- **Total runs**: 54
- **Success**: 19
- **Failed**: 0
- **Skipped**: 35
- **Fallback adjustments**: 4
- **Lagged snapshots**: 4
- **Providers**: alpha_vantage (54)

## Annotation Coverage

- **Total observations**: 126
- **Confirmed**: 126
- **Pending**: 0
- **Unlabeled**: 0
- **Coverage rate**: 100.0%

## Representative Successes

1. **2026-11-26T08:00:00+09:00** — Predicted up (2.5237219095635486 bp), Realized up (3.1407035175886544 bp), Error: 0.6 bp
2. **2026-11-12T08:00:00+09:00** — Predicted up (8.33153132589059 bp), Realized up (5.007197846903929 bp), Error: 3.3 bp
3. **2026-11-12T08:00:00+09:00** — Predicted up (8.773023708325193 bp), Realized up (5.007197846903929 bp), Error: 3.8 bp

## Representative Failures

1. **2026-11-20T08:00:00+09:00** — Predicted up (13.25117215171218 bp), Realized down (-72.64074143653306 bp), Error: 85.9 bp
2. **2026-11-20T08:00:00+09:00** — Predicted up (12.882968499462091 bp), Realized down (-72.64074143653306 bp), Error: 85.5 bp
3. **2026-11-20T08:00:00+09:00** — Predicted up (12.414459898534172 bp), Realized down (-72.64074143653306 bp), Error: 85.1 bp

## Recommendation Summary

Review direction logic per regime — a confirmed regime slice collapsed despite an acceptable blended metric. Review direction logic per volatility regime — a confirmed volatility slice collapsed despite an acceptable blended metric.

---

*This report is generated from persisted CSV artifacts only. No forecast logic was re-executed. Internal UGH/baseline/engine logic is unchanged.*
