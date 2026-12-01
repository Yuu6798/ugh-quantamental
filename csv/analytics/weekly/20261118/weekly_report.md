# FX Weekly Report v2 — 20261111 to 20261117

Generated: 2026-12-01T17:47:26Z
Report date (JST): 2026-11-18T08:00:00+09:00
Business days: 5
Total observations: 35
Core analysis ready: Yes
Annotated analysis ready: Yes

## Core Analysis

### Strategy Performance

| Strategy | Obs | Dir Hit | Dir Rate | Range Rate | State Persist | State Correct | Mean Err (bp) | Median Err (bp) |
|---|---|---|---|---|---|---|---|---|
| baseline_prev_day_direction | 5 | 4 | 80.0% | - | - | - | 19.7 | 11.7 |
| baseline_random_walk | 5 | 0 | 0.0% | - | - | - | 19.7 | 10.6 |
| baseline_simple_technical | 5 | 2 | 40.0% | - | - | - | 35.6 | 37.8 |
| ugh_v2_alpha | 5 | 2 | 40.0% | 100.0% | 100.0% | 80.0% | 23.3 | 20.6 |
| ugh_v2_beta | 5 | 2 | 40.0% | 100.0% | 100.0% | 80.0% | 21.2 | 17.1 |
| ugh_v2_delta | 5 | 2 | 40.0% | 100.0% | 100.0% | 80.0% | 22.2 | 18.8 |
| ugh_v2_gamma | 5 | 2 | 40.0% | 100.0% | 100.0% | 80.0% | 23.1 | 20.3 |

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
| baseline_prev_day_direction | low | 4 | 75.0% | - | 21.7 |
| baseline_prev_day_direction | medium | 1 | 100.0% | - | 11.7 |
| baseline_random_walk | low | 4 | 0.0% | - | 8.6 |
| baseline_random_walk | medium | 1 | 0.0% | - | 64.2 |
| baseline_simple_technical | low | 4 | 25.0% | - | 35.0 |
| baseline_simple_technical | medium | 1 | 100.0% | - | 37.8 |
| ugh_v2_alpha | low | 4 | 25.0% | 100.0% | 14.5 |
| ugh_v2_alpha | medium | 1 | 100.0% | 100.0% | 58.6 |
| ugh_v2_beta | low | 4 | 25.0% | 100.0% | 12.6 |
| ugh_v2_beta | medium | 1 | 100.0% | 100.0% | 55.7 |
| ugh_v2_delta | low | 4 | 25.0% | 100.0% | 13.5 |
| ugh_v2_delta | medium | 1 | 100.0% | 100.0% | 57.0 |
| ugh_v2_gamma | low | 4 | 25.0% | 100.0% | 14.1 |
| ugh_v2_gamma | medium | 1 | 100.0% | 100.0% | 58.9 |

### Regime Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | trending | 5 | 80.0% | - | 19.7 |
| baseline_random_walk | trending | 5 | 0.0% | - | 19.7 |
| baseline_simple_technical | trending | 5 | 40.0% | - | 35.6 |
| ugh_v2_alpha | trending | 5 | 40.0% | 100.0% | 23.3 |
| ugh_v2_beta | trending | 5 | 40.0% | 100.0% | 21.2 |
| ugh_v2_delta | trending | 5 | 40.0% | 100.0% | 22.2 |
| ugh_v2_gamma | trending | 5 | 40.0% | 100.0% | 23.1 |

### Volatility Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | low | 1 | 100.0% | - | 59.2 |
| baseline_prev_day_direction | normal | 4 | 75.0% | - | 9.8 |
| baseline_random_walk | low | 1 | 0.0% | - | 5.0 |
| baseline_random_walk | normal | 4 | 0.0% | - | 23.4 |
| baseline_simple_technical | low | 1 | 100.0% | - | 24.5 |
| baseline_simple_technical | normal | 4 | 25.0% | - | 38.4 |
| ugh_v2_alpha | low | 1 | 100.0% | 100.0% | 3.8 |
| ugh_v2_alpha | normal | 4 | 25.0% | 100.0% | 28.2 |
| ugh_v2_beta | low | 1 | 100.0% | 100.0% | 6.2 |
| ugh_v2_beta | normal | 4 | 25.0% | 100.0% | 25.0 |
| ugh_v2_delta | low | 1 | 100.0% | 100.0% | 5.0 |
| ugh_v2_delta | normal | 4 | 25.0% | 100.0% | 26.4 |
| ugh_v2_gamma | low | 1 | 100.0% | 100.0% | 3.3 |
| ugh_v2_gamma | normal | 4 | 25.0% | 100.0% | 28.0 |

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
