# FX Daily Report — 2026-12-18

Generated: 2026-12-18T11:29:07Z

## Run Summary

- **as_of_jst**: 2026-12-18T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261218T080000_v1_c3ef4d3607d643a5
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | DOWN | -36.4 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +22.1 | - |
| ugh_v2_alpha | UP | +4.2 | failure |
| ugh_v2_beta | FLAT | +0.0 | failure |
| ugh_v2_delta | FLAT | +0.0 | failure |
| ugh_v2_gamma | UP | +4.1 | failure |

## Previous Window Outcome

- **Window**: 2026-12-17T08:00:00+09:00 → 2026-12-18T08:00:00+09:00
- **Direction**: DOWN
- **Close change**: -36.4 bp
- **OHLC**: O=162.10 H=162.25 L=161.04 C=161.51
- **Range**: 1.21

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | False | - | 61.7 | 11.1 | No |
| baseline_random_walk | False | - | 36.4 | 36.4 | No |
| baseline_simple_technical | False | - | 57.8 | 15.0 | No |
| ugh_v2_alpha | False | True | 48.9 | 23.9 | No |
| ugh_v2_beta | False | True | 49.5 | 23.3 | No |
| ugh_v2_delta | False | True | 49.4 | 23.4 | No |
| ugh_v2_gamma | False | True | 48.1 | 24.7 | No |

## Observation Notes

- UGH direction hit: **False**
- UGH range hit: **True**
- UGH close error: **48.9 bp**
- Baseline direction hits: 0/3
