# FX Daily Report — 2026-12-03

Generated: 2026-12-03T09:12:07Z

## Run Summary

- **as_of_jst**: 2026-12-03T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261203T080000_v1_a044d83c23e25afa
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | FLAT | +0.0 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +25.9 | - |
| ugh_v2_alpha | UP | +7.1 | setup |
| ugh_v2_beta | UP | +5.3 | setup |
| ugh_v2_delta | UP | +6.1 | setup |
| ugh_v2_gamma | UP | +6.8 | setup |

## Previous Window Outcome

- **Window**: 2026-12-02T08:00:00+09:00 → 2026-12-03T08:00:00+09:00
- **Direction**: FLAT
- **Close change**: +0.0 bp
- **OHLC**: O=160.82 H=161.47 L=160.47 C=160.82
- **Range**: 1.00

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | False | - | 75.2 | 75.2 | No |
| baseline_random_walk | True | - | 0.0 | 0.0 | No |
| baseline_simple_technical | False | - | 26.7 | 26.7 | No |
| ugh_v2_alpha | False | True | 8.7 | 8.7 | No |
| ugh_v2_beta | False | True | 10.7 | 10.7 | No |
| ugh_v2_delta | False | True | 9.7 | 9.7 | No |
| ugh_v2_gamma | False | True | 8.0 | 8.0 | No |

## Observation Notes

- UGH direction hit: **False**
- UGH range hit: **True**
- UGH close error: **8.7 bp**
- Baseline direction hits: 1/3
