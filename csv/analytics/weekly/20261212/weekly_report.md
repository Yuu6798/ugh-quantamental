# FX Weekly Report v2 — 20261207 to 20261211

Generated: 2026-12-12T04:21:51Z
Report date (JST): 2026-12-12T08:00:00+09:00
Business days: 5
Total observations: 28
Core analysis ready: Yes
Annotated analysis ready: Yes

## Core Analysis

### Strategy Performance

| Strategy | Obs | Dir Hit | Dir Rate | Range Rate | State Persist | State Correct | Mean Err (bp) | Median Err (bp) |
|---|---|---|---|---|---|---|---|---|
| baseline_prev_day_direction | 4 | 3 | 75.0% | - | - | - | 17.3 | 12.4 |
| baseline_random_walk | 4 | 0 | 0.0% | - | - | - | 25.0 | 22.7 |
| baseline_simple_technical | 4 | 3 | 75.0% | - | - | - | 15.7 | 9.4 |
| ugh_v2_alpha | 4 | 2 | 50.0% | 100.0% | 50.0% | 25.0% | 22.5 | 24.6 |
| ugh_v2_beta | 4 | 2 | 50.0% | 100.0% | 50.0% | 25.0% | 20.4 | 21.8 |
| ugh_v2_delta | 4 | 2 | 50.0% | 100.0% | 50.0% | 25.0% | 21.7 | 23.9 |
| ugh_v2_gamma | 4 | 2 | 50.0% | 100.0% | 50.0% | 25.0% | 22.6 | 24.5 |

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
| failure_reason | 8 | 0 | 0 | 0 | 8 | 20 |

## Annotation-Dependent Analysis

### Intervention Risk

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | low | 4 | 75.0% | - | 17.3 |
| baseline_random_walk | low | 4 | 0.0% | - | 25.0 |
| baseline_simple_technical | low | 4 | 75.0% | - | 15.7 |
| ugh_v2_alpha | low | 4 | 50.0% | 100.0% | 22.5 |
| ugh_v2_beta | low | 4 | 50.0% | 100.0% | 20.4 |
| ugh_v2_delta | low | 4 | 50.0% | 100.0% | 21.7 |
| ugh_v2_gamma | low | 4 | 50.0% | 100.0% | 22.6 |

### Regime Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | choppy | 2 | 50.0% | - | 28.3 |
| baseline_prev_day_direction | trending | 2 | 100.0% | - | 6.2 |
| baseline_random_walk | choppy | 2 | 0.0% | - | 21.8 |
| baseline_random_walk | trending | 2 | 0.0% | - | 28.3 |
| baseline_simple_technical | choppy | 2 | 50.0% | - | 21.9 |
| baseline_simple_technical | trending | 2 | 100.0% | - | 9.4 |
| ugh_v2_alpha | choppy | 2 | 0.0% | 100.0% | 24.6 |
| ugh_v2_alpha | trending | 2 | 100.0% | 100.0% | 20.4 |
| ugh_v2_beta | choppy | 2 | 0.0% | 100.0% | 21.8 |
| ugh_v2_beta | trending | 2 | 100.0% | 100.0% | 19.0 |
| ugh_v2_delta | choppy | 2 | 0.0% | 100.0% | 23.9 |
| ugh_v2_delta | trending | 2 | 100.0% | 100.0% | 19.5 |
| ugh_v2_gamma | choppy | 2 | 0.0% | 100.0% | 24.5 |
| ugh_v2_gamma | trending | 2 | 100.0% | 100.0% | 20.8 |

### Volatility Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | normal | 4 | 75.0% | - | 17.3 |
| baseline_random_walk | normal | 4 | 0.0% | - | 25.0 |
| baseline_simple_technical | normal | 4 | 75.0% | - | 15.7 |
| ugh_v2_alpha | normal | 4 | 50.0% | 100.0% | 22.5 |
| ugh_v2_beta | normal | 4 | 50.0% | 100.0% | 20.4 |
| ugh_v2_delta | normal | 4 | 50.0% | 100.0% | 21.7 |
| ugh_v2_gamma | normal | 4 | 50.0% | 100.0% | 22.6 |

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
