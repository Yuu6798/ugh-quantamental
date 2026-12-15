# FX Daily Report — 2026-12-15

Generated: 2026-12-15T08:47:25Z

## Run Summary

- **as_of_jst**: 2026-12-15T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261215T080000_v1_bfc6f2748aeed301
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +29.1 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +20.3 | - |
| ugh_v2_alpha | UP | +12.0 | fire |
| ugh_v2_beta | UP | +12.5 | fire |
| ugh_v2_delta | UP | +12.2 | fire |
| ugh_v2_gamma | UP | +11.4 | fire |

## Previous Window Outcome

- **Window**: 2026-12-14T08:00:00+09:00 → 2026-12-15T08:00:00+09:00
- **Direction**: UP
- **Close change**: +29.1 bp
- **OHLC**: O=161.36 H=161.98 L=161.31 C=161.83
- **Range**: 0.67

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | False | - | 45.2 | 13.0 | No |
| baseline_random_walk | False | - | 29.1 | 29.1 | No |
| baseline_simple_technical | True | - | 9.6 | 9.6 | No |
| ugh_v2_alpha | True | True | 25.7 | 25.7 | No |
| ugh_v2_beta | False | True | 29.1 | 29.1 | No |
| ugh_v2_delta | False | True | 29.1 | 29.1 | No |
| ugh_v2_gamma | False | True | 29.1 | 29.1 | No |

## Observation Notes

- UGH direction hit: **True**
- UGH range hit: **True**
- UGH close error: **25.7 bp**
- Baseline direction hits: 1/3
