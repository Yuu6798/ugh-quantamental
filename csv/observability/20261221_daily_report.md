# FX Daily Report — 2026-12-21

Generated: 2026-12-21T16:57:48Z

## Run Summary

- **as_of_jst**: 2026-12-21T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261221T080000_v1_ac9874f4ba4d3d23
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +13.6 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +19.2 | - |
| ugh_v2_alpha | UP | +9.8 | setup |
| ugh_v2_beta | UP | +9.9 | setup |
| ugh_v2_delta | UP | +10.0 | setup |
| ugh_v2_gamma | UP | +9.3 | setup |

## Previous Window Outcome

- **Window**: 2026-12-18T08:00:00+09:00 → 2026-12-21T08:00:00+09:00
- **Direction**: UP
- **Close change**: +13.6 bp
- **OHLC**: O=161.56 H=161.87 L=160.76 C=161.78
- **Range**: 1.11

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | False | - | 50.0 | 22.8 | No |
| baseline_random_walk | False | - | 13.6 | 13.6 | No |
| baseline_simple_technical | True | - | 8.5 | 8.5 | No |
| ugh_v2_alpha | True | True | 9.4 | 9.4 | No |
| ugh_v2_beta | False | True | 13.6 | 13.6 | No |
| ugh_v2_delta | False | True | 13.6 | 13.6 | No |
| ugh_v2_gamma | True | True | 9.6 | 9.6 | No |

## Observation Notes

- UGH direction hit: **True**
- UGH range hit: **True**
- UGH close error: **9.4 bp**
- Baseline direction hits: 1/3
