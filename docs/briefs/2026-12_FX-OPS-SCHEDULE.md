# Task Brief: FX-OPS-SCHEDULE - 外部スケジューラからの起動と、未達の検知

## Phase
自動運用化プログラム 2027 (`docs/auto_ops_2027_planning.md`) Stage 1、Milestone 20。横断契約は planning §3.6
(運用ゲート O1・O2)、§3.7 (人の操作)、§4 Stage 1 の時刻表。`docs/engine_review_2026_11_findings.md` §5 / §9 #4
(PRICE-ALERT の gap 判定) をここで解消する。engine・forecast・執行層・`fx_protocol/automation.py` は変えない。

## Goal
日次 protocol と価格アラートを、外部のスケジューラから `workflow_dispatch` で定時に起動できる形にする。「締切までに
その日の forecast batch が無い」ことを、前回の状態に依存しない規則で検知して Issue に出す。あわせて、不達のままの
日次メールと LLM 要約を撤去し、運用ゲート O1 (定時性) を data branch の記録から集計できるようにする。
スケジューラの作成・token の発行・repo 変数の設定はユーザーの作業で、この brief の対象外。merge しただけで
(変数を何も設定しなくても) 今より誤報が減ること。

## Acceptance Criteria

### A. 起動の契約 (`fx-daily-protocol.yml` と `fx-price-alert.yml`)
- [ ] `fx-daily-protocol.yml` の `workflow_dispatch` に input `last_retry` (new) を足す: `type: choice`、`options` は
      `'1'` と `'0'`、`default: '1'`、`required: false`
- [ ] `FX_LAST_RETRY` の式を次のとおりにする (cron 3 本の文字列は変えない):
      - schedule `23 11 * * 1-5` → `1`、schedule の他の 2 本 → `0` (今と同じ)
      - `workflow_dispatch` で `last_retry` が `0` → `0`
      - `workflow_dispatch` で `last_retry` が `1`、または未指定 (API が `inputs` を送らない場合を含む) → `1`
        (今の手動実行と同じ)
- [ ] 両方の workflow の `workflow_dispatch` に input `source` (new) を足す: `type: choice`、`options` は `manual` と
      `scheduler`、`default: manual`、`required: false`。両方に `run-name` (new) を足し、起動元が run の一覧で
      分かるようにする: `FX Daily Protocol (...)` / `FX Price Alert (...)` の括弧の中は、`source` の値、無ければ
      `github.event_name` (planning §3.7 の「人の操作」を run の一覧から数えるため)
- [ ] 「Run FX daily protocol」step の最初で、`FX_LAST_RETRY` の値・`github.event_name`・`source` を 1 行 echo する
      (merge 後に上の対応を run のログで確かめるため)。値は step の `env:` で受けて shell 変数として echo する
      (`${{ ... }}` を `run:` の中に直接書かない)
- [ ] `scripts/run_fx_daily_protocol.py` は挙動を変えない。docstring と comment の「manual dispatch は常に final」
      という説明 (`FX_LAST_RETRY` の項と、`Final scheduled retry or manual dispatch` の comment) だけを新しい対応に直す

### B. data branch への書き込みの直列化
- [ ] data branch に push する 4 つの workflow (`fx-daily-protocol.yml`、`fx-analysis-pipeline.yml`、
      `fx-weekly-report.yml`、`fx-monthly-review.yml`) の workflow レベルに、同じ concurrency を足す:
      `group: fx-daily-data-writer` (new)、`cancel-in-progress: false`
- [ ] `fx-price-alert.yml` には別の group `fx-price-alert` (new)、`cancel-in-progress: false`
      (同時に走った 2 本が同じ alert を二重に投稿しないため)
- [ ] 上の 5 つの job に `timeout-minutes` を足す: 書き込み側の 4 つ (`run-daily-protocol`、`run-analysis-pipeline`、
      `run-weekly-report`、`run-monthly-review`) は `20`、`price-alert` は `10`。止まった run が group を塞ぎ続けない
      ようにするため (Implementation Hints に実測)
- [ ] concurrency の `queue:` は使わない (Implementation Hints)

### C. gap 判定の作り直し (`scripts/run_fx_price_alert.py`)
- [ ] 期待する forecast の日付を純関数 1 つで決める: `expected_forecast_date_jst(now_jst, grace_hours) -> date` (new)。
      `now_jst >= d 08:00 JST + grace_hours` を満たす月〜金の日 d のうち、最新のものを返す (`is_business_day_jst` を
      使う。祝日は見ない — spec §7 の方針のまま)。`grace_hours` が 0〜24 の外、または `nan` なら `ValueError`
- [ ] `evaluate_data_gap(now_jst, forecast, *, grace_hours) -> tuple[bool, date]` に変える。返り値は
      `(active, expected_date)` で、`active` は「forecast が無い、または `forecast.as_of_jst < expected_date`」。
      **前回の状態を引数に取らない** (`was_active` を消す)。`target_business_date_jst`、`gap_cutoff_reached`、
      `GAP_CUTOFF_HOUR_JST` は削除する
- [ ] `evaluate_alerts` に `gap_grace_hours: float = DEFAULT_GAP_GRACE_HOURS` (new、値は `24.0`) を足す。24 は
      その日の batch を作れる期限 (翌暦日 08:00 JST、`fx_daily_automation_v1.md` の Step 1) と同じ。gap の発火と解除は
      今までどおり `_apply` と `_GAP_KEY` を通す (発火で 1 回、解除で 1 回だけ投稿する挙動は変えない)。alert の本文には、
      期待する日付・その締切 (JST の日時)・最後の forecast の `as_of` を入れる
- [ ] `main()` は環境変数 `FX_ALERT_GAP_GRACE_HOURS` (new、既定 `24`) を読む。数値にできない値・`nan`・0 未満・
      24 超は、既定値に戻したうえで、`FX_ALERT_MOVE_BP` と同じ経路の config error (`fetch_failure:config`、本文に
      変数名と値) にする。`fx-price-alert.yml` の env に
      `FX_ALERT_GAP_GRACE_HOURS: ${{ vars.FX_ALERT_GAP_GRACE_HOURS || '24' }}` を足す。module docstring の環境変数の
      一覧にも足す
- [ ] stdlib だけ、という独立性の契約は変えない (`TestIndependenceContract` が無変更で通る。この test が認める import は
      `json`・`os`・`re`・`sys`・`urllib`・`dataclasses`・`datetime`・`__future__` だけで、`math` は通らない)
- [ ] 「Pure helpers: schedule-aware business-day / cutoff rules」の comment にある「`fx_protocol.calendar` から独立で
      いるために精度を譲る」という説明を、G の spec §7 と同じ内容に直す
- [ ] test (`tests/ops/test_run_fx_price_alert.py`)。日付は 2026 年の実際の曜日 (11/16 月、11/17 火、11/27 金、
      11/30 月、12/1 火)。`grace_hours=24` (既定) で:
      - 2026-11-17 の誤報が出ない: 11/17 22:46、forecast が 11/16 分 → inactive (期待日は 11/16)
      - 2026-11-25 の誤報が出ない: 11/25 23:00、forecast が 11/24 分 → inactive
      - 2026-11-27 の欠落は出る: forecast が 11/26 分のまま → 11/28 (土) 07:59:59 は inactive、08:00:00 は active で
        期待日は 11/27。11/29 (日) 12:00・11/30 (月) 09:00 も active で、期待日は 11/27 のまま (前回の状態が無くても)。
        forecast が 11/30 分になった後の 11/30 09:30 → inactive。forecast が 11/26 分のままの 12/1 (火) 08:00 → active で、
        期待日は 11/30
      - forecast が `None` のときは、いつでも active
      `grace_hours` を変えて:
      - `14`: 11/27 (金) 21:59:59 は期待日が 11/26、22:00:00 と 22:00:01 は 11/27。11/17 22:46 に forecast が 11/16 分
        → active、forecast が 11/17 分になった後の 11/18 01:00 → inactive (期待日は 11/17 のまま)
      - `1.5`: 12/1 (火) 09:29:59 は期待日が 11/30、09:30:00 は 12/1。11/30 (月) 09:29:59 は 11/27
      - `23`: 11/28 (土) 06:59:59 は期待日が 11/26、07:00:00 は 11/27
      - `0`: 11/30 (月) 07:59:59 は期待日が 11/27、08:00:00 は 11/30
      - `-1`・`24.5`・`nan` は `ValueError`
      `evaluate_alerts` 経由:
      - 前回の状態が `{"gap": True}` でも、forecast が期待日に追いついていれば `cleared_keys == ("gap",)`
      - gap が発火したとき、本文に期待する日付・締切・最後の `as_of` の 3 つが入っている
      - 既存の `test_evaluate_alerts_end_to_end_monday_morning_no_false_clear` が**無変更で**通る
      `main()` (`TestMainConfigErrorHandling` に追加):
      - `FX_ALERT_GAP_GRACE_HOURS` が `abc`・`nan`・`-1`・`25` のそれぞれで落ちず、config error の本文に変数名が入る
- [ ] 書き直してよい既存 test は次の 17 本だけ。それ以外の 54 本は無変更で通ること:
      - `TestBusinessDayRules` の `test_target_date_*` 3 本と `test_cutoff_*` 4 本 (削除する関数を呼んでいる)
      - `TestEvaluateDataGap` のうち `evaluate_data_gap` を直接呼ぶ 9 本
        (`test_evaluate_alerts_end_to_end_monday_morning_no_false_clear` は含まない)。このうち
        `test_monday_morning_without_was_active_does_not_yet_fire` は期待が逆になる (意図した変更): 月曜 09:00 に
        forecast が木曜分のままなら、前回の状態が無くても active。`test_monday_morning_stays_active_no_false_clear` と
        `test_true_clear_when_mondays_forecast_appears` は、期待日が月曜 (8/31) から金曜 (8/28) に変わる。
        日時を変えずに残す場合は `grace_hours=14` を渡す (22:00 JST の締切を前提にした日時なので。たとえば
        `test_gap_when_forecast_missing_after_cutoff` の金曜 22:00 は、24 では inactive になる)
      - `TestEvaluateAlertsSuppression::test_data_gap_fires_once_then_suppressed_across_polls` (金曜 22:00 に発火する
        前提。既定が 24 になるので、発火を土曜 08:00 以降に置き直す)

### D. 日次メールと LLM 要約の撤去
- [ ] `fx-daily-protocol.yml` から 3 つの step を削除する: 「Install LLM summary dependency (best-effort)」
      「Build notification body」「Notify by email on new commit」。「Commit and push data branch if changed」step と
      その outputs はそのまま残す
- [ ] `scripts/build_notification_summary.py` を削除する (これを参照する test は無い)
- [ ] `grep -rn "build_notification_summary\|action-send-mail\|ANTHROPIC_API_KEY\|MAIL_PASSWORD" .github scripts src`
      が 0 件

### E. 運用ゲート O1 の集計 `scripts/report_ops_timeliness.py` (new)
- [ ] 引数: `--csv-dir` (data branch の `csv/`)、`--start` / `--end` (JST の日付、両端を含む)、`--deadline-jst HH:MM`
      (既定 `09:30`)、`--as-of-utc` (ISO 8601。既定は実行時刻)、`--out-dir` (任意)、`--require-streak N` (任意)、
      `--excuse-provider-lag` (任意)
- [ ] 読むのは `{csv-dir}/provider_health.csv` だけ (列は `fx_protocol/observability.py` の
      `PROVIDER_HEALTH_FIELDNAMES`)。`generated_at_utc` が `--as-of-utc` より後の行は無視する。営業日は
      `fx_protocol/calendar.py` の `is_protocol_business_day` (月〜金。祝日は見ない)。分母は calendar から作る
      (記録が無い日は `missing` になり、分母が黙って縮まない)
- [ ] 営業日 d ごとの判定は、行の list を受け取る純関数にする (ファイルを読まない):
      - 締切 = d の `--deadline-jst` (JST)。締切が `--as-of-utc` より後の日は `pending` (集計に入れない)
      - 作成時刻 = `run_status` が `ok` で `as_of_jst` の日付が d の行のうち、最も早い `generated_at_utc`
      - `on_time`: 作成時刻 ≤ 締切 / `late`: 作成時刻 > 締切 / `missing`: `ok` の行が無い
      - `provider_lag_seen`: `generated_at_utc` が [d 09:00 JST, 翌暦日 08:00 JST) にあり、
        `snapshot_lag_business_days` ≥ 1 の行がある (`as_of_jst` が前の営業日の行でも、生成された日 d に付ける)。
        09:00 JST より前の lag 行は数えない (足が確定する前なので、provider の遅れとは言えない。planning §1.4)
- [ ] 出力: 日ごとの表と要約。`--out-dir` があれば `ops_timeliness.md` と `ops_timeliness.csv` (new) を書き、無ければ
      markdown を stdout に出す
      - 表の列: `date` (YYYY-MM-DD)、`weekday` (`Mon`〜`Fri`)、`status`、`first_ok_generated_at_jst`
        (ISO 8601、+09:00。`missing`・`pending` は空)、`minutes_after_deadline` (作成時刻 − 締切の分、小数 1 桁。
        早ければ負。`missing`・`pending` は空)、`provider_lag_seen` (`true` / `false`)
      - 要約: `on_time`・`late`・`missing`・`pending` の日数、`current_on_time_streak` (判定済みの最後の日から遡って
        続く `on_time` の日数)、`current_streak_excusing_provider_lag` (同じ数え方で、`provider_lag_seen` が true の
        `late`・`missing` の日を飛ばす。途切れさせず、数にも入れない)、`longest_on_time_streak`、使った締切と
        `--as-of-utc`
- [ ] exit code: `--require-streak N` を付けて、`current_on_time_streak` (`--excuse-provider-lag` があるときは
      `current_streak_excusing_provider_lag`) が N 未満なら 1。`provider_health.csv` が無い、列が足りない、`--start` が
      `--end` より後、のどれかなら 2
- [ ] test (`tests/scripts/` に new、network なし・乱数なし): 純関数に行を直接渡して、on_time・late・missing・pending、
      締切ちょうど (on_time) と 1 秒後 (late)、`idempotent_skip` の行だけの日 (missing)、`ok` が 2 行ある日 (早い方)、
      翌日未明に作られた batch (late)、lag 行の帰属 (`as_of_jst` が前の営業日でも生成された日に付く)、週末をまたぐ
      streak、lag のある日を飛ばす streak、`--as-of-utc` より後の行の無視、を確かめる。CLI は `tmp_path` の小さな CSV で
      `--require-streak` の exit code 0 / 1、`--excuse-provider-lag` を付けると 1 が 0 に変わる例、入力不備の 2 を
      確かめる。09:00 JST より前の lag 行だけの日は `provider_lag_seen` が false になることも確かめる

### F. 契約の test `tests/ops/test_workflow_contracts.py` (new、stdlib だけ。workflow を text として読む)
- [ ] `.github/workflows/` のうち `git push origin HEAD:"$FX_DATA_BRANCH"` を含む file はすべて、
      `group: fx-daily-data-writer` と `cancel-in-progress: false` を含む。この検出で B の 4 つの file がすべて見つかる
      ことも確かめる (push の行の書き方が変わって検出から漏れたときに落ちるように)
- [ ] `fx-daily-protocol.yml`: `last_retry` と `source` の input 定義、`github.event.inputs.last_retry || '1'` と
      `github.event.inputs.source` の参照、`run-name:`、A の echo の行があり、D で削除した 3 つの step 名と
      `action-send-mail` が無い
- [ ] `fx-price-alert.yml`: `group: fx-price-alert`、`FX_ALERT_GAP_GRACE_HOURS`、`source` の input 定義、
      `github.event.inputs.source` を使った `run-name:` がある
- [ ] B の 5 つの workflow すべてに `timeout-minutes:` があり、`queue:` が無い

### G. 文書
- [ ] `docs/specs/fx_price_alert_v1.md`:
      - §1 の「three retry attempts ending 20:23 JST」を、起動が外部スケジューラと予備の cron になることに合わせて直す
      - §3.3 を新しい規則で書き直す: 式、`FX_ALERT_GAP_GRACE_HOURS` と例 (`1.5` = 当日 09:30 JST、`14` = 当日 22:00 JST、
        `23` = 翌日 07:00 JST、`24` = 翌日 08:00 JST で batch を作れる期限)、既定が `24` である理由、前回の状態に
        依存しないこと、Issue を閉じた後も gap が続いていれば次の run で改めて出ること、未達が何日続いても投稿は発火の
        1 回であること、2026-11-17・11-25・11-27 の経緯。削除した関数名と「Sticky once active」の段落は残さない
      - §3.4 の config error の対象に `FX_ALERT_GAP_GRACE_HOURS` を足す
      - §7: `target_business_date_jst` への参照を直す。「`fx_protocol.calendar` は祝日を扱う」という記述を実装に合わせる
        (`is_protocol_business_day` も月〜金だけで、docstring に `Holidays are not excluded.` とある)
- [ ] `docs/specs/fx_daily_automation_v1.md` § GitHub Actions workflow: Triggers に input `last_retry`・`source` と A の
      対応、concurrency と `timeout-minutes`、「主な起動は外部スケジューラ、cron 3 本は予備」であることを書く
- [ ] `docs/specs/fx_ops_schedule_v1.md` (new):
      - 起動の契約: `POST /repos/{owner}/{repo}/actions/workflows/{file}/dispatches`、body は `ref` (`main`) と
        `inputs`。`inputs` は workflow ごとに違う: `fx-daily-protocol.yml` は `last_retry` と `source`、
        `fx-price-alert.yml` は `source` だけ (定義に無い input を送ると起動が拒まれるので、body を使い回さない)。
        fine-grained token に要る権限は repository permission の Actions (read and write)
      - 時刻表: planning §4 Stage 1 の表を写す (暫定であることと、planning が正であることを書く)
      - concurrency: 2 つの group。待機できるのは group ごとに 1 本で、待機中の run は新しい run に置き換えられて
        cancelled になる。同じ group の run が 3 本、1 本の実行時間 (ふつう 1 分未満) のうちに重なったときだけ起きる。
        置き換えられたのが daily なら次の起動が補うが、週次・月次の pipeline と `last_retry=1` の run は補われない
        ので、cancelled になっていたら起動し直す
      - O1 の測り方: E の定義。`generated_at_utc` は run の中の時刻で、push は同じ job の中で続くこと。記録が残らない
        失敗 (取得の失敗など、Step 7 まで進まなかった run) は `missing` になり、`provider_lag_seen` も付かないこと
      - gap 判定との関係: 締切 09:30 JST は `FX_ALERT_GAP_GRACE_HOURS=1.5`、確認は 09:45 JST の起動。
        既定の `24` は外部スケジューラを使い始めるまでの値
- [ ] `ruff check .` / `pytest -q` pass (lint は CI と同じ `ruff==0.15.8`。`.github/workflows/ci.yml` が pin している。
      新しい版は既存コードに別の指摘を出すが、それは直さない)

## Scope
- IN: `.github/workflows/fx-daily-protocol.yml`、`fx-analysis-pipeline.yml`、`fx-weekly-report.yml`、
      `fx-monthly-review.yml`、`fx-price-alert.yml`、`scripts/run_fx_price_alert.py`、
      `scripts/run_fx_daily_protocol.py` (docstring と comment だけ)、`scripts/report_ops_timeliness.py` (new)、
      `scripts/build_notification_summary.py` (削除)、`tests/ops/test_run_fx_price_alert.py`、
      `tests/ops/test_workflow_contracts.py` (new)、`tests/scripts/` (追加)、`docs/specs/fx_price_alert_v1.md`、
      `docs/specs/fx_daily_automation_v1.md`、`docs/specs/fx_ops_schedule_v1.md` (new)
- OUT: `src/ugh_quantamental/` (import するだけ)、cron の文字列、`fx-intraday-fetch.yml`、外部スケジューラの作成と
      token、repo 変数と secret の変更、運用手順書 `docs/ops/runbook.md` (Claude が planning の Open Question 4 の後に
      書く)、`.claude/skills/` (Claude が merge 後に直す)、データ品質ガード (FX-DATA-GUARD)、執行層の建値の時刻

## Allowed Dependencies (optional)
なし (標準ライブラリと既存の依存だけ。workflow の test に YAML parser を足さない)。

## Implementation Hints (optional)
- `FX_LAST_RETRY` の式の例:
  `${{ (github.event.schedule == '23 11 * * 1-5' || (github.event_name == 'workflow_dispatch' && (github.event.inputs.last_retry || '1') != '0')) && '1' || '0' }}`。
  `|| '1'` が要る: Actions の式は型の違う比較を数値に寄せるので、`inputs` が無い dispatch で
  `github.event.inputs.last_retry` が null のとき、`null != '0'` は偽になる。schedule の event では
  `github.event_name == 'workflow_dispatch'` が偽なので、後半全体が偽になる。
- `run-name` の例: `FX Daily Protocol (${{ github.event.inputs.source || github.event_name }})`。
- `FX_LAST_RETRY=1` の run だけが、fetch の失敗を赤にし (`Data fetch failed on final retry`)、金曜の週次 artifact を作る
  (`scripts/run_fx_daily_protocol.py`)。スケジューラは 12:10 JST の 1 本だけ `last_retry=1` で起動する。
- 実行時間の実測: 直近 40 本の daily run は 16〜58 秒、analysis pipeline の直近 10 本は 15〜20 秒が 8 本・24 秒と
  4 分 45 秒が 1 本ずつ (どちらも 2026-10-26 の手動実行)。alpha_vantage の retry は最長 15 + 30 + 60 = 105 秒。
- GitHub は 2026 年に、待機中の run を置き換えずに保持する `queue:` を concurrency に足したと報じられているが、公式 doc の
  本文を確認できていない。構文が通らないと日次の workflow ごと動かなくなるので、この brief では使わない
  (planning Open Question 10)。
- `nan` は `v < 0 or v > 24` では弾けない (どちらも偽)。`not (0 <= v <= 24)` で判定する。`math` は import しない
  (`TestIndependenceContract` が落ちる)。
- gap の規則は作業用コピーで試作済み。C の日付と期待値はその試作で通っている。既存 test は 71 本のうち 17 本が落ちる:
  削除する関数を呼ぶ 7 本、`was_active` を渡す 3 本、必須になった `grace_hours` が無い 6 本、既定値の変更による 1 本。
- `expected_forecast_date_jst` は今日から 1 日ずつ遡れば、`grace_hours` が 24 以下なら 4 日以内に必ず見つかる。
- `is_protocol_business_day` は `datetime` を取る (`date` を渡すと `AttributeError`)。
- `provider_health.csv` に行が付くのは、Step 7 の 7e まで進んだ run だけ (`automation.py`、`generated_at_utc` は run の
  中の `obs_now`)。途中で失敗した run (2026-11-27 の 3 本など) は行を残さない。`run_status` が `ok` の行は、その日の
  batch を作った run に付き、1 つの `as_of_jst` に多くて 1 行 (2026-12-08 までの 518 行で、175 日のうち 174 日に 1 行。
  2026-03-25 は `idempotent_skip` だけ)。provider が遅れた日は、`as_of_jst` が前の営業日・lag 1 の `idempotent_skip` 行に
  なる (2026-10-23 の 2 行)。
- 参考値 (review で突き合わせる): 2026-12-08 までの記録に E の定義を当てると、2026-10-01〜12-08 の 49 営業日は
  `on_time` 2 (12/1・12/2)、`late` 45、`missing` 2 (10/23・11/27)。`provider_lag_seen` は 10/23 と 11/23〜11/26。
  11/23〜11/26 は provider の遅れではなく、#146 より前の run が JST の翌日未明に始まって付いた lag 行 (findings §4.3 の
  「偽の lag」) で、定義どおりに拾われる。lag の行を 08:00 JST から数えると、全期間で 2026-03-31 だけが余分に付く
  (08:26 JST の run の lag 行。足が確定する前)。
- gap の再生 (2026-11-02〜12-08。既存の alert の cron が予定どおり届いたとして、実際の batch の作成時刻に当てる):
  新しい規則の既定 `24` では発火は 1 回 (本物の 11/27)。`14` では 7 回で、うち 6 回は batch が後から届いた日。
  `1.5` では 24 回 (スケジューラを使い始める前に `1.5` にしない)。今の規則では 3 回 (11/17・11/23・12/7) で、
  どれも batch が後から届いた日に立ち、11/23 の分は 12/1 まで解除されず、本物の 11/27 がその中に埋もれる。
- script の test は、既存の `tests/scripts/` と同じく `importlib` で file から読み込む。

## Required Outputs
- Branch name: `codex/fx-ops-schedule`
- PR title: `feat(ops): dispatch-driven schedule contract, stateless data-gap alert and O1 timeliness report`
- Expected files changed: 上の IN のとおり
- Required tests: C の gap 規則 (既定 24 の 3 つの再現・grace 4 通り・範囲外・本文・`main()` の config error)、
  E の純関数と CLI、F の契約

## Done When
- All acceptance criteria are checked
- `ruff check .` passes
- `pytest -q` passes
- PR body starts with a Completion Summary
- Completion Summary に、書き直した既存 test の名前 (17 本以内) と、F の test が落ちる例 (group を 1 つ外した場合) を
  確かめたことを示す
