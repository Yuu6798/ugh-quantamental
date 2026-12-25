# FX Daily Report — 2026-12-25

Generated: 2026-12-25T17:51:57Z

## Run Summary

- **as_of_jst**: 2026-12-25T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261225T080000_v1_151c0561a190e3bc
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +10.5 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +18.0 | - |
| ugh_v2_alpha | UP | +6.4 | setup |
| ugh_v2_beta | UP | +6.9 | setup |
| ugh_v2_delta | UP | +6.7 | setup |
| ugh_v2_gamma | UP | +5.9 | setup |

## Previous Window Outcome

- **Window**: 2026-12-24T08:00:00+09:00 → 2026-12-25T08:00:00+09:00
- **Direction**: UP
- **Close change**: +10.5 bp
- **OHLC**: O=161.77 H=162.03 L=161.71 C=161.94
- **Range**: 0.32

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | True | - | 5.6 | 5.6 | No |
| baseline_random_walk | False | - | 10.5 | 10.5 | No |
| baseline_simple_technical | True | - | 7.1 | 7.1 | No |
| ugh_v2_alpha | True | True | 5.3 | 5.3 | No |
| ugh_v2_beta | True | True | 3.7 | 3.7 | No |
| ugh_v2_delta | True | True | 4.3 | 4.3 | No |
| ugh_v2_gamma | True | True | 5.6 | 5.6 | No |

## Observation Notes

- UGH direction hit: **True**
- UGH range hit: **True**
- UGH close error: **5.3 bp**
- Baseline direction hits: 2/3
