# FX Daily Report — 2026-12-01

Generated: 2026-12-01T00:10:14Z

## Run Summary

- **as_of_jst**: 2026-12-01T08:00:00+09:00
- **forecast_batch_id**: fb_USDJPY_20261201T080000_v1_72eff8517ec8e826
- **forecast count**: 7
- **outcome recorded**: Yes
- **evaluation count**: 7
- **protocol_version**: v1

## Today's Forecasts

| Strategy | Direction | Expected Change (bp) | Dominant State |
|---|---|---|---|
| baseline_prev_day_direction | UP | +1.3 | - |
| baseline_random_walk | FLAT | +0.0 | - |
| baseline_simple_technical | UP | +25.2 | - |
| ugh_v2_alpha | UP | +5.4 | setup |
| ugh_v2_beta | UP | +4.8 | setup |
| ugh_v2_delta | UP | +5.1 | setup |
| ugh_v2_gamma | UP | +5.1 | setup |

## Previous Window Outcome

- **Window**: 2026-11-30T08:00:00+09:00 → 2026-12-01T08:00:00+09:00
- **Direction**: UP
- **Close change**: +1.3 bp
- **OHLC**: O=159.57 H=159.78 L=159.36 C=159.59
- **Range**: 0.42

## Evaluation Comparison

| Strategy | Dir Hit | Range Hit | Close Err (bp) | Magnitude Err (bp) | Disconfirmer |
|---|---|---|---|---|---|
| baseline_prev_day_direction | True | - | 17.6 | 17.6 | No |
| baseline_random_walk | False | - | 1.3 | 1.3 | No |
| baseline_simple_technical | True | - | 25.5 | 25.5 | No |
| ugh_v2_alpha | True | True | 5.5 | 5.5 | No |
| ugh_v2_beta | True | True | 7.3 | 7.3 | No |
| ugh_v2_delta | True | True | 6.5 | 6.5 | No |
| ugh_v2_gamma | True | True | 5.0 | 5.0 | No |

## Observation Notes

- UGH direction hit: **True**
- UGH range hit: **True**
- UGH close error: **5.5 bp**
- Baseline direction hits: 2/3
