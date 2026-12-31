# FX Daily Report — 2026-12-31

Generated: 2026-12-31T18:53:52Z

## Run Summary

- **as_of_jst**: 2026-12-31T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261231T080000_v1_556cc36ab038c0e5
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | DOWN | -20.3 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +17.1 | - |
| ugh_v2_alpha | FLAT | +0.0 | failure |
| ugh_v2_beta | FLAT | +0.0 | failure |
| ugh_v2_delta | FLAT | +0.0 | failure |
| ugh_v2_gamma | FLAT | +0.0 | failure |

## Previous Window Outcome

- **Window**: 2026-12-30T08:00:00+09:00 → 2026-12-31T08:00:00+09:00
- **Direction**: DOWN
- **Close change**: -20.3 bp
- **OHLC**: O=162.77 H=162.79 L=162.03 C=162.44
- **Range**: 0.76

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | False | - | 22.7 | 17.8 | No |
| baseline_random_walk | False | - | 20.3 | 20.3 | No |
| baseline_simple_technical | False | - | 36.3 | 4.2 | No |
| ugh_v2_alpha | False | True | 26.0 | 14.6 | No |
| ugh_v2_beta | False | True | 25.2 | 15.4 | No |
| ugh_v2_delta | False | True | 25.5 | 15.1 | No |
| ugh_v2_gamma | False | True | 25.6 | 15.0 | No |

## Observation Notes

- UGH direction hit: **False**
- UGH range hit: **True**
- UGH close error: **26.0 bp**
- Baseline direction hits: 0/3
