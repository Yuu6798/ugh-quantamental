# FX Weekly Report v2 — 20261104 to 20261110

Generated: 2026-12-01T17:47:26Z
Report date (JST): 2026-11-11T08:00:00+09:00
Business days: 5
Total observations: 35
Core analysis ready: Yes
Annotated analysis ready: Yes

## Core Analysis

### Strategy Performance

| Strategy | Obs | Dir Hit | Dir Rate | Range Rate | State Persist | State Correct | Mean Err (bp) | Median Err (bp) |
|---|---|---|---|---|---|---|---|---|
| baseline_prev_day_direction | 5 | 1 | 20.0% | - | - | - | 68.1 | 74.7 |
| baseline_random_walk | 5 | 0 | 0.0% | - | - | - | 37.7 | 46.1 |
| baseline_simple_technical | 5 | 3 | 60.0% | - | - | - | 35.7 | 27.8 |
| ugh_v2_alpha | 5 | 0 | 0.0% | 100.0% | 100.0% | 20.0% | 39.0 | 46.1 |
| ugh_v2_beta | 5 | 0 | 0.0% | 100.0% | 100.0% | 20.0% | 42.0 | 46.1 |
| ugh_v2_delta | 5 | 0 | 0.0% | 100.0% | 100.0% | 20.0% | 40.1 | 46.1 |
| ugh_v2_gamma | 5 | 0 | 0.0% | 100.0% | 100.0% | 20.0% | 38.9 | 46.1 |

## AI Annotation Layer

- **AI annotated**: 35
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
| regime_label | 35 | 0 | 0 | 0 | 35 | 0 |
| event_tags | 0 | 0 | 0 | 0 | 0 | 35 |
| volatility_label | 35 | 0 | 0 | 0 | 35 | 0 |
| intervention_risk | 35 | 0 | 0 | 0 | 35 | 0 |
| failure_reason | 20 | 0 | 0 | 0 | 20 | 15 |

## Annotation-Dependent Analysis

### Intervention Risk

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | low | 4 | 25.0% | - | 65.7 |
| baseline_prev_day_direction | medium | 1 | 0.0% | - | 77.8 |
| baseline_random_walk | low | 4 | 0.0% | - | 34.0 |
| baseline_random_walk | medium | 1 | 0.0% | - | 52.6 |
| baseline_simple_technical | low | 4 | 50.0% | - | 37.6 |
| baseline_simple_technical | medium | 1 | 100.0% | - | 27.8 |
| ugh_v2_alpha | low | 4 | 0.0% | 100.0% | 35.6 |
| ugh_v2_alpha | medium | 1 | 0.0% | 100.0% | 52.6 |
| ugh_v2_beta | low | 4 | 0.0% | 100.0% | 38.5 |
| ugh_v2_beta | medium | 1 | 0.0% | 100.0% | 55.7 |
| ugh_v2_delta | low | 4 | 0.0% | 100.0% | 37.0 |
| ugh_v2_delta | medium | 1 | 0.0% | 100.0% | 52.6 |
| ugh_v2_gamma | low | 4 | 0.0% | 100.0% | 35.5 |
| ugh_v2_gamma | medium | 1 | 0.0% | 100.0% | 52.6 |

### Regime Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | trending | 5 | 20.0% | - | 68.1 |
| baseline_random_walk | trending | 5 | 0.0% | - | 37.7 |
| baseline_simple_technical | trending | 5 | 60.0% | - | 35.7 |
| ugh_v2_alpha | trending | 5 | 0.0% | 100.0% | 39.0 |
| ugh_v2_beta | trending | 5 | 0.0% | 100.0% | 42.0 |
| ugh_v2_delta | trending | 5 | 0.0% | 100.0% | 40.1 |
| ugh_v2_gamma | trending | 5 | 0.0% | 100.0% | 38.9 |

### Volatility Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | high | 1 | 0.0% | - | 61.4 |
| baseline_prev_day_direction | normal | 4 | 25.0% | - | 69.8 |
| baseline_random_walk | high | 1 | 0.0% | - | 15.1 |
| baseline_random_walk | normal | 4 | 0.0% | - | 43.4 |
| baseline_simple_technical | high | 1 | 100.0% | - | 6.4 |
| baseline_simple_technical | normal | 4 | 50.0% | - | 43.0 |
| ugh_v2_alpha | high | 1 | 0.0% | 100.0% | 15.1 |
| ugh_v2_alpha | normal | 4 | 0.0% | 100.0% | 44.9 |
| ugh_v2_beta | high | 1 | 0.0% | 100.0% | 20.0 |
| ugh_v2_beta | normal | 4 | 0.0% | 100.0% | 47.4 |
| ugh_v2_delta | high | 1 | 0.0% | 100.0% | 19.0 |
| ugh_v2_delta | normal | 4 | 0.0% | 100.0% | 45.4 |
| ugh_v2_gamma | high | 1 | 0.0% | 100.0% | 15.1 |
| ugh_v2_gamma | normal | 4 | 0.0% | 100.0% | 44.8 |

## Provider Health Summary

- **Total runs**: 15
- **Success**: 5
- **Failed**: 0
- **Skipped**: 10
- **Fallback adjustments**: 0
- **Lag occurrences**: 0
- **Providers used**: alpha_vantage (15)

## Notes

- This report is generated from persisted CSV artifacts only.
- No forecast logic was re-executed.
- Core analysis (strategy performance) is always available.
- AI annotations are the primary source for slice analysis.
- Manual annotations are optional compatibility inputs.
