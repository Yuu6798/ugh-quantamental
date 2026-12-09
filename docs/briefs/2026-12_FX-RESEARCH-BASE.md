# Task Brief: FX-RESEARCH-BASE - 判断点・指標・分割と登録簿、現行の入力の長期検証

## Phase
自動運用化プログラム 2027 (`docs/auto_ops_2027_planning.md`) Stage 2 の 1、Milestone 19 の後半。横断契約は planning §3.1
(判断時刻までに確定した足だけを入力にする)、§3.4 (データの分割と試行の記録)、§3.5 (holdout を開く順序)。
**前提: `docs/briefs/2026-12_FX-RESEARCH-DATA.md` が merge 済み** (`fx_research/history.py` と
`docs/specs/fx_research_base_v1.md` §1 がある)。engine・protocol・`execution_version` は変えない (読み取りと新規の
module だけ)。

## Goal
長期の日足から「判断時点で使えた入力」だけを作って翌窓の結果と突き合わせる基盤 (判断点、指標、分割、候補の登録簿) を
作る。最初の調査として、現行の統計量と engine v2.8 の方向・値幅の入力を長期データで測る (2026-12-09 の 12 か月・
264 日の scratch 分析を、定義を固定した再現できる形で、取得できた全期間に延ばす)。損益の backtest は対象外。

## Acceptance Criteria

### A. 判断点 (`src/ugh_quantamental/fx_research/pit.py`、new)
- [ ] `build_snapshot_at(windows, as_of_jst, *, provenance, max_history=100) -> FxProtocolMarketSnapshot | None` (new)。
      `window_end_jst <= as_of_jst` の窓だけを使い、その最後の窓が `as_of_jst` ちょうどで終わり、かつ 20 本以上あるとき
      だけ snapshot を返す (それ以外は `None`)。`completed_windows` は最後の `max_history` 本、`current_spot` は最後の窓の
      終値、`pair` は USDJPY。本番の alpha_vantage の snapshot と同じ作り (`_parse_av_snapshot`)。`max_history` が
      20 未満なら `ValueError`
- [ ] `build_decision_points(windows, *, provenance, max_history=100) -> DecisionPointSet` (new)。各窓 W を結果の窓として、
      `build_snapshot_at(windows, W.window_start_jst, ...)` が snapshot を返すものだけを判断点にする
      - `DecisionPoint` (new): `snapshot`、`outcome_window`、`lookback_has_gap` (snapshot の直近 20 本の間の 19 個の
        継ぎ目に、`window_end_jst` と次の `window_start_jst` が一致しない箇所があれば true)
      - `DecisionPointSet` (new): `points` と、出さなかった数 2 つ — `skipped_short` (前の窓が 20 本に足りない) と
        `skipped_stale` (20 本以上あるが、直前の窓が W の開始で終わらない)
      - 判断点は**落とさずに印を付ける**: 直近 20 本の中に不連続があっても、本番は forecast を作る
        (`FxProtocolMarketSnapshot` は順序だけを検査する)
- [ ] 先読みが無いことの test: すべての判断点で `snapshot.completed_windows` の全窓が `window_end_jst <= as_of_jst`。
      結果の窓の OHLC を変えても、`snapshot` と `compute_snapshot_statistics(snapshot)` が変わらない
- [ ] `max_history` を 20・57・100 に変えても `compute_snapshot_statistics` の結果が同じであることの test
      (統計量は直近 20 本だけを使う)

### B. 指標 (`src/ugh_quantamental/fx_research/metrics.py`、new。純関数、乱数なし)
次の定義をそのまま実装し、spec に式を書く。標本が足りないときは例外にせず `None` を返す。

| 項目 | 定義 |
|---|---|
| 結果の変化 | 結果の窓の `(close − open) / open × 10_000` (本番の `realized_close_change_bp`、`outcomes.py`) |
| 結果の値幅 | 結果の窓の `(high − low) / open × 10_000` |
| 上昇・下落 | 変化 > 0 が上昇、< 0 が下落。変化が 0 の日は、上昇率・的中率・対比較の分母から外し、日数を別に出す |
| 符号別の上昇率 | 入力 > 0 の日と入力 < 0 の日それぞれの上昇率 (入力が 0 の日は外す)。差の z は `(p1 − p2) / sqrt(p(1 − p)(1/n1 + 1/n2))`、`p` は 2 群を合わせた上昇率 |
| 「常に up」との対比較 | 入力も変化も 0 でない日のうち、b = 入力の符号が当たり、かつ下落した日 (入力だけ当たり)、c = 入力の符号が外れ、かつ上昇した日 (「常に up」だけ当たり)。z は `(b − c) / sqrt(b + c)` |
| engine の的中 | forecast が `up` か `down` で、変化が 0 でない日の 2×2。n は 4 つのマスの合計、的中率は `(up かつ上昇 + down かつ下落) / n`、`pu` は `up` の日の割合、`qu` は上昇した日の割合、「同じ頻度で up を出した場合」は `pu × qu + (1 − pu)(1 − qu)` |
| 符号 × 変化 | すべての判断点について、forecast が `up` なら +変化、`down` なら −変化、`flat` なら 0。平均、標本標準偏差 (n − 1)、t は `平均 / (標準偏差 / sqrt(n))` |
| 相関 | Pearson と Spearman (同順位は平均順位)。入力と変化の全判断点 (0 を含む) |
| 3 分位 | 入力の昇順に並べ (同値は日付順)、`k = n // 3` として下位 k 本・中位 k 本・残り。各群について、結果 (値幅や \|変化\|) の平均を出す |
| 値幅の入力の bp 化 | `trailing_mean_range / current_spot × 10_000` |
| `None` を返す条件 | 相関は n < 3 または片方の分散が 0。符号別の上昇率はその群が 0 本、z は片方の群が 0 本、または `p` が 0 か 1。engine の的中は n = 0。t は n < 2 または標準偏差が 0。対比較の z は b + c = 0。3 分位は n < 3 |

- [ ] test: 手で数えられる小さな例 (10〜20 行) で各定義の値を固定する。変化が 0 の日、入力が 0 の日、同順位、
      `None` の各条件を含む

### C. 分割と登録簿
- [ ] `splits.py` (new): planning §3.4 の境界を定数にする — 研究期間は 2023-12-31 まで、holdout は 2024-01-01〜2025-11-30、
      既視期間は 2025-12-01 から。判定は結果の窓の `window_start_jst` の JST 日付。
      `select_points(points, split, *, registry=None, candidate_id=None)` (new): `research` と `seen` は無条件で返す。
      `holdout` は、登録簿にあり、`status` が `eligible_for_holdout` で、`holdout_read_on` が空の候補の ID を渡したとき
      だけ返す。それ以外は `PermissionError`
      (文言 `holdout access requires a registered candidate that is eligible and has not read holdout yet` (new))
- [ ] `registry.py` (new) と `docs/research/candidate_registry.json` (new、初期値は候補 0 件)。候補 1 件は frozen な
      pydantic model: `candidate_id`、`registered_on`、`definition`、`parameters`、`status`、`holdout_read_on` (日付か null)、
      `trials` (試した組み合わせの list。既定は空)、`notes`
      - `status` は 5 値: `registered`、`eligible_for_holdout` (planning §3.5 の「判定の順序」の条件を研究期間で満たした。
        A の R1〜R5、または B の R1 (t ≥ 2.0) と R3〜R5)、
        `tier_a`、`tier_b`、`rejected`
      - 読み込み時に `ValueError` にするもの: ID の重複、未知の `status`、候補が 12 件を超える
        (`MAX_CANDIDATES = 12` (new)、planning §3.4)、`tier_a` か `tier_b` なのに `holdout_read_on` が空
- [ ] `select_points` は登録簿を書き換えない。holdout を読んだ日を `holdout_read_on` に書くのは、結果と同じ commit で
      行う手順として spec に書く (書いた後は guard が 2 回目を拒む)
- [ ] test: 境界の日 (2023-12-29、2024-01-01、2025-11-28、2025-12-01 の結果の窓)、holdout の拒否 4 通り (候補なし、
      `registered` のまま、`holdout_read_on` が入っている、ID が登録簿に無い) と許可 1 通り、登録簿の検証 4 通り

### D. 最初の調査 `scripts/run_input_validity_study.py` (new)
- [ ] 引数: `--history-csv`、`--manifest` (`load_daily_history` で照合)、`--out-dir`、`--expected-decision-days N` (必須)、
      `--exclude-gap-lookback` (任意)。研究期間と既視期間の判断点の合計が N と違えば exit code 2。
      **holdout は読まない** (読む引数を持たない。`select_points` の `research` と `seen` だけを使う)
- [ ] engine の再現は、既存の replay と同じ関数をそのまま使う (Implementation Hints の手順)。設定は v2.8 に固定する
- [ ] 出力 `input_validity.md` と `input_validity_tables.csv` (new)。区分 (研究期間・既視期間) ごと、研究期間は 5 年ごと
      (西暦が 5 で割り切れる年から 5 年) の小区分も出す。指標は B の定義:
      - 方向の入力 3 つ (`momentum_5d`、`spot_vs_sma20`、`prev_close_change_bp`): 符号別の日数と上昇率、差の z、
        「常に up」との対比較、変化との Pearson と Spearman
      - `directional_consistency`: `sign(momentum_5d) × 変化` との Pearson (続きやすさの入力として)
      - engine の 4 variant (`VARIANTS`): `up`・`down`・`flat` の本数、`up` と出した日と `down` と出した日の上昇率、
        的中率と「同じ頻度で up を出した場合」、符号 × 変化の平均と t
      - 値幅の入力 3 つ (`trailing_mean_abs_change_bp`、`trailing_mean_range` を bp にしたもの、`range_expansion`):
        結果の |変化| と値幅との Spearman、3 分位ごとの平均
      - 冒頭に、CSV の `sha256`、行数、区分ごとの判断点の数、`skipped_short`・`skipped_stale`、`lookback_has_gap` の
        判断点の数 (区分ごと・暦年ごと)、変化が 0 の日数、engine の設定
      - `--exclude-gap-lookback` を付けると、`lookback_has_gap` の判断点を外して同じ表を出す (`--expected-decision-days` は
        外した後の数と比べる)
- [ ] 本番との照合 `--fxdata-dir` (任意。付けたら `--expected-validated M` が必須):
      - 対象: `{fxdata-dir}/history/*/*/forecast.csv` の行のうち、`strategy_kind` が `VARIANTS` にあり、
        `market_data_vendor` が `alpha_vantage`、`engine_version` が `EXPANSION_MAX_BY_ENGINE_VERSION` にあるもの
      - 単位: `(as_of_jst, strategy_kind)`。同じ batch の写しが後の日付の directory にもあるので、内容が同じ重複は 1 件に
        まとめる。`forecast_direction` か `expected_close_change_bp` が食い違う重複があれば exit code 2
      - 作り直し: `build_snapshot_at(windows, as_of_jst, ...)` の snapshot から、その行の `engine_version` の設定で作る。
        `forecast_direction` と `expected_close_change_bp` が保存値と完全に一致すること (`==`)
      - `as_of_jst` が長期データの最後の `window_end_jst` より後の行は「範囲外」として件数を出し、照合に数えない。
        それ以外で snapshot を作れない行があれば exit code 2
      - 照合した件数が M と違う、または 1 件でも食い違えば exit code 2。yahoo 由来の行は対象外として件数を出す
- [ ] test (`tests/scripts/` に new、network なし・乱数なし。`forecasting` を import するので、`tests/fx_protocol/` と
      同じ `HAS_SQLALCHEMY` の skipif を付ける): 決定的に作った合成の日足 (300 本以上、平日の欠けを 1 か所含む) で、
      出力の主要な数値、`lookback_has_gap` の数、`--expected-decision-days` の不一致を確かめる。照合は、同じ合成の
      日足から同じ手順で作った `forecast.csv` を `tmp_path` に置いて、一致 (exit code 0)、1 行を書き換えた不一致、
      `--expected-validated` の不一致、範囲外の行、食い違う重複、範囲の中なのに snapshot を作れない行 (平日の欠けの
      直後の日)、のそれぞれを確かめる

### E. 文書
- [ ] `docs/specs/fx_research_base_v1.md` に §2 以降を足す: 判断点の定義と出さない条件・`lookback_has_gap`、B の表、
      分割の境界、登録簿の形式と `status` の遷移 (`registered` → `eligible_for_holdout` → holdout を 1 回読む →
      `tier_a` / `tier_b` / `rejected`)、guard が `select_points` にしか無いこと (判断点の一覧そのものは holdout の期間を
      含むので、script は必ず `select_points` を通す)、調査の出力、照合の単位
- [ ] `ruff check .` / `pytest -q` pass (lint は CI と同じ `ruff==0.15.8`。`.github/workflows/ci.yml` が pin している)

## Scope
- IN: `src/ugh_quantamental/fx_research/` (`pit.py`、`metrics.py`、`splits.py`、`registry.py` を追加)、
      `scripts/run_input_validity_study.py` (new)、`docs/research/candidate_registry.json` (new)、
      `docs/specs/fx_research_base_v1.md` (追記)、`tests/fx_research/` (追加)、`tests/scripts/` (追加)
- OUT: engine、`fx_protocol/` (import するだけ)、`fx_research/history.py` の形式、既存の workflow と script
      (`analyze_estar_lag.py` と `replay_magnitude_counterfactual.py` は import するだけで変えない)、`fx-daily-data` と
      `fx-research-data` の branch、損益の backtest (建玉・コスト・Sharpe・drawdown と研究ゲートの判定は、planning §9 の
      FX-RESEARCH-BACKTEST)、価格以外の入力 (Milestone 21)

## Allowed Dependencies (optional)
なし (標準ライブラリと既存の pydantic)。

## Implementation Hints (optional)
- engine の再現の手順 (この手順で、本番の alpha_vantage・v2.6〜v2.8 の 352 行が完全に一致することを確かめてある):
  1. `stats = compute_snapshot_statistics(snapshot)`
  2. `req = build_ugh_request_from_snapshot(snapshot, snapshot_ref=..., stats=stats)`
     (`fx_protocol/market_ugh_builder.py`)
  3. variant ごとに `cfg = _variant_config(v).model_copy(update={"volatility_expansion_max": ..., "magnitude_conviction_weight": ...})`。
     値は `EXPANSION_MAX_BY_ENGINE_VERSION` と `MAGNITUDE_CONVICTION_WEIGHT_BY_ENGINE_VERSION` の、その版のもの
     (調査の本体は `"v2.8"`)
  4. `res = _replay_projection(req, cfg, None)` (`scripts/analyze_estar_lag.py`)
  5. `direction, bp = _forecast_bp(req, res, cfg, stats["trailing_mean_abs_change_bp"], conviction_factor=0.5 + 0.5 * res.conviction, expansion=True, magnitude_factor=_magnitude_factor(res.conviction, cfg))`
     (`scripts/replay_magnitude_counterfactual.py`、`_magnitude_factor` は `fx_protocol/forecasting.py`)
- `_replay_projection` などは script の中の関数なので、`replay_magnitude_counterfactual.py` と同じく `sys.path` に
  `scripts/` を足して import する。package (`fx_research`) からは import しない。`forecasting.py` は SQLAlchemy が要るので、
  script とその test も SQLAlchemy が要る。package 側は FX-RESEARCH-DATA の import の規則のまま。
- `scripts/analyze_estar_lag.py` の docstring にある「OHLC からの再構成は本番と合わない (`current_spot` は別の feed)」は、
  yahoo の旧経路の話。alpha_vantage の `current_spot` は最新の完成窓の終値 (`_parse_av_snapshot`) なので、上の手順で合う。
- forecast の方向と bp は、直近 20 本と `current_spot` だけで決まる (DB、前日の状態、時計、event tag を使わない)。
  `forecast.csv` は float を `repr` で書くので、`==` で比べられる。日足は後から書き換わっていない (本番の alpha_vantage の
  snapshot 173 本で、同じ窓の OHLC が snapshot によって違う例は 0 件)。
- 照合の参考値 (review で突き合わせる): 2026-12-08 までの archive では、対象は 88 日 × 4 variant の 352 件 (v2.6 が 164、
  v2.7 が 108、v2.8 が 80)。`history/*/*/forecast.csv` の該当行は重複を含めて 412 行。yahoo 由来で対象外になるのは
  2026-09-29 の 4 行。「範囲外」になるのは、archive が長期データより新しいとき (長期データを取った後の日の forecast)。
  同じ日かそれより後に取った長期データなら、archive の最新の日も照合できる。
- `MarketDataProvenance` は `_parse_av_snapshot` と同じ値で埋める (`vendor`・`feed_name`・`retrieved_at_utc` は manifest から)。
- B の定義は、planning §1.1 の 12 か月の数字 (264 判断点。変化が 0 の日は 2026-01-01 と 2026-12-02 の 2 日) を作った
  scratch 分析と同じもの。review では、本番の snapshot に残る 284 窓を `write_daily_history` で書いた CSV に調査を
  走らせ (判断点 264)、§1.1 と突き合わせる。
- 合成の日足は、乱数を使わずに式で作る (例: 正弦波の和に小さな傾きを足す)。平日の欠けを入れると、その直後の 1 点が
  `skipped_stale`、続く 19 点が `lookback_has_gap` になる。

## Required Outputs
- Branch name: `codex/fx-research-base`
- PR title: `feat(research): point-in-time decision points, pinned metrics, splits and registry, input validity study`
- Expected files changed: 上の IN のとおり
- Required tests: A の判断点と先読みなし、B の定義、C の境界・guard・登録簿、D の調査と照合 6 通り

## Done When
- All acceptance criteria are checked
- `ruff check .` passes
- `pytest -q` passes
- PR body starts with a Completion Summary
- Completion Summary に、合成データでの `input_validity.md` の冒頭 (sha256・判断点の数・`lookback_has_gap` の数) と、
  照合の 6 通りの test 名を示す
