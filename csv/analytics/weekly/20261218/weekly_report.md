# FX Weekly Report v2 — 20261211 to 20261217

Generated: 2027-01-01T08:43:00Z
Report date (JST): 2026-12-18T08:00:00+09:00
Business days: 5
Total observations: 35
Core analysis ready: Yes
Annotated analysis ready: Yes

## Core Analysis

### Strategy Performance

| Strategy | Obs | Dir Hit | Dir Rate | Range Rate | State Persist | State Correct | Mean Err (bp) | Median Err (bp) |
|---|---|---|---|---|---|---|---|---|
| baseline_prev_day_direction | 5 | 0 | 0.0% | - | - | - | 43.3 | 45.2 |
| baseline_random_walk | 5 | 0 | 0.0% | - | - | - | 21.9 | 25.3 |
| baseline_simple_technical | 5 | 2 | 40.0% | - | - | - | 26.1 | 22.8 |
| ugh_v2_alpha | 5 | 2 | 40.0% | 100.0% | 0.0% | 0.0% | 26.5 | 24.8 |
| ugh_v2_beta | 5 | 1 | 20.0% | 100.0% | 0.0% | 0.0% | 28.1 | 25.9 |
| ugh_v2_delta | 5 | 1 | 20.0% | 100.0% | 0.0% | 0.0% | 27.7 | 25.5 |
| ugh_v2_gamma | 5 | 1 | 20.0% | 100.0% | 0.0% | 0.0% | 26.9 | 24.4 |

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
| failure_reason | 15 | 0 | 0 | 0 | 15 | 20 |

## Annotation-Dependent Analysis

### Intervention Risk

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | low | 5 | 0.0% | - | 43.3 |
| baseline_random_walk | low | 5 | 0.0% | - | 21.9 |
| baseline_simple_technical | low | 5 | 40.0% | - | 26.1 |
| ugh_v2_alpha | low | 5 | 40.0% | 100.0% | 26.5 |
| ugh_v2_beta | low | 5 | 20.0% | 100.0% | 28.1 |
| ugh_v2_delta | low | 5 | 20.0% | 100.0% | 27.7 |
| ugh_v2_gamma | low | 5 | 20.0% | 100.0% | 26.9 |

### Regime Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | trending | 5 | 0.0% | - | 43.3 |
| baseline_random_walk | trending | 5 | 0.0% | - | 21.9 |
| baseline_simple_technical | trending | 5 | 40.0% | - | 26.1 |
| ugh_v2_alpha | trending | 5 | 40.0% | 100.0% | 26.5 |
| ugh_v2_beta | trending | 5 | 20.0% | 100.0% | 28.1 |
| ugh_v2_delta | trending | 5 | 20.0% | 100.0% | 27.7 |
| ugh_v2_gamma | trending | 5 | 20.0% | 100.0% | 26.9 |

### Volatility Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | high | 1 | 0.0% | - | 61.7 |
| baseline_prev_day_direction | low | 1 | 0.0% | - | 31.6 |
| baseline_prev_day_direction | normal | 3 | 0.0% | - | 41.1 |
| baseline_random_walk | high | 1 | 0.0% | - | 36.4 |
| baseline_random_walk | low | 1 | 0.0% | - | 2.5 |
| baseline_random_walk | normal | 3 | 0.0% | - | 23.5 |
| baseline_simple_technical | high | 1 | 0.0% | - | 57.8 |
| baseline_simple_technical | low | 1 | 0.0% | - | 22.8 |
| baseline_simple_technical | normal | 3 | 66.7% | - | 16.7 |
| ugh_v2_alpha | high | 1 | 0.0% | 100.0% | 48.9 |
| ugh_v2_alpha | low | 1 | 0.0% | 100.0% | 14.4 |
| ugh_v2_alpha | normal | 3 | 66.7% | 100.0% | 23.1 |
| ugh_v2_beta | high | 1 | 0.0% | 100.0% | 49.5 |
| ugh_v2_beta | low | 1 | 0.0% | 100.0% | 14.9 |
| ugh_v2_beta | normal | 3 | 33.3% | 100.0% | 25.4 |
| ugh_v2_delta | high | 1 | 0.0% | 100.0% | 49.4 |
| ugh_v2_delta | low | 1 | 0.0% | 100.0% | 14.6 |
| ugh_v2_delta | normal | 3 | 33.3% | 100.0% | 24.8 |
| ugh_v2_gamma | high | 1 | 0.0% | 100.0% | 48.1 |
| ugh_v2_gamma | low | 1 | 0.0% | 100.0% | 13.9 |
| ugh_v2_gamma | normal | 3 | 33.3% | 100.0% | 24.2 |

## Provider Health Summary

- **Total runs**: 16
- **Success**: 5
- **Failed**: 0
- **Skipped**: 11
- **Fallback adjustments**: 1
- **Lag occurrences**: 1
- **Providers used**: alpha_vantage (16)

## Notes

- This report is generated from persisted CSV artifacts only.
- No forecast logic was re-executed.
- Core analysis (strategy performance) is always available.
- AI annotations are the primary source for slice analysis.
- Manual annotations are optional compatibility inputs.
