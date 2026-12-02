# FX Daily Report — 2026-12-02

Generated: 2026-12-02T04:41:42Z

## Run Summary

- **as_of_jst**: 2026-12-02T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261202T080000_v1_88b4968b2f614445
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +75.2 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +26.7 | - |
| ugh_v2_alpha | UP | +8.7 | setup |
| ugh_v2_beta | UP | +10.7 | setup |
| ugh_v2_delta | UP | +9.7 | setup |
| ugh_v2_gamma | UP | +8.0 | setup |

## Previous Window Outcome

- **Window**: 2026-12-01T08:00:00+09:00 → 2026-12-02T08:00:00+09:00
- **Direction**: UP
- **Close change**: +75.2 bp
- **OHLC**: O=159.61 H=160.89 L=159.48 C=160.81
- **Range**: 1.41

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | True | - | 73.9 | 73.9 | No |
| baseline_random_walk | False | - | 75.2 | 75.2 | No |
| baseline_simple_technical | True | - | 49.9 | 49.9 | No |
| ugh_v2_alpha | True | False | 69.8 | 69.8 | No |
| ugh_v2_beta | True | False | 70.4 | 70.4 | No |
| ugh_v2_delta | True | False | 70.1 | 70.1 | No |
| ugh_v2_gamma | True | False | 70.1 | 70.1 | No |

## Observation Notes

- UGH direction hit: **True**
- UGH range hit: **False**
- UGH close error: **69.8 bp**
- Baseline direction hits: 2/3
