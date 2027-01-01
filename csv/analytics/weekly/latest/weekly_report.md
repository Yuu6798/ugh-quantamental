# FX Weekly Report v2 — 20261228 to 20270101

Generated: 2027-01-01T18:56:19Z
Report date (JST): 2027-01-02T08:00:00+09:00
Business days: 5
Total observations: 28
Core analysis ready: Yes
Annotated analysis ready: Yes

## Core Analysis

### Strategy Performance

| Strategy | Obs | Dir Hit | Dir Rate | Range Rate | State Persist | State Correct | Mean Err (bp) | Median Err (bp) |
|---|---|---|---|---|---|---|---|---|
| baseline_prev_day_direction | 4 | 2 | 50.0% | - | - | - | 44.5 | 51.5 |
| baseline_random_walk | 4 | 0 | 0.0% | - | - | - | 27.0 | 26.1 |
| baseline_simple_technical | 4 | 3 | 75.0% | - | - | - | 26.1 | 26.6 |
| ugh_v2_alpha | 4 | 2 | 50.0% | 100.0% | 50.0% | 25.0% | 27.9 | 29.0 |
| ugh_v2_beta | 4 | 2 | 50.0% | 100.0% | 50.0% | 25.0% | 28.2 | 28.6 |
| ugh_v2_delta | 4 | 2 | 50.0% | 100.0% | 50.0% | 25.0% | 28.0 | 28.7 |
| ugh_v2_gamma | 4 | 2 | 50.0% | 100.0% | 50.0% | 25.0% | 27.7 | 28.8 |

### Event-Tag Analysis (sources: auto_only: 7, none: 21)

| Strategy | Tag | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | month_end | 1 | 0.0% | - | 52.3 |
| baseline_prev_day_direction | quarter_end | 1 | 0.0% | - | 52.3 |
| baseline_random_walk | month_end | 1 | 0.0% | - | 32.0 |
| baseline_random_walk | quarter_end | 1 | 0.0% | - | 32.0 |
| baseline_simple_technical | month_end | 1 | 100.0% | - | 14.9 |
| baseline_simple_technical | quarter_end | 1 | 100.0% | - | 14.9 |
| ugh_v2_alpha | month_end | 1 | 0.0% | 100.0% | 32.0 |
| ugh_v2_alpha | quarter_end | 1 | 0.0% | 100.0% | 32.0 |
| ugh_v2_beta | month_end | 1 | 0.0% | 100.0% | 32.0 |
| ugh_v2_beta | quarter_end | 1 | 0.0% | 100.0% | 32.0 |
| ugh_v2_delta | month_end | 1 | 0.0% | 100.0% | 32.0 |
| ugh_v2_delta | quarter_end | 1 | 0.0% | 100.0% | 32.0 |
| ugh_v2_gamma | month_end | 1 | 0.0% | 100.0% | 32.0 |
| ugh_v2_gamma | quarter_end | 1 | 0.0% | 100.0% | 32.0 |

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
| event_tags | 0 | 7 | 0 | 0 | 7 | 21 |
| volatility_label | 28 | 0 | 0 | 0 | 28 | 0 |
| intervention_risk | 28 | 0 | 0 | 0 | 28 | 0 |
| failure_reason | 8 | 0 | 0 | 0 | 8 | 20 |

## Annotation-Dependent Analysis

### Intervention Risk

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | low | 3 | 33.3% | - | 41.9 |
| baseline_prev_day_direction | medium | 1 | 100.0% | - | 52.5 |
| baseline_random_walk | low | 3 | 0.0% | - | 18.2 |
| baseline_random_walk | medium | 1 | 0.0% | - | 53.1 |
| baseline_simple_technical | low | 3 | 66.7% | - | 22.8 |
| baseline_simple_technical | medium | 1 | 100.0% | - | 36.0 |
| ugh_v2_alpha | low | 3 | 33.3% | 100.0% | 21.1 |
| ugh_v2_alpha | medium | 1 | 100.0% | 100.0% | 48.4 |
| ugh_v2_beta | low | 3 | 33.3% | 100.0% | 21.3 |
| ugh_v2_beta | medium | 1 | 100.0% | 100.0% | 49.0 |
| ugh_v2_delta | low | 3 | 33.3% | 100.0% | 21.1 |
| ugh_v2_delta | medium | 1 | 100.0% | 100.0% | 48.7 |
| ugh_v2_gamma | low | 3 | 33.3% | 100.0% | 20.7 |
| ugh_v2_gamma | medium | 1 | 100.0% | 100.0% | 48.7 |

### Regime Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | trending | 4 | 50.0% | - | 44.5 |
| baseline_random_walk | trending | 4 | 0.0% | - | 27.0 |
| baseline_simple_technical | trending | 4 | 75.0% | - | 26.1 |
| ugh_v2_alpha | trending | 4 | 50.0% | 100.0% | 27.9 |
| ugh_v2_beta | trending | 4 | 50.0% | 100.0% | 28.2 |
| ugh_v2_delta | trending | 4 | 50.0% | 100.0% | 28.0 |
| ugh_v2_gamma | trending | 4 | 50.0% | 100.0% | 27.7 |

### Volatility Label

| Strategy | Label | Obs | Dir Rate | Range Rate | Mean Err (bp) |
|---|---|---|---|---|---|
| baseline_prev_day_direction | high | 2 | 50.0% | - | 37.6 |
| baseline_prev_day_direction | normal | 2 | 50.0% | - | 51.5 |
| baseline_random_walk | high | 2 | 0.0% | - | 36.7 |
| baseline_random_walk | normal | 2 | 0.0% | - | 17.2 |
| baseline_simple_technical | high | 2 | 50.0% | - | 36.2 |
| baseline_simple_technical | normal | 2 | 100.0% | - | 16.1 |
| ugh_v2_alpha | high | 2 | 50.0% | 100.0% | 37.2 |
| ugh_v2_alpha | normal | 2 | 50.0% | 100.0% | 18.6 |
| ugh_v2_beta | high | 2 | 50.0% | 100.0% | 37.1 |
| ugh_v2_beta | normal | 2 | 50.0% | 100.0% | 19.3 |
| ugh_v2_delta | high | 2 | 50.0% | 100.0% | 37.1 |
| ugh_v2_delta | normal | 2 | 50.0% | 100.0% | 19.0 |
| ugh_v2_gamma | high | 2 | 50.0% | 100.0% | 37.2 |
| ugh_v2_gamma | normal | 2 | 50.0% | 100.0% | 18.3 |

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
