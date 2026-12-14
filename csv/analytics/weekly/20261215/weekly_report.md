# FX Weekly Report v2 — 20261208 to 20261214

Generated: 2026-12-14T15:05:34Z
Report date (JST): 2026-12-15T08:00:00+09:00
Business days: 5
Total observations: 21
Core analysis ready: Yes
Annotated analysis ready: Yes

## Core Analysis

### Strategy Performance

| Strategy | Obs | Dir Hit | Dir Rate | Range Rate | State Persist | State Correct | Mean Err (bp) | Median Err (bp) |
|---|---|---|---|---|---|---|---|---|
| baseline_prev_day_direction | 3 | 2 | 66.7% | - | - | - | 18.7 | 11.7 |
| baseline_random_walk | 3 | 0 | 0.0% | - | - | - | 26.5 | 23.1 |
| baseline_simple_technical | 3 | 3 | 100.0% | - | - | - | 6.8 | 2.5 |
| ugh_v2_alpha | 3 | 2 | 66.7% | 100.0% | 66.7% | 0.0% | 21.3 | 23.1 |
| ugh_v2_beta | 3 | 2 | 66.7% | 100.0% | 66.7% | 0.0% | 20.3 | 23.1 |
| ugh_v2_delta | 3 | 2 | 66.7% | 100.0% | 66.7% | 0.0% | 20.7 | 23.1 |
| ugh_v2_gamma | 3 | 2 | 66.7% | 100.0% | 66.7% | 0.0% | 21.5 | 23.1 |

## AI Annotation Layer

- **AI annotated**: 21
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
| regime_label | 21 | 0 | 0 | 0 | 21 | 0 |
| event_tags | 0 | 0 | 0 | 0 | 0 | 21 |
| volatility_label | 21 | 0 | 0 | 0 | 21 | 0 |
| intervention_risk | 21 | 0 | 0 | 0 | 21 | 0 |
| failure_reason | 4 | 0 | 0 | 0 | 4 | 17 |

## Annotation-Dependent Analysis

### Intervention Risk

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | low | 3 | 66.7% | - | 18.7 |
| baseline_random_walk | low | 3 | 0.0% | - | 26.5 |
| baseline_simple_technical | low | 3 | 100.0% | - | 6.8 |
| ugh_v2_alpha | low | 3 | 66.7% | 100.0% | 21.3 |
| ugh_v2_beta | low | 3 | 66.7% | 100.0% | 20.3 |
| ugh_v2_delta | low | 3 | 66.7% | 100.0% | 20.7 |
| ugh_v2_gamma | low | 3 | 66.7% | 100.0% | 21.5 |

### Regime Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | choppy | 1 | 0.0% | - | 43.6 |
| baseline_prev_day_direction | trending | 2 | 100.0% | - | 6.2 |
| baseline_random_walk | choppy | 1 | 0.0% | - | 23.1 |
| baseline_random_walk | trending | 2 | 0.0% | - | 28.3 |
| baseline_simple_technical | choppy | 1 | 100.0% | - | 1.7 |
| baseline_simple_technical | trending | 2 | 100.0% | - | 9.4 |
| ugh_v2_alpha | choppy | 1 | 0.0% | 100.0% | 23.1 |
| ugh_v2_alpha | trending | 2 | 100.0% | 100.0% | 20.4 |
| ugh_v2_beta | choppy | 1 | 0.0% | 100.0% | 23.1 |
| ugh_v2_beta | trending | 2 | 100.0% | 100.0% | 19.0 |
| ugh_v2_delta | choppy | 1 | 0.0% | 100.0% | 23.1 |
| ugh_v2_delta | trending | 2 | 100.0% | 100.0% | 19.5 |
| ugh_v2_gamma | choppy | 1 | 0.0% | 100.0% | 23.1 |
| ugh_v2_gamma | trending | 2 | 100.0% | 100.0% | 20.8 |

### Volatility Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | normal | 3 | 66.7% | - | 18.7 |
| baseline_random_walk | normal | 3 | 0.0% | - | 26.5 |
| baseline_simple_technical | normal | 3 | 100.0% | - | 6.8 |
| ugh_v2_alpha | normal | 3 | 66.7% | 100.0% | 21.3 |
| ugh_v2_beta | normal | 3 | 66.7% | 100.0% | 20.3 |
| ugh_v2_delta | normal | 3 | 66.7% | 100.0% | 20.7 |
| ugh_v2_gamma | normal | 3 | 66.7% | 100.0% | 21.5 |

## Provider Health Summary

- **Total runs**: 13
- **Success**: 4
- **Failed**: 0
- **Skipped**: 9
- **Fallback adjustments**: 1
- **Lag occurrences**: 1
- **Providers used**: alpha_vantage (13)

## Notes

- This report is generated from persisted CSV artifacts only.
- No forecast logic was re-executed.
- Core analysis (strategy performance) is always available.
- AI annotations are the primary source for slice analysis.
- Manual annotations are optional compatibility inputs.
