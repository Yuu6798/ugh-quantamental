# FX Weekly Report v2 — 20261125 to 20261201

Generated: 2026-12-01T17:47:26Z
Report date (JST): 2026-12-02T08:00:00+09:00
Business days: 5
Total observations: 21
Core analysis ready: Yes
Annotated analysis ready: Yes

## Core Analysis

### Strategy Performance

| Strategy | Obs | Dir Hit | Dir Rate | Range Rate | State Persist | State Correct | Mean Err (bp) | Median Err (bp) |
|---|---|---|---|---|---|---|---|---|
| baseline_prev_day_direction | 3 | 1 | 33.3% | - | - | - | 17.0 | 17.6 |
| baseline_random_walk | 3 | 0 | 0.0% | - | - | - | 3.1 | 3.1 |
| baseline_simple_technical | 3 | 2 | 66.7% | - | - | - | 26.7 | 25.5 |
| ugh_v2_alpha | 3 | 2 | 66.7% | 100.0% | 100.0% | 33.3% | 5.7 | 5.5 |
| ugh_v2_beta | 3 | 1 | 33.3% | 100.0% | 100.0% | 33.3% | 7.9 | 7.3 |
| ugh_v2_delta | 3 | 1 | 33.3% | 100.0% | 100.0% | 33.3% | 7.3 | 6.5 |
| ugh_v2_gamma | 3 | 1 | 33.3% | 100.0% | 100.0% | 33.3% | 6.2 | 5.0 |

### Event-Tag Analysis (sources: auto_only: 7, none: 14)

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
| event_tags | 0 | 7 | 0 | 0 | 7 | 14 |
| volatility_label | 21 | 0 | 0 | 0 | 21 | 0 |
| intervention_risk | 21 | 0 | 0 | 0 | 21 | 0 |
| failure_reason | 7 | 0 | 0 | 0 | 7 | 14 |

## Annotation-Dependent Analysis

### Intervention Risk

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | low | 3 | 33.3% | - | 17.0 |
| baseline_random_walk | low | 3 | 0.0% | - | 3.1 |
| baseline_simple_technical | low | 3 | 66.7% | - | 26.7 |
| ugh_v2_alpha | low | 3 | 66.7% | 100.0% | 5.7 |
| ugh_v2_beta | low | 3 | 33.3% | 100.0% | 7.9 |
| ugh_v2_delta | low | 3 | 33.3% | 100.0% | 7.3 |
| ugh_v2_gamma | low | 3 | 33.3% | 100.0% | 6.2 |

### Regime Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | trending | 3 | 33.3% | - | 17.0 |
| baseline_random_walk | trending | 3 | 0.0% | - | 3.1 |
| baseline_simple_technical | trending | 3 | 66.7% | - | 26.7 |
| ugh_v2_alpha | trending | 3 | 66.7% | 100.0% | 5.7 |
| ugh_v2_beta | trending | 3 | 33.3% | 100.0% | 7.9 |
| ugh_v2_delta | trending | 3 | 33.3% | 100.0% | 7.3 |
| ugh_v2_gamma | trending | 3 | 33.3% | 100.0% | 6.2 |

### Volatility Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | low | 2 | 50.0% | - | 12.9 |
| baseline_prev_day_direction | normal | 1 | 0.0% | - | 25.2 |
| baseline_random_walk | low | 2 | 0.0% | - | 2.2 |
| baseline_random_walk | normal | 1 | 0.0% | - | 5.0 |
| baseline_simple_technical | low | 2 | 100.0% | - | 24.4 |
| baseline_simple_technical | normal | 1 | 0.0% | - | 31.4 |
| ugh_v2_alpha | low | 2 | 100.0% | 100.0% | 3.1 |
| ugh_v2_alpha | normal | 1 | 0.0% | 100.0% | 11.1 |
| ugh_v2_beta | low | 2 | 50.0% | 100.0% | 5.2 |
| ugh_v2_beta | normal | 1 | 0.0% | 100.0% | 13.2 |
| ugh_v2_delta | low | 2 | 50.0% | 100.0% | 4.8 |
| ugh_v2_delta | normal | 1 | 0.0% | 100.0% | 12.3 |
| ugh_v2_gamma | low | 2 | 50.0% | 100.0% | 4.1 |
| ugh_v2_gamma | normal | 1 | 0.0% | 100.0% | 10.6 |

## Provider Health Summary

- **Total runs**: 9
- **Success**: 4
- **Failed**: 0
- **Skipped**: 5
- **Fallback adjustments**: 2
- **Lag occurrences**: 2
- **Providers used**: alpha_vantage (9)

## Notes

- This report is generated from persisted CSV artifacts only.
- No forecast logic was re-executed.
- Core analysis (strategy performance) is always available.
- AI annotations are the primary source for slice analysis.
- Manual annotations are optional compatibility inputs.
