# FX Daily Report — 2026-12-07

Generated: 2026-12-07T20:52:26Z

## Run Summary

- **as_of_jst**: 2026-12-07T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261207T080000_v1_4fa2b7a6143abbc9
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | DOWN | -7.5 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +21.6 | - |
| ugh_v2_alpha | UP | +5.6 | setup |
| ugh_v2_beta | FLAT | +0.0 | setup |
| ugh_v2_delta | UP | +4.1 | setup |
| ugh_v2_gamma | UP | +5.4 | setup |

## Previous Window Outcome

- **Window**: 2026-12-04T08:00:00+09:00 → 2026-12-07T08:00:00+09:00
- **Direction**: DOWN
- **Close change**: -7.5 bp
- **OHLC**: O=160.82 H=161.16 L=160.37 C=160.70
- **Range**: 0.79

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | False | - | 9.3 | 5.6 | No |
| baseline_random_walk | False | - | 7.5 | 7.5 | No |
| baseline_simple_technical | False | - | 31.2 | 16.3 | No |
| ugh_v2_alpha | False | True | 15.4 | 0.5 | No |
| ugh_v2_beta | False | True | 13.5 | 1.4 | No |
| ugh_v2_delta | False | True | 14.3 | 0.6 | No |
| ugh_v2_gamma | False | True | 15.1 | 0.1 | No |

## Observation Notes

- UGH direction hit: **False**
- UGH range hit: **True**
- UGH close error: **15.4 bp**
- Baseline direction hits: 0/3
