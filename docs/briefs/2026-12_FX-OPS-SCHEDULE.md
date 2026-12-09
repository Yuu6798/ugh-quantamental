# Task Brief: FX-OPS-SCHEDULE - 外部スケジューラからの起動と、未達の検知

## Phase
自動運用化プログラム 2027 (`docs/auto_ops_2027_planning.md`) Stage 1、Milestone 20。横断契約は planning §3.6
(運用ゲート O1・O2) と §4 Stage 1 の時刻表。`docs/engine_review_2026_11_findings.md` §5 / §9 #4 (PRICE-ALERT の gap
判定) をここで解消する。engine・forecast・執行層・`fx_protocol/automation.py` は変えない。

## Goal
日次 protocol と価格アラートを、外部のスケジューラから `workflow_dispatch` で定時に起動できる形にする。「締切までに
当日の forecast batch が無い」ことを、前回の状態に依存しない規則で検知して Issue に出す。あわせて、不達のままの
日次メールと LLM 要約を撤去し、運用ゲート O1 (定時性) を data branch の記録から集計できるようにする。
スケジューラの作成・token の発行・repo 変数の設定はユーザーの作業で、この brief の対象外。

## Acceptance Criteria

### A. 起動の契約 (`.github/workflows/fx-daily-protocol.yml`)
- [ ] `workflow_dispatch` に input `last_retry` (new) を足す: `type: choice`、`options` は `'1'` と `'0'`、
      `default: '1'`、`required: false`
- [ ] `FX_LAST_RETRY` の式を次のとおりにする (cron 3 本の文字列は変えない):
      - schedule `23 11 * * 1-5` → `1`、schedule の他の 2 本 → `0` (今と同じ)
      - `workflow_dispatch` で `last_retry` が `0` → `0`
      - `workflow_dispatch` で `last_retry` が `1`、または未指定 → `1` (今の手動実行と同じ)
- [ ] 「Run FX daily protocol」step の最初で、`FX_LAST_RETRY` の値と `github.event_name` を 1 行 echo する
      (merge 後に上の対応を run のログで確かめるため)。`scripts/run_fx_daily_protocol.py` は変えない

### B. data branch への書き込みの直列化
- [ ] data branch に push する 4 つの workflow (`fx-daily-protocol.yml`、`fx-analysis-pipeline.yml`、
      `fx-weekly-report.yml`、`fx-monthly-review.yml`) の workflow レベルに、同じ concurrency を足す:
      `group: fx-daily-data-writer` (new)、`cancel-in-progress: false`
- [ ] `fx-price-alert.yml` には別の group `fx-price-alert` (new)、`cancel-in-progress: false`
      (同時に走った 2 本が同じ alert を二重に投稿しないため)
- [ ] 上の 5 つの job に `timeout-minutes` を足す: 書き込み側の 4 つ (`run-daily-protocol`、`run-analysis-pipeline`、
      `run-weekly-report`、`run-monthly-review`) は `20`、`price-alert` は `10`。止まった run が group を塞ぎ続けない
      ようにするため (直近 40 本の daily run は 16〜58 秒、alpha_vantage の retry は最長 105 秒)
- [ ] concurrency の `queue:` は使わない (Implementation Hints)

### C. gap 判定の作り直し (`scripts/run_fx_price_alert.py`)
- [ ] 期待する forecast の日付を純関数 1 つで決める: `expected_forecast_date_jst(now_jst, grace_hours) -> date` (new)。
      `now_jst >= d 08:00 JST + grace_hours` を満たす月〜金の日 d のうち、最新のものを返す (`is_business_day_jst` を
      使う。祝日は見ない — spec §7 の方針のまま)。`grace_hours` が 0〜24 の外なら `ValueError`
- [ ] `evaluate_data_gap(now_jst, forecast, *, grace_hours) -> tuple[bool, date]` に変える。返り値は
      `(active, expected_date)` で、`active` は「forecast が無い、または `forecast.as_of_jst < expected_date`」。
      **前回の状態を引数に取らない** (`was_active` を消す)。`target_business_date_jst`、`gap_cutoff_reached`、
      `GAP_CUTOFF_HOUR_JST` は削除する
- [ ] `evaluate_alerts` に `gap_grace_hours: float = DEFAULT_GAP_GRACE_HOURS` (new、値は `14.0`) を足す。gap の発火と
      解除は今までどおり `_apply` と `_GAP_KEY` を通す (1 回だけ投稿し、解除も 1 回だけ投稿する挙動は変えない)。
      alert の本文には、期待する日付・その締切 (JST の日時)・最後の forecast の `as_of` を入れる
- [ ] `main()` は環境変数 `FX_ALERT_GAP_GRACE_HOURS` (new、既定 `14`) を読む。数値にできない値・`nan`・0 未満・
      24 超は、既定値に戻したうえで、`FX_ALERT_MOVE_BP` と同じ経路の config error (`fetch_failure:config`、本文に
      変数名と値) にする。`fx-price-alert.yml` の env に
      `FX_ALERT_GAP_GRACE_HOURS: ${{ vars.FX_ALERT_GAP_GRACE_HOURS || '14' }}` を足す。module docstring の環境変数の
      一覧にも足す
- [ ] stdlib だけ、という独立性の契約は変えない (`TestIndependenceContract` が無変更で通る)
- [ ] test (`tests/ops/test_run_fx_price_alert.py`)。日付は 2026 年の実際の曜日 (11/16 月、11/17 火、11/27 金、
      11/30 月、12/1 火)。`grace_hours=14` で:
      - 境界: 金曜 11/27 の 21:59:59 は期待日が 11/26、22:00:00 と 22:00:01 は 11/27
      - 11/17 の誤報の再現: 11/17 22:46、forecast が 11/16 分 → active。forecast が 11/17 分になった後の
        11/18 01:00 → inactive (期待日は 11/17 のまま)
      - 11/25 の再現: forecast が 11/25 分になった後の 11/26 03:00 → inactive
      - 11/27 の欠落の再現: forecast が 11/26 分のまま → 11/28 (土) 12:00・11/29 (日) 12:00・11/30 (月) 09:00 の
        どれも active で、期待日は 11/27。forecast が 11/30 分になった後の 11/30 09:30 → inactive。
        forecast が 11/26 分のままの 11/30 22:00 → active で、期待日は 11/30
      - forecast が `None` のとき、締切の後は active
      `grace_hours` を変えて:
      - `1.5`: 12/1 (火) 09:29:59 は期待日が 11/30、09:30:00 は 12/1。11/30 (月) 09:29:59 は 11/27
      - `23`: 11/28 (土) 06:59:59 は期待日が 11/26、07:00:00 は 11/27 (金曜分の締切は土曜 07:00)
      - `24`: 11/30 (月) 07:59:59 と 12/1 (火) 07:59:59 は期待日が 11/27、12/1 08:00:00 は 11/30
      - `0`: 11/30 (月) 07:59:59 は期待日が 11/27、08:00:00 は 11/30
      - `-1` と `24.5` は `ValueError`
      `evaluate_alerts` 経由:
      - 前回の状態が `{"gap": True}` でも、forecast が期待日に追いついていれば `cleared_keys == ("gap",)`
      - 既存の `test_data_gap_fires_once_then_suppressed_across_polls` と
        `test_evaluate_alerts_end_to_end_monday_morning_no_false_clear` が**無変更で**通る
      `main()` (`TestMainConfigErrorHandling` に追加):
      - `FX_ALERT_GAP_GRACE_HOURS` が `abc`・`nan`・`-1`・`25` のそれぞれで落ちず、config error の本文に変数名が入る
- [ ] 書き直してよい既存 test は次の 16 本だけ (削除した関数と signature を直接呼んでいるもの)。それ以外の 55 本は
      無変更で通ること:
      - `TestBusinessDayRules` の `test_target_date_*` 3 本と `test_cutoff_*` 4 本
      - `TestEvaluateDataGap` のうち `evaluate_data_gap` を直接呼ぶ 9 本
        (`test_evaluate_alerts_end_to_end_monday_morning_no_false_clear` は含まない)
      このうち `test_monday_morning_without_was_active_does_not_yet_fire` は期待が逆になる (意図した変更): 月曜 09:00 に
      forecast が木曜分のままなら、前回の状態が無くても active

### D. 日次メールと LLM 要約の撤去
- [ ] `fx-daily-protocol.yml` から 3 つの step を削除する: 「Install LLM summary dependency (best-effort)」
      「Build notification body」「Notify by email on new commit」。「Commit and push data branch if changed」step と
      その outputs はそのまま残す
- [ ] `scripts/build_notification_summary.py` を削除する (これを参照する test は無い)
- [ ] `grep -rn "build_notification_summary\|action-send-mail\|ANTHROPIC_API_KEY\|MAIL_PASSWORD" .github scripts src`
      が 0 件

### E. 運用ゲート O1 の集計 `scripts/report_ops_timeliness.py` (new)
- [ ] 引数: `--csv-dir` (data branch の `csv/`)、`--start` / `--end` (JST の日付、両端を含む)、`--deadline-jst HH:MM`
      (既定 `09:30`)、`--as-of-utc` (ISO 8601。既定は実行時刻)、`--out-dir` (任意)、`--require-streak N` (任意)
- [ ] 読むのは `{csv-dir}/provider_health.csv` だけ (列は `fx_protocol/observability.py` の
      `PROVIDER_HEALTH_FIELDNAMES`)。営業日は `fx_protocol/calendar.py` の `is_protocol_business_day` (月〜金。祝日は
      見ない)。分母は calendar から作る (記録が無い日は `missing` になり、分母が黙って縮まない)
- [ ] 営業日 d ごとの判定は、行の list を受け取る純関数にする (ファイルを読まない):
      - 締切 = d の `--deadline-jst` (JST)。締切が `--as-of-utc` より後の日は `pending` (集計に入れない)
      - 作成時刻 = `run_status` が `ok` で `as_of_jst` の日付が d の行のうち、最も早い `generated_at_utc`
      - `on_time`: 作成時刻 ≤ 締切 / `late`: 作成時刻 > 締切 / `missing`: `ok` の行が無い
      - `provider_lag_seen`: `generated_at_utc` が [d 08:00 JST, 翌暦日 08:00 JST) にあり、
        `snapshot_lag_business_days` ≥ 1 の行がある (`as_of_jst` が前の営業日の行でも、生成された日 d に付ける)
- [ ] 出力: 日ごとの表 (列 `date,weekday,status,first_ok_generated_at_jst,minutes_after_deadline,provider_lag_seen`) と、
      要約 (`on_time` / `late` / `missing` / `pending` の日数、`current_on_time_streak` = 判定済みの最後の日から遡って
      続く `on_time` の日数、`longest_on_time_streak`、使った締切と `--as-of-utc`)。`--out-dir` があれば
      `ops_timeliness.md` と `ops_timeliness.csv` (new) を書き、無ければ markdown を stdout に出す
- [ ] exit code: `--require-streak N` を付けて `current_on_time_streak < N` なら 1。`provider_health.csv` が無い、
      列が足りない、`--start` が `--end` より後、のどれかなら 2
- [ ] test (`tests/scripts/` に new、network なし・乱数なし): 純関数に行を直接渡して、on_time・late・missing・pending、
      締切ちょうど (on_time) と 1 秒後 (late)、`idempotent_skip` の行だけの日 (missing)、`ok` が 2 行ある日 (早い方)、
      翌日未明に作られた batch (late)、lag 行の帰属 (`as_of_jst` が前の営業日でも生成された日に付く)、週末をまたぐ
      streak、を確かめる。CLI は `tmp_path` の小さな CSV で `--require-streak` の exit code 0 / 1 と、入力不備の 2 を
      確かめる

### F. 契約の test `tests/ops/test_workflow_contracts.py` (new、stdlib だけ。workflow を text として読む)
- [ ] `.github/workflows/` のうち `git push origin HEAD:"$FX_DATA_BRANCH"` を含む file はすべて、
      `group: fx-daily-data-writer` と `cancel-in-progress: false` を含む (書き込む workflow を後から足しても漏れない)
- [ ] `fx-daily-protocol.yml`: `last_retry` の input 定義と `github.event.inputs.last_retry` の参照があり、D で削除した
      3 つの step 名と `action-send-mail` が無い
- [ ] `fx-price-alert.yml`: `group: fx-price-alert` と `FX_ALERT_GAP_GRACE_HOURS` がある
- [ ] B の 5 つの workflow すべてに `timeout-minutes:` がある

### G. 文書
- [ ] `docs/specs/fx_price_alert_v1.md`:
      - §3.3 を新しい規則で書き直す: 式、`FX_ALERT_GAP_GRACE_HOURS` と例 (`1.5` = 当日 09:30 JST、`14` = 当日 22:00 JST、
        `23` = 翌日 07:00 JST)、前回の状態に依存しないこと、Issue を閉じた後も gap が続いていれば次の run で改めて
        出ること、2026-11-17・11-25・11-27 の経緯。削除した関数名と「Sticky once active」の段落は残さない
      - §3.4 の config error の対象に `FX_ALERT_GAP_GRACE_HOURS` を足す
      - §7: `target_business_date_jst` への参照を直す。「`fx_protocol.calendar` は祝日を扱う」という記述を実装に合わせる
        (`is_protocol_business_day` も月〜金だけで、docstring に `Holidays are not excluded.` とある)
- [ ] `docs/specs/fx_daily_automation_v1.md` § GitHub Actions workflow: Triggers に input `last_retry` と A の対応、
      concurrency と `timeout-minutes`、「主な起動は外部スケジューラ、cron 3 本は予備」であることを書く
- [ ] `docs/specs/fx_ops_schedule_v1.md` (new):
      - 起動の契約: `POST /repos/{owner}/{repo}/actions/workflows/{file}/dispatches`、body は `ref` (`main`) と
        `inputs`。fine-grained token に要る権限は repository permission の Actions (read and write)
      - 時刻表: planning §4 Stage 1 の表を写す (暫定であることと、planning が正であることを書く)
      - concurrency: 2 つの group、待機できるのは group ごとに 1 本で、待機中の run は新しい run に置き換えられて
        cancelled になること、daily は冪等なので実害が無いこと
      - O1 の測り方: E の定義。`generated_at_utc` は run の中の時刻で、push は同じ job の中で続くこと
      - gap 判定との関係: 締切 09:30 JST は `FX_ALERT_GAP_GRACE_HOURS=1.5`、確認は 09:45 JST の起動。
        既定の `14` は外部スケジューラを使い始めるまでの値
- [ ] `ruff check .` / `pytest -q` pass

## Scope
- IN: `.github/workflows/fx-daily-protocol.yml`、`fx-analysis-pipeline.yml`、`fx-weekly-report.yml`、
      `fx-monthly-review.yml`、`fx-price-alert.yml`、`scripts/run_fx_price_alert.py`、
      `scripts/report_ops_timeliness.py` (new)、`scripts/build_notification_summary.py` (削除)、
      `tests/ops/test_run_fx_price_alert.py`、`tests/ops/test_workflow_contracts.py` (new)、`tests/scripts/` (追加)、
      `docs/specs/fx_price_alert_v1.md`、`docs/specs/fx_daily_automation_v1.md`、`docs/specs/fx_ops_schedule_v1.md` (new)
- OUT: `src/ugh_quantamental/` (import するだけ)、`scripts/run_fx_daily_protocol.py`、cron の文字列、
      `fx-intraday-fetch.yml`、外部スケジューラの作成と token、repo 変数と secret の変更、
      運用手順書 `docs/ops/runbook.md` (Claude が planning の Open Question 4 の後に書く)、`.claude/skills/`、
      データ品質ガード (FX-DATA-GUARD)、執行層の建値の時刻

## Allowed Dependencies (optional)
なし (標準ライブラリと既存の依存だけ。workflow の test に YAML parser を足さない)。

## Implementation Hints (optional)
- `FX_LAST_RETRY` の式の例:
  `${{ (github.event.schedule == '23 11 * * 1-5' || (github.event_name == 'workflow_dispatch' && github.event.inputs.last_retry != '0')) && '1' || '0' }}`。
  schedule の event では `github.event.inputs` が無いので、後半は偽になる。
- `FX_LAST_RETRY=1` の run だけが、fetch の失敗を赤にし (`Data fetch failed on final retry`)、金曜の週次 artifact を作る
  (`scripts/run_fx_daily_protocol.py`)。スケジューラは 12:10 JST の 1 本だけ `last_retry=1` で起動する。
- concurrency は、待機できる run が group ごとに 1 本で、新しい run が来ると待機中の run が cancelled になる。
  同じ group で 3 本が 1 分以内に重なったときだけ起きるので、許容する。GitHub は 2026 年に待機を保持する `queue:` を
  足したと報じられているが、公式 doc の本文を確認できていない。構文が通らないと日次の workflow ごと動かなくなるので、
  この brief では使わない (planning Open Question 10)。
- gap の規則は作業用コピーで試作済み。上の C の日付と期待値 24 件はその試作で通っている。既存 test は 71 本のうち
  16 本だけが落ち、どれも削除した関数か `was_active` を直接使っているもの。
- `expected_forecast_date_jst` は今日から 1 日ずつ遡れば、`grace_hours` が 24 以下なら 5 日以内に必ず見つかる。
- `provider_health.csv` は run ごとに 1 行 (`automation.py` の 7e、`generated_at_utc` は run の中の `obs_now`)。
  `run_status` が `ok` の行は、その日の batch を作った run にだけ付く (2026-12-08 までの 518 行で、どの `as_of_jst` にも
  `ok` は 1 行)。provider が遅れた日は、`as_of_jst` が前の営業日・lag 1 の `idempotent_skip` 行になる (2026-10-23 の 2 行)。
- 参考値 (review で突き合わせる): 2026-12-08 までの記録に E の定義を当てると、2026-10-01〜12-08 の 49 営業日は
  `on_time` 2 (12/1・12/2)、`late` 45、`missing` 2 (10/23・11/27)。`provider_lag_seen` は 10/23 と 11/23〜11/26。
- script の test は、既存の `tests/scripts/` と同じく `importlib` で file から読み込む。

## Required Outputs
- Branch name: `codex/fx-ops-schedule`
- PR title: `feat(ops): dispatch-driven schedule contract, stateless data-gap alert and O1 timeliness report`
- Expected files changed: 上の IN のとおり
- Required tests: C の gap 規則 (境界・3 つの再現・grace 5 通り・範囲外・`main()` の config error)、E の純関数と CLI、
  F の契約

## Done When
- All acceptance criteria are checked
- `ruff check .` passes
- `pytest -q` passes
- PR body starts with a Completion Summary
- Completion Summary に、書き直した既存 test の名前 (16 本以内) と、F の test が落ちる例 (group を 1 つ外した場合) を
  確かめたことを示す
