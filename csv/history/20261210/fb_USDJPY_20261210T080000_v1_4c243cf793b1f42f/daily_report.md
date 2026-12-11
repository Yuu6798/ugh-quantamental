# FX Daily Report — 2026-12-10

Generated: 2026-12-11T00:22:49Z

## Run Summary

- **as_of_jst**: 2026-12-10T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261210T080000_v1_4c243cf793b1f42f
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +22.4 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +17.8 | - |
| ugh_v2_alpha | UP | +7.8 | fire |
| ugh_v2_beta | UP | +9.1 | fire |
| ugh_v2_delta | UP | +8.6 | fire |
| ugh_v2_gamma | UP | +7.5 | fire |

## Previous Window Outcome

- **Window**: 2026-12-09T08:00:00+09:00 → 2026-12-10T08:00:00+09:00
- **Direction**: UP
- **Close change**: +22.4 bp
- **OHLC**: O=160.66 H=161.68 L=160.65 C=161.02
- **Range**: 1.03

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | True | - | 0.7 | 0.7 | No |
| baseline_random_walk | False | - | 22.4 | 22.4 | No |
| baseline_simple_technical | True | - | 2.5 | 2.5 | No |
| ugh_v2_alpha | True | True | 14.5 | 14.5 | No |
| ugh_v2_beta | True | True | 12.9 | 12.9 | No |
| ugh_v2_delta | True | True | 13.4 | 13.4 | No |
| ugh_v2_gamma | True | True | 14.9 | 14.9 | No |

## Observation Notes

- UGH direction hit: **True**
- UGH range hit: **True**
- UGH close error: **14.5 bp**
- Baseline direction hits: 2/3
