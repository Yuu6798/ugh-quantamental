# FX Weekly Report v2 — 20261130 to 20261204

Generated: 2026-12-04T19:47:20Z
Report date (JST): 2026-12-05T08:00:00+09:00
Business days: 5
Total observations: 28
Core analysis ready: Yes
Annotated analysis ready: Yes

## Core Analysis

### Strategy Performance

| Strategy | Obs | Dir Hit | Dir Rate | Range Rate | State Persist | State Correct | Mean Err (bp) | Median Err (bp) |
|---|---|---|---|---|---|---|---|---|
| baseline_prev_day_direction | 4 | 2 | 50.0% | - | - | - | 42.1 | 45.8 |
| baseline_random_walk | 4 | 1 | 25.0% | - | - | - | 19.6 | 1.6 |
| baseline_simple_technical | 4 | 3 | 75.0% | - | - | - | 31.5 | 26.1 |
| ugh_v2_alpha | 4 | 3 | 75.0% | 75.0% | 100.0% | 50.0% | 22.3 | 7.1 |
| ugh_v2_beta | 4 | 3 | 75.0% | 75.0% | 100.0% | 50.0% | 23.0 | 9.0 |
| ugh_v2_delta | 4 | 3 | 75.0% | 75.0% | 100.0% | 50.0% | 22.6 | 8.1 |
| ugh_v2_gamma | 4 | 3 | 75.0% | 75.0% | 100.0% | 50.0% | 22.0 | 6.5 |

### Event-Tag Analysis (sources: auto_only: 7, none: 21)

| Strategy | Tag | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | month_end | 1 | 100.0% | - | 17.6 |
| baseline_random_walk | month_end | 1 | 0.0% | - | 1.2 |
| baseline_simple_technical | month_end | 1 | 100.0% | - | 25.5 |
| ugh_v2_alpha | month_end | 1 | 100.0% | 100.0% | 5.5 |
| ugh_v2_beta | month_end | 1 | 100.0% | 100.0% | 7.3 |
| ugh_v2_delta | month_end | 1 | 100.0% | 100.0% | 6.5 |
| ugh_v2_gamma | month_end | 1 | 100.0% | 100.0% | 5.0 |

## AI Annotation Layer

- **AI annotated**: 28
- **Auto annotated**: 0
- **Manual compat**: 0
- **OHLC fallback**: 0
- **Unannotated**: 0
- **Model versions**: deterministic-v1
- **Prompt versions**: deterministic-p1
- **Slices interpretable**: Yes

### Field-Level Coverage

| Field | AI | Auto | Manual | Fallback | Effective | Missing |
|---|---|---|---|---|---|---|
| regime_label | 28 | 0 | 0 | 0 | 28 | 0 |
| event_tags | 0 | 7 | 0 | 0 | 7 | 21 |
| volatility_label | 28 | 0 | 0 | 0 | 28 | 0 |
| intervention_risk | 28 | 0 | 0 | 0 | 28 | 0 |
| failure_reason | 4 | 0 | 0 | 0 | 4 | 24 |

## Annotation-Dependent Analysis

### Intervention Risk

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | low | 3 | 33.3% | - | 31.5 |
| baseline_prev_day_direction | medium | 1 | 100.0% | - | 73.9 |
| baseline_random_walk | low | 3 | 33.3% | - | 1.0 |
| baseline_random_walk | medium | 1 | 0.0% | - | 75.2 |
| baseline_simple_technical | low | 3 | 66.7% | - | 25.4 |
| baseline_simple_technical | medium | 1 | 100.0% | - | 49.9 |
| ugh_v2_alpha | low | 3 | 66.7% | 100.0% | 6.5 |
| ugh_v2_alpha | medium | 1 | 100.0% | 0.0% | 69.8 |
| ugh_v2_beta | low | 3 | 66.7% | 100.0% | 7.2 |
| ugh_v2_beta | medium | 1 | 100.0% | 0.0% | 70.4 |
| ugh_v2_delta | low | 3 | 66.7% | 100.0% | 6.8 |
| ugh_v2_delta | medium | 1 | 100.0% | 0.0% | 70.1 |
| ugh_v2_gamma | low | 3 | 66.7% | 100.0% | 6.0 |
| ugh_v2_gamma | medium | 1 | 100.0% | 0.0% | 70.1 |

### Regime Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | trending | 4 | 50.0% | - | 42.1 |
| baseline_random_walk | trending | 4 | 25.0% | - | 19.6 |
| baseline_simple_technical | trending | 4 | 75.0% | - | 31.5 |
| ugh_v2_alpha | trending | 4 | 75.0% | 75.0% | 22.3 |
| ugh_v2_beta | trending | 4 | 75.0% | 75.0% | 23.0 |
| ugh_v2_delta | trending | 4 | 75.0% | 75.0% | 22.6 |
| ugh_v2_gamma | trending | 4 | 75.0% | 75.0% | 22.0 |

### Volatility Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | high | 1 | 100.0% | - | 73.9 |
| baseline_prev_day_direction | low | 1 | 100.0% | - | 17.6 |
| baseline_prev_day_direction | normal | 2 | 0.0% | - | 38.5 |
| baseline_random_walk | high | 1 | 0.0% | - | 75.2 |
| baseline_random_walk | low | 1 | 0.0% | - | 1.2 |
| baseline_random_walk | normal | 2 | 50.0% | - | 0.9 |
| baseline_simple_technical | high | 1 | 100.0% | - | 49.9 |
| baseline_simple_technical | low | 1 | 100.0% | - | 25.5 |
| baseline_simple_technical | normal | 2 | 50.0% | - | 25.4 |
| ugh_v2_alpha | high | 1 | 100.0% | 0.0% | 69.8 |
| ugh_v2_alpha | low | 1 | 100.0% | 100.0% | 5.5 |
| ugh_v2_alpha | normal | 2 | 50.0% | 100.0% | 7.0 |
| ugh_v2_beta | high | 1 | 100.0% | 0.0% | 70.4 |
| ugh_v2_beta | low | 1 | 100.0% | 100.0% | 7.3 |
| ugh_v2_beta | normal | 2 | 50.0% | 100.0% | 7.1 |
| ugh_v2_delta | high | 1 | 100.0% | 0.0% | 70.1 |
| ugh_v2_delta | low | 1 | 100.0% | 100.0% | 6.5 |
| ugh_v2_delta | normal | 2 | 50.0% | 100.0% | 7.0 |
| ugh_v2_gamma | high | 1 | 100.0% | 0.0% | 70.1 |
| ugh_v2_gamma | low | 1 | 100.0% | 100.0% | 5.0 |
| ugh_v2_gamma | normal | 2 | 50.0% | 100.0% | 6.4 |

## Provider Health Summary

- **Total runs**: 12
- **Success**: 5
- **Failed**: 0
- **Skipped**: 7
- **Fallback adjustments**: 0
- **Lag occurrences**: 0
- **Providers used**: alpha_vantage (12)

## Notes

- This report is generated from persisted CSV artifacts only.
- No forecast logic was re-executed.
- Core analysis (strategy performance) is always available.
- AI annotations are the primary source for slice analysis.
- Manual annotations are optional compatibility inputs.
