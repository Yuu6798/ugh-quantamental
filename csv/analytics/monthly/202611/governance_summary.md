# FX Monthly Governance Summary v1

**Review month**: 202611
**Overall judgment**: `logic_audit`

## Review Flags

- `regime_direction_collapse`
- `volatility_direction_collapse`

## Baseline Comparison Summary

| Baseline | Dir Delta | Close Err Delta | Mag Err Delta |
|---|---|---|---|
| baseline_random_walk | -0.33 | -1.85 bp | +3.43 bp |
| baseline_prev_day_direction | +0.11 | +13.55 bp | -0.65 bp |
| baseline_simple_technical | +0.22 | +5.74 bp | -0.98 bp |

## Weekly Trends

| Week | Obs | UGH Dir Rate | UGH Mean Err | Prov OK | Prov Fail | Fallback | Ann Cov |
|---|---|---|---|---|---|---|---|
| 20261102-20261106 | 28 | - |  | 5 | 0 | 0 | 100.0% |
| 20261104-20261110 | 35 | - |  | 5 | 0 | 0 | 100.0% |
| 20261109-20261113 | 28 | - |  | 5 | 0 | 0 | 100.0% |
| 20261111-20261117 | 35 | - |  | 5 | 0 | 0 | 100.0% |
| 20261116-20261120 | 28 | - |  | 5 | 0 | 0 | 100.0% |
| 20261118-20261124 | 35 | - |  | 5 | 0 | 2 | 100.0% |
| 20261123-20261127 | 21 | - |  | 4 | 0 | 4 | 100.0% |
| 20261125-20261201 | 21 | - |  | 4 | 0 | 2 | 100.0% |

## Logic Audit Candidates

- regime-stratified direction logic
- volatility-stratified direction logic

## Change Candidates

| ID | Category | Rationale | Status |
|---|---|---|---|
| CC-001 | logic_audit | UGH direction rate collapsed below 40% in confirmed regime slice(s): trending... | proposed |
| CC-002 | logic_audit | UGH direction rate collapsed below 40% in confirmed volatility slice(s): norm... | proposed |

## Version Decision

- **Update performed**: False
- **Unchanged**: theory_version, engine_version, schema_version, protocol_version
- **Note**: Version updates require human decision after logic audit investigation. This record is auto-generated; update fields manually if a version promotion is approved.

## Final Recommendation

> Review direction logic per regime — a confirmed regime slice collapsed despite an acceptable blended metric. Review direction logic per volatility regime — a confirmed volatility slice collapsed despite an acceptable blended metric.

---

*This governance summary is auto-generated from monthly review and weekly report artifacts. Logic modifications require human decision.*
