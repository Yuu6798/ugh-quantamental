---
name: fx-weekly-report
description: Generate the weekly FX prediction report (USDJPY daily-protocol results) from the fx-daily-data branch artifacts, write it to docs/reports/, push it, and reply with a Japanese summary. Use when the user asks for a 週間レポート / 週間サマリー / weekly report of prediction results, names a specific week (e.g. 「7月4週」「6/29から7/3」), or when the scheduled weekly-report Routine fires. Also use for follow-up questions about a past week's prediction results that a report would answer.
---

# fx-weekly-report — 週間予測レポートの定型作成

Turns the persisted `fx-daily-data` artifacts for one Mon–Fri week into a
Japanese weekly report committed under `docs/reports/`, plus a chat summary.
This skill is the **executor**; the numbers' source of truth is always the
pipeline-generated weekly v2 artifact on `fx-daily-data` — never re-run
forecast logic, and never hand-compute a metric the artifact already provides.

Established by the 2026-06-29 → 2026-07-24 reports in `docs/reports/`
(4 consecutive weeks). Read the most recent one before writing a new one:
each report's 「次週への持ち越し」 items must be resolved or carried forward,
and multi-week patterns (e.g. high-vol day range misses) count consecutive
weeks — keep those counters accurate.

## 1. Target week

Default (scheduled run / 「今週」): the most recent completed Mon–Fri week.
An explicit week in the request (「7月4週」= 4th week of that month, or a date
range) wins. Call the Monday `<start>`, the Friday `<end>`.

Timing contract of the protocol — this drives everything below:

- A forecast issued on day D covers window D → next business day; it is
  evaluated the morning after the window closes.
- Therefore Friday `<end>`'s forecast is **always pending** when the report is
  written on the weekend (its evaluation lands Monday). The week has
  7 strategies × 4 evaluated days = 28 observations, not 35.
- The **previous Friday's** forecast (pending in last week's report) resolved
  on `<start>` — report it as the 先週持ち越し section.

## 2. Data refresh

The data lives on the `fx-daily-data` branch (never push to it). Keep a
checkout in the session scratchpad:

```bash
git fetch origin fx-daily-data
# first time:
git worktree add <scratchpad>/fxdata origin/fx-daily-data
# subsequent runs:
git -C <scratchpad>/fxdata checkout -f origin/fx-daily-data && git -C <scratchpad>/fxdata clean -fdq
```

## 3. Collect the numbers

1. **Weekly v2 artifact** (source of truth for aggregates):
   `csv/analytics/weekly/<saturday YYYYMMDD>/weekly_report.md` with window
   `<start>`–`<end>`. Its producer is **the daily protocol itself**, not the
   disabled `fx-weekly-report.yml`: `run_fx_daily_protocol.py` auto-generates
   and exports it on Friday's final attempt (`as_of_jst` is a Friday AND
   `FX_LAST_RETRY=1` AND step 8 produced fresh observations), and the
   workflow pushes it to the data branch. **A missing Saturday artifact is
   therefore a symptom, never the normal state** — generation-and-publication
   did not succeed — **once you have ruled out that CSV exports were off at
   all**. `FX_WRITE_CSV_EXPORTS=0` skips Step 8 entirely *and* fails the
   trigger's own first clause, so the run is green with no header and no
   warning even though `history/` is perfectly healthy. Check the workflow
   env / repo variable first; that is a configuration state, not one of the
   failures below, and diagnosing it as "zero observation rows" sends you to
   the wrong place.

   With exports on: **two of the four failure points leave the run green**, so
   a green Friday is not proof the artifact exists — and equally, a red Friday
   is not proof the guard was the cause. Walk them in pipeline order, each
   with its own log signature:

   | # | Failure point | Run | Log signature |
   |---|---|---|---|
   | a | **Any** failure before the weekly block, which needs an `automation_result` the run never produced: the business-day guard (since FX-ASOF-LATE-RUN: a run from Saturday 08:00 JST — 23:00 UTC Friday — with no complete Friday batch; before it, any retry that crossed 15:00 UTC into JST Saturday, which is how 2026-11-27 was lost), but equally a config/validation error, a final-retry data-fetch failure, a stale-snapshot rejection, a migration error | **red** | whichever `_fail` message applies — `is not a protocol business day`, `Data fetch failed on final retry`, or the generic `Protocol run failed` wrapper. Read the message; do not assume the guard |
   | b | The Friday auto-trigger's `if` was false. It has **four** clauses — `write_csv_exports`, the returned `as_of_jst` is a Friday, `FX_LAST_RETRY=1`, fresh observations — and any one of them skips the block | green | **no** `--- Weekly report (Friday auto-trigger) ---` header. The skip prints nothing, so the missing header is the only tell common to all four — see below for finding which clause |
   | c | The weekly block ran and threw; also a non-fatal `except` | green | `[WARN] Weekly report generation failed` |
   | d | Generation succeeded but the data-branch push step failed | **red** (the step has no `continue-on-error`) | the push step's own failure |

   **Case (b): establish which clause was false before blaming the data.**
   A missing header tells you the `if` was false and nothing more, and three
   of the four clauses can fail on a run that is entirely healthy. Walk them
   in order:

   1. `write_csv_exports` — ruled out above.
   2. **The returned `as_of_jst` is a Friday.** This is
      `automation_result.as_of_jst`, not the date the run was launched with.
      When the provider's newest completed window is one business day behind,
      `automation.py` rewrites `as_of_jst` back to Thursday and re-fetches,
      logging `Provider data is 1 business day behind ... adjusting as_of_jst
      from ... to ...`. That is a supported fallback: the run is green and the
      data is fine, but it is no longer a Friday run, so the weekly block is
      skipped. Read the effective `as_of_jst` out of the log before going
      further. (Since FX-ASOF-LATE-RUN this applies only to a Friday run that
      starts on Friday JST and finds no Friday batch yet. A run whose Friday batch is
      already complete, or a final retry that starts between Saturday 00:00
      and 08:00 JST, never falls back: it fails red with `Refusing to move the
      as_of backwards` / `A late run never falls back`, which is case (a).)
   3. `FX_LAST_RETRY=1` — set only on the last scheduled attempt. A Friday run
      with no header is **expected** for the earlier attempts; confirm you are
      reading the final one.
   4. `_has_fresh_observations` — the gate proper, which tests one thing:
      whether `labeled_observations_path` came back truthy. Four things leave
      it falsy and **only three of them log anything**:

      - `run_annotation_analytics` itself raised → `Annotation/analytics layer
        failed (non-fatal)` (caught in `automation.py`);
      - its Step C raised → `Labeled observations step failed (non-fatal)`
        (caught in `analytics_annotations.py`);
      - `build_labeled_observations` swallowed its own exception and returned
        `None` → `labeled_observations generation failed (non-fatal)` (caught
        in `labeled_observations.py`);
      - it returned `None` with **no** warning at all, because `history/` was
        missing or the scan produced zero rows.

   Only once clauses 1–3 check out and none of those three warnings appears
   may you conclude that the observations step returned no rows and go
   inspect `history/` itself.

   Case (a) is what happened on 08-29, 09-05 and 09-12, the only absences
   since the artifact began appearing weekly from 2026-04-18 through 08-22.
   Report what you find under 運用ヘルス; never record the absence as
   expected. A second directory also exists per week —
   `fx-analysis-pipeline.yml`'s *Monday*-dated one covers the **previous**
   week, so reading it silently gives you last week's numbers. **Always
   verify the window in the title line** of whatever file you open. To
   regenerate as a workaround, without touching the branch:
   `FX_CSV_OUTPUT_DIR=<scratchpad>/fxdata/csv FX_REPORT_DATE=<next Monday> FX_WEEK_DAYS=5 python scripts/run_fx_weekly_report.py`
   (report date = next Monday makes the window land on `<start>`–`<end>`).
   **Sanity-check the artifact's `Obs` column before using any number from
   it**: per strategy it must equal the number of *distinct* evaluated
   windows whose forecast `as_of` falls in `<start>`–`<end>` — 4 when the
   report is written on the weekend (Friday pending), 5 when an older week is
   regenerated after its Friday was evaluated, fewer when a run was missed.
   Derive the expectation from the evaluations actually present (distinct
   `evaluation_id`s per strategy in `history/*/*/evaluation.csv` for those
   `as_of` dates), never from a fixed number. Outcome catch-up (2026-08-31 onward) republishes a window's
   forecast/outcome/evaluation under the window's END-date directory, so the
   same forecast_id can sit in two directories; the 2026-09-05 run found the
   writer of `labeled_observations.csv` counting those twice (7 obs instead
   of 4, and the 2026-08 monthly governance inputs double-counted 8/21–8/27).
   The writer now dedupes by forecast_id; if `Obs` is ever wrong again, count
   `evaluation_id`s across `history/*/*/evaluation.csv` yourself and treat the
   artifact as broken until the collector is fixed — never publish its rates.
2. **Daily detail + carry-over** (per-day narrative):
   `python .claude/skills/fx-weekly-report/scripts/build_weekly_detail.py --csv-dir <scratchpad>/fxdata/csv --week-start <start>`
   — prints per-day forecast vs realized per strategy, the UGH alpha
   state/conviction trajectory, annotation labels, failure reasons, and the
   previous-Friday carry-over row. Read-only. It keys forecasts by their own
   `as_of_jst`, not by directory date, and reads outcomes/evaluations from
   history batches too, for the same END-dir reason as above. When the
   previous Friday has no forecast of its own (a missed Friday run) it prints
   the Thursday batch recovered by catch-up, labelled
   `(carry-over, recovered by catch-up)`. Catch-up publishes forecast, outcome
   and evaluation together, so a row carrying that label with
   `(outcome pending)` is **not** a normal layout — it means the END-dir
   publication is incomplete or the helper is broken. Investigate (the
   `history/<END date>/<batch>/` triple must exist) and report it under
   運用ヘルス; never narrate it as a pending Thursday.
3. **Ops health is two-layered** — `provider_health.csv` / the artifact's
   Provider Health section only see runs that *executed the protocol script*.
   Check the `fx-daily-protocol.yml` Actions run conclusions covering the
   whole `<start>`–`<end>` interval as well (`actions_list` — the workflow
   schedules three runs per weekday, so ~15 newest entries cover only about
   one current week; for an explicitly requested past week, paginate until
   the target dates are covered): a red conclusion needs its **failed step
   inspected (`get_job_logs` with `failed_only`) before assigning a cause** —
   data being present does not prove a post-protocol failure, because an
   earlier retry can have committed the data while the final 11:23 UTC retry
   still fails hard on a fetch error (`FX_LAST_RETRY=1`). The 2026-08 Gmail-535
   case (every inspected run from 8/17 onward was red at the mail step while data flowed; the confirmed 8/17–8/21 weekly report
   said 安定稼働, pre-8/17 Actions runs were not inspected, and the user's daily emails silently stopped) was one cause
   among several possible; missing runs or runs landing on the wrong
   JST day mean scheduler delay (the 2026-08-28 gap: crons fired ~11h late,
   landed on Saturday JST, and the business-day guard refused them — no Friday
   forecast, no Thursday evaluation, no weekly artifact). A missing Saturday
   artifact is a symptom: find which run failed to produce it and report why.
4. **Market context** — invoke the `fx-market-context` skill. The protocol
   records no reason for anything it sees (`event_tags` is auto-derived and
   near-empty), so a policy event and a technical pattern look identical in the
   OHLC. The 2026-07-30 week showed why: 8/3 looks like a textbook selling
   climax on the chart, and an official intervention is a documented candidate
   cause of the 163→155 selloff around it — but neither the chart nor the public
   record establishes what produced that particular low. Run it every week, and
   treat it as mandatory before writing any sentence about tops, bottoms,
   reversals or regime change.

## 4. Write the report

File: `docs/reports/fx_weekly_report_<start>_<end>.md`, same section skeleton
as the existing reports (keep headings verbatim so the series stays greppable):

1. Title + metadata bullets (対象 / 評価済み観測 / 元データ artifact path /
   前週レポート link)
2. `## TL;DR` — the week's conclusion in one paragraph, not a metrics dump
3. `## 先週持ち越し: …` — how the previous Friday's pending forecast resolved
4. `## 週間値動きと日次結果` — the 5-row day table (Friday row = 未確定)
5. `## 相場コンテキスト (公開情報)` — from `fx-market-context`. Omit only when
   the week was genuinely quiet and the search turned up nothing that changes
   the reading; never omit it after a shock day.
6. `## 戦略別サマリー` — per-strategy table from the weekly artifact
7. One section for **the week's structural observation** — the thing worth
   remembering (e.g. magnitude under-call in strong trends, retreat-release
   lag). This is the report's reason to exist beyond the tables.
8. `## スライス別の傾向` / `## 運用ヘルス` / `## 次週への持ち越し` (numbered,
   each item either new or explicitly carried from last week)

Interpretation rules learned over the series — apply, don't re-derive:

- **Direction scoring remains binary.** `direction_hit` follows exact forecast-direction
  equality with the realized direction in `src/ugh_quantamental/fx_protocol/outcomes.py`. A
  `FLAT` forecast on any nonzero realized close move is therefore a direction miss, even when
  the move is small. Do not reinterpret the legacy direction rate as epsilon-aware; any
  tolerance-based metric must be separately named and reported.
- **Before committing, verify every aggregate or chronology claim in prose
  against the day table it summarizes.** This series' recurring failure mode
  (PR #124: five review rounds) is prose contradicted by its own tables:
  a "9/9" that was 12/12, an "all up days missed" beside a β up-HIT row, an
  e_star turn dated 8 business days late. Three mechanical checks: (a) recount
  any N/M by multiplying the table out; (b) an `up`/`down` forecast implies
  the same e_star sign — never narrate a sign transition later than the first
  such forecast in the table; (c) count business-day spans on a calendar, don't
  estimate them.
  Quote median close error and range hit alongside direction rate whenever
  FLAT days distort it (e.g. 7/13 week: 25% direction but best-in-series
  median error).
- **A claim appears in three places; correcting one does not correct the
  others.** Every conclusion is stated in the TL;DR, argued in its body
  section, and restated imperatively in 次週への持ち越し. After changing any
  claim, grep the whole report for its key term and re-read *every* hit —
  the TL;DR included, since that is what a reader carries away. The
  2026-09-12 report failed this twice in consecutive review rounds: the
  momentum attribution was retracted in the body, still stood in the
  carry-over (round 4), was fixed there, and still stood in the TL;DR
  (round 5). A narrow "body↔carry-over" pass is not enough. Treat this as a
  mandatory consistency sweep alongside prose↔table.
- **Recount running tallies from the data every week; never carry them
  forward by addition.** The non-low `intervention_risk` tally (UGH
  variants with `intervention_risk` ≠ `low` in
  `analytics/labeled_observations.csv`, hit/miss from `direction_hit`) was
  carried forward by hand, and the Friday windows that resolve the next
  Monday (9/11, 9/18) were never added: the 9/14–10/19 week reports
  understated it by 8 obs (60 vs 68), corrected in the 10/19 week report's
  10/26 addendum. Count it afresh each week and say what the count spans.
- **A difference between two days is not a version effect until a
  counterfactual says so.** The 10/19 week report credited v2.7 for 10/22's
  +3bp magnitude against 9/25's +46bp. Recomputed from the snapshots, 10/22
  gives the same value under the v2.6 setting and 9/25 still gives +35–38bp
  under v2.7: the gap was e_star and the trailing move. Before writing
  "v2.x reduced …", recompute both days under both configs:
  `scripts/replay_magnitude_counterfactual.py --fxdata-dir <csv> --out-dir
  <out> --start D --end D` writes mode A (v2.6 ceiling 1.8) and mode C
  (v2.7, 1.0) per variant to `daily_rows.csv` and fails unless it
  reproduces that day's persisted forecasts.
- **A carry-over that names a script must state whether that script can
  actually do the job.** `analyze_estar_lag.py` hard-codes its analysis and
  search windows to 2026-08-28 with no CLI override, so "run it on September
  data" is not executable as written. Check the tool's parameters before
  directing the next brief at it, and make any needed parameterization an
  explicit prerequisite task.
- `baseline_simple_technical` carries a standing up-bias; its direction rate
  flatters it in rising weeks. Compare via close error, not rate alone.
- `state_correctness_hit` compares forecast dominant_state against the
  OHLC-derived realized state (`classify_realized_state` in
  `src/ugh_quantamental/fx_protocol/outcomes.py`); `state_proxy_hit` is
  persistence only. High stC in quiet weeks / 0% in strong trends is the
  expected signature, not noise.
- FLAT retreats after shocks (hysteresis v2.4) are judged by range hit +
  close error, not direction. Track the retreat/release timing vs what the
  market did next — the 7/3 (worked) vs 7/10 (didn't) pair is the reference.

## 執行層 (仮想売買)

`fx_execution_layer_v1.md` §8 の執行層 (6 book の仮想売買) は、weekly v2 と同じ金曜 block が
`csv/analytics/execution/weekly/<saturday YYYYMMDD>/execution_weekly.md` (`fx-daily-data`。月曜
pipeline の `<monday YYYYMMDD>` dir は前週分なので、ここでも title 行の窓を必ず確認) に書く。
レポートには `## 戦略別サマリー` の直後に短い `## 執行層 (仮想売買)` 節を 1 つ置き、artifact の
`### Books` 表から 6 book の当週行 (Decisions / Trades / Skips / Live cov / Hit rate / Capture /
Live mean / P&L live / Max DD live) をそのまま写す — live 系列が正本、bar 系列は backfill を含む
参考値で、どの数値も再計算しない。ゲート進捗は artifact の `## Acceptance gate` から 1 行
`ゲート: <passed|blocked(reasons)> — trades N/100, calendar days D/182, t x.xx/2.0, DD x.x%/10%,
vs GPT-M3/long` の形に写す: 先頭は `Passed: yes` なら `passed`、`no` なら `blocked(<Blocked reasons:
の値>)` (`none` なら `blocked(criteria)`)、`trades` / `calendar days` は条件 1 の Current、`t` は
条件 2、`DD` は条件 3、`vs GPT-M3/long` は条件 4 の Met (`yes` / `no`) で、閾値は定数のまま書く。
ゲートは期間窓と独立な累積 live コホートなので週次の表とは母集団が違うことを一言添える。artifact が
無い週は 運用ヘルス に欠落として記録し (weekly v2 と同じ失敗点 a〜d)、再計算で埋めない。

## 4b. (削除) リピート注文モニタ

2026-10-24 のユーザー判断で終了。`## リピート注文モニタ` 節は書かない (2026-07-27〜10-16 週の
レポートにある節は当時の記録として残す)。グリッドの方針追跡は 2026-08-30 に終了済み。

## 5. Deliver

1. **Only commit and push when the report was asked for as a deliverable** —
   a scheduled run, or a request to write/save/update the weekly report. When
   someone is just asking what happened last week, answer with the summary and
   leave the tree alone; an unrequested commit is a side effect they did not
   ask for. When you do commit, use the session's working branch (never main,
   never `fx-daily-data`) and `git push -u origin <branch>`. Never open a PR
   unless asked.
2. Send the file to the user (SendUserFile if available).
3. Reply in Japanese: 結論 first (bold, one sentence), the day table, then
   3–6 bullets — carry-over resolution, structural observation, continuing
   multi-week patterns with week counts, ops health one-liner — and close by
   noting the pending Friday forecast and when it resolves. No PR unless
   asked.
