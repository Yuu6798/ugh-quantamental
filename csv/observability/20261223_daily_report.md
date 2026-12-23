# FX Daily Report — 2026-12-23

Generated: 2026-12-23T14:58:55Z

## Run Summary

- **as_of_jst**: 2026-12-23T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261223T080000_v1_3f6302ade907b204
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +5.0 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +17.1 | - |
| ugh_v2_alpha | UP | +4.9 | setup |
| ugh_v2_beta | UP | +4.5 | setup |
| ugh_v2_delta | UP | +4.9 | setup |
| ugh_v2_gamma | UP | +4.7 | setup |

## Previous Window Outcome

- **Window**: 2026-12-22T08:00:00+09:00 → 2026-12-23T08:00:00+09:00
- **Direction**: UP
- **Close change**: +5.0 bp
- **OHLC**: O=161.59 H=161.80 L=161.34 C=161.67
- **Range**: 0.46

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | False | - | 5.6 | 4.3 | No |
| baseline_random_walk | False | - | 5.0 | 5.0 | No |
| baseline_simple_technical | True | - | 12.9 | 12.9 | No |
| ugh_v2_alpha | True | True | 0.5 | 0.5 | No |
| ugh_v2_beta | True | True | 1.2 | 1.2 | No |
| ugh_v2_delta | True | True | 0.3 | 0.3 | No |
| ugh_v2_gamma | True | True | 0.2 | 0.2 | No |

## Observation Notes

- UGH direction hit: **True**
- UGH range hit: **True**
- UGH close error: **0.5 bp**
- Baseline direction hits: 1/3
