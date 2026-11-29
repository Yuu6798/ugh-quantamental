# FX Daily Automation v1

## Overview

This document specifies the automated daily execution layer for the FX Daily Protocol (Phase 2).
It covers data ingestion, request construction, orchestration, durable storage, and GitHub Actions scheduling.

Milestones 13, 14, and 15 define the protocol schema, forecast workflow, and outcome/evaluation workflow respectively.
This document specifies the operational automation layer that drives those workflows on a daily cadence.

---

## Scope

- USDJPY only (v1)
- GitHub Actions schedule-triggered execution
- Durable SQLite storage via a dedicated Git data branch
- No weekly/monthly reporting
- No async, no external broker, no scheduler framework
- No new core protocol logic

---

## Data model (`data_models.py`)

### `FxCompletedWindow`

A single completed OHLC window with event annotations.

| Field | Type | Description |
|---|---|---|
| `window_start_jst` | `datetime` | 08:00 JST on a business day (canonical open) |
| `window_end_jst` | `datetime` | 08:00 JST on the next business day (canonical close) |
| `open_price` | `float` | Canonical open price (positive finite) |
| `high_price` | `float` | Canonical high price |
| `low_price` | `float` | Canonical low price |
| `close_price` | `float` | Canonical close price |
| `event_tags` | `tuple[EventTag, ...]` | Zero or more event tags for this window |

Ordering: `completed_windows` in `FxProtocolMarketSnapshot` must be ordered oldest→newest.

### `FxProtocolMarketSnapshot`

Typed provider output for one USDJPY market snapshot.

| Field | Type | Description |
|---|---|---|
| `pair` | `CurrencyPair` | Always `USDJPY` for v1 |
| `as_of_jst` | `datetime` | Canonical 08:00 JST timestamp for today's forecast window |
| `current_spot` | `float` | Spot the forecast is built from: the close of the newest completed window for the Alpha Vantage and Yahoo providers (a custom `FX_DATA_URL` feed supplies its own) |
| `completed_windows` | `tuple[FxCompletedWindow, ...]` | At least 20 completed windows, oldest first |
| `market_data_provenance` | `MarketDataProvenance` | Source metadata |

---

## Data provider abstraction (`data_sources.py`)

### `FxMarketDataProvider` (protocol)

A structural typing protocol:

```python
class FxMarketDataProvider(Protocol):
    def fetch_snapshot(self, as_of_jst: datetime) -> FxProtocolMarketSnapshot: ...
```

Provider selection order (evaluated by the script entrypoint):

1. `FX_DATA_URL` set → `HttpJsonFxMarketDataProvider` (custom private endpoint)
2. `ALPHAVANTAGE_API_KEY` set → `AlphaVantageXMarketDataProvider` (**recommended**)
3. Neither set → `YahooFinanceFxMarketDataProvider` (public fallback, no auth)

### `AlphaVantageXMarketDataProvider` (recommended)

Uses the [Alpha Vantage](https://www.alphavantage.co) `FX_DAILY` endpoint (free API key required).

Endpoint:
```
https://www.alphavantage.co/query?function=FX_DAILY&from_symbol=USD&to_symbol=JPY&outputsize=compact&apikey=<key>
```

- Requires `ALPHAVANTAGE_API_KEY` set as a GitHub Actions repository secret.
- Uses only stdlib `urllib.request`; no third-party SDK dependency.
- `outputsize=compact` returns the last ~100 data points, which is sufficient to cover
  the required 20+ completed windows.
- **`current_spot`** is set to the `close_price` of the newest completed window (not a
  separate live quote field), which avoids look-ahead contamination.

### `YahooFinanceFxMarketDataProvider` (public fallback)

Uses the Yahoo Finance chart API with no authentication.

Endpoint:
```
https://query2.finance.yahoo.com/v8/finance/chart/USDJPY=X?interval=1d&range=60d
```

- No API key, no GitHub Secrets required.
- Uses only stdlib `urllib.request`.
- Returns the last 60 calendar days of daily OHLC bars.
- `current_spot` is set to the `close_price` of the newest completed window, as for Alpha
  Vantage. `meta.regularMarketPrice` (the live quote at fetch time) is not used: it is a price
  from after `as_of_jst`, by as much as the run is late (FX-ASOF-LATE-RUN creates a batch up to
  24h after its fixing).

### `HttpJsonFxMarketDataProvider` (optional, custom endpoint)

Retained for users who have a private data feed.  Requires `FX_DATA_URL`.

Configuration via environment variables:
- `FX_DATA_URL` — base URL for the data endpoint (required for this provider only)
- `FX_DATA_AUTH_TOKEN` — optional bearer token

---

## Normalization rule: public source → protocol windows

Both `YahooFinanceFxMarketDataProvider` and `AlphaVantageXMarketDataProvider` map raw daily
bars to protocol windows as follows (deterministic):

| Step | Operation |
|---|---|
| 1 | Parse the bar date string (or Unix timestamp) and convert to JST |
| 2 | Discard bars whose JST date is Saturday or Sunday |
| 3 | `window_start_jst` = 08:00 JST on the JST date of the bar |
| 4 | `window_end_jst` = `next_as_of_jst(window_start_jst)` = 08:00 JST next business day |
| 5 | Only include windows where `window_end_jst ≤ as_of_jst` (completed windows) |
| 6 | If `high < low` (rare FX artefact): swap them |
| 7 | Clamp `open` and `close` to `[low, high]` to tolerate floating-point drift |

`current_spot` derivation differs by provider:

| Provider | `current_spot` source |
|---|---|
| `YahooFinanceFxMarketDataProvider` | `close_price` of the **newest completed window** (avoids look-ahead contamination; before FX-ASOF-LATE-RUN it read the live `meta.regularMarketPrice`) |
| `AlphaVantageXMarketDataProvider` | `close_price` of the **newest completed window** (avoids look-ahead contamination) |
| `HttpJsonFxMarketDataProvider` | `current_spot` field from the JSON payload |

---

## Request builders (`request_builders.py`)

### `build_baseline_context(snapshot) -> BaselineContext`

Derives `BaselineContext` from the last 20+ completed windows:

- `current_spot` = `snapshot.current_spot`
- `previous_close_change_bp` = close change in basis points of the most recent completed window
- `trailing_mean_range_price` = mean of `(high - low)` over last 20 completed windows
- `trailing_mean_abs_close_change_bp` = mean of `|close_change_bp|` over last 20 completed windows
- `sma5` = mean of close prices over last 5 completed windows
- `sma20` = mean of close prices over last 20 completed windows
- `warmup_window_count` = `len(completed_windows)`

### `build_daily_forecast_request(snapshot, *, ugh_request, ...) -> DailyForecastWorkflowRequest`

Builds a complete `DailyForecastWorkflowRequest` from a market snapshot.
Uses `build_baseline_context` for the baseline context field.
The `ugh_request` parameter is a pre-built `FullWorkflowRequest` constructed by the caller; in the default automation path this is produced by `build_ugh_request_from_snapshot` (see below).

### `build_daily_outcome_request(snapshot, *, schema_version, protocol_version) -> DailyOutcomeWorkflowRequest`

Builds a `DailyOutcomeWorkflowRequest` from the most recent completed window (newest in `completed_windows`). Delegates to `build_outcome_request_for_window` below.

### `build_outcome_request_for_window(window, *, pair, market_data_provenance, schema_version, protocol_version) -> DailyOutcomeWorkflowRequest`

Generalizes `build_daily_outcome_request` to an arbitrary `FxCompletedWindow` (not necessarily the newest). Used by outcome catch-up (§ below) to build an outcome request for any recovered window.

### `catchup_window_candidates(snapshot, *, max_business_days) -> tuple[FxCompletedWindow, ...]`

Returns the windows in `snapshot.completed_windows` whose business-day distance from `snapshot.as_of_jst` is between `1` and `max_business_days` inclusive, oldest first (distance `0` — the immediately-preceding window — is excluded; that one is `previous_window_matches`'s territory). `max_business_days <= 0` returns `()`. Only bounds the *candidate set*; batch-completeness and evaluation-idempotency are checked separately by the caller. See § Outcome catch-up below.

---

## Market-derived UGH builder (`market_ugh_builder.py`)

### `build_ugh_request_from_snapshot(snapshot, *, snapshot_ref) -> FullWorkflowRequest`

Deterministic pure function that derives all UGH engine inputs from a `FxProtocolMarketSnapshot`.
Called by `run_fx_daily_protocol_once` to build the UGH forecast request without placeholder constants.

**Intermediate statistics** (from `completed_windows`, last 20):

| Statistic | Formula |
|---|---|
| `momentum_5d` | `(SMA5 − SMA20) / SMA20` |
| `directional_consistency` | Fraction of last 5 windows with same sign as 5-window net change |
| `range_expansion` | `recent_mean_range_5 / trailing_mean_range_20` |
| `spot_vs_sma20` | `(current_spot − SMA20) / SMA20` |
| `trailing_mean_abs_change_bp` | Mean of `|close_change_bp|` over last 20 windows |

**Derived feature blocks:**

- **QuestionFeatures**: direction from momentum sign (±5 bp threshold), `q_strength = clamp(|momentum_5d| × 100, 0, 1)`, `s_q` = directional_consistency
- **SignalFeatures**: `fundamental_score = clamp(spot_vs_sma20 × 100, -1, 1)`, `technical_score = clamp(momentum_5d × 100, -1, 1)`, `price_implied_score = clamp(prev_close_change_bp / trailing_mean_abs_change_bp, -1, 1)`, context from range_expansion
- **AlignmentInputs**: pairwise `|score_a − score_b| / 2` for all (Q, F, T, P) combinations
- **StateEventFeatures**: catalyst from |prev_change|/trailing, follow_through from consistency, saturation from range_expansion, disconfirmation from opposing momentum/close signs

Note: `momentum_5d` and `spot_vs_sma20` are small ratios (typically ±0.001–0.01); the `× 100` scaling converts them to a [0, 1] or [-1, 1] range before clamping.

All values are clamped to their declared Pydantic field bounds. The same snapshot always produces the same request.

**Tie-break rule**: When lifecycle state probabilities tie after rounding, the first state in canonical `LifecycleState` order wins (deterministic).

---

## Automation layer

### `FxDailyAutomationConfig` (`automation_models.py`)

| Field | Type | Description |
|---|---|---|
| `pair` | `CurrencyPair` | Target pair |
| `theory_version` | `str` | UGH theory version string |
| `engine_version` | `str` | UGH engine version string |
| `schema_version` | `str` | Schema version string |
| `protocol_version` | `str` | Protocol version string |
| `data_branch` | `str` | Git branch for durable data storage (default: `fx-daily-data`) |
| `sqlite_path` | `str` | Path to SQLite file in the data branch checkout |
| `run_outcome_evaluation` | `bool` | Whether to run outcome/evaluation workflow |
| `run_forecast_generation` | `bool` | Whether to run forecast workflow |
| `write_csv_exports` | `bool` | Whether to write CSV exports after each run (default: `True`) |
| `csv_output_dir` | `str` | Root directory for CSV output files (default: `./data/csv`) |
| `outcome_catchup_days` | `int` | Max protocol business days of closed-but-unevaluated forecast windows to recover per run, oldest first (default: `5`, `ge=0`; `0` disables catch-up entirely) |
| `run_execution_layer` | `bool` | Whether to run the FX execution layer — decision recording and the archive evaluation scan (steps 6a / 6c below) — effective only together with `write_csv_exports` (default: `True`) |

### `CatchupWindowResult` (`automation_models.py`)

One closed forecast window recovered by the outcome catch-up pass (§ Outcome catch-up below). Reported only for windows whose evaluation was newly registered during *that* run's catch-up pass — a window already fully evaluated by a prior run is an idempotent no-op and does not reappear.

| Field | Type | Description |
|---|---|---|
| `window_start_jst` | `datetime` | Recovered window's start (= the original forecast's `as_of_jst`) |
| `window_end_jst` | `datetime` | Recovered window's end |
| `forecast_batch_id` | `str` | The *original* forecast batch this recovery evaluates |
| `outcome_id` | `str` | Outcome ID recorded for this window |
| `evaluation_count` | `int` | Number of evaluation records generated (== `EXPECTED_DAILY_BATCH_SIZE` on success) |
| `outcome_csv_path` | `str \| None` | Path of the written outcome CSV (staging), or `None` if CSV exports disabled |
| `evaluation_csv_path` | `str \| None` | Path of the written evaluation CSV (staging), or `None` if CSV exports disabled |

### `FxDailyAutomationResult` (`automation_models.py`)

| Field | Type | Description |
|---|---|---|
| `as_of_jst` | `datetime` | Canonical as_of_jst for this run |
| `forecast_batch_id` | `str \| None` | Batch ID if forecast was created or already existed |
| `outcome_id` | `str \| None` | Outcome ID if outcome was recorded |
| `forecast_created` | `bool` | Whether a new forecast batch was created |
| `outcome_recorded` | `bool` | Whether a new outcome was recorded |
| `evaluation_count` | `int` | Number of evaluation records |
| `data_commit_created` | `bool` | Whether the data branch was updated (set by caller/script) |
| `forecast_csv_path` | `str \| None` | Absolute path of the written forecast CSV (staging), or `None` if skipped |
| `outcome_csv_path` | `str \| None` | Absolute path of the written outcome CSV (staging), or `None` if skipped |
| `evaluation_csv_path` | `str \| None` | Absolute path of the written evaluation CSV (staging), or `None` if skipped |
| `manifest_path` | `str \| None` | Absolute path of `latest/manifest.json`, or `None` if CSV exports disabled |
| `catchup_windows` | `tuple[CatchupWindowResult, ...]` | Windows recovered by the outcome catch-up pass this run (default `()`); see § Outcome catch-up |
| `execution_csv_path` | `str \| None` | Staging path of the execution-decision CSV written for this run's batch (step 6a), or `None` when no decisions were recorded |
| `execution_evaluation_csv_path` | `str \| None` | Archived path (`history/{date}/{batch}/execution_evaluation.csv`) of the newest window the archive scan (step 6c) evaluated this run, or `None`; the full per-window list is `execution_evaluation_windows` |
| `execution_decisions_recorded` | `int` | Decision rows recorded this run (`6` or `0`) |
| `execution_evaluations_recorded` | `int` | Evaluation rows recorded this run, summed over every window the scan evaluated (`6` per window) |

### `run_fx_daily_protocol_once(config, provider, session) -> FxDailyAutomationResult`

Orchestration function in `automation.py`:

1. Determine canonical `as_of_jst`: **08:00 JST of the latest fixing at or before the run's
   clock** (FX-ASOF-LATE-RUN). Business day d owns every run with
   `d 08:00 ≤ now < d 08:00 + 24h` — Mon–Thu until the next business day's fixing, Friday until
   **Saturday 08:00 JST** (a deadline set here; Friday's window itself runs to Monday 08:00).
   GitHub starts the scheduled runs hours late (2026-11: +7h to +12h), so a run regularly starts
   after midnight JST; it still belongs to the day that just ended. In that case:
   - the day's batch is complete → the run is carried over (every remaining step is idempotent;
     at any hour, a run whose day already has a complete batch is such a retry, and step 3
     never slides it back a day);
   - no batch → the batch is created now. The delay does not change its inputs: the providers
     return only windows that closed by `as_of_jst`, and `current_spot` is the newest such
     window's close (Alpha Vantage and Yahoo). This relaxes FX-ASOF-FIXING's "never create a
     forecast after the fixing" — which the one-day fallback already did for Mon–Thu — to an
     explicit 24h period;
   - a partial batch → the forecast workflow's partial-batch guard fails the run (unchanged).

   A run between Saturday 08:00 and Monday 08:00 JST belongs to no business day: it carries over
   to the previous business day (Friday) **only when that day's forecast batch is already
   complete** (`_has_complete_forecast_batch`), and otherwise raises `... is not a protocol
   business day, and the previous business day (...) has no complete forecast batch to carry
   over ...` — a genuine outage (PR #130). Monday 00:00–08:00 JST is in this period: a batch is
   never created before its own day's fixing. In every case the provider is queried for the day
   the run belongs to, so step 3's lag measurement and `provider_health.csv` record lag 0 / no
   fallback
2. Fetch one USDJPY snapshot via `provider.fetch_snapshot(as_of_jst)`
3. **Freshness guard** (orchestration layer): validate that the newest completed window in the snapshot is at most **1 business-day behind** `as_of_jst`; raises `ValueError` if the data is staler than that.  This check lives in `run_fx_daily_protocol_once`, not in the provider itself — direct callers of `fetch_snapshot` bypass this guard.  A run whose day already has a complete batch (a same-day or late retry, or a weekend carry-over) and a late run that is creating its day never take the one-day fallback: they raise instead (`Refusing to move the as_of backwards` / `A late run never falls back`). The fallback would move them to a window that has already closed, and a complete day would be republished into `latest/` as the older one. What remains is an on-time run whose day has no batch yet: it falls back to the previous day, which is an idempotent re-run when that day's batch is complete and, when it is absent, **creates it after its window closed and its 24h period ended** — the one path that still creates a batch outside its period. That is the original design for a provider that publishes a day late. It has not occurred in the 500 runs recorded through 2026-11 (all three on-time fallbacks re-ran a complete batch); it is left to `docs/engine_review_2026_11_findings.md` §9 #9.
4. Build `FullWorkflowRequest` (UGH inputs) from the snapshot via `build_ugh_request_from_snapshot`
5. Build `DailyForecastWorkflowRequest` using request builders (injects UGH request + baseline context)
6. If `config.run_forecast_generation`: call `run_daily_forecast_workflow`; idempotent
6a. **Execution-layer decisions** (`automation.py` Step 3b; only when `config.write_csv_exports and config.run_execution_layer` and a batch id is known): if `history/{date}/{batch}/execution.csv` is not complete (`is_complete_decision_file`: missing, header-only or truncated) **and** the run clock is still inside the forecast window (`now_utc < window_end_jst`), fetch the live spot once (`fetch_live_spot_yahoo`; a `FxDataFetchError` degrades to `entry_status = "live_unavailable"`) and record the six `ExecutionDecision` rows via the pure `build_execution_decisions`. A complete archive is left untouched without re-fetching; a closed window is left to the backfill with one warning. Non-fatal. See § Execution layer below
6. If `config.run_outcome_evaluation` and prior window data is available in snapshot: call `run_daily_outcome_evaluation_workflow` for the **immediately preceding window only** (`previous_window_matches` + `_prior_batch_ready`, unchanged); idempotent
6b. **Outcome catch-up** (if `config.run_outcome_evaluation` and `config.outcome_catchup_days > 0`): recover older closed-but-unevaluated windows — see § Outcome catch-up below; reported via `catchup_windows`, never mutates the singular `outcome_id` / `outcome_recorded` / `evaluation_count` / `outcome_csv_path` / `evaluation_csv_path` fields from step 6
6c. **Execution-layer evaluation scan** (`automation.py` Step 4c; same gate as 6a): archive-wide and independent of 6 / 6b — every complete `history/*/*/execution.csv` whose sibling `execution_evaluation.csv` is not complete (`is_complete_evaluation_file`) and whose window outcome is in the DB (`make_outcome_id` recomputed from the decision rows' `as_of_jst` / `window_end_jst`) gets its six `ExecutionEvaluation` rows via the pure `evaluate_execution_decisions`; a pending window is skipped silently; no lookback bound. Non-fatal, per window and as a whole
7. If `config.write_csv_exports`: write forecast / outcome / evaluation CSVs under `config.csv_output_dir`; skipped gracefully when the relevant batch or outcome ID is `None`
8. If `config.write_csv_exports` and forecast CSV was written: **publish to `latest/` and `history/` layout** via `publish_csv_to_layout`; absent outcome/evaluation files are **deleted** from `latest/`; **write `latest/manifest.json`** via `write_latest_manifest`. **Execution-layer files** (`automation.py` Steps 5b / 6b) are exported and published inside steps 6a / 6c themselves through `publish_execution_csvs`: `history/{date}/{batch}/execution.csv` (+ `latest/execution.csv`) at decision time, `history/{date}/{batch}/execution_evaluation.csv` in the **evaluated** window's batch directory at evaluation time; a complete `execution.csv` is never overwritten
9. Return `FxDailyAutomationResult` (includes `manifest_path`, `catchup_windows`, `execution_csv_path`, `execution_evaluation_csv_path`, `execution_decisions_recorded`, `execution_evaluations_recorded`)

Idempotency: rerunning the same `as_of_jst` must not duplicate records. Both workflows are already idempotent per Milestones 14 and 15. CSV exports overwrite the same deterministic paths on each rerun. Outcome catch-up (step 6b) reuses the same idempotent `run_daily_outcome_evaluation_workflow` and additionally short-circuits before calling it once a window's evaluation is already complete, so a recovered window is never re-processed or re-reported on a later run.

---

## Execution layer (Steps 3b / 4c / 5b / 6b)

The FX execution layer (`docs/specs/fx_execution_layer_v1.md`) records six paper-trading
book decisions per forecast batch and evaluates them once the window's outcome is known.
It is wired into `run_fx_daily_protocol_once` as steps 6a / 6c above; `automation.py`
labels them Step 3b (right after forecast generation) and Step 4c (right after outcome
catch-up), with the CSV export / publication (Steps 5b / 6b) performed inside the same
helpers (`_record_execution_decisions`, `_evaluate_execution_archive`).

- **Gate**: `config.write_csv_exports and config.run_execution_layer`. The CSV archive is
  the layer's only persistence (no ORM table), so it cannot run without CSV exports.
- **Timing**: a decision is recorded only while the forecast window is open
  (`now_utc < window_end_jst`, the next business day's 08:00 JST). A batch whose window
  has already closed when the run reaches Step 3b — a batch created by the one-day
  provider fallback the next morning, or one whose every run failed to write — gets no
  live decision (one warning); the backfill fills such days with `backfill_bar` rows.
  The open window is the only test: a Friday batch first created after the weekly FX close
  (Saturday ≈06:00–07:00 JST) but before Saturday 08:00 (FX-ASOF-LATE-RUN) records its live
  decision at the frozen closing price, which is also the window's realized close, so the trade
  is ≈ −cost. Entry timing is a pending decision (`docs/engine_review_2026_11_findings.md` §7, §9 #7).
- **Once per batch**: a complete `execution.csv` is never overwritten and the live spot
  is not fetched again on a same-day retry. A missing, header-only or truncated file is
  treated as absent and recorded by the next run inside the window (recovery path, with
  that run's live spot and `entry_time_utc`).
- **Evaluation**: the Step 4c scan is archive-wide and keyed only on the completeness
  predicates (`is_complete_decision_file` / `is_complete_evaluation_file`) plus the
  presence of the window's `OutcomeRecord`; it therefore covers the immediately-preceding
  window, catch-up windows and any window whose earlier evaluation write failed, without
  an `outcome_catchup_days` bound, and is idempotent given the persisted outcome.
  `execution_evaluation.csv` lands in the evaluated window's own batch directory.
- **Failure isolation**: every exception in Step 3b or 4c is caught and logged as a
  warning (per window inside the scan, and around each step as a whole); the result's
  `execution_*` fields stay at their defaults and forecast generation, outcome
  recording, evaluation and the existing CSV steps are unaffected.
- **Clock**: `now_utc` (the run clock resolved in step 1) is both `decided_at_utc` and
  `evaluated_at_utc`; the pure functions in `execution.py` never read the clock.

## Outcome catch-up (bounded backward recovery)

### Problem

`previous_window_matches` (step 6 above) only evaluates the **immediately preceding** protocol window. If a day's run does not execute at all (business-day-guard refusal, scheduler delay, transient failure before this step runs), the forecast batch issued for that window is never evaluated — and once a later day's run makes a *different* window the "immediately preceding" one, that gap becomes **permanent**: nothing in the original single-window gate ever revisits it. This is exactly what happened to the real 2026-08-27 USDJPY batch (window 2026-08-27 08:00 → 2026-08-28 08:00 JST): the 2026-08-28 runs were refused by the business-day guard, so the batch sat closed, complete, and unevaluated.

### Conditions

A completed window `w` (drawn from `snapshot.completed_windows`, i.e. within the snapshot's trailing history — typically the last 20+ windows) is a catch-up **candidate** iff:

1. Its business-day distance from `snapshot.as_of_jst` is `>= 1` (distance `0` is the immediately-preceding window, already handled by step 6 — catch-up never re-processes it) and `<= config.outcome_catchup_days`. Distance is measured by repeatedly applying `prev_as_of_jst` from `as_of_jst`; a window not landing on a business-day-aligned timestamp within the bound is excluded.
2. Its forecast batch (`make_forecast_batch_id(pair, w.window_start_jst, protocol_version)`) exists and is **complete** (`len(forecasts) == EXPECTED_DAILY_BATCH_SIZE`). A missing or partial batch is skipped — logged, never raised.
3. It is **not yet fully recovered**: either no `OutcomeRecord` exists for `(pair, w.window_start_jst, w.window_end_jst, schema_version)` (or one exists but its evaluation batch is incomplete) — in which case the evaluation workflow runs — **or** the DB evaluation is already complete but its history CSVs are not (see § CSV export below) — in which case the evaluation workflow is skipped and only publication is retried, so a window is never re-evaluated once its `OutcomeRecord` exists. A window whose DB evaluation *and* history CSVs are both already complete is a silent idempotent no-op (not re-reported in `catchup_windows`).

Candidates are generated by `request_builders.catchup_window_candidates(snapshot, max_business_days=config.outcome_catchup_days)`, which bounds condition 1 only; conditions 2–3 are checked per-candidate in `automation.py` Step 4b.

### Bound and order

- **Bound**: at most `config.outcome_catchup_days` protocol business days behind `as_of_jst` (default `5`; `0` disables catch-up entirely). A window whose gap exceeds this bound is never recovered by this pass (it would need a config change or a manual replay).
- **Order**: oldest first (largest distance first), so a multi-day backlog is recovered in chronological order.

### Idempotency and failure isolation

- Re-running the same `as_of_jst` (or a later run whose lookback window still covers an already-recovered window) does not duplicate outcome/evaluation records — condition 3 above short-circuits before calling `run_daily_outcome_evaluation_workflow`, and that workflow is itself idempotent.
- One window's failure (batch missing/incomplete, or an unexpected exception during recovery) is caught, logged, and skipped — it never aborts another candidate window's recovery, the current window's evaluation (step 6), or the day's forecast generation (step 5). Same defensive posture as the existing `_prior_batch_ready` guard.

### Result contract

The singular `outcome_id` / `outcome_recorded` / `evaluation_count` / `outcome_csv_path` / `evaluation_csv_path` fields on `FxDailyAutomationResult` continue to describe **only** the window handled by step 6 (the immediately preceding one) — bit-identical to the pre-catch-up behaviour on a day with no gap. Catch-up recoveries are reported exclusively via the new `catchup_windows: tuple[CatchupWindowResult, ...]` field (default `()`), which is empty whenever there is nothing to recover.

### CSV export: history-only

A catch-up recovery writes its outcome/evaluation CSVs into `history/{date_str}/{forecast_batch_id}/`, via `csv_exports.publish_csv_to_history_only` — a history-only counterpart to `publish_csv_to_layout` that never touches `latest/`. This keeps `latest/` pointing at the **current** day's batch even after a multi-window catch-up recovery, whereas `publish_csv_to_layout` (used for the current day's own window in step 8) intentionally updates both `history/` and `latest/`.

`forecast_batch_id` is the recovered window's own originating batch
(`make_forecast_batch_id(pair, w.window_start_jst, protocol_version)`) —
the same value in both the normal and catch-up paths. **`date_str`,
however, is the window's END date (`w.window_end_jst`), never its start
date.** The start-date directory is already owned by that batch for its
own `forecast.csv` (published the day the forecast was generated) and,
whenever that start date's own run evaluated a window normally via step 6,
for *that* window's outcome/evaluation too — filed there under the
**next** day's own new forecast-batch id, which happens to be numerically
identical to a later catch-up's `forecast_batch_id` for the window one day
after. Publishing catch-up recoveries under the start date would silently
overwrite that already-archived content; keying by the end date instead
gives every recovery its own directory.

**That directory is not, however, the only place the window's evaluation
can live, and the parenthetical this paragraph used to carry — "if the
end-day run had happened normally, the window would not be a catch-up
candidate" — was false.** Candidacy is distance `>= 1`, so the window that
closed yesterday is a candidate on every run, including runs where
yesterday evaluated it normally. A normal step-6 evaluation files that
window under the end date but keyed by the **end day's own** batch, which
is a *different* directory from the recovery's (keyed by the window's
start). Condition 3 below must therefore treat either directory as
published; a check that looked only at the recovery location read every
normally-evaluated window as unpublished and republished it, so each run
wrote a second directory holding the same evaluations and readers counted
them twice.

Because `publish_csv_to_history_only` never writes `forecast.csv` on its
own, and the recovered window's own `forecast.csv` lives under a
*different* (start-date) directory that may not exist — e.g. the original
day's own publish step itself failed after its evaluation flushed —
catch-up additionally re-exports the persisted batch's forecast rows (via
`export_daily_forecast_csv`, from the DB records already loaded for the
batch-completeness check) and passes them as `publish_csv_to_history_only`'s
optional `forecast_path` argument, so the end-date directory is
self-contained (`forecast.csv` + `outcome.csv` + `evaluation.csv`) for
downstream rebuilds that only consider a directory carrying all three
(`labeled_observations.collect_evaluated_forecast_rows`). The
history-completeness check that gates condition 3 above therefore asks
whether this window's evaluation is published, in either of the two
directories described above, by verifying content rather than filenames:

1. `outcome.csv` names the window's `outcome_id`. The path cannot
   establish this on its own — forecast batch IDs omit the schema version
   while outcome IDs include it, so a directory can hold a complete set
   describing a *different* outcome of the same window.
2. `evaluation.csv` carries a full batch of rows for that `outcome_id`,
   **and the `forecast_id`s on those rows are exactly the batch's**. Rows
   without a usable `forecast_id` join to nothing, so an archive holding
   them is not published in any sense that matters.
   `publish_csv_to_history_only` copies outcome, evaluation and forecast in
   sequence, so an interrupted publish can leave a current outcome beside
   the previous evaluations.
3. The evaluated batch's `forecast_id`s are archived — in that same
   directory, or in the window's own start-date origin directory. A
   directory owned by a different batch carries a `forecast.csv` of its
   own, which says nothing about this window, and
   `collect_evaluated_forecast_rows` joins by `forecast_id`, so
   evaluations whose forecasts were never archived stay invisible to
   rebuilds.

Anything unreadable counts as unpublished; re-publishing is idempotent.

A batch's forecast rows can legitimately appear in two directories once
recovered this way (its own start-date one and the recovery's end-date
one); `collect_evaluated_forecast_rows` dedupes by `forecast_id` so this
never double-counts a forecast or its evaluation in a rebuild.

---

## Durable storage strategy

GitHub Actions runners are ephemeral; the SQLite database would be lost after each run.

Strategy:
- Maintain a dedicated Git branch (`fx-daily-data`) separate from the code branch
- Check out this branch into a subdirectory during the workflow
- Run Alembic migrations against the SQLite file in that directory
- After protocol execution, commit and push the updated SQLite (and any log files) back to `fx-daily-data`
- The code branch (`main`) is never modified by the data workflow

Rationale:
- SQLite + Git is simple, auditable, and requires no external storage service
- The data branch accumulates history; individual runs are commit-stamped
- SQLite files are small enough for this research/scaffold use case

---

## GitHub Actions workflow (`.github/workflows/fx-daily-protocol.yml`)

### Triggers

- `schedule`: `23 5 * * 1-5`, `23 7 * * 1-5`, `23 11 * * 1-5` (UTC) = 14:23 / 16:23 / 20:23 JST
  Mon–Fri; the 11:23 UTC run is the final retry (`FX_LAST_RETRY=1`). GitHub delivers them hours
  late (2026-11: +7h to +12h), so they often start after midnight JST — see step 1 of
  `run_fx_daily_protocol_once`
- `workflow_dispatch`: manual trigger

### Permissions

```yaml
permissions:
  contents: write
```

Required to push to the data branch.

### Steps

1. Check out code branch
2. Set up Python 3.11
3. Install dependencies (`pip install -e .`)
4. Check out or create `fx-daily-data` branch into `./data`
5. Run Alembic migrations against `./data/fx_protocol.db`
6. Run `python scripts/run_fx_daily_protocol.py`
7. If data branch changed: commit and push to `fx-daily-data`

### Environment variables

Provider selection: `FX_DATA_URL` (custom) → `ALPHAVANTAGE_API_KEY` (recommended) → Yahoo Finance (public fallback).
Set `ALPHAVANTAGE_API_KEY` as a **repository secret** (Settings → Secrets → Actions) for the recommended provider.

| Variable | Kind | Required | Description |
|---|---|---|---|
| `ALPHAVANTAGE_API_KEY` | Secret | No | Alpha Vantage API key; activates `AlphaVantageXMarketDataProvider` (recommended) |
| `FX_DATA_URL` | Secret | No | Custom private endpoint URL; takes precedence over `ALPHAVANTAGE_API_KEY` |
| `FX_DATA_AUTH_TOKEN` | Secret | No | Bearer token for custom endpoint only |
| `FX_DATA_BRANCH` | Variable | No | Data branch name (default: `fx-daily-data`) |
| `FX_SQLITE_FILENAME` | Variable | No | SQLite filename (default: `fx_protocol.db`) |
| `FX_THEORY_VERSION` | Variable | No | Theory version (default: `v1`) |
| `FX_ENGINE_VERSION` | Variable | No | Engine version (default: `v1`) |
| `FX_SCHEMA_VERSION` | Variable | No | Schema version (default: `v1`) |
| `FX_PROTOCOL_VERSION` | Variable | No | Protocol version (default: `v1`) |
| `FX_WRITE_CSV_EXPORTS` | Variable | No | Set to `"0"` to disable CSV exports (default: enabled) |
| `FX_CSV_OUTPUT_DIR` | Variable | No | Root directory for CSV output; **must be inside `FX_DATA_DIR`** or the script fails fast. Default in Actions: `{github.workspace}/data/csv` (absolute path). |
| `FX_OUTCOME_CATCHUP_DAYS` | Variable | No | Max protocol business days of closed-but-unevaluated forecast windows to recover per run (default: `5`; `0` disables catch-up). See § Outcome catch-up. |

---

## Script entrypoint (`scripts/run_fx_daily_protocol.py`)

- Reads all config from environment variables
- Initializes DB engine against the SQLite file
- Runs Alembic migrations
- Selects provider by priority: `FX_DATA_URL` → `ALPHAVANTAGE_API_KEY` → Yahoo Finance fallback
- Creates a session and calls `run_fx_daily_protocol_once`
- Prints a concise summary including provider name and CSV paths
- Exits non-zero on validation failure

---

## Out of scope (v1)

- Weekly reporting
- Monthly review
- Multi-pair support
- Intraday or high-frequency data
- External broker integration
- Async execution
- General scheduler framework
- ML calibration
