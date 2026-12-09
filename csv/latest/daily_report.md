# FX Daily Report — 2026-12-09

Generated: 2026-12-09T22:34:18Z

## Run Summary

- **as_of_jst**: 2026-12-09T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261209T080000_v1_0b76f1770e4a5d98
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +23.1 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +19.9 | - |
| ugh_v2_alpha | UP | +7.9 | fire |
| ugh_v2_beta | UP | +9.5 | fire |
| ugh_v2_delta | UP | +9.0 | fire |
| ugh_v2_gamma | UP | +7.5 | fire |

## Previous Window Outcome

- **Window**: 2026-12-08T08:00:00+09:00 → 2026-12-09T08:00:00+09:00
- **Direction**: UP
- **Close change**: +23.1 bp
- **OHLC**: O=160.38 H=160.84 L=160.13 C=160.75
- **Range**: 0.71

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | False | - | 43.6 | 2.5 | No |
| baseline_random_walk | False | - | 23.1 | 23.1 | No |
| baseline_simple_technical | True | - | 1.7 | 1.7 | No |
| ugh_v2_alpha | False | True | 23.1 | 23.1 | No |
| ugh_v2_beta | False | True | 23.1 | 23.1 | No |
| ugh_v2_delta | False | True | 23.1 | 23.1 | No |
| ugh_v2_gamma | False | True | 23.1 | 23.1 | No |

## Observation Notes

- UGH direction hit: **False**
- UGH range hit: **True**
- UGH close error: **23.1 bp**
- Baseline direction hits: 1/3
