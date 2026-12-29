# FX Daily Report — 2026-12-29

Generated: 2026-12-29T13:46:35Z

## Run Summary

- **as_of_jst**: 2026-12-29T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261229T080000_v1_8b87a7f236426b1c
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +53.1 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +19.7 | - |
| ugh_v2_alpha | UP | +7.7 | setup |
| ugh_v2_beta | UP | +9.1 | setup |
| ugh_v2_delta | UP | +8.4 | setup |
| ugh_v2_gamma | UP | +7.1 | setup |

## Previous Window Outcome

- **Window**: 2026-12-28T08:00:00+09:00 → 2026-12-29T08:00:00+09:00
- **Direction**: UP
- **Close change**: +53.1 bp
- **OHLC**: O=161.89 H=162.90 L=161.84 C=162.75
- **Range**: 1.06

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | True | - | 52.5 | 52.5 | No |
| baseline_random_walk | False | - | 53.1 | 53.1 | No |
| baseline_simple_technical | True | - | 36.0 | 36.0 | No |
| ugh_v2_alpha | True | True | 48.4 | 48.4 | No |
| ugh_v2_beta | True | True | 49.0 | 49.0 | No |
| ugh_v2_delta | True | True | 48.7 | 48.7 | No |
| ugh_v2_gamma | True | True | 48.7 | 48.7 | No |

## Observation Notes

- UGH direction hit: **True**
- UGH range hit: **True**
- UGH close error: **48.4 bp**
- Baseline direction hits: 2/3
