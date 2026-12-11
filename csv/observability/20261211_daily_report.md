# FX Daily Report — 2026-12-11

Generated: 2026-12-11T22:10:22Z

## Run Summary

- **as_of_jst**: 2026-12-11T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261211T080000_v1_b06e85a7035f7f31
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +34.1 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +19.3 | - |
| ugh_v2_alpha | UP | +8.7 | fire |
| ugh_v2_beta | UP | +9.9 | fire |
| ugh_v2_delta | UP | +9.4 | fire |
| ugh_v2_gamma | UP | +8.3 | fire |

## Previous Window Outcome

- **Window**: 2026-12-10T08:00:00+09:00 → 2026-12-11T08:00:00+09:00
- **Direction**: UP
- **Close change**: +34.1 bp
- **OHLC**: O=161.06 H=161.73 L=160.72 C=161.61
- **Range**: 1.01

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | True | - | 11.7 | 11.7 | No |
| baseline_random_walk | False | - | 34.1 | 34.1 | No |
| baseline_simple_technical | True | - | 16.3 | 16.3 | No |
| ugh_v2_alpha | True | True | 26.3 | 26.3 | No |
| ugh_v2_beta | True | True | 25.1 | 25.1 | No |
| ugh_v2_delta | True | True | 25.6 | 25.6 | No |
| ugh_v2_gamma | True | True | 26.7 | 26.7 | No |

## Observation Notes

- UGH direction hit: **True**
- UGH range hit: **True**
- UGH close error: **26.3 bp**
- Baseline direction hits: 2/3
