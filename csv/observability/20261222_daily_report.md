# FX Daily Report — 2026-12-22

Generated: 2026-12-22T15:06:45Z

## Run Summary

- **as_of_jst**: 2026-12-22T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261222T080000_v1_b7054a08e1f5f096
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | DOWN | -0.6 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +17.8 | - |
| ugh_v2_alpha | UP | +5.4 | setup |
| ugh_v2_beta | UP | +3.7 | setup |
| ugh_v2_delta | UP | +4.6 | setup |
| ugh_v2_gamma | UP | +5.2 | setup |

## Previous Window Outcome

- **Window**: 2026-12-21T08:00:00+09:00 → 2026-12-22T08:00:00+09:00
- **Direction**: DOWN
- **Close change**: -0.6 bp
- **OHLC**: O=161.66 H=161.93 L=161.40 C=161.65
- **Range**: 0.53

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | False | - | 14.2 | 13.0 | No |
| baseline_random_walk | False | - | 0.6 | 0.6 | No |
| baseline_simple_technical | False | - | 19.8 | 18.5 | No |
| ugh_v2_alpha | False | True | 10.5 | 9.2 | No |
| ugh_v2_beta | False | True | 10.5 | 9.2 | No |
| ugh_v2_delta | False | True | 10.6 | 9.4 | No |
| ugh_v2_gamma | False | True | 10.0 | 8.7 | No |

## Observation Notes

- UGH direction hit: **False**
- UGH range hit: **True**
- UGH close error: **10.5 bp**
- Baseline direction hits: 0/3
