# FX Daily Report — 2026-12-17

Generated: 2026-12-17T11:48:28Z

## Run Summary

- **as_of_jst**: 2026-12-17T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261217T080000_v1_4ab03f8aead3d5f2
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +25.3 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +21.4 | - |
| ugh_v2_alpha | UP | +12.5 | fire |
| ugh_v2_beta | UP | +13.1 | fire |
| ugh_v2_delta | UP | +13.0 | fire |
| ugh_v2_gamma | UP | +11.7 | fire |

## Previous Window Outcome

- **Window**: 2026-12-16T08:00:00+09:00 → 2026-12-17T08:00:00+09:00
- **Direction**: UP
- **Close change**: +25.3 bp
- **OHLC**: O=161.81 H=162.26 L=161.66 C=162.22
- **Range**: 0.60

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | False | - | 27.8 | 22.9 | No |
| baseline_random_walk | False | - | 25.3 | 25.3 | No |
| baseline_simple_technical | True | - | 5.2 | 5.2 | No |
| ugh_v2_alpha | True | True | 18.7 | 18.7 | No |
| ugh_v2_beta | True | True | 21.1 | 21.1 | No |
| ugh_v2_delta | True | True | 19.9 | 19.9 | No |
| ugh_v2_gamma | True | True | 19.0 | 19.0 | No |

## Observation Notes

- UGH direction hit: **True**
- UGH range hit: **True**
- UGH close error: **18.7 bp**
- Baseline direction hits: 1/3
