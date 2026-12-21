# FX Weekly Report v2 — 20261214 to 20261218

Generated: 2026-12-21T06:41:33Z
Report date (JST): 2026-12-21T08:00:00+09:00
Business days: 5
Total observations: 28
Core analysis ready: Yes
Annotated analysis ready: Yes

## Core Analysis

### Strategy Performance

| Strategy | Obs | Dir Hit | Dir Rate | Range Rate | State Persist | State Correct | Mean Err (bp) | Median Err (bp) |
|---|---|---|---|---|---|---|---|---|
| baseline_prev_day_direction | 4 | 0 | 0.0% | - | - | - | 41.6 | 38.4 |
| baseline_random_walk | 4 | 0 | 0.0% | - | - | - | 23.3 | 27.2 |
| baseline_simple_technical | 4 | 2 | 50.0% | - | - | - | 23.8 | 16.2 |
| ugh_v2_alpha | 4 | 2 | 50.0% | 100.0% | 0.0% | 0.0% | 26.9 | 22.2 |
| ugh_v2_beta | 4 | 1 | 25.0% | 100.0% | 0.0% | 0.0% | 28.7 | 25.1 |
| ugh_v2_delta | 4 | 1 | 25.0% | 100.0% | 0.0% | 0.0% | 28.3 | 24.5 |
| ugh_v2_gamma | 4 | 1 | 25.0% | 100.0% | 0.0% | 0.0% | 27.5 | 24.1 |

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
| event_tags | 0 | 0 | 0 | 0 | 0 | 28 |
| volatility_label | 28 | 0 | 0 | 0 | 28 | 0 |
| intervention_risk | 28 | 0 | 0 | 0 | 28 | 0 |
| failure_reason | 11 | 0 | 0 | 0 | 11 | 17 |

## Annotation-Dependent Analysis

### Intervention Risk

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | low | 4 | 0.0% | - | 41.6 |
| baseline_random_walk | low | 4 | 0.0% | - | 23.3 |
| baseline_simple_technical | low | 4 | 50.0% | - | 23.8 |
| ugh_v2_alpha | low | 4 | 50.0% | 100.0% | 26.9 |
| ugh_v2_beta | low | 4 | 25.0% | 100.0% | 28.7 |
| ugh_v2_delta | low | 4 | 25.0% | 100.0% | 28.3 |
| ugh_v2_gamma | low | 4 | 25.0% | 100.0% | 27.5 |

### Regime Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | trending | 4 | 0.0% | - | 41.6 |
| baseline_random_walk | trending | 4 | 0.0% | - | 23.3 |
| baseline_simple_technical | trending | 4 | 50.0% | - | 23.8 |
| ugh_v2_alpha | trending | 4 | 50.0% | 100.0% | 26.9 |
| ugh_v2_beta | trending | 4 | 25.0% | 100.0% | 28.7 |
| ugh_v2_delta | trending | 4 | 25.0% | 100.0% | 28.3 |
| ugh_v2_gamma | trending | 4 | 25.0% | 100.0% | 27.5 |

### Volatility Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | high | 1 | 0.0% | - | 61.7 |
| baseline_prev_day_direction | low | 1 | 0.0% | - | 31.6 |
| baseline_prev_day_direction | normal | 2 | 0.0% | - | 36.5 |
| baseline_random_walk | high | 1 | 0.0% | - | 36.4 |
| baseline_random_walk | low | 1 | 0.0% | - | 2.5 |
| baseline_random_walk | normal | 2 | 0.0% | - | 27.2 |
| baseline_simple_technical | high | 1 | 0.0% | - | 57.8 |
| baseline_simple_technical | low | 1 | 0.0% | - | 22.8 |
| baseline_simple_technical | normal | 2 | 100.0% | - | 7.4 |
| ugh_v2_alpha | high | 1 | 0.0% | 100.0% | 48.9 |
| ugh_v2_alpha | low | 1 | 0.0% | 100.0% | 14.4 |
| ugh_v2_alpha | normal | 2 | 100.0% | 100.0% | 22.2 |
| ugh_v2_beta | high | 1 | 0.0% | 100.0% | 49.5 |
| ugh_v2_beta | low | 1 | 0.0% | 100.0% | 14.9 |
| ugh_v2_beta | normal | 2 | 50.0% | 100.0% | 25.1 |
| ugh_v2_delta | high | 1 | 0.0% | 100.0% | 49.4 |
| ugh_v2_delta | low | 1 | 0.0% | 100.0% | 14.6 |
| ugh_v2_delta | normal | 2 | 50.0% | 100.0% | 24.5 |
| ugh_v2_gamma | high | 1 | 0.0% | 100.0% | 48.1 |
| ugh_v2_gamma | low | 1 | 0.0% | 100.0% | 13.9 |
| ugh_v2_gamma | normal | 2 | 50.0% | 100.0% | 24.1 |

## Provider Health Summary

- **Total runs**: 15
- **Success**: 5
- **Failed**: 0
- **Skipped**: 10
- **Fallback adjustments**: 1
- **Lag occurrences**: 1
- **Providers used**: alpha_vantage (15)

## Notes

- This report is generated from persisted CSV artifacts only.
- No forecast logic was re-executed.
- Core analysis (strategy performance) is always available.
- AI annotations are the primary source for slice analysis.
- Manual annotations are optional compatibility inputs.
