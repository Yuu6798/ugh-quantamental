# FX Daily Report — 2026-12-24

Generated: 2026-12-24T17:50:16Z

## Run Summary

- **as_of_jst**: 2026-12-24T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261224T080000_v1_e286c4aedad77ede
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +16.1 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +17.6 | - |
| ugh_v2_alpha | UP | +5.2 | setup |
| ugh_v2_beta | UP | +6.8 | setup |
| ugh_v2_delta | UP | +6.2 | setup |
| ugh_v2_gamma | UP | +4.9 | setup |

## Previous Window Outcome

- **Window**: 2026-12-23T08:00:00+09:00 → 2026-12-24T08:00:00+09:00
- **Direction**: UP
- **Close change**: +16.1 bp
- **OHLC**: O=161.57 H=161.94 L=161.49 C=161.83
- **Range**: 0.45

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | True | - | 11.1 | 11.1 | No |
| baseline_random_walk | False | - | 16.1 | 16.1 | No |
| baseline_simple_technical | True | - | 1.0 | 1.0 | No |
| ugh_v2_alpha | True | True | 11.2 | 11.2 | No |
| ugh_v2_beta | True | True | 11.6 | 11.6 | No |
| ugh_v2_delta | True | True | 11.2 | 11.2 | No |
| ugh_v2_gamma | True | True | 11.4 | 11.4 | No |

## Observation Notes

- UGH direction hit: **True**
- UGH range hit: **True**
- UGH close error: **11.2 bp**
- Baseline direction hits: 2/3
