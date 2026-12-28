# FX Daily Report — 2026-12-28

Generated: 2026-12-28T17:56:41Z

## Run Summary

- **as_of_jst**: 2026-12-28T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261228T080000_v1_ff61a988698d0927
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +0.6 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +17.1 | - |
| ugh_v2_alpha | UP | +4.7 | setup |
| ugh_v2_beta | UP | +4.1 | setup |
| ugh_v2_delta | UP | +4.4 | setup |
| ugh_v2_gamma | UP | +4.4 | setup |

## Previous Window Outcome

- **Window**: 2026-12-25T08:00:00+09:00 → 2026-12-28T08:00:00+09:00
- **Direction**: UP
- **Close change**: +0.6 bp
- **OHLC**: O=161.91 H=162.00 L=161.76 C=161.92
- **Range**: 0.24

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | True | - | 9.9 | 9.9 | No |
| baseline_random_walk | False | - | 0.6 | 0.6 | No |
| baseline_simple_technical | True | - | 17.4 | 17.4 | No |
| ugh_v2_alpha | True | True | 5.8 | 5.8 | No |
| ugh_v2_beta | True | True | 6.3 | 6.3 | No |
| ugh_v2_delta | True | True | 6.1 | 6.1 | No |
| ugh_v2_gamma | True | True | 5.3 | 5.3 | No |

## Observation Notes

- UGH direction hit: **True**
- UGH range hit: **True**
- UGH close error: **5.8 bp**
- Baseline direction hits: 2/3
