# FX Daily Report — 2026-12-14

Generated: 2026-12-14T23:00:40Z

## Run Summary

- **as_of_jst**: 2026-12-14T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261214T080000_v1_7de6553110bc0d9d
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | DOWN | -16.1 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +19.5 | - |
| ugh_v2_alpha | UP | +3.4 | setup |
| ugh_v2_beta | FLAT | +0.0 | setup |
| ugh_v2_delta | FLAT | +0.0 | setup |
| ugh_v2_gamma | FLAT | +0.0 | setup |

## Previous Window Outcome

- **Window**: 2026-12-11T08:00:00+09:00 → 2026-12-14T08:00:00+09:00
- **Direction**: DOWN
- **Close change**: -16.1 bp
- **OHLC**: O=161.64 H=161.70 L=160.94 C=161.38
- **Range**: 0.76

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | False | - | 50.2 | 18.1 | No |
| baseline_random_walk | False | - | 16.1 | 16.1 | No |
| baseline_simple_technical | False | - | 35.4 | 3.2 | No |
| ugh_v2_alpha | False | True | 24.8 | 7.4 | No |
| ugh_v2_beta | False | True | 25.9 | 6.2 | No |
| ugh_v2_delta | False | True | 25.5 | 6.7 | No |
| ugh_v2_gamma | False | True | 24.4 | 7.7 | No |

## Observation Notes

- UGH direction hit: **False**
- UGH range hit: **True**
- UGH close error: **24.8 bp**
- Baseline direction hits: 0/3
