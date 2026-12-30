# FX Daily Report — 2026-12-30

Generated: 2026-12-30T12:58:58Z

## Run Summary

- **as_of_jst**: 2026-12-30T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261230T080000_v1_a045f56968561dd3
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +2.5 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +16.0 | - |
| ugh_v2_alpha | UP | +5.7 | setup |
| ugh_v2_beta | UP | +4.9 | setup |
| ugh_v2_delta | UP | +5.2 | setup |
| ugh_v2_gamma | UP | +5.3 | setup |

## Previous Window Outcome

- **Window**: 2026-12-29T08:00:00+09:00 → 2026-12-30T08:00:00+09:00
- **Direction**: UP
- **Close change**: +2.5 bp
- **OHLC**: O=162.72 H=162.84 L=162.53 C=162.76
- **Range**: 0.31

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | True | - | 50.7 | 50.7 | No |
| baseline_random_walk | False | - | 2.5 | 2.5 | No |
| baseline_simple_technical | True | - | 17.2 | 17.2 | No |
| ugh_v2_alpha | True | True | 5.3 | 5.3 | No |
| ugh_v2_beta | True | True | 6.6 | 6.6 | No |
| ugh_v2_delta | True | True | 5.9 | 5.9 | No |
| ugh_v2_gamma | True | True | 4.6 | 4.6 | No |

## Observation Notes

- UGH direction hit: **True**
- UGH range hit: **True**
- UGH close error: **5.3 bp**
- Baseline direction hits: 2/3
