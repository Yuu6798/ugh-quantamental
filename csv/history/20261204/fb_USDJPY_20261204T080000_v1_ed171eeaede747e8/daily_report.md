# FX Daily Report — 2026-12-04

Generated: 2026-12-04T16:05:50Z

## Run Summary

- **as_of_jst**: 2026-12-04T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261204T080000_v1_ed171eeaede747e8
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +1.9 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +23.7 | - |
| ugh_v2_alpha | UP | +8.0 | setup |
| ugh_v2_beta | UP | +6.0 | setup |
| ugh_v2_delta | UP | +6.8 | setup |
| ugh_v2_gamma | UP | +7.6 | setup |

## Previous Window Outcome

- **Window**: 2026-12-03T08:00:00+09:00 → 2026-12-04T08:00:00+09:00
- **Direction**: UP
- **Close change**: +1.9 bp
- **OHLC**: O=160.84 H=161.04 L=160.16 C=160.87
- **Range**: 0.88

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | False | - | 1.9 | 1.9 | No |
| baseline_random_walk | False | - | 1.9 | 1.9 | No |
| baseline_simple_technical | True | - | 24.1 | 24.1 | No |
| ugh_v2_alpha | True | True | 5.3 | 5.3 | No |
| ugh_v2_beta | True | True | 3.5 | 3.5 | No |
| ugh_v2_delta | True | True | 4.2 | 4.2 | No |
| ugh_v2_gamma | True | True | 4.9 | 4.9 | No |

## Observation Notes

- UGH direction hit: **True**
- UGH range hit: **True**
- UGH close error: **5.3 bp**
- Baseline direction hits: 1/3
