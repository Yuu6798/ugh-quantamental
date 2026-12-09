# Session Memory Index

`Yuu6798/semantic-ci-code` から移植した永続記憶ワークフローの索引ファイル。詳細な convention は `CLAUDE.md` の Session Memory セクションを参照する。

## 構成

各エントリは 1 行サマリー形式。詳細サマリーは同じディレクトリの `YYYY-MM-DD.md` に保存する。

## エントリ

- 2026-05-08: FX 通知メール改善 / `fx_protocol` refactor Phase 1 / 永続記憶 convention 移植 ほか (PR #92-#100/#103)。詳細は `archive/2026-05/2026-05-08.md`
- 2026-05-30: engine review 2026-05 planning doc (P0/P1/P2)、Codex 13 rounds / 22 threads (PR #104)。詳細は `archive/2026-05/2026-05-30.md`
- 2026-05-31: dev-flow / session-end protocol を移植 (AGENTS.md、tiered CLAUDE.md、wrap-up / new-brief skills、discipline gates、PR #106)。詳細は `archive/2026-05/2026-05-31.md`
- 2026-06-01 (S1/S2): engine review 2026-05 を全クローズ — v2.1〜v2.3 (#107〜#111)、conviction spec + Option B (#112)、Milestone 18 の PLANS.md 同期。詳細は `archive/2026-06/2026-06-01.md`
- 2026-06-27: 2026-06 engine review program (planning doc + Task Brief 5 本、PR #114、Codex 8 rounds)。regime ラベルの循環を検出。詳細は `archive/2026-06/2026-06-27.md`
- 2026-06-28: 2026-06 の 5 briefs を全実装 (#116〜#120)、engine default v2.5 (ANNOT-LIVE / HYSTERESIS / MAG-EXPANSION / STATEPROXY-REDEF / GOV-REGIME-FLAGS)。詳細は `archive/2026-06/2026-06-28.md`
- 2026-10-01: 2026-09 月次レビュー — 9 月の RW 比悪化は conviction 上限の順張り反転 × v2.5 拡張項に集中 → engine v2.7 (#134)、fixing 前着地の繰り越し (#135)、findings + briefs + replay script (#133)、policy encode (#136)。詳細は `archive/2026-10/2026-10-01.md`
- 2026-10-08: UGH の売買価値の切り分けと仮想売買試算、執行層 v1 の spec + brief FX-EXEC-LAYER / FX-EXEC-REPORTING を起草、9/29 yahoo 退化 bar を発見。詳細は `archive/2026-10/2026-10-08.md`
- 2026-10-08: (Session 2) PR #138 merge (Codex 21 rounds) → FX-EXEC-LAYER を実装 (PR #139)。詳細は `archive/2026-10/2026-10-08.md`
- 2026-10-08: (Session 3) FX-EXEC-REPORTING を実装 (PR #140、Codex 4 rounds / 12 件)。詳細は `archive/2026-10/2026-10-08.md`
- 2026-10-17: 週報 10/5 週・10/12 週 (執行層 live 初週・ドリフト実測、PR #141)、backfill の本番 push と activation 日 10/8 の確定。詳細は `archive/2026-10/2026-10-17.md`
- 2026-10-24: 週報 10/19〜10/23 と欠損補填の判断、10/23 を執行層から除外 (#142)、リピート注文モニタ廃止、Gmail 535 を発見。詳細は `archive/2026-10/2026-10-24.md`
- 2026-10-26: 10/19 週の欠損補填を実行 (10/22 窓確定、artifact を CI 再実行で補填)、週報 skill の規則 2 項目 (PR #143)。詳細は `archive/2026-10/2026-10-26.md`
- 2026-11-10: 週報 2 本 (10/26 週・11/2 週、土曜 Routine) と 2026-10 月次ロジックレビュー — 147 日 replay で方向入力はドリフト以上の情報なし・conviction は 8 月以降逆転・gravity は上向き補正、方向側候補は全て不採用。予測幅の conviction 結合を外す **engine v2.8** を、縮小が主である点と 7 月 §5.6・9 月 §5.3 の前例との緊張を明記したうえでユーザー承認 (PR #144、Codex 0 件、merge `4eafa5a`)。
- 2026-11-10: (Session 2) STATUS.md の section 構造を discipline test 化 (PR #145) — 見出しは 3 つが 1 回ずつ・順に、他の `## ` 行なし、本文中の見出し文字列は閉じた code span 内。#144 の sweep で起きた split 事故と断片なしの変種を検出、履歴 38 版で誤検出 0。
- 2026-11-29: 週報 3 本 (11/9・11/16・11/23 週、土曜 Routine) と 2026-11 月次ロジックレビュー (報告のみ、engine は変えない)。11/27 の forecast 欠落の原因 (as_of の決め方) を FX-ASOF-LATE-RUN で修正し、yahoo の spot の先読み除去・11/27 の執行層除外とあわせて PR #146 (セルフレビュー agent の指摘 2 件を反映、Codex 2 rounds / 0 件、merge `2b2ca1a`)。
- 2026-12-09: 週報 11/30 週 (12/5 の土曜 Routine)。UGH 予測の振り返り (方向は初期から改善なし、入力は直近 20 本の日足だけ、値幅は有効) を受け、ユーザーが自動運用化へ方針を決定。planning doc `docs/auto_ops_2027_planning.md` と brief 3 本 (FX-RESEARCH-DATA / FX-RESEARCH-BASE / FX-OPS-SCHEDULE) を起草し、検証 agent 2 本 × 2 回と Codex 1 件を反映して PR #147 (merge `eb969d3`)。

<!--
新規エントリのテンプレート:
- YYYY-MM-DD: <主題 1-2 文> (PR #NNN: <タイトル>, ...)
-->
