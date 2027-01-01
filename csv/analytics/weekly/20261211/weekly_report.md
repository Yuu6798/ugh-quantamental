# FX Weekly Report v2 — 20261204 to 20261210

Generated: 2027-01-01T08:43:00Z
Report date (JST): 2026-12-11T08:00:00+09:00
Business days: 5
Total observations: 35
Core analysis ready: Yes
Annotated analysis ready: Yes

## Core Analysis

### Strategy Performance

| Strategy | Obs | Dir Hit | Dir Rate | Range Rate | State Persist | State Correct | Mean Err (bp) | Median Err (bp) |
|---|---|---|---|---|---|---|---|---|
| baseline_prev_day_direction | 5 | 3 | 60.0% | - | - | - | 15.7 | 11.7 |
| baseline_random_walk | 5 | 0 | 0.0% | - | - | - | 21.5 | 22.4 |
| baseline_simple_technical | 5 | 3 | 60.0% | - | - | - | 18.8 | 16.3 |
| ugh_v2_alpha | 5 | 2 | 40.0% | 100.0% | 60.0% | 40.0% | 21.1 | 23.1 |
| ugh_v2_beta | 5 | 2 | 40.0% | 100.0% | 60.0% | 40.0% | 19.0 | 20.5 |
| ugh_v2_delta | 5 | 2 | 40.0% | 100.0% | 60.0% | 40.0% | 20.2 | 23.1 |
| ugh_v2_gamma | 5 | 2 | 40.0% | 100.0% | 60.0% | 40.0% | 21.1 | 23.1 |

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
| baseline_prev_day_direction | low | 5 | 60.0% | - | 15.7 |
| baseline_random_walk | low | 5 | 0.0% | - | 21.5 |
| baseline_simple_technical | low | 5 | 60.0% | - | 18.8 |
| ugh_v2_alpha | low | 5 | 40.0% | 100.0% | 21.1 |
| ugh_v2_beta | low | 5 | 40.0% | 100.0% | 19.0 |
| ugh_v2_delta | low | 5 | 40.0% | 100.0% | 20.2 |
| ugh_v2_gamma | low | 5 | 40.0% | 100.0% | 21.1 |

### Regime Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | choppy | 2 | 50.0% | - | 28.3 |
| baseline_prev_day_direction | trending | 3 | 66.7% | - | 7.2 |
| baseline_random_walk | choppy | 2 | 0.0% | - | 21.8 |
| baseline_random_walk | trending | 3 | 0.0% | - | 21.3 |
| baseline_simple_technical | choppy | 2 | 50.0% | - | 21.9 |
| baseline_simple_technical | trending | 3 | 66.7% | - | 16.7 |
| ugh_v2_alpha | choppy | 2 | 0.0% | 100.0% | 24.6 |
| ugh_v2_alpha | trending | 3 | 66.7% | 100.0% | 18.8 |
| ugh_v2_beta | choppy | 2 | 0.0% | 100.0% | 21.8 |
| ugh_v2_beta | trending | 3 | 66.7% | 100.0% | 17.1 |
| ugh_v2_delta | choppy | 2 | 0.0% | 100.0% | 23.9 |
| ugh_v2_delta | trending | 3 | 66.7% | 100.0% | 17.8 |
| ugh_v2_gamma | choppy | 2 | 0.0% | 100.0% | 24.5 |
| ugh_v2_gamma | trending | 3 | 66.7% | 100.0% | 18.9 |

### Volatility Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | normal | 5 | 60.0% | - | 15.7 |
| baseline_random_walk | normal | 5 | 0.0% | - | 21.5 |
| baseline_simple_technical | normal | 5 | 60.0% | - | 18.8 |
| ugh_v2_alpha | normal | 5 | 40.0% | 100.0% | 21.1 |
| ugh_v2_beta | normal | 5 | 40.0% | 100.0% | 19.0 |
| ugh_v2_delta | normal | 5 | 40.0% | 100.0% | 20.2 |
| ugh_v2_gamma | normal | 5 | 40.0% | 100.0% | 21.1 |

## Provider Health Summary

- **Total runs**: 14
- **Success**: 5
- **Failed**: 0
- **Skipped**: 9
- **Fallback adjustments**: 1
- **Lag occurrences**: 1
- **Providers used**: alpha_vantage (14)

## Notes

- This report is generated from persisted CSV artifacts only.
- No forecast logic was re-executed.
- Core analysis (strategy performance) is always available.
- AI annotations are the primary source for slice analysis.
- Manual annotations are optional compatibility inputs.
