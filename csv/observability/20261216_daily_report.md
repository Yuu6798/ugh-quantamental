# FX Daily Report — 2026-12-16

Generated: 2026-12-16T01:24:52Z

## Run Summary

- **as_of_jst**: 2026-12-16T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261216T080000_v1_bb103ab1ca7ae5d0
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | DOWN | -2.5 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +20.2 | - |
| ugh_v2_alpha | UP | +6.7 | setup |
| ugh_v2_beta | UP | +4.3 | setup |
| ugh_v2_delta | UP | +5.5 | setup |
| ugh_v2_gamma | UP | +6.4 | setup |

## Previous Window Outcome

- **Window**: 2026-12-15T08:00:00+09:00 → 2026-12-16T08:00:00+09:00
- **Direction**: DOWN
- **Close change**: -2.5 bp
- **OHLC**: O=161.84 H=162.13 L=161.65 C=161.80
- **Range**: 0.48

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | False | - | 31.6 | 26.7 | No |
| baseline_random_walk | False | - | 2.5 | 2.5 | No |
| baseline_simple_technical | False | - | 22.8 | 17.8 | No |
| ugh_v2_alpha | False | True | 14.4 | 9.5 | No |
| ugh_v2_beta | False | True | 14.9 | 10.0 | No |
| ugh_v2_delta | False | True | 14.6 | 9.7 | No |
| ugh_v2_gamma | False | True | 13.9 | 8.9 | No |

## Observation Notes

- UGH direction hit: **False**
- UGH range hit: **True**
- UGH close error: **14.4 bp**
- Baseline direction hits: 0/3
