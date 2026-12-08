# FX Daily Report — 2026-12-08

Generated: 2026-12-08T00:37:19Z

## Run Summary

- **as_of_jst**: 2026-12-08T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261208T080000_v1_ef645a7744bb45ff
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | DOWN | -20.5 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +21.4 | - |
| ugh_v2_alpha | FLAT | +0.0 | failure |
| ugh_v2_beta | FLAT | +0.0 | failure |
| ugh_v2_delta | FLAT | +0.0 | failure |
| ugh_v2_gamma | FLAT | +0.0 | failure |

## Previous Window Outcome

- **Window**: 2026-12-07T08:00:00+09:00 → 2026-12-08T08:00:00+09:00
- **Direction**: DOWN
- **Close change**: -20.5 bp
- **OHLC**: O=160.68 H=160.98 L=160.20 C=160.35
- **Range**: 0.78

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | True | - | 13.1 | 13.1 | No |
| baseline_random_walk | False | - | 20.5 | 20.5 | No |
| baseline_simple_technical | False | - | 42.2 | 1.1 | No |
| ugh_v2_alpha | False | True | 26.2 | 14.9 | No |
| ugh_v2_beta | False | True | 20.5 | 20.5 | No |
| ugh_v2_delta | False | True | 24.6 | 16.4 | No |
| ugh_v2_gamma | False | True | 26.0 | 15.1 | No |

## Observation Notes

- UGH direction hit: **False**
- UGH range hit: **True**
- UGH close error: **26.2 bp**
- Baseline direction hits: 1/3
