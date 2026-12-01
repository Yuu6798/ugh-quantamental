# FX Weekly Report v2 — 20261118 to 20261124

Generated: 2026-12-01T17:47:26Z
Report date (JST): 2026-11-25T08:00:00+09:00
Business days: 5
Total observations: 35
Core analysis ready: Yes
Annotated analysis ready: Yes

## Core Analysis

### Strategy Performance

| Strategy | Obs | Dir Hit | Dir Rate | Range Rate | State Persist | State Correct | Mean Err (bp) | Median Err (bp) |
|---|---|---|---|---|---|---|---|---|
| baseline_prev_day_direction | 5 | 2 | 40.0% | - | - | - | 45.4 | 23.2 |
| baseline_random_walk | 5 | 0 | 0.0% | - | - | - | 28.6 | 21.3 |
| baseline_simple_technical | 5 | 3 | 60.0% | - | - | - | 28.0 | 6.7 |
| ugh_v2_alpha | 5 | 2 | 40.0% | 80.0% | 60.0% | 60.0% | 28.9 | 12.4 |
| ugh_v2_beta | 5 | 2 | 40.0% | 80.0% | 60.0% | 60.0% | 28.6 | 13.5 |
| ugh_v2_delta | 5 | 2 | 40.0% | 80.0% | 60.0% | 60.0% | 28.8 | 12.1 |
| ugh_v2_gamma | 5 | 2 | 40.0% | 80.0% | 60.0% | 60.0% | 28.9 | 12.9 |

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
| failure_reason | 12 | 0 | 0 | 0 | 12 | 23 |

## Annotation-Dependent Analysis

### Intervention Risk

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | low | 4 | 50.0% | - | 33.3 |
| baseline_prev_day_direction | medium | 1 | 0.0% | - | 94.0 |
| baseline_random_walk | low | 4 | 0.0% | - | 17.6 |
| baseline_random_walk | medium | 1 | 0.0% | - | 72.6 |
| baseline_simple_technical | low | 4 | 75.0% | - | 10.7 |
| baseline_simple_technical | medium | 1 | 0.0% | - | 97.0 |
| ugh_v2_alpha | low | 4 | 50.0% | 100.0% | 14.9 |
| ugh_v2_alpha | medium | 1 | 0.0% | 0.0% | 85.1 |
| ugh_v2_beta | low | 4 | 50.0% | 100.0% | 14.2 |
| ugh_v2_beta | medium | 1 | 0.0% | 0.0% | 85.9 |
| ugh_v2_delta | low | 4 | 50.0% | 100.0% | 14.6 |
| ugh_v2_delta | medium | 1 | 0.0% | 0.0% | 85.5 |
| ugh_v2_gamma | low | 4 | 50.0% | 100.0% | 15.1 |
| ugh_v2_gamma | medium | 1 | 0.0% | 0.0% | 84.2 |

### Regime Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | trending | 5 | 40.0% | - | 45.4 |
| baseline_random_walk | trending | 5 | 0.0% | - | 28.6 |
| baseline_simple_technical | trending | 5 | 60.0% | - | 28.0 |
| ugh_v2_alpha | trending | 5 | 40.0% | 80.0% | 28.9 |
| ugh_v2_beta | trending | 5 | 40.0% | 80.0% | 28.6 |
| ugh_v2_delta | trending | 5 | 40.0% | 80.0% | 28.8 |
| ugh_v2_gamma | trending | 5 | 40.0% | 80.0% | 28.9 |

### Volatility Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | high | 1 | 0.0% | - | 94.0 |
| baseline_prev_day_direction | normal | 4 | 50.0% | - | 33.3 |
| baseline_random_walk | high | 1 | 0.0% | - | 72.6 |
| baseline_random_walk | normal | 4 | 0.0% | - | 17.6 |
| baseline_simple_technical | high | 1 | 0.0% | - | 97.0 |
| baseline_simple_technical | normal | 4 | 75.0% | - | 10.7 |
| ugh_v2_alpha | high | 1 | 0.0% | 0.0% | 85.1 |
| ugh_v2_alpha | normal | 4 | 50.0% | 100.0% | 14.9 |
| ugh_v2_beta | high | 1 | 0.0% | 0.0% | 85.9 |
| ugh_v2_beta | normal | 4 | 50.0% | 100.0% | 14.2 |
| ugh_v2_delta | high | 1 | 0.0% | 0.0% | 85.5 |
| ugh_v2_delta | normal | 4 | 50.0% | 100.0% | 14.6 |
| ugh_v2_gamma | high | 1 | 0.0% | 0.0% | 84.2 |
| ugh_v2_gamma | normal | 4 | 50.0% | 100.0% | 15.1 |

## Provider Health Summary

- **Total runs**: 15
- **Success**: 5
- **Failed**: 0
- **Skipped**: 10
- **Fallback adjustments**: 2
- **Lag occurrences**: 2
- **Providers used**: alpha_vantage (15)

## Notes

- This report is generated from persisted CSV artifacts only.
- No forecast logic was re-executed.
- Core analysis (strategy performance) is always available.
- AI annotations are the primary source for slice analysis.
- Manual annotations are optional compatibility inputs.
