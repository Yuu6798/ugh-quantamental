# Task Brief: FX-RESEARCH-DATA - 長期日足の取得と保存

## Phase
自動運用化プログラム 2027 (`docs/auto_ops_2027_planning.md`) Stage 2 の 1、Milestone 19 の前半。関係する節は
planning §3.1 (足の定義)、§5.3 (長期データ)、Open Question 2 (全履歴が無料の key で取れるか) と 3 (置き場所)。
後半は `docs/briefs/2026-12_FX-RESEARCH-BASE.md` で、この brief の merge を前提にする。engine・protocol の挙動は
変えない。

## Goal
USDJPY の日足を、本番と同じ取得元・同じ足の定義 (alpha_vantage の `FX_DAILY`) で取れる限り遡って取得し、確定した足
だけを、内容を検証できる形 (CSV と manifest) で専用の branch に保存する。保存した履歴を読み戻して検証する loader を
用意する。実データの取得は merge 後にユーザーが workflow を起動して行う (この brief の完了条件ではない)。

## Acceptance Criteria

### A. 取得 (`src/ugh_quantamental/fx_protocol/data_sources.py`)
- [ ] 純関数 `_parse_av_daily_history(payload, *, fetched_at_utc) -> AvDailyHistory` (new)。`AvDailyHistory` (new) は
      `data_sources.py` に置く frozen な入れ物で、`windows` (古い順の `tuple[FxCompletedWindow, ...]`)、
      `skipped_entries`、`dropped_incomplete`、`retrieved_at_utc` を持つ
      - 各 entry は既存の `_av_date_to_window` で窓にする (足の定義を本番と同じにするため)
      - **形成中の足を入れない**: entry の日付 (UTC) が `fetched_at_utc` の UTC の日付以降のものは捨て、
        `dropped_incomplete` に数える (`_parse_av_snapshot` は `window_end_jst <= as_of_jst` で切っているが、全履歴には
        `as_of_jst` が無い。窓のラベルは UTC の 1 日より 1 時間早く終わるので、窓の終わりでは切れない)
      - 土日の日付は数えずに捨てる (`_av_date_to_window` と同じ)
      - `skipped_entries` に数えるもの: OHLC を数値にできない entry、日付として読めない entry、平日なのに
        `_av_date_to_window` が `None` を返した entry
      - 判定の順序 (1 つの entry はどれか 1 つにだけ当たる): 日付として読めない → `skipped_entries`。土日 → 数えない。
        日付が `fetched_at_utc` の UTC の日付以降 → `dropped_incomplete`。OHLC を数値にできない、または窓にできない →
        `skipped_entries`。それ以外は窓にする
      - 時系列が空 (`Note` / `Information` だけの応答) は、`_parse_av_snapshot` と同じ文言
        `Alpha Vantage returned no time-series data. API message: ...` の `FxDataFetchError`
- [ ] `AlphaVantageXMarketDataProvider.fetch_daily_history() -> AvDailyHistory` (new): `FX_DAILY` を
      `outputsize=full` で取得し、上の純関数に渡す。`fetched_at_utc` は request を送る前の時刻で、`retrieved_at_utc` は
      それと同じ値にする。時系列が空の応答に対する retry は `fetch_snapshot` と同じ回数・同じ
      待ち時間にする (retry の loop を private な helper に切り出してよい。`fetch_snapshot` の挙動と
      `_AV_OUTPUT_SIZE = "compact"` は変えず、既存の `tests/fx_protocol/test_data_sources_alphavantage.py` が無変更で通る)
- [ ] test (`tests/fx_protocol/test_data_sources_alphavantage.py` に追加。network なし、時計に依存しない):
      正常な payload、`fetched_at_utc` 当日と翌日の entry を含む payload (2 つとも平日の日付にする。どちらも入らず
      `dropped_incomplete` が 2)、土日の entry (数えない)、数値にできない entry と壊れた日付 (`skipped_entries`)、
      `Information` だけの payload (retry の後に上の文言。API message が例外に入る)。
      切り捨ての境界は次の 3 つで固定する (窓の終わりで切る実装では通らない):
      - 月〜木の日付の entry は、`fetched_at_utc` が同じ日の 23:30 UTC なら捨てる (窓の終わりは 30 分前に過ぎている)
      - 前日の日付の entry は残す
      - 金曜の日付の entry は、`fetched_at_utc` が土曜 (UTC) なら残す (窓の終わりは月曜 08:00 JST でまだ先)

### B. 保存の形式と loader (`src/ugh_quantamental/fx_research/history.py`、package ごと new)
- [ ] `write_daily_history(windows, out_dir, *, vendor, feed_name, retrieved_at_utc, skipped_entries, dropped_incomplete)`
      (new) が次の 2 つを書く
      - `usdjpy_daily_alpha_vantage.csv` (new): 列は `window_start_jst,window_end_jst,open_price,high_price,low_price,close_price`
        (`FxCompletedWindow` の field 名)。時刻は ISO 8601 (+09:00)、古い順、数値は `repr(float)`
      - `manifest.json` (new): `vendor` (`alpha_vantage`)、`feed_name` (`FX_DAILY/USDJPY`。どちらも `_parse_av_snapshot` が
        provenance に入れる値と同じで、script が渡す)、`retrieved_at_utc`、`row_count`、`first_window_start_jst`、
        `last_window_start_jst`、`skipped_entries`、`dropped_incomplete`、`non_contiguous_joins` (`window_end_jst` が次の行の
        `window_start_jst` と一致しない箇所の数)、`missing_weekdays` (最初と最後の窓の間で、窓が無い月〜金の日数)、
        `sha256` (CSV の bytes)
- [ ] `parse_daily_history(rows) -> tuple[FxCompletedWindow, ...]` (new、純関数): 古い順であること、
      `window_start_jst` の重複が無いことを検証し、違反は `ValueError`。価格と窓の形は `FxCompletedWindow` の validator に
      任せる
- [ ] `load_daily_history(csv_path, manifest_path)` (new): CSV と manifest を読み、`sha256` と `row_count` が合わなければ
      `ValueError`。窓の tuple と manifest の内容を返す
- [ ] 書いて読み戻すと、窓が完全に一致する (float の `==`)
- [ ] `ugh_quantamental.fx_research` は SQLAlchemy 無しで import できる。import してよいのは標準ライブラリ、pydantic、
      `fx_protocol` の `data_models`・`models`・`calendar`・`market_ugh_builder`。`forecasting`・`automation`・
      `persistence` は import しない (`forecasting.py` は SQLAlchemy が要る)。test は `tests/fx_protocol/test_execution_reporting.py` の
      `test_module_importable_without_sqlalchemy` と同じやり方 (別 process で `sys.modules['sqlalchemy'] = None`)

### C. 取得の script と workflow
- [ ] `scripts/fetch_fx_history.py` (new): `ALPHAVANTAGE_API_KEY` で `fetch_daily_history()` を呼び、`--out-dir` に B の
      2 ファイルを書く。成功したら manifest の要約 (行数、最初と最後の日付、`skipped_entries`、`dropped_incomplete`、
      `non_contiguous_joins`、`missing_weekdays`) を stdout に出す。取得に失敗したら何も書かず、API message を stderr に
      出して exit code 2。key が無ければ exit code 2
- [ ] `.github/workflows/fx-research-data.yml` (new): trigger は `workflow_dispatch` だけ。上の script を実行し、branch
      `fx-research-data` (new。無ければ orphan で作る — `fx-daily-protocol.yml` の「Check out or create data branch」と同じ
      手順) の `history/` に 2 ファイルを commit / push する。`permissions: contents: write`、
      `concurrency` は `group: fx-research-data` と `cancel-in-progress: false`、job に `timeout-minutes: 15`。
      script が失敗したら commit しない。
      **`fx-daily-data` には一切書かない**: `grep -c "fx-daily-data\|FX_DATA_BRANCH" .github/workflows/fx-research-data.yml` が 0
- [ ] test (`tests/scripts/` に new): provider を差し替えて、成功時に 2 ファイルができ manifest が CSV と合うこと、
      失敗時に何も書かれず exit code 2 になること

### D. 文書
- [ ] `docs/specs/fx_research_base_v1.md` (new) の §1 として、CSV と manifest の列、形成中の足を捨てる規則、
      `skipped_entries` に数えるもの、branch と workflow、loader の検証を書く (§2 以降は FX-RESEARCH-BASE が足す)
- [ ] `ruff check .` / `pytest -q` pass (lint は CI と同じ `ruff==0.15.8`。`.github/workflows/ci.yml` が pin している)

## Scope
- IN: `src/ugh_quantamental/fx_protocol/data_sources.py` (追加と、retry の helper への切り出しだけ)、
      `src/ugh_quantamental/fx_research/__init__.py` と `history.py` (new)、`scripts/fetch_fx_history.py` (new)、
      `.github/workflows/fx-research-data.yml` (new)、`docs/specs/fx_research_base_v1.md` (new)、
      `tests/fx_research/` (new)、`tests/scripts/` (追加)、`tests/fx_protocol/test_data_sources_alphavantage.py` (追加だけ)
- OUT: `fetch_snapshot` と `_parse_av_snapshot` の挙動、engine、`automation.py`、既存の workflow、`fx-daily-data` branch、
      判断点・指標・分割・登録簿・調査 (FX-RESEARCH-BASE)、alpha_vantage 以外の取得元

## Allowed Dependencies (optional)
なし (標準ライブラリと既存の pydantic)。

## Implementation Hints (optional)
- alpha_vantage は、その UTC の日がまだ終わっていなくても当日の足を返すことがある (本番の記録: 2026-03-25 23:25 UTC の
  run が、UTC 3/25 の足を使う 3/26 08:00 JST 締めの窓を受け取っている)。A の切り捨てはこのため。
- 無料の key で `outputsize=full` が使えるかは未確認 (planning Open Question 2)。実装と test は payload を差し替えて進める。
  premium の案内が返る場合は `Information` だけの応答になり、A の例外と C の exit code 2 で表に出る。
- 本番の snapshot に残る 284 窓 (2025-11-05〜2026-12-07) には、不連続も平日の欠けも無い (2025-12-25 と 2026-01-01 の足も
  ある)。古い年については分からないので、manifest の `non_contiguous_joins` と `missing_weekdays` で確かめる。
- branch の名前と「workflow だけが書く」という方針は planning Open Question 3 の案で、merge のときにユーザーが決める。
- `AvDailyHistory` は `NamedTuple` でも frozen な dataclass でもよい。`data_sources.py` に置き、script がそれを受け取って
  `write_daily_history` に渡す (`fx_research` からは import しない)。

## Required Outputs
- Branch name: `codex/fx-research-data`
- PR title: `feat(research): full daily history fetch with completed bars only, CSV and manifest`
- Expected files changed: 上の IN のとおり
- Required tests: A の 5 通りの payload、B の検証・読み戻し・import、C の成功と失敗

## Done When
- All acceptance criteria are checked
- `ruff check .` passes
- `pytest -q` passes
- PR body starts with a Completion Summary
- Completion Summary に、`fetched_at_utc` 当日の entry が CSV に入らないことを確かめた test の名前を示す
