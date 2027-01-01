# FX Daily Report — 2027-01-01

Generated: 2027-01-01T18:56:19Z

## Run Summary

- **as_of_jst**: 2027-01-01T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20270101T080000_v1_6745afed9b8d53ec
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +32.0 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +18.6 | - |
| ugh_v2_alpha | UP | +8.4 | fire |
| ugh_v2_beta | UP | +9.5 | fire |
| ugh_v2_delta | UP | +9.0 | fire |
| ugh_v2_gamma | UP | +7.9 | fire |

## Previous Window Outcome

- **Window**: 2026-12-31T08:00:00+09:00 → 2027-01-01T08:00:00+09:00
- **Direction**: UP
- **Close change**: +32.0 bp
- **OHLC**: O=162.45 H=162.99 L=162.20 C=162.97
- **Range**: 0.79

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | False | - | 52.3 | 11.7 | No |
| baseline_random_walk | False | - | 32.0 | 32.0 | No |
| baseline_simple_technical | True | - | 15.0 | 15.0 | No |
| ugh_v2_alpha | False | True | 32.0 | 32.0 | No |
| ugh_v2_beta | False | True | 32.0 | 32.0 | No |
| ugh_v2_delta | False | True | 32.0 | 32.0 | No |
| ugh_v2_gamma | False | True | 32.0 | 32.0 | No |

## Observation Notes

- UGH direction hit: **False**
- UGH range hit: **True**
- UGH close error: **32.0 bp**
- Baseline direction hits: 1/3
