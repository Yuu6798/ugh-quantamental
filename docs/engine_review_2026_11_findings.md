# 2026-11 月次ロジックレビュー — findings

- 対象: USDJPY 日次予測プロトコル (theory v2 / engine v2.7 → **v2.8 (11/10 発行から)** / schema v1 / protocol v1)
- データ: 評価済みの **11/2〜11/25 の 18 営業日** (11/2〜11/9 は v2.7、11/10 以降は v2.8)。11/26 窓は 11/30 の catch-up 待ち、
  11/27 は forecast 欠落、11/30 は未発行
- 月次 artifact (正式版は 12/1 生成) の代わりに、`FX_PIPELINE_MODE=monthly FX_REPORT_DATE=20261201 python
  scripts/run_fx_analysis_pipeline.py` を scratchpad の data checkout で回した**暫定版**を使った (data branch には push して
  いない)。窓は 11/3〜11/30 の 20 営業日で、17 日を収録、3 日欠け (11/26・11/27・11/30)
- 前月: `engine_review_2026_10_findings.md` (v2.8 採用、PR #144)
- 本レビューは**報告のみ**で、コード・設定は変えていない。修正項目 (§9) は承認後に brief / PR にする

## 0. TL;DR

**engine (予測ロジック) は変えない。直すべきなのは自動化と測定器の 3 点で、うち 1 点は 12/4 (金) までに直さないと金曜の
forecast がまた消える。**

1. **[P0] as_of の決め方の欠陥 (自動化)** — `current_as_of_jst()` は「run 時点の JST の日付の 08:00」を返すので、JST 0〜8 時に
   始まった run は未来の as_of を作る。GitHub の cron 遅延が +8h40〜+11h56 に広がった 11/23 週は、初回 run がすべて JST の
   翌日に始まった。月〜木は provider 遅れの fallback で前日に戻って救われた (偽の lag / fallback 行が 4 本)。金曜は営業日
   ガードが先に効いて 3 run とも失敗し、11/27 の forecast と土曜の artifact が消えた (§4)。修正では、yahoo 経路が live の spot を
   使う先読み (§4.4) も同時に直す。11/27 の欠落は 11/30 08:00 JST 以降、執行層のゲートを `missing_decisions` で止める
   (10/23 と同じく除外リストへの追加が要る — §4.3)。
2. **[P1] regime 分類器の縮退 (測定器)** — `classify_regime` は 5 日窓の符号の多数派が 60% 以上で trending とする。0 でない
   5 個の符号なら多数派は必ず 3/5 = 60% 以上なので、系列の始まり (3/23、窓に変化が 2 つしかない日) を除き**常に trending**
   になる。「choppy 標本ゼロ
   22 週」は相場ではなく閾値の性質で、governance の `regime_direction_collapse` (CC-001) は月全体の方向率の言い換えに
   なっている (§6)。
3. **[P1] PRICE-ALERT の gap 判定** — cutoff 22:00 JST と「当日の forecast」基準が run の遅延と合わず、11/17・11/25 に
   「protocol 停止」を誤報し、forecast が JST 翌日に出る状態では平日に解除されない (§5)。

v2.8 の rollback trigger は 2 つとも不成立の見込み: 方向・FLAT の不一致は 48 件中 0 件。v2.8 発行の評価済み 12 日で、平均
誤差は mode C (v2.7 の係数) より **0.13〜0.17bp 小さい** (§2)。方向は 11 月も情報を持たず (UGH 22〜28%、technical の符号
的中 8/18・fundamental 5/18)、方向ロジックは変えない (§3)。執行層は live 建値が窓の残り約 7 時間 (JST 0〜1 時) に
ずれ込んでおり、ゲートの母集団をどう扱うかは判断が要る (§7)。

## 1. 判定の概要

| 項目 | 暫定の結果 | 本レビューの判断 |
|---|---|---|
| governance の自動判定 | `logic_audit` (flag: `regime_direction_collapse` trending 24%・`volatility_direction_collapse` normal 23%、CC-001 / CC-002) | 方向の変更はしない。CC-001 は分類器の縮退 (§6)、CC-002 は slice が月の 76% (CC-M09) |
| v2.8 の rollback trigger (前月 §8.1) | (a) 不一致 0/48、(b) v2.8 が −0.13〜−0.17bp | 維持 (§2)。正式判定は 12/1 の artifact と 11/26・11/30 を加えて 12 月月次で |
| `inspect_magnitude_mapping` (UGH が random_walk より 5.0bp 超悪いと発火) | UGH は random_walk より 18 日で 1.56〜1.75bp 悪い (暫定 review の 17 日窓では 1.65〜1.86bp) | 不発火 |
| `inspect_state_mapping` (30bp) | UGH の平均 magnitude 誤差 23.6〜24.7bp (暫定 review) | 不発火 |
| 自動化・監視・測定器 | §4〜§7 | 修正項目あり (§9) |

## 2. v2.8 の 11 月 A/B (前月 §8.3 N1)

`scripts/replay_magnitude_counterfactual.py --start 2026-11-02 --end 2026-11-27 --expected-validated 72` は本番 72 件 (18 日 ×
4 variant) を完全一致で再現した (11/26 は outcome 待ち、11/27 は batch なしで対象外)。mode C = v2.7 の係数、mode E = v2.8 (本番):

| 範囲 | α | β | γ | δ |
|---|---|---|---|---|
| v2.8 発行の評価済み 12 日 (11/10〜11/25) の平均誤差の差 (E − C) | −0.14 | −0.17 | −0.13 | −0.17 |
| 11 月 18 日 (v2.7 発行の 6 日を含む) | −0.11 | −0.12 | −0.10 | −0.12 |
| 平均 magnitude 誤差の差 (12 日) | +0.29 | +0.35 | +0.26 | +0.31 |
| 平均 \|記録値\| (12 日) C → E | 7.38 → 6.98 | 7.34 → 6.83 | 6.95 → 6.58 | 7.28 → 6.81 |

- (a) 方向・FLAT の不一致: 12 日 × 4 variant で 0 件。
- (b) v2.8 の平均誤差が mode C を 0.5bp 超上回る variant: 0。差を決めたのは 11/20 (conviction 0.805〜0.825 の `up` が −72.6bp に
  外れ、v2.8 の記録値が 17〜18% 小さかった分、2.35〜2.87bp 有利)。11/10〜11/19 の 8 日だけなら +0.14〜+0.15bp で v2.7 が
  有利だった — 改善の向きは高 conviction の外れの有無で決まる。
- 正式な窓に残る 11/26・11/30 で (b) が成立するには、2 日で合計 +8.5〜+9.0bp の差が要る (14 日平均で 0.5bp 超)。1 日の差は記録値の
  1/3 を超えず (|C − E| = 記録値 × |0.5c − 0.25| / 0.75)、記録値は |e*| ≤ 1 (`compute_e_star` の clamp) と拡大上限 1.0 から
  0.75·T (T は trailing 平均 |変化|、11/26 時点 26.4bp) を超えない。11/26 は α の +2.5bp だけが非 FLAT (差は最大 0.5bp)、11/30 は
  最大 6.6bp で、合計 7.1bp 前後は必要量に届かない — T が 33bp 前後まで跳ね上がらない限り (b) は成立しない。(a) は replay で確かめる。
- 平均 magnitude 誤差は前月の想定 (+0.17〜+0.22bp) と同じ向きで +0.26〜+0.35bp 悪化した。§1 の `inspect_state_mapping` には
  遠い。

## 3. 6 軸の要約 (11/2〜11/25、18 日)

| 軸 | 11 月 | 10 月 (前月 findings、governance 窓) | 読み |
|---|---|---|---|
| 方向 | α 4/18・β 5/18・γ 4/18・δ 5/18 (22〜28%、FLAT は外れ)。FLAT を除くと 33〜38% | 33〜39% | 「常に up」は 9/18 (50%)、prev_day_direction 8/18、simple_technical 8/18 |
| 平均誤差 | UGH 30.04〜30.24bp、random_walk 28.48bp (+1.56〜+1.75bp) | random_walk より +1.1〜+1.4bp | 中央値は 23.23〜23.87 vs 23.30 でほぼ同じ |
| Range | 4 variant とも 17/18 (11/20 だけ外れ) | 94.4% (10/22 だけ外れ) | 幅 197.75〜231.9pips。sharpness 基準が先 (据え置き) |
| State 正解 | 9/18 | — | 11/3・11/23 の `failure` は大変動の直後 |
| 予測の向き | 72 本中 up 48・down 2 (β の 11/6・11/10)・flat 22 | — | 上向きの偏り (gravity、CC-M07) とトレンド期の SMA 系 2 項 |
| conviction (非 FLAT) | 0.7 以上は 4 variant とも 0/2 (11/20・11/25) で、random_walk 比 −17〜−21bp と最大の損 | 「conviction は信頼度の順位付けになっていない」(§3) | 11 月も同じ。v2.8 は magnitude 側だけを切り離した |

- 方向の入力は 11 月も情報を持たない: technical の符号的中 8/18、fundamental 5/18 (前月 §2 は 147 日で 51〜53%)。前月に
  事前登録した gravity 側の候補 (G0・Gs、CC-M07 / N2) の再評価条件は「下落基調の月」で、11 月は 9/18 日が上昇・通算 +121.8bp
  なので条件を満たさない。AL1 (alignment の重複除去) は前月 CC-M01 で rejected され、再評価条件は置かれていない。どれも
  再評価はしない。
- e_star の向きは月の前半 (10/26〜11/13 発行) は前日の窓をなぞり、11/10・11/11 の急騰の後は SMA 系 2 項 (+0.52〜+1.00) が
  支配した (11/16 週報)。どちらも前月 §2.6 の機序の範囲内で、方向の情報を増やしてはいない。

## 4. [P0] 自動化: as_of の決め方と金曜の欠落

### 4.1 何が起きたか

| 週 | 初回 run の開始 (UTC) | JST | 結果 |
|---|---|---|---|
| 11/9 週 | 12:49〜14:05Z | 21:49〜23:05 | 正常 |
| 11/16 週 | 13:50〜14:42Z | 22:50〜23:42 | 正常 (PRICE-ALERT が誤報) |
| 11/23 週 | 15:22〜16:13Z | **翌日** 00:22〜01:13 | 月〜木は fallback で救済 (偽 lag 4 本)、**金曜は 3 run とも失敗** |

cron は 05:23 / 07:23 / 11:23 UTC で、遅延は 11/9 週 +7h12〜+10h16、11/16 週 +7h46〜+9h47、11/23 週 +8h40〜+11h56。

### 4.2 コードの挙動 (`fx_protocol/automation.py`、`calendar.py`)

- Step 1: `as_of_jst = current_as_of_jst(now_utc)` — **JST の日付の 08:00** を返す (`calendar.py` の docstring どおり)。JST
  0〜8 時に始まった run では as_of が未来になる。
- (a) 営業日でない日 (土日) は、前営業日の batch が完成しているときだけ前営業日へ繰り越し、無ければ `Today (... JST) is not a
  protocol business day, and the previous business day (...) has no complete forecast batch to carry over.` で失敗 (#130)。
- (b) `now_utc < as_of_jst` (08:00 前) も、前営業日の batch が完成しているときだけ繰り越す (FX-ASOF-FIXING、#135)。batch が
  無ければ Step 2 の「provider が 1 営業日遅れ」の fallback に落ちて as_of を前日へ戻す — forecast は正しいが、
  `provider_health` に lag 1 / fallback True が残る (`docs/specs/fx_daily_automation_v1.md` が明記している挙動)。
- つまり**月〜木の遅れた初回 run は救われ、金曜の遅れた初回 run は救われない**。設計は「初回 run は当日の JST のうちに
  始まり、日付をまたぐのは retry だけ」を前提にしていた。

### 4.3 影響

- 金曜: 3 run がそろって 15:00Z 以降 (遅れが初回 9h37・2 本目 7h37・最終 3h37 以上) に始まると、forecast が消える。11/27 は
  9h59 / 10h08 / 8h40。12/4 もこの水準なら同じ失敗になる。
- 月〜木: 救済が provider 遅れの fallback 頼みで、provider が本当に 1 日遅れた日に重なると最新窓が 2 営業日前になり、
  `Stale snapshot` で失敗する。
- 記録: 偽の lag / fallback 行 (11/23〜11/26 の 4 本)。11 月の月次閾値 (lag・fallback とも 30%) には届かないが、本物の遅れと
  区別できない。
- 失われたもの: 11/27 の forecast (永久欠落)、11/28 付の weekly v2 と執行層の artifact。11/26 窓の評価と執行の評価は 11/30 の
  catch-up で遅れて入る。
- 執行層のゲート: 11/27 は窓が閉じる 11/30 08:00 JST に `expected_decision_days` (`execution_reporting.py`) へ入り、
  execution.csv が無いので `missing_decisions` / `missing_live` でゲートが止まる。10/23 と同じく `EXECUTION_EXCLUDED_AS_OF`
  (`execution.py`) への追加が要る (spec `fx_execution_layer_v1.md` §9)。

### 4.4 修正案 (FX-ASOF-LATE-RUN、新規)

営業日 d について **d 08:00 ≤ now < d 08:00 + 24 時間** なら protocol 日を d とし、その日の batch が無ければ作る (今の (b) の
救済を、provider の fallback を経由せずに行う)。月〜木はこれが「翌営業日 08:00 まで」と同じで、金曜は「土曜 08:00 まで」に
なる — 金曜の窓そのものは月曜 08:00 まで続くので、土曜 08:00 は新しく置く 24 時間の期限。範囲の外 (土曜 08:00 以降・日曜・
月曜 0〜8 時) は今の週末ガード (完成した batch があるときだけ繰り越し、無ければ失敗) のまま。

- 効果: 11/27 の 3 run はどれも金曜の forecast を作れた。偽の lag 行は出ない。Step 2 の 1 日 fallback は、本当に provider が
  遅れたときだけに戻る。
- 守る性質: 入力は as_of 08:00 までの完成窓のまま。土曜 08:00 以降の、batch が無い金曜分は今と同じく失敗させる (本物の障害)。
- #135 の不変条件 (`automation.py`: 救済で fixing 後に forecast を作らない) を緩める変更になる。月〜木の fallback 経路では既に
  起きていることを明示的に認める形なので、brief と spec にそう書く。
- **先読みの条件**: 「入力は as_of 時点まで」は alpha_vantage 経路 (`current_spot` = 最新の完成窓の終値、`data_sources.py`) でだけ
  成り立つ。yahoo 経路は `current_spot` に live の `regularMarketPrice` を使い、fundamental_score (`spot_vs_sma20`、
  `market_ugh_builder.py`) とレンジの中心 (`forecasting.py`) に入る。遅れて作る batch ほど先読みが大きくなるので、yahoo の spot も
  完成窓の終値にそろえる修正 (§9 #2) を同時に入れる。yahoo で作られた batch は全期間で 9/29 の 1 件だけ (11 月は 0 件)。
- テスト: `tests/fx_protocol/test_automation.py` に、JST 0〜8 時の月〜木・JST 土曜 0〜8 時・土曜 08:00 以降・日曜・月曜 0〜8 時の
  各ケース (batch あり / なし) を追加。spec `fx_daily_automation_v1.md` の Step 1 を書き換える。
- 規模: 0.5〜1 日。**12/4 (金) の初回 run (おそらく 12/4 15:00Z 前後) までに merge したい。**
- 補完 (任意): cron を早める (日をまたぐ頻度が下がり、執行の建値も戻る — §7)。今週の土曜 artifact は、10/24 分と同じく CI の
  手動実行で補填できる (data branch への push を伴うのでユーザー判断。11/27 の forecast は後から作らない)。

## 5. [P1] PRICE-ALERT の gap 判定

- cutoff は 22:00 JST 固定 (`scripts/run_fx_price_alert.py` `gap_cutoff_reached`、spec `fx_price_alert_v1.md`: 「最終 cron 20:23
  JST + 猶予」)。target は暦日ごとに進み (`target_business_date_jst`)、一度立った gap は「今日の target の forecast がある」と
  きだけ解除される (`evaluate_data_gap`)。
- 11/17 13:46Z (forecast は 14:42Z = 23:42 JST、同じ JST 日) と 11/25 14:51Z (同 15:49Z = 翌日 00:49 JST) に誤報した。11/17 の
  gap は、alert の run が forecast の後から JST の日付が変わるまで (13:50〜15:00Z) に一度も入らず、11/20 まで解除されなかった。
  11/25 以降は forecast が JST の翌日に出るので、target が先に進んで平日に解除される機会自体が無い。11/25 の gap は解除されない
  まま、11/27 の本物の欠落に重なっている。
- alert の workflow 自体も 2 時間ごとの cron のうち平日 1 日 2〜3 回しか走っていない (11/16〜11/20 で 14 run)。
- 修正案: 期待する forecast の protocol 日を §4.4 と同じ規則 (d 08:00 ≤ now < d 08:00 + 24 時間) で決め、cutoff をその範囲の中の
  時刻 (例: 翌朝 07:00 JST) で置く。§4.4 と同じ brief にまとめる。

## 6. [P1] 測定器: regime 分類器の縮退 (CC-M11、新規) と collapse flag (CC-M09)

- `fx_protocol/annotation_fallback.py`: `REGIME_WINDOW_DAYS = 5`、`REGIME_TRENDING_FRACTION = 0.6`。`classify_regime` は 0 でない
  変化の符号の多数派の割合で判定する。5 個なら多数派は 3/5・4/5・5/5 のどれかで、**どれも 0.6 以上**。AI annotation
  (`ai_annotations.py`、deterministic-v1) の regime もこの関数から作られる。
- 実データ (4/1〜11/25 の 160 日。窓はモジュールと同じく直近に観測された 5 日): 多数派 3/5 が 81 日、4/5 が 73 日、5/5 が 6 日 —
  すべて trending。choppy は系列の始まり (3/20 開始) の 3/23 だけで、窓の変化は 2 つ (+96.4・−49.6bp、1 対 1)。
- 影響: 暫定の月次 review の regime slice は trending が UGH 68 観測の 100%。CC-001 は月全体の方向率の言い換えで、前月
  §8.2 の「slice = 月の 100%」も同じ原因。週報の「choppy 標本ゼロ N 週」(STATUS queue 5) は数える意味が無い。
- 代替の見積もり (同じ 160 日): 多数派 4/5 以上を trending とすると 50.6% (81 日) が choppy、効率比 (|Σ変化| / Σ|変化|) 0.3 未満を
  choppy とすると 34.4% (55 日)。定義を事前登録してから切り替える (切り替えた月から regime slice の比較が始まる)。
- 窓の取り方にも問題がある: 窓には評価される日自身の終値変化が入っている (`annotation_fallback.py` の `day_order[i − 4 : i + 1]`)。
  今の規則は常に trending なので害が無いが、代替の規則では反転した日 (トレンド追随が外す日) が choppy になりやすく、ラベルが
  結果を一部含む — モジュールの docstring が禁じている循環。CC-M11 では as_of までに完成した 5 窓で判定する。
- CC-M09 (collapse flag が FLAT 込みの方向率で、slice が窓の大半でも発火する) は前月のまま未対応で、11 月も volatility の
  normal (月の 76%) で発火した。CC-M11 と同じ brief で、flag の FLAT-aware 化と「slice が窓の 70% 超なら発火しない」の
  ような条件を決める。

## 7. [P1・判断事項] 執行層: live 建値の時刻

- 建値の時刻 (JST): 10 月 18:57〜22:40 (前月 §6.3) → 11/16 週 22:50〜23:42 → 11/23 週 翌日 00:29〜01:14 (窓の残り
  6h45m〜7h30m)。11/27 の欠落によるゲートの停止は §4.3。live の P&L は窓の最後の約 7 時間しか見ていない。
- 暫定の月次 (11/3〜11/30、17 batch): ugh_x1 は 15 取引で live 平均 −0.9bp・live t −0.21、bench_long は bar +23,753 円に対して
  live −10,955 円。累積ゲートは t 0.44 (11/5 時点 1.83)、`Blocked reasons: missing_evaluations` (11/26 の評価待ち)。
- 前月は「live を正本とし、run 時刻は GitHub 側の遅延次第」で現状維持とした (§6.3)。その判断は建値が夕方〜夜だった期間の
  もので、窓の残り 7 時間で建てる状態は想定していない。
- 選択肢: (i) 現状維持 (ゲートは遅い建値を含めて数える)、(ii) cron を早めて建値の時刻を戻す (§4.4 の補完。08:00 直後の
  provider の更新状況を確認してから)、(iii) 窓の開始から N 時間を超えた建値を `live_late` として、ゲートの母集団から分ける。
  spec (`fx_execution_layer_v1.md` §9) はパラメータを変えない方針なので、(iii) は spec 変更になる。**どれを採るかはユーザー
  判断。**

## 8. その他の継続項目

- 前月 N2 (CC-M07 / CC-M08、gravity と alignment): 下落基調の月が来るまで監視 (§3)。11/20 の高 conviction は 3 入力がそろって
  大きく正だった型で、CC-M08 (3 入力が 0 近くでそろう型、10/22) とは別 — 前月 §3 (CC-M01 の一般化) の例。
- 前月 N3 (CC-M09): §6。
- 前月 N4 (CC-M03 の spec Axis 4 の記述修正): 未対応、docs のみ。
- 前月 N5 (月次ラベルの統一): 暫定 run でも review は `analytics/monthly/202612/`、governance と執行層は `202611/` に出た。
  review 側を対象月に揃える 1 行変更 (前月 §6.2)。
- 前月 N6 (通知): 11/24・11/20 の run でも Gmail 535 と `ANTHROPIC_API_KEY` の 401。ユーザー操作待ち。
- STATUS queue 7 (a) (`labeled_observations.csv` に `engine_version` 列が無く、weekly v2 の版別層別が no-op): 11 月は v2.7 / v2.8
  が混在したので、月次の数字は混在のまま。版の分離は replay で行った (§2)。
- STATUS queue 7 (e) (金曜の provider 遅延の第 3 経路 + yahoo 退化 bar ガード): 経路の一部 (金曜のガードの順序) は §4.4 と
  重なるので、同じ brief で整理する。
- ツール: `.claude/skills/fx-weekly-report/scripts/build_weekly_detail.py` は conviction を丸めずに 5 文字で切り捨てて表示する
  (週報の conv が最大 0.001 低く出る)。週報 skill に「週の Range 全勝は金曜の確定を待って数える」(10/19 週報の 10/26 追記の
  規則) が書かれておらず、11/16 週報で確定前の「4 週連続全勝」を書いた。どちらも小変更。

## 9. 修正項目一覧

| # | 優先 | 項目 | 対象 | 根拠 | 形式・規模 |
|---|---|---|---|---|---|
| 1 | **P0** | FX-ASOF-LATE-RUN: 営業日 d の protocol 日を「d 08:00 ≤ now < d 08:00 + 24 時間」で決め、遅れた run がその日の batch を作れるようにする (#135 の不変条件を緩める) | `fx_protocol/calendar.py` / `automation.py`、spec `fx_daily_automation_v1.md`、`tests/fx_protocol/test_automation.py` | §4: 11/27 の欠落、偽 lag 4 本、12/4 も同条件 | brief (または小 PR)、0.5〜1 日。**12/4 前** |
| 2 | **P0** (#1 と同時) | yahoo 経路の `current_spot` を live 価格から最新の完成窓の終値に変える (先読みの除去) | `fx_protocol/data_sources.py` | §4.4: 遅れて作る batch ほど先読みが大きい。過去の該当は 9/29 の 1 件 | #1 と同じ brief |
| 3 | P1 | 11/27 を `EXECUTION_EXCLUDED_AS_OF` に追加 | `fx_protocol/execution.py`、spec `fx_execution_layer_v1.md` §9 | §4.3: 11/30 08:00 JST 以降ゲートが `missing_decisions` で止まる (10/23 と同じ) | 小 PR (定数 1 行 + spec)。12/1 の月次の前が望ましい |
| 4 | P1 | PRICE-ALERT の gap: 期待する protocol 日と cutoff を #1 と揃え、sticky な解除条件を直す | `scripts/run_fx_price_alert.py`、spec `fx_price_alert_v1.md` | §5: 11/17・11/25 の誤報、平日に解除されない | #1 と同じ brief |
| 5 | P1 | CC-M11: regime 分類器の定義を直す (事前登録してから。窓は as_of までに完成した 5 窓) | `fx_protocol/annotation_fallback.py`、月次 review の regime slice | §6: 160 日すべて trending、CC-001 が常に月全体の言い換え、窓に当日の結果が入る | brief、0.5 日 + 定義の決定 |
| 6 | P1 | CC-M09: collapse flag の FLAT-aware 化と、slice が窓の大半のときの扱い | `fx_protocol/monthly_review.py` | §6: 11 月も normal (76%) で発火 | #5 と同じ brief |
| 7 | P1 判断 | 執行層の建値の時刻とゲートの母集団 (§7 の i〜iii) | 運用 / spec `fx_execution_layer_v1.md` | §7: 建値が窓の残り約 7 時間 | ユーザー判断 → 必要なら brief |
| 8 | P2 | `labeled_observations.csv` に `engine_version` / `theory_version` 列 (版別層別の no-op を解消) | `fx_protocol/labeled_observations.py` ほか | §8、STATUS queue 7 (a) | brief |
| 9 | P2 | yahoo 退化 bar ガード + 金曜の provider 遅延の第 3 経路 | `automation.py` / provider | STATUS queue 7 (e)。一部は #1・#2 で解消 | #1 の後に残りを brief |
| 10 | P3 | 月次 review の出力先を対象月に揃える | `scripts/run_fx_analysis_pipeline.py` 周辺 | §8、前月 N5 | 1 行 |
| 11 | P3 | spec Axis 4 の記述修正 (CC-M03) | docs | 前月 N4 | docs |
| 12 | P3 | `build_weekly_detail.py` の conviction を丸める、週報 skill に Range 全勝の数え方を書く | `.claude/skills/fx-weekly-report/` | §8 | 小 |
| — | ユーザー操作 | 通知の secret (`MAIL_PASSWORD`、`ANTHROPIC_API_KEY`) | repo secrets | 前月 N6 | 随時 |
| — | ユーザー判断 | 11/28 付の土曜 artifact を CI の手動実行で補填するか | data branch | §4.4 | 任意 |

## 10. 変えないもの

| 項目 | 理由 |
|---|---|
| 方向ロジック (e_star の合成、gravity、alignment) | 入力の符号的中は 11 月も technical 8/18・fundamental 5/18 で、方向の情報が無い。gravity 側の候補 (G0・Gs) の再評価条件 (下落基調の月) を満たさず、AL1 は前月 rejected (§3) |
| v2.8 (magnitude の decouple) | rollback trigger 不成立の見込み、12 日で v2.8 が 0.13〜0.17bp 有利 (§2)。magnitude 誤差の悪化 (+0.26〜+0.35bp) は採用時に記録した代償の範囲 |
| レンジ幅の較正 | 17/18 (前月 94.4% と同じ)。sharpness 基準の定義が先という判断を変える材料なし |
| `inspect_*` の絶対 bp 閾値 (CC-M02) | 11 月はどちらも発火から遠く、検証材料なし。次の高ボラ月で |

## 11. 制限事項

- 月次の数値は暫定 (12/1 の正式 artifact は 11/26 を含み、窓の扱いが変わりうる)。11/30 の forecast も未発行。
- §2 の (b) 不成立は記録値の構造上の上限 (0.75·T) からの議論で、T が 11/30 までに 33bp 前後へ跳ね上がれば崩れる。(a) は replay
  で確かめる必要がある。
- §6 の代替定義の見積もりは `labeled_observations.csv` の終値変化からの再計算 (窓の取り方はモジュールと同じ) で、AI annotation の
  実装を通していない。as_of までの窓に変えた場合の分布は未計算。
- §7 の執行層の数値は、scratchpad で再生成した暫定の月次 (`execution_monthly.md`) から。
