# Task Brief: FX-RESEARCH-BASE - 長期日足の取得と、入力を検証する研究基盤

## Phase
自動運用化プログラム 2027 (`docs/auto_ops_2027_planning.md`) Stage 2 の 1、Milestone 19。横断契約は planning §3.2
(point-in-time)、§3.4 (データの分割と試行の記録)。engine・protocol・`execution_version` は変えない (読み取りと新規
package だけ)。

## Goal
USDJPY の長期日足を本番と同じ足の定義で取得して保存し、その上で「判断時点で使えた入力」だけを作って翌窓の結果と
突き合わせる研究用の基盤を作る。最初の調査として、現行の 5 統計量と engine v2.8 の方向・値幅の入力を長期データで
測る (2026-12-09 の 12 か月・264 日の scratch 分析を、再現できる形で 10 年以上に延ばす)。

## Acceptance Criteria

### A. 長期日足の取得 (network は GitHub Actions 上だけ)
- [ ] `src/ugh_quantamental/fx_protocol/data_sources.py` の `AlphaVantageXMarketDataProvider` に
      `fetch_daily_history() -> tuple[FxCompletedWindow, ...]` (new) を足す。`FX_DAILY` を `outputsize=full` で 1 回
      呼び、各 entry を既存の `_av_date_to_window` で窓にして、古い順に返す。`fetch_snapshot` の挙動と
      `_AV_OUTPUT_SIZE = "compact"` は変えない (既存の `tests/fx_protocol/test_data_sources_alphavantage.py` が無変更で通る)
- [ ] 時系列が空の応答 (`Note` / `Information`) は、`fetch_snapshot` と同じ retry の後、既存の文言
      `Alpha Vantage returned no time-series data. API message: ...` の `FxDataFetchError` にする。premium 専用の案内が
      返った場合も同じ経路で、API message が例外に入ること (test: `Information` だけの payload)
- [ ] `scripts/fetch_fx_history.py` (new): 上の関数で取得し、`--out-dir` に次の 2 つを書く
      - `usdjpy_daily_alpha_vantage.csv` (new): 列は `window_start_jst,window_end_jst,open_price,high_price,low_price,close_price`
        (`FxCompletedWindow` の field 名)。時刻は ISO 8601 (+09:00)、古い順、`window_start_jst` の重複なし
      - `manifest.json` (new): `vendor` (`alpha_vantage`)、`feed_name` (`FX_DAILY/USDJPY`)、`retrieved_at_utc`、`row_count`、
        `first_window_start_jst`、`last_window_start_jst`、`skipped_entries` (数値にできなかった entry と、窓にできなかった
        平日 entry の数)、`non_contiguous_joins` (`window_end_jst` が次の行の `window_start_jst` と一致しない箇所の数)、
        `sha256` (CSV の bytes)
      - 取得に失敗したら何も書かず、API message を stderr に出して exit code 2
- [ ] `.github/workflows/fx-research-data.yml` (new): trigger は `workflow_dispatch` だけ。`ALPHAVANTAGE_API_KEY` で
      上の script を実行し、branch `fx-research-data` (new。無ければ orphan で作る — `fx-daily-protocol.yml` の
      「Check out or create data branch」と同じ手順) の `history/` に 2 ファイルを commit / push する。
      `permissions: contents: write`、`concurrency: group: fx-research-data`。
      **`fx-daily-data` には一切書かない**: `grep -c "fx-daily-data\|FX_DATA_BRANCH" .github/workflows/fx-research-data.yml` が 0

### B. 研究用 package `src/ugh_quantamental/fx_research/` (new、標準ライブラリと pydantic だけ)
- [ ] `history.py`: `parse_daily_history(rows) -> tuple[FxCompletedWindow, ...]` (純関数。順序・重複・価格を検証し、
      違反は `ValueError`) と、CSV と `manifest.json` を読んで `sha256` と `row_count` を照合する
      `load_daily_history(csv_path, manifest_path)`。不一致は `ValueError`
- [ ] `pit.py`: `iter_decision_points(windows, *, min_history=20, max_history=100)` が、各判断点について
      `(snapshot, outcome_window)` を返す。`snapshot` は `FxProtocolMarketSnapshot` で、`as_of_jst` =
      `outcome_window.window_start_jst`、`completed_windows` = それより前の最大 `max_history` 本、`current_spot` =
      直前の窓の終値 (alpha_vantage の本番 snapshot と同じ)。次のどちらかに当たる判断点は**出さない** (数は呼び出し側が
      取れるようにする): 直前 `min_history` 本の中に不連続がある、直前の窓の `window_end_jst` が `outcome_window` の
      `window_start_jst` と一致しない
- [ ] 先読みが無いことの test: どの判断点でも `snapshot.completed_windows` の全窓が `window_end_jst <= as_of_jst`、
      かつ `outcome_window` の値を変えても `snapshot` と、そこから `compute_snapshot_statistics` で作る統計量が変わらない
- [ ] `metrics.py` (純関数、乱数なし): 入力の符号別の翌窓上昇率と 2 群の差の z、「入力の符号」と「常に up」の
      対比較 (片方だけ当たった日数の 2 つと z)、Pearson / Spearman (同順位は平均順位)、3 分位ごとの平均、
      平均・標本標準偏差 (n − 1)・t。標本が足りないときは `None` を返す (例外にしない)。各式は spec に書く
- [ ] `splits.py`: planning §3.4 の境界を定数にする — 研究期間は 2023-12-31 まで、holdout は 2024-01-01〜2025-11-30、
      既視期間は 2025-12-01 から (判定は `outcome_window.window_start_jst` の JST 日付)。holdout の行を返す関数は、
      登録簿にあり `status` が `passed_research_gate` の候補 ID を渡さないと `PermissionError`
      (文言 `holdout access requires a registered candidate that passed the research gate` (new))
- [ ] `registry.py` と `docs/research/candidate_registry.json` (new、初期値は候補 0 件): 候補 1 件は frozen な pydantic
      model (`candidate_id`、`registered_on`、`definition`、`parameters`、`status`)。`status` は `registered` /
      `passed_research_gate` / `rejected` の 3 値。ID の重複と未知の `status` は読み込み時に `ValueError`
- [ ] `ugh_quantamental.fx_research` は SQLAlchemy 無しで import できる (import だけを確かめる test)

### C. 最初の調査 `scripts/run_input_validity_study.py` (new)
- [ ] 入力は `--history-csv` / `--manifest` / `--out-dir`。`--expected-decision-days N` を必須にし、研究期間と既視期間の
      判断点の合計が N と違えば exit code 2 (件数を外から固定する、`AGENTS.md` §5.3)。**holdout は読まない**
      (`--split holdout` は B の `PermissionError` で止まる)
- [ ] engine の再現は、既存の replay と同じ経路を使う: `scripts/analyze_estar_lag.py` の `_replay_projection` /
      `_variant_config`、`scripts/replay_magnitude_counterfactual.py` の `_forecast_bp` / `VARIANTS`、
      `fx_protocol/forecasting.py` の `_magnitude_factor`。設定は v2.8 に固定する
      (`EXPANSION_MAX_BY_ENGINE_VERSION["v2.8"]`、`MAGNITUDE_CONVICTION_WEIGHT_BY_ENGINE_VERSION["v2.8"]`)
- [ ] 出力 `input_validity.md` と `input_validity_tables.csv` (new)。区分 (研究期間・既視期間) ごと、研究期間は暦年
      5 年ごとの小区分も出す:
      - 方向の入力 3 つ (`momentum_5d`、`spot_vs_sma20`、`prev_close_change_bp`): 符号別の日数と翌窓上昇率、差の z、
        「常に up」との対比較、翌窓変化との Pearson / Spearman
      - engine の 4 variant: `up` / `down` / `flat` の本数、`up` と出した日・`down` と出した日の翌窓上昇率、flat を除く
        的中率と「同じ頻度で `up` を出した場合」の期待値、`符号 × 翌窓変化` の平均と t
      - 値幅の入力 3 つ (`trailing_mean_abs_change_bp`、`trailing_mean_range` を価格比 bp にしたもの、`range_expansion`):
        翌窓の |変化| と値幅 (high − low) との Spearman、3 分位ごとの平均
      - 冒頭に CSV の `sha256`、行数、区分ごとの判断点の数、出さなかった判断点の数、engine の設定
- [ ] 本番との一致の確認 `--fxdata-dir` (任意): 保存済みの `ugh_v2_*` forecast のうち `market_data_vendor` が
      `alpha_vantage` で、`engine_version` が `EXPANSION_MAX_BY_ENGINE_VERSION` にあるものについて、長期データから
      作り直した向き (`forecast_direction`) と `expected_close_change_bp` が完全一致すること。作り直しは、その行の
      `engine_version` の設定で行う (Implementation Hints)。単位は **保存済みの variant 行 1 件**。`--fxdata-dir` を
      付けたときは `--expected-validated M` を必須にし、照合した件数が M と違う、1 件でも食い違う、対象日の判断点が
      長期データから作れない、のどれでも exit code 2。yahoo 由来の行は対象外として件数を表示する
- [ ] test (`tests/scripts/` に new、network なし・乱数なし): 決定的に作った合成の日足 (300 本以上、祝日相当の欠けを 1 か所
      含む) で、出力の主要な数値、`--expected-decision-days` の不一致、holdout の拒否を確かめる

### D. 文書
- [ ] `docs/specs/fx_research_base_v1.md` (new): CSV と manifest の列、判断点の定義と出さない条件、各指標の式、
      分割の境界、登録簿の形式、調査の出力
- [ ] `ruff check .` / `pytest -q` pass

## Scope
- IN: `src/ugh_quantamental/fx_protocol/data_sources.py` (`fetch_daily_history` の追加だけ)、
      `src/ugh_quantamental/fx_research/` (new)、`scripts/fetch_fx_history.py` (new)、
      `scripts/run_input_validity_study.py` (new)、`.github/workflows/fx-research-data.yml` (new)、
      `docs/specs/fx_research_base_v1.md` (new)、`docs/research/candidate_registry.json` (new)、
      `tests/fx_research/` (new)、`tests/scripts/` (追加)、`tests/fx_protocol/test_data_sources_alphavantage.py` (追加だけ)
- OUT: engine、`market_ugh_builder.py`、`forecasting.py`、`automation.py`、執行層、既存の workflow と script
      (`analyze_estar_lag.py` / `replay_magnitude_counterfactual.py` は import するだけで変えない)、`fx-daily-data` branch、
      損益の backtest (建玉・コスト・Sharpe・drawdown は M22 の brief)、価格以外の入力 (M21)、alpha_vantage 以外の
      取得元

## Allowed Dependencies (optional)
なし (標準ライブラリと既存の pydantic)。

## Implementation Hints (optional)
- alpha_vantage の日足は UTC の日付で、`_av_date_to_window` が 08:00 JST の窓にする (週末は捨てる)。平日の足が
  無い日があると、その前後で窓が不連続になる。B の 2 つの条件のうち、「直前の窓が `as_of_jst` で終わらない」は本番の
  Step 2 と同じ扱い (`automation.py` は最新窓が `as_of_jst` で終わらないと進まない)。「直前 20 本の中の不連続」は本番では
  検査されない (`FxProtocolMarketSnapshot` は順序だけを見る) が、研究では統計量が歪むので落とし、数を出す。
  本番の snapshot に残る 284 窓 (2025-11-05〜2026-12-07) には不連続も平日の欠けも無いので、C の `--fxdata-dir` の
  照合には影響しない。
- `FxProtocolMarketSnapshot` に要る `pair` と `market_data_provenance` は、`_parse_av_snapshot` と同じ値で埋める
  (`retrieved_at_utc` は manifest の値)。
- 日足は後から書き換わっていない: 本番の alpha_vantage の snapshot 173 本で、同じ窓の OHLC が snapshot によって違う
  例は 0 件。長期データから作り直した入力が保存済み forecast と完全一致する、という C の照合はこれが前提。
- 統計量は直近 20 本しか使わない (`compute_snapshot_statistics` の `_MIN_WINDOWS = 20`)。`max_history=100` は本番の
  snapshot (100 本) に合わせた値で、結果には影響しない。
- `_replay_projection` と `_forecast_bp` は script 内の関数なので、`replay_magnitude_counterfactual.py` と同じく
  `sys.path` に `scripts/` を足して import する。package 側 (`fx_research`) からは import しない。
- 版ごとの作り直しは、`replay_magnitude_counterfactual.py` の `run` が保存済み forecast の検証でやっている手順と
  同じにする: variant の設定に、その版の `volatility_expansion_max` (`EXPANSION_MAX_BY_ENGINE_VERSION`) と
  `magnitude_conviction_weight` (`MAGNITUDE_CONVICTION_WEIGHT_BY_ENGINE_VERSION`) を入れ、
  `_forecast_bp(..., conviction_factor=0.5 + 0.5 * conviction, expansion=True, magnitude_factor=_magnitude_factor(...))`。
  `forecast.csv` は float を repr で書くので、完全一致 (`==`) で比べられる。C の調査本体は v2.8 の値で同じ手順を使う。
- 無料の key で `outputsize=full` が使えるかは未確認 (planning Open Question 2)。実装と test は payload を mock して
  進める。実データの取得は merge 後にユーザーが workflow を起動して行い、premium の案内が返ったら planning の
  Open Question 2 に戻す (この brief の完了条件ではない)。
- 2026-12-09 の scratch 分析 (snapshot に残る 284 本から 264 判断点) の値は planning §1.1 にある。C の出力の既視期間は
  これと同じ向きになるはずで、review で突き合わせる。

## Required Outputs
- Branch name: `codex/fx-research-base`
- PR title: `feat(research): long daily history, point-in-time inputs and the input validity study`
- Expected files changed: 上の IN のとおり (既存ファイルの変更は `data_sources.py` と alpha_vantage の test への追加だけ)
- Required tests: A の履歴取得 (正常・`Information` だけの payload)、B の検証・先読みなし・指標・holdout の拒否・
  登録簿、C の合成データでの調査と 2 つの件数固定

## Done When
- All acceptance criteria are checked
- `ruff check .` passes
- `pytest -q` passes
- PR body starts with a Completion Summary
- Completion Summary に、合成データでの `input_validity.md` の冒頭 (sha256・判断点の数) と、`--expected-validated` の
  照合が一致・不一致の両方で期待どおり動いた test 名を示す
