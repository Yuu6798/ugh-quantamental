# FX Weekly Report v2 — 20261218 to 20261224

Generated: 2027-01-01T08:43:00Z
Report date (JST): 2026-12-25T08:00:00+09:00
Business days: 5
Total observations: 35
Core analysis ready: Yes
Annotated analysis ready: Yes

## Core Analysis

### Strategy Performance

| Strategy | Obs | Dir Hit | Dir Rate | Range Rate | State Persist | State Correct | Mean Err (bp) | Median Err (bp) |
|---|---|---|---|---|---|---|---|---|
| baseline_prev_day_direction | 5 | 2 | 40.0% | - | - | - | 17.3 | 11.1 |
| baseline_random_walk | 5 | 0 | 0.0% | - | - | - | 9.2 | 10.5 |
| baseline_simple_technical | 5 | 4 | 80.0% | - | - | - | 9.8 | 8.5 |
| ugh_v2_alpha | 5 | 4 | 80.0% | 100.0% | 80.0% | 20.0% | 7.3 | 9.4 |
| ugh_v2_beta | 5 | 3 | 60.0% | 100.0% | 80.0% | 20.0% | 8.1 | 10.5 |
| ugh_v2_delta | 5 | 3 | 60.0% | 100.0% | 80.0% | 20.0% | 8.0 | 10.6 |
| ugh_v2_gamma | 5 | 4 | 80.0% | 100.0% | 80.0% | 20.0% | 7.3 | 9.6 |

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
| failure_reason | 6 | 0 | 0 | 0 | 6 | 29 |

## Annotation-Dependent Analysis

### Intervention Risk

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | low | 5 | 40.0% | - | 17.3 |
| baseline_random_walk | low | 5 | 0.0% | - | 9.2 |
| baseline_simple_technical | low | 5 | 80.0% | - | 9.8 |
| ugh_v2_alpha | low | 5 | 80.0% | 100.0% | 7.3 |
| ugh_v2_beta | low | 5 | 60.0% | 100.0% | 8.1 |
| ugh_v2_delta | low | 5 | 60.0% | 100.0% | 8.0 |
| ugh_v2_gamma | low | 5 | 80.0% | 100.0% | 7.3 |

### Regime Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | trending | 5 | 40.0% | - | 17.3 |
| baseline_random_walk | trending | 5 | 0.0% | - | 9.2 |
| baseline_simple_technical | trending | 5 | 80.0% | - | 9.8 |
| ugh_v2_alpha | trending | 5 | 80.0% | 100.0% | 7.3 |
| ugh_v2_beta | trending | 5 | 60.0% | 100.0% | 8.1 |
| ugh_v2_delta | trending | 5 | 60.0% | 100.0% | 8.0 |
| ugh_v2_gamma | trending | 5 | 80.0% | 100.0% | 7.3 |

### Volatility Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | low | 3 | 66.7% | - | 7.4 |
| baseline_prev_day_direction | normal | 2 | 0.0% | - | 32.1 |
| baseline_random_walk | low | 3 | 0.0% | - | 10.5 |
| baseline_random_walk | normal | 2 | 0.0% | - | 7.1 |
| baseline_simple_technical | low | 3 | 100.0% | - | 7.0 |
| baseline_simple_technical | normal | 2 | 50.0% | - | 14.1 |
| ugh_v2_alpha | low | 3 | 100.0% | 100.0% | 5.6 |
| ugh_v2_alpha | normal | 2 | 50.0% | 100.0% | 9.9 |
| ugh_v2_beta | low | 3 | 100.0% | 100.0% | 5.5 |
| ugh_v2_beta | normal | 2 | 0.0% | 100.0% | 12.1 |
| ugh_v2_delta | low | 3 | 100.0% | 100.0% | 5.3 |
| ugh_v2_delta | normal | 2 | 0.0% | 100.0% | 12.1 |
| ugh_v2_gamma | low | 3 | 100.0% | 100.0% | 5.7 |
| ugh_v2_gamma | normal | 2 | 50.0% | 100.0% | 9.8 |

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
