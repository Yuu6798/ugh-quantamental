"""FX Daily Automation orchestration (v1).

Implements ``run_fx_daily_protocol_once``, which drives the full daily
forecast and outcome/evaluation cycle for USDJPY.

SQLAlchemy is required at call time; the module itself is importable without it.
"""

from __future__ import annotations

import csv
import glob
import logging
import os
import shutil
from datetime import datetime, timedelta, timezone
from typing import TYPE_CHECKING

from ugh_quantamental.fx_protocol.automation_models import (
    CatchupWindowResult,
    ExecutionEvaluationWindowResult,
    FxDailyAutomationConfig,
    FxDailyAutomationResult,
)
from ugh_quantamental.fx_protocol.calendar import (
    current_as_of_jst,
    is_protocol_business_day,
    prev_as_of_jst,
)
from ugh_quantamental.fx_protocol.data_sources import (
    FxDataFetchError,
    FxMarketDataProvider,
    fetch_live_spot_yahoo,
)
from ugh_quantamental.fx_protocol.execution import (
    build_execution_decisions,
    evaluate_execution_decisions,
)
from ugh_quantamental.fx_protocol.execution_models import LiveEntry
from ugh_quantamental.fx_protocol.ids import make_forecast_batch_id, make_outcome_id
from ugh_quantamental.fx_protocol.models import EXPECTED_DAILY_BATCH_SIZE, _to_aware_utc
from ugh_quantamental.fx_protocol.request_builders import (
    build_baseline_context,
    build_daily_forecast_request,
    build_daily_outcome_request,
    build_outcome_request_for_window,
    catchup_window_candidates,
    previous_window_matches,
)

if TYPE_CHECKING:
    from sqlalchemy.orm import Session

    from ugh_quantamental.fx_protocol.data_models import FxProtocolMarketSnapshot
    from ugh_quantamental.fx_protocol.execution_models import EntryStatus

logger = logging.getLogger(__name__)


def _make_default_ugh_request(snapshot_ref: str):  # type: ignore[return]
    """Build a minimal placeholder UGH ``FullWorkflowRequest`` for automation runs.

    In a research/scaffold context the UGH engine inputs are not derived from
    market data.  This function provides stable, non-random defaults so that the
    automation pipeline produces deterministic records without requiring external
    UGH input calibration at this milestone.

    Callers that have real UGH inputs should construct the ``FullWorkflowRequest``
    themselves and pass it to ``build_daily_forecast_request`` directly.
    """
    from ugh_quantamental.engine.projection_models import (
        AlignmentInputs,
        QuestionDirectionSign,
        QuestionFeatures,
        SignalFeatures,
    )
    from ugh_quantamental.engine.state_models import StateEventFeatures
    from ugh_quantamental.schemas.enums import LifecycleState, MacroCycleRegime, MarketRegime
    from ugh_quantamental.schemas.market_svp import MarketSVP, Phi, StateProbabilities
    from ugh_quantamental.schemas.omega import BlockObservability, EvidenceLineageRecord, Omega
    from ugh_quantamental.schemas.ssv import (
        FBlock,
        PBlock,
        QBlock,
        QuestionLedger,
        QuestionRecord,
        RBlock,
        SSVSnapshot,
        TBlock,
        XBlock,
    )
    from ugh_quantamental.workflows.models import (
        FullWorkflowRequest,
        FullWorkflowStateRequest,
        ProjectionWorkflowRequest,
    )

    probs = StateProbabilities(
        dormant=0.10,
        setup=0.50,
        fire=0.15,
        expansion=0.10,
        exhaustion=0.10,
        failure=0.05,
    )
    phi = Phi(dominant_state=LifecycleState.setup, probabilities=probs)
    market_svp = MarketSVP(
        as_of="2020-01-01T00:00:00Z",
        regime=MarketRegime.neutral,
        phi=phi,
        confidence=0.5,
    )
    question_record = QuestionRecord(
        question_id=snapshot_ref,
        direction="positive",
        score=0.5,
        weight=1.0,
    )
    question_ledger = QuestionLedger(
        as_of="2020-01-01",
        coverage_ratio=1.0,
        questions=(question_record,),
    )
    block_obs = BlockObservability(q=0.8, f=0.8, t=0.8, p=0.8, r=0.8, x=0.8)
    omega = Omega(
        omega_id=f"omega-{snapshot_ref}",
        market_svp=market_svp,
        question_ledger=question_ledger,
        evidence_lineage=(
            EvidenceLineageRecord(
                source_id="auto",
                observed_at="2020-01-01T00:00:00Z",
                source_type="internal",
            ),
        ),
        block_confidence=block_obs,
        block_observability=block_obs,
        confidence=0.8,
    )
    snapshot = SSVSnapshot(
        snapshot_id=snapshot_ref,
        q=QBlock(ledger=question_ledger),
        f=FBlock(factor_count=3, aggregate_signal=0.1),
        t=TBlock(timestamp="2020-01-01T00:00:00Z", lookback_days=20),
        p=PBlock(implied_move_30d=0.02, implied_volatility=0.1, skew_25d=0.0),
        phi=phi,
        r=RBlock(
            market_regime=MarketRegime.neutral,
            macro_cycle_regime=MacroCycleRegime.expansion,
            conviction=0.5,
        ),
        x=XBlock(tags=("auto",)),
    )
    return FullWorkflowRequest(
        projection=ProjectionWorkflowRequest(
            projection_id=snapshot_ref,
            horizon_days=1,
            question_features=QuestionFeatures(
                question_direction=QuestionDirectionSign.positive,
                q_strength=0.5,
                s_q=0.5,
                temporal_score=0.5,
            ),
            signal_features=SignalFeatures(
                fundamental_score=0.2,
                technical_score=0.2,
                price_implied_score=0.2,
                context_score=1.0,
                grv_lock=0.5,
                regime_fit=0.5,
                narrative_dispersion=0.3,
                evidence_confidence=0.8,
                fire_probability=0.4,
            ),
            alignment_inputs=AlignmentInputs(
                d_qf=0.1,
                d_qt=0.1,
                d_qp=0.1,
                d_ft=0.1,
                d_fp=0.1,
                d_tp=0.1,
            ),
        ),
        state=FullWorkflowStateRequest(
            snapshot=snapshot,
            omega=omega,
            event_features=StateEventFeatures(
                catalyst_strength=0.5,
                follow_through=0.5,
                pricing_saturation=0.3,
                disconfirmation_strength=0.2,
                regime_shock=0.1,
                observation_freshness=0.8,
            ),
        ),
    )


#: Columns ``observability._parse_evaluation_row`` indexes directly.  An
#: archived evaluation missing any of them cannot be read back, so it does not
#: count as published no matter how well-formed the file is.
#: Columns ``labeled_observations.collect_evaluated_forecast_rows`` reads off a
#: forecast row.  Without ``as_of_jst`` the deterministic annotation pass cannot
#: date the row and drops it; without ``strategy_kind`` the labeled observation
#: loses its dimensions.  An archive short of these is not usable either.
_FORECAST_REQUIRED_COLUMNS: tuple[str, ...] = (
    "forecast_id",
    "forecast_batch_id",
    "as_of_jst",
    "strategy_kind",
    "forecast_direction",
    "expected_close_change_bp",
)

_EVALUATION_REQUIRED_COLUMNS: tuple[str, ...] = (
    "evaluation_id",
    "forecast_id",
    "outcome_id",
    "pair",
    "strategy_kind",
    "direction_hit",
    "evaluated_at_utc",
)


def _read_csv_rows(
    path: str, required_columns: tuple[str, ...] = ()
) -> list[dict[str, str]] | None:
    """Return the CSV at *path* as a list of row dicts, or ``None`` if unusable.

    ``strict=True`` so an archive truncated inside a quoted field raises
    instead of yielding a silently shortened value: the default parser accepts
    an unterminated quote at EOF, which is exactly what an interrupted copy
    leaves behind.  A row that is structurally short or long does not raise
    even then, so those are rejected explicitly.
    """
    try:
        with open(path, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh, strict=True))
    except (OSError, UnicodeDecodeError, csv.Error):
        # None of these is proof of publication, and re-publishing is
        # idempotent.  Letting one escape would reach the catch-up loop's broad
        # handler, which skips the candidate before the publication-repair
        # branch -- leaving the corrupt archive in place on every retry.
        return None

    # A row cut short keeps its leading columns and has the rest padded with
    # None; one with extra fields collects them under the None restkey. Neither
    # raises, so strict parsing alone does not catch a copy interrupted partway
    # through a row -- and the leading columns are exactly the IDs the caller
    # checks, so such a row would pass every content check and then break
    # _parse_evaluation_row on the first field it coerces.
    for row in rows:
        if None in row or None in row.values():
            return None

    # A header that is itself short parses cleanly -- every row matches it, so
    # no None appears -- yet the reader indexes columns it does not have.
    # "Published" is defined as "the reader can consume it", so a file missing
    # a column that reader requires is not published however well-formed it is.
    if required_columns and rows:
        present = set(rows[0])
        if not set(required_columns) <= present:
            return None
    return rows


def _has_published_evaluation(
    history_dir: str,
    outcome_id: str,
    forecast_ids: frozenset[str],
    forecast_dirs: tuple[str, ...] = (),
) -> bool:
    """Return ``True`` iff *outcome_id*'s evaluation is published **and usable**.

    "Usable" means what ``collect_evaluated_forecast_rows`` needs, since that is
    the reader every rebuild goes through: it joins evaluations to forecasts by
    ``forecast_id``.  An archive that exists but cannot be joined is invisible
    to the weekly and monthly analytics, so accepting it here would skip the
    repair for good.  Each condition below has been observed to fail on its own:

    1. ``outcome.csv`` in *history_dir* names *outcome_id*.  The path cannot
       establish this: forecast batch IDs omit the schema version while outcome
       IDs include it, so a directory can hold a complete set describing a
       different outcome of the same window.
    2. ``evaluation.csv`` there carries a full batch of rows for that outcome,
       **and those rows carry exactly the batch's forecast IDs**.  Rows without
       a usable ``forecast_id`` join to nothing.
       ``publish_csv_to_history_only`` copies outcome, evaluation and forecast
       in sequence, so an interrupted publish can leave a current outcome
       beside the previous evaluations.
    3. The batch's forecast rows are archived and readable, in *history_dir* or
       in one of *forecast_dirs* (the window's own origin directory).  A
       directory owned by a different batch carries a ``forecast.csv`` of its
       own, which says nothing about this window.
    """
    outcome_rows = _read_csv_rows(os.path.join(history_dir, "outcome.csv"))
    if outcome_rows is None or not any(row.get("outcome_id") == outcome_id for row in outcome_rows):
        return False

    evaluation_rows = _read_csv_rows(
        os.path.join(history_dir, "evaluation.csv"), _EVALUATION_REQUIRED_COLUMNS
    )
    if evaluation_rows is None:
        return False
    matching = [row for row in evaluation_rows if row.get("outcome_id") == outcome_id]
    if len(matching) != EXPECTED_DAILY_BATCH_SIZE:
        return False
    if {row.get("forecast_id", "") for row in matching} != set(forecast_ids):
        return False

    for candidate in (history_dir, *forecast_dirs):
        forecast_rows = _read_csv_rows(
            os.path.join(candidate, "forecast.csv"), _FORECAST_REQUIRED_COLUMNS
        )
        if forecast_rows is not None and forecast_ids <= {
            row.get("forecast_id", "") for row in forecast_rows
        }:
            return True
    return False


def _has_complete_forecast_batch(
    session: "Session",
    config: FxDailyAutomationConfig,
    as_of_jst: datetime,
) -> bool:
    """Return ``True`` iff *as_of_jst* already has a complete forecast batch persisted.

    Step 1 uses it for the day a run belongs to: a complete batch makes the run an
    idempotent retry (Step 2 then refuses to slide it back a day), and a weekend
    landing may carry over to the preceding business day only when that day's
    batch is complete.
    """
    # Deferred to avoid transitive SQLAlchemy import at module load time.
    from ugh_quantamental.persistence.repositories import FxForecastRepository

    batch_id = make_forecast_batch_id(config.pair, as_of_jst, config.protocol_version)
    batch = FxForecastRepository.load_fx_forecast_batch(session, batch_id)
    return batch is not None and len(batch.forecasts) == EXPECTED_DAILY_BATCH_SIZE


# ---------------------------------------------------------------------------
# FX Execution Layer v1 (docs/specs/fx_execution_layer_v1.md §7)
# ---------------------------------------------------------------------------

#: Provenance of the live spot written on every decision row (spec §5.1 / §6).
_LIVE_SPOT_VENDOR: str = "yahoo_finance"
_LIVE_SPOT_FEED: str = "chart/USDJPY=X"


def _record_execution_decisions(
    session: "Session",
    config: FxDailyAutomationConfig,
    snapshot: "FxProtocolMarketSnapshot",
    forecast_batch_id: str,
    as_of_jst: datetime,
    now_utc: datetime,
    *,
    forecast_created: bool,
) -> tuple[str | None, int]:
    """Automation Step 3b (with Steps 5b / 6b for decisions): record the six book decisions.

    Returns ``(staging_csv_path, decision_count)``.  ``(None, 0)`` means nothing
    was recorded, which happens in two cases that are both silent for the
    caller's result fields:

    - ``history/{date}/{batch}/execution.csv`` already holds one verified row
      per book (``is_complete_decision_file``).  The archive is never
      overwritten and the live spot is **not** fetched again (same-day retry,
      spec §3).  A missing, header-only or truncated file counts as absent and
      is recorded now, with the live spot of *this* run (recovery path).
    - The forecast window has already closed: ``now_utc >= window_end_jst``
      (next business day 08:00 JST).  A live price taken at or after the
      window end is not an execution price, so the batch is left to the
      ``backfill_bar`` backfill (spec §3) and one warning is logged.

    Otherwise the batch is reloaded from the DB.  When this run did not create
    the batch (``forecast_created`` False: the in-window recovery path), the
    deterministic inputs come from the batch's archived
    ``history/{date}/{batch}/input_snapshot.json`` (the forecast-time market
    data, spec §3) rather than from this run's provider fetch, which may carry
    revised bars; if that archive is missing the run snapshot is used and a
    warning is logged.  Then the live spot is fetched exactly once (a ``FxDataFetchError`` degrades to ``entry_status =
    "live_unavailable"`` with a warning, never an exception), the decisions
    are built by the pure :func:`build_execution_decisions` with
    ``decided_at_utc = now_utc``, exported to the staging CSV and published to
    ``history/{date}/{batch}/execution.csv`` + ``latest/execution.csv``.  Any
    other exception propagates: the caller treats it as non-fatal.
    """
    from ugh_quantamental.fx_protocol.execution_exports import (
        export_execution_csv,
        is_complete_decision_file,
        publish_execution_csvs,
        sync_latest_execution_csv,
    )
    from ugh_quantamental.fx_protocol.observability import load_input_snapshot
    from ugh_quantamental.persistence.repositories import FxForecastRepository

    date_str = as_of_jst.strftime("%Y%m%d")
    history_execution = os.path.join(
        os.path.abspath(config.csv_output_dir),
        "history",
        date_str,
        forecast_batch_id,
        "execution.csv",
    )
    if is_complete_decision_file(history_execution):
        # Already recorded: no rebuild, no live fetch.  Only make sure latest/
        # mirrors the archive, in case an earlier publish wrote the archive and
        # failed before refreshing latest/ (no-op when the bytes already match).
        if sync_latest_execution_csv(config.csv_output_dir, history_execution):
            logger.warning(
                "Execution layer: latest/execution.csv refreshed from the archived decisions "
                "of batch %s.",
                forecast_batch_id,
            )
        return None, 0

    batch = FxForecastRepository.load_fx_forecast_batch(session, forecast_batch_id)
    if batch is None or len(batch.forecasts) != EXPECTED_DAILY_BATCH_SIZE:
        raise ValueError(
            "execution layer requires a complete persisted forecast batch; "
            f"{forecast_batch_id} is missing or partial"
        )
    first_forecast = batch.forecasts[0]
    window_end_jst = first_forecast.window_end_jst
    if _to_aware_utc(now_utc) >= _to_aware_utc(window_end_jst):
        logger.warning(
            "Execution layer: window for batch %s already closed at run time "
            "(window_end_jst=%s, now_utc=%s); decision left to backfill (non-fatal).",
            forecast_batch_id,
            window_end_jst.isoformat(),
            now_utc.isoformat(),
        )
        return None, 0

    # Deterministic inputs first (spec §4): the batch's directions, the
    # snapshot's baseline statistics and its completed closes (oldest -> newest).
    # On the recovery path the snapshot is the archived forecast-time one.
    inputs_snapshot = snapshot
    if not forecast_created:
        archived_snapshot = os.path.join(os.path.dirname(history_execution), "input_snapshot.json")
        if os.path.isfile(archived_snapshot):
            inputs_snapshot = load_input_snapshot(archived_snapshot)
        else:
            logger.warning(
                "Execution layer: no archived input_snapshot.json for batch %s; recovering "
                "decisions from this run's market snapshot.",
                forecast_batch_id,
            )
    forecast_directions = {f.strategy_kind: f.forecast_direction for f in batch.forecasts}
    baseline_context = build_baseline_context(inputs_snapshot)
    completed_closes = tuple(w.close_price for w in inputs_snapshot.completed_windows)

    # Live spot: exactly one fetch per judgment (spec §6).  A failed fetch is
    # recorded as ``live_unavailable``, never raised.
    entry_status: "EntryStatus" = "live"
    live_entry: LiveEntry | None
    try:
        spot, retrieved_at_utc = fetch_live_spot_yahoo()
        live_entry = LiveEntry(
            price=spot,
            retrieved_at_utc=retrieved_at_utc,
            vendor=_LIVE_SPOT_VENDOR,
            feed=_LIVE_SPOT_FEED,
        )
    except (FxDataFetchError, ValueError) as exc:
        logger.warning(
            "Execution layer: live spot unavailable for batch %s (%s); "
            "recording entry_status=live_unavailable.",
            forecast_batch_id,
            exc,
        )
        entry_status = "live_unavailable"
        live_entry = None

    decisions = build_execution_decisions(
        forecast_directions=forecast_directions,
        baseline_context=baseline_context,
        completed_closes=completed_closes,
        as_of_jst=first_forecast.as_of_jst,
        window_end_jst=window_end_jst,
        forecast_batch_id=forecast_batch_id,
        entry_status=entry_status,
        live_entry=live_entry,
        decided_at_utc=now_utc,
    )

    # Steps 5b / 6b (decisions): staging export, then history/ + latest/ publication.
    staging_path = export_execution_csv(
        decisions, first_forecast.as_of_jst, config.pair.value, config.csv_output_dir
    )
    publish_execution_csvs(config.csv_output_dir, date_str, forecast_batch_id, staging_path, None)
    return staging_path, len(decisions)


def _evaluate_execution_archive(
    session: "Session",
    config: FxDailyAutomationConfig,
    now_utc: datetime,
) -> tuple[ExecutionEvaluationWindowResult, ...]:
    """Automation Step 4c (with Steps 5b / 6b for evaluations): archive-wide evaluation scan.

    Walks every ``history/*/*/execution.csv`` under ``config.csv_output_dir``
    (sorted, so the order is deterministic).  For each complete decision file
    (``is_complete_decision_file``) whose sibling ``execution_evaluation.csv``
    is not complete (``is_complete_evaluation_file``), the window's outcome is
    looked up in the DB under ``make_outcome_id`` recomputed from the decision
    rows' own ``as_of_jst`` / ``window_end_jst`` (never from the directory
    name).  A window whose outcome is not persisted (today's pending window)
    is skipped silently.  Otherwise the six evaluations are built by the pure
    :func:`evaluate_execution_decisions` with ``evaluated_at_utc = now_utc``,
    exported to the staging CSV and published into the **evaluated** window's
    batch directory, not the current run's.

    The scan has no lookback bound, so the immediately-preceding window
    (Step 4), catch-up windows (Step 4b) and any window whose earlier
    evaluation write failed are all covered by the same pass, and the pass is
    idempotent given the persisted outcome.  One window's failure is logged
    and does not stop the scan.

    Returns one ``ExecutionEvaluationWindowResult`` per window evaluated in
    this pass, ascending by ``as_of_jst`` (empty when nothing was evaluated).
    """
    from ugh_quantamental.fx_protocol.execution_exports import (
        export_execution_evaluation_csv,
        is_complete_decision_file,
        is_complete_evaluation_file,
        load_execution_decisions_csv,
        publish_execution_csvs,
    )
    from ugh_quantamental.persistence.repositories import FxOutcomeEvaluationRepository

    pattern = os.path.join(
        glob.escape(os.path.abspath(config.csv_output_dir)), "history", "*", "*", "execution.csv"
    )
    windows: list[ExecutionEvaluationWindowResult] = []
    for decision_file in sorted(glob.glob(pattern)):
        evaluation_file = os.path.join(os.path.dirname(decision_file), "execution_evaluation.csv")
        try:
            if not is_complete_decision_file(decision_file):
                continue
            if is_complete_evaluation_file(evaluation_file):
                continue
            decisions = load_execution_decisions_csv(decision_file)
            first = decisions[0]
            batch_dir = os.path.dirname(decision_file)
            expected_dir = (
                first.as_of_jst.strftime("%Y%m%d"),
                first.forecast_batch_id,
            )
            actual_dir = (
                os.path.basename(os.path.dirname(batch_dir)),
                os.path.basename(batch_dir),
            )
            if actual_dir != expected_dir:
                # A decision file whose rows do not belong to its directory
                # (copied or renamed out of band) would be re-evaluated and
                # re-published elsewhere on every run; leave it alone.
                logger.warning(
                    "Execution layer: %s holds decisions for %s/%s; skipping (non-fatal).",
                    decision_file,
                    *expected_dir,
                )
                continue
            outcome_id = make_outcome_id(
                config.pair, first.as_of_jst, first.window_end_jst, config.schema_version
            )
            outcome = FxOutcomeEvaluationRepository.load_fx_outcome_record(session, outcome_id)
            if outcome is None:
                # Window still open, or its outcome not recorded yet: pending.
                continue
            evaluations = evaluate_execution_decisions(
                decisions,
                outcome_id=outcome.outcome_id,
                window_start_jst=outcome.window_start_jst,
                realized_open=outcome.realized_open,
                realized_close=outcome.realized_close,
                evaluated_at_utc=now_utc,
            )
            staging_path = export_execution_evaluation_csv(
                evaluations, first.as_of_jst, config.pair.value, config.csv_output_dir
            )
            published = publish_execution_csvs(
                config.csv_output_dir,
                first.as_of_jst.strftime("%Y%m%d"),
                first.forecast_batch_id,
                None,
                staging_path,
            )
            history_relative = published["history_execution_evaluation"]
            assert history_relative is not None  # publish always writes the evaluation copy
            windows.append(
                ExecutionEvaluationWindowResult(
                    forecast_batch_id=first.forecast_batch_id,
                    as_of_jst=first.as_of_jst,
                    # The immutable archive copy, not the date-only staging file
                    # (which two batches sharing a date would overwrite).
                    evaluation_csv_path=os.path.join(
                        os.path.abspath(config.csv_output_dir), history_relative
                    ),
                    evaluation_count=len(evaluations),
                )
            )
        except Exception as exc:
            logger.warning(
                "Execution layer evaluation step failed for %s (non-fatal): %s",
                decision_file,
                exc,
                exc_info=True,
            )
            continue
    return tuple(sorted(windows, key=lambda w: w.as_of_jst))


def run_fx_daily_protocol_once(
    config: FxDailyAutomationConfig,
    provider: FxMarketDataProvider,
    session: "Session",
    *,
    now_utc: datetime | None = None,
) -> FxDailyAutomationResult:
    """Execute one full daily FX protocol run.

    ``now_utc`` is the run's wall clock; it defaults to ``datetime.now(timezone.utc)``
    and exists so tests can place a run before or after the 08:00 JST fixing.

    Steps
    -----
    1. Determine canonical ``as_of_jst``: 08:00 JST of the latest fixing at or
       before ``now_utc``, so business day d owns every run with
       ``d 08:00 <= now < d 08:00 + 24h`` (FX-ASOF-LATE-RUN). A run in that period
       creates d's batch if it has none. A run between Saturday 08:00 and Monday
       08:00 JST belongs to no business day: it carries over to the previous
       business day when that day's forecast batch is complete, and fails
       otherwise.
    2. Fetch one USDJPY snapshot from the provider.
    3. If ``config.run_forecast_generation``: build and run the forecast workflow
       (idempotent — rerunning the same window returns the existing batch).
    3b. If ``config.write_csv_exports and config.run_execution_layer``: record the
       execution-layer decisions for that batch (non-fatal; see
       ``_record_execution_decisions``).
    4. If ``config.run_outcome_evaluation`` and the newest completed window matches
       the immediately-previous protocol window: build and run the outcome/evaluation
       workflow (idempotent).
    4c. Same gate as 3b: evaluate every archived execution decision whose window
       outcome is persisted (non-fatal; see ``_evaluate_execution_archive``).
    5. Return a typed ``FxDailyAutomationResult``.

    Parameters
    ----------
    config:
        Automation configuration.
    provider:
        Market data provider to fetch the USDJPY snapshot from.
    session:
        Active SQLAlchemy session.  The caller owns the transaction; this
        function flushes but does not commit.

    Returns
    -------
    FxDailyAutomationResult
        Summary of what was created or already existed.
    """
    # Deferred to avoid transitive SQLAlchemy import at module load time.
    from ugh_quantamental.fx_protocol.forecasting import run_daily_forecast_workflow
    from ugh_quantamental.fx_protocol.outcomes import run_daily_outcome_evaluation_workflow

    # --- Step 1: canonical as_of_jst ---
    if now_utc is None:
        now_utc = datetime.now(timezone.utc)
    as_of_jst = current_as_of_jst(now_utc)
    # FX-ASOF-LATE-RUN: a run belongs to the protocol day of the latest 08:00 JST
    # fixing at or before now_utc.  current_as_of_jst returns 08:00 JST on the
    # JST *date* of now_utc, which is still in the future for a run that starts
    # between 00:00 and 08:00 JST; that run belongs to the previous calendar
    # day's fixing.  So business day d owns every run with
    # d 08:00 <= now < d 08:00 + 24h: Mon-Thu that is "until the next business
    # day's fixing", and for Friday it ends at Saturday 08:00 JST -- a deadline
    # set here, since Friday's window itself runs on to Monday 08:00.
    #
    # GitHub delivers the scheduled runs (05:23 / 07:23 / 11:23 UTC) up to ~12h
    # late, so the first run regularly starts after midnight JST.  Deriving the
    # day from the JST date instead lost the 2026-11-27 forecast (all three
    # Friday runs started on JST Saturday and hit the weekend guard below) and,
    # Mon-Thu, routed the late runs through the one-day provider fallback in
    # Step 2, which recorded lag / fallback rows that never happened.
    started_before_fixing = now_utc < as_of_jst
    if started_before_fixing:
        as_of_jst -= timedelta(days=1)
    # Set when the business day this run belongs to already has a complete
    # forecast batch -- a same-day or late retry, or a weekend landing carried
    # over to Friday.  Every remaining step is then idempotent, and Step 2
    # refuses to slide the run back a day.
    batch_complete = False
    # Set when this run starts after midnight JST and must still create its
    # business day's batch.  Step 2 refuses any fallback for it: the previous
    # day's window has already closed.
    late_run = False
    if not is_protocol_business_day(as_of_jst):
        # Saturday 08:00 to Monday 08:00 JST belongs to no business day.  A
        # scheduled attempt still lands here when its delay runs past Friday's
        # 24h period, and raising would fail the whole run and skip every later
        # step -- including the Friday weekly-report block in
        # scripts/run_fx_daily_protocol.py, which requires an as_of_jst that is
        # a Friday.  That is how three consecutive Saturday-dated weekly
        # artifacts were lost (2026-08-29, 09-05, 09-12).
        #
        # Carry over to the previous business day, but only when that day's
        # forecast batch is already complete: the day's work is then provably
        # done and every remaining step is idempotent.  An absent or partial
        # batch is a genuine outage and must keep failing: creating it now would
        # issue a forecast after its creation period ended.  (The one-day
        # provider fallback of an on-time run, in Step 2, is the one path that
        # can still create a previous day's batch after its period.)
        #
        # This is the previous *business* day, not the previous calendar day, so
        # a Sunday or early-Monday landing also carries over to Friday.  The
        # batch-completeness check, not the size of the gap, makes it safe.
        previous_day = prev_as_of_jst(as_of_jst)
        if _has_complete_forecast_batch(session, config, previous_day):
            batch_complete = True
            logger.warning(
                "Run started at %s, after the last business day's batch period "
                "(the latest 08:00 JST fixing, %s, is not a protocol business "
                "day); carrying over to the previous business day %s, whose "
                "forecast batch is already complete.",
                now_utc.isoformat(),
                as_of_jst.date().isoformat(),
                previous_day.date().isoformat(),
            )
            as_of_jst = previous_day
        else:
            raise ValueError(
                f"The latest 08:00 JST fixing before this run ({as_of_jst.date()} JST) "
                "is not a protocol business day, and the previous business day "
                f"({previous_day.date()} JST) has no complete forecast batch to carry "
                "over. A late run can create a business day's batch only until 08:00 "
                "JST on the following calendar day."
            )
    else:
        batch_complete = _has_complete_forecast_batch(session, config, as_of_jst)
        if started_before_fixing:
            # A late run between 00:00 and 08:00 JST (Tue-Sat) still belongs to the
            # business day that just ended, whose window is still open.
            if batch_complete:
                # The day's work is done (a delayed retry): every remaining step is
                # idempotent.
                logger.warning(
                    "Run started at %s, before the next 08:00 JST fixing; it belongs "
                    "to %s, whose forecast batch is already complete.",
                    now_utc.isoformat(),
                    as_of_jst.date().isoformat(),
                )
            else:
                # Create the batch now.  Its inputs are unchanged by the delay: the
                # providers only return windows that closed by as_of_jst, and the
                # Alpha Vantage and Yahoo providers set current_spot to the newest
                # such window's close (a custom FX_DATA_URL feed supplies its own).
                # This relaxes FX-ASOF-FIXING's "never create a forecast after the
                # fixing" -- which the one-day fallback already did for Mon-Thu --
                # to an explicit 24h period.
                late_run = True
                logger.warning(
                    "Run started at %s, before the next 08:00 JST fixing; creating the "
                    "forecast batch of %s, which has none yet.",
                    now_utc.isoformat(),
                    as_of_jst.date().isoformat(),
                )

    # --- Step 2: fetch snapshot ---
    # The as_of the provider is actually queried with.  Step 7 measures provider
    # lag against this, not against wall-clock "today": a run that started after
    # midnight JST, or carried over from a weekend, queries the business day it
    # belongs to and gets that day's current data, which is not provider lag.
    requested_as_of_jst = as_of_jst
    snapshot = provider.fetch_snapshot(as_of_jst)

    # Freshness guard: the newest completed window must close at exactly as_of_jst.
    # A lagging or cached provider would return a window_end_jst in the past,
    # causing today's forecast batch to be built from stale history.  Once
    # persisted it would be treated as idempotent-complete by later reruns,
    # permanently blocking regeneration with correct data.
    #
    # Exception: Yahoo Finance FX daily bars are typically published on the next
    # calendar day, so a lag of exactly 1 protocol business day is acceptable.
    # When this occurs, as_of_jst is adjusted to newest_end and the snapshot is
    # re-fetched so that snapshot.as_of_jst and all derived batch IDs are
    # consistent with the actual data available.
    if not snapshot.completed_windows:
        raise ValueError("Provider returned a snapshot with no completed windows.")
    newest_end = snapshot.completed_windows[-1].window_end_jst
    if newest_end != as_of_jst:
        if batch_complete:
            # as_of_jst's batch is complete, so an earlier attempt did see a
            # snapshot ending at as_of_jst: a provider that now reports an older
            # window has regressed (the Alpha Vantage -> Yahoo fallback after a
            # rate limit, a bar with a null close).  This holds at any hour, for
            # a same-day retry as much as for a late or weekend carry-over.
            # Taking the ordinary one-day fallback would move as_of_jst back a
            # day, republish that older day into latest/ over good artifacts, and
            # drop out of the Friday weekly-report gate -- turning a retry into a
            # regression.  Fail instead: the persisted data is untouched.
            raise ValueError(
                f"The forecast batch of {as_of_jst.date()} JST is already complete, "
                f"but the provider's newest completed window ends at "
                f"{newest_end.isoformat()}. Refusing to move the as_of backwards "
                "and republish stale artifacts."
            )
        if late_run:
            # The run started after midnight JST to create the batch of the day
            # that just ended.  The one-day fallback would move it to the day
            # before, whose window closed at this day's fixing: that forecast's
            # outcome is already observable, and the older day would be
            # republished into latest/.  Fail instead, as the same wall-clock run
            # did before FX-ASOF-LATE-RUN (it queried the next day and found the
            # provider two business days behind).
            raise ValueError(
                f"Late run for {as_of_jst.date()} JST (started at {now_utc.isoformat()}, "
                "before the next 08:00 JST fixing), but the provider's newest completed "
                f"window ends at {newest_end.isoformat()}, not at {as_of_jst.isoformat()}. "
                "A late run never falls back to an earlier day: that window has "
                "already closed."
            )
        if newest_end == prev_as_of_jst(as_of_jst):
            # On-time run, no batch yet for as_of_jst.  If the previous day's
            # batch is complete this is an idempotent re-run of it.  If it is
            # absent, the fallback creates it -- after its window closed and its
            # 24h period ended, the one path that still does.  That is the
            # original design for a provider that publishes a day late; with the
            # current schedule it has not happened in the recorded runs (it has
            # only re-run complete batches).  Revisit with
            # docs/engine_review_2026_11_findings.md §9 #9.
            logger.warning(
                "Provider data is 1 business day behind "
                "(newest window ends %s); adjusting as_of_jst from %s to %s.",
                newest_end.isoformat(),
                as_of_jst.isoformat(),
                newest_end.isoformat(),
            )
            as_of_jst = newest_end
            snapshot = provider.fetch_snapshot(as_of_jst)
            if not snapshot.completed_windows:
                raise ValueError("Provider returned a snapshot with no completed windows.")
            newest_end = snapshot.completed_windows[-1].window_end_jst
            if newest_end != as_of_jst:
                raise ValueError(
                    f"Stale snapshot after 1-day fallback: newest completed window ends at "
                    f"{newest_end.isoformat()} but as_of_jst is {as_of_jst.isoformat()}. "
                    "Provider data may be lagging or cached."
                )
        else:
            raise ValueError(
                f"Stale snapshot: newest completed window ends at {newest_end.isoformat()} "
                f"but as_of_jst is {as_of_jst.isoformat()}. "
                "Provider data may be lagging or cached."
            )

    # --- Step 3: forecast generation ---
    forecast_batch_id: str | None = None
    forecast_created = False

    if config.run_forecast_generation:
        from ugh_quantamental.fx_protocol.market_ugh_builder import (
            build_ugh_request_from_snapshot,
        )

        ugh_request = build_ugh_request_from_snapshot(
            snapshot, snapshot_ref=config.input_snapshot_ref
        )
        forecast_request = build_daily_forecast_request(
            snapshot,
            ugh_request=ugh_request,
            input_snapshot_ref=config.input_snapshot_ref,
            theory_version=config.theory_version,
            engine_version=config.engine_version,
            schema_version=config.schema_version,
            protocol_version=config.protocol_version,
        )
        # Check idempotency: compute what the batch ID would be.
        expected_batch_id = make_forecast_batch_id(config.pair, as_of_jst, config.protocol_version)
        from ugh_quantamental.persistence.repositories import FxForecastRepository

        existing = FxForecastRepository.load_fx_forecast_batch(session, expected_batch_id)
        if existing is not None and len(existing.forecasts) == EXPECTED_DAILY_BATCH_SIZE:
            # Complete batch already exists — idempotent skip.
            forecast_batch_id = existing.forecast_batch_id
            forecast_created = False
        else:
            # Either no batch or a partial batch: delegate to the workflow which
            # enforces completeness and raises on partial-batch corruption.
            result = run_daily_forecast_workflow(session, forecast_request)
            forecast_batch_id = result.forecast_batch_id
            forecast_created = True

    # --- Step 3b: execution-layer decisions (non-fatal) ---
    # Record the six paper-trading book decisions for the batch Step 3 created
    # or found (docs/specs/fx_execution_layer_v1.md §7).  The CSV archive under
    # history/{date}/{batch}/ is the layer's only persistence (Steps 5b / 6b
    # happen inside the helper), so the layer runs only with CSV exports on.
    # Skipped without a live-spot fetch when a complete execution.csv already
    # exists or when the forecast window has already closed.  Any exception is
    # logged and leaves the result fields at their defaults: the outcome,
    # evaluation and CSV steps below are unaffected.
    execution_csv_path: str | None = None
    execution_decisions_recorded = 0
    if config.write_csv_exports and config.run_execution_layer and forecast_batch_id is not None:
        try:
            execution_csv_path, execution_decisions_recorded = _record_execution_decisions(
                session,
                config,
                snapshot,
                forecast_batch_id,
                as_of_jst,
                now_utc,
                forecast_created=forecast_created,
            )
        except Exception as exc:
            logger.warning(
                "Execution layer decision step failed (non-fatal): %s", exc, exc_info=True
            )
            execution_csv_path = None
            execution_decisions_recorded = 0

    # --- Step 4: outcome/evaluation ---
    outcome_id: str | None = None
    outcome_recorded = False
    evaluation_count = 0

    # For outcome evaluation we additionally require that the prior-day forecast
    # batch exists and is complete.  On a fresh or backfilled database the batch
    # may be absent; proceeding without it would let run_daily_outcome_evaluation_workflow
    # raise ValueError inside the transaction, rolling back the newly-created
    # today's forecast batch.
    _prior_batch_ready = False
    if config.run_outcome_evaluation and previous_window_matches(snapshot):
        from ugh_quantamental.persistence.repositories import FxForecastRepository as _FxFR

        prior_as_of = snapshot.completed_windows[-1].window_start_jst
        prior_batch_id = make_forecast_batch_id(config.pair, prior_as_of, config.protocol_version)
        prior_batch = _FxFR.load_fx_forecast_batch(session, prior_batch_id)
        _prior_batch_ready = (
            prior_batch is not None and len(prior_batch.forecasts) == EXPECTED_DAILY_BATCH_SIZE
        )

    if _prior_batch_ready:
        outcome_request = build_daily_outcome_request(
            snapshot,
            schema_version=config.schema_version,
            protocol_version=config.protocol_version,
        )
        outcome_result = run_daily_outcome_evaluation_workflow(session, outcome_request)
        outcome_id = outcome_result.outcome.outcome_id
        evaluation_count = len(outcome_result.evaluations)

        # Both workflows are idempotent; any completion here counts as "recorded".
        outcome_recorded = True

    # --- Step 4b: outcome catch-up (bounded backward recovery) ---
    # Recovers closed forecast windows that were never evaluated because some
    # prior day's run did not execute at all (business-day guard skip,
    # scheduler delay, etc.) — see docs/specs/fx_daily_automation_v1.md §
    # Outcome catch-up. Only windows strictly older than the one handled in
    # Step 4 above (distance 0) are considered, bounded to
    # config.outcome_catchup_days protocol business days back. The singular
    # outcome_id / outcome_recorded / evaluation_count / *_csv_path fields
    # above are untouched by this step and keep describing Step 4's window
    # only — catch-up results are reported exclusively via catchup_windows.
    #
    # One window's failure (or a missing/incomplete forecast batch) is
    # defensively skipped and logged, never raised — same posture as
    # _prior_batch_ready above — so it cannot abort another window's recovery
    # or today's forecast.
    catchup_results: list[CatchupWindowResult] = []
    if config.run_outcome_evaluation and config.outcome_catchup_days > 0:
        from ugh_quantamental.persistence.repositories import (
            FxForecastRepository as _CuFxFR,
            FxOutcomeEvaluationRepository as _CuFxOER,
        )

        for window in catchup_window_candidates(
            snapshot, max_business_days=config.outcome_catchup_days
        ):
            try:
                cu_batch_id = make_forecast_batch_id(
                    config.pair, window.window_start_jst, config.protocol_version
                )
                cu_batch = _CuFxFR.load_fx_forecast_batch(session, cu_batch_id)
                if cu_batch is None or len(cu_batch.forecasts) != EXPECTED_DAILY_BATCH_SIZE:
                    logger.info(
                        "Outcome catch-up: skipping window %s -> %s "
                        "(forecast batch %s missing or incomplete).",
                        window.window_start_jst.isoformat(),
                        window.window_end_jst.isoformat(),
                        cu_batch_id,
                    )
                    continue

                cu_outcome_id = make_outcome_id(
                    config.pair,
                    window.window_start_jst,
                    window.window_end_jst,
                    config.schema_version,
                )
                cu_existing_outcome = _CuFxOER.load_fx_outcome_record(session, cu_outcome_id)
                cu_existing_evals = None
                if cu_existing_outcome is not None:
                    cu_existing_evals = _CuFxOER.load_fx_evaluation_batch(session, cu_outcome_id)

                cu_existing_complete = (
                    cu_existing_outcome is not None
                    and cu_existing_evals is not None
                    and len(cu_existing_evals) == EXPECTED_DAILY_BATCH_SIZE
                )
                # History is filed by the window's END date (the day the
                # window closed), never its start date. The start-date
                # directory is already owned by that window's own
                # originating batch — which uses it, on ITS OWN day, to file
                # the *previous* window's evaluation under the exact batch id
                # (make_forecast_batch_id keyed by window START) recomputed
                # here as cu_batch_id. Publishing catch-up recoveries there
                # would silently overwrite that already-archived
                # outcome.csv / evaluation.csv. See
                # docs/specs/fx_daily_automation_v1.md § Outcome catch-up.
                cu_date_str = window.window_end_jst.strftime("%Y%m%d")
                cu_history_complete = False
                if config.write_csv_exports:
                    cu_history_root = os.path.join(config.csv_output_dir, "history", cu_date_str)
                    # Two directories under that date can already hold this
                    # window's evaluation, and either one means "published":
                    #
                    #  - cu_batch_id: the catch-up location, keyed by the
                    #    window's own forecast batch (i.e. its START date).
                    #  - the batch keyed by the window's END date: the
                    #    directory owned by the run of the day the window
                    #    closed.  A window evaluated normally in Step 4 lands
                    #    there, never under cu_batch_id.
                    #
                    # Checking only the first made every normally-evaluated
                    # window look unpublished, so each run republished the
                    # preceding window into a second directory holding the same
                    # evaluations.  Readers then counted them twice, which is
                    # what corrupted the weekly, monthly and governance inputs
                    # in PR #128 (fixed there on the read side with a
                    # forecast_id dedupe; this stops the write).
                    cu_normal_batch_id = make_forecast_batch_id(
                        config.pair, window.window_end_jst, config.protocol_version
                    )
                    cu_forecast_ids = frozenset(f.forecast_id for f in cu_batch.forecasts)
                    # Where this window's own forecast rows were archived on
                    # the day they were generated.
                    cu_origin_dir = os.path.join(
                        config.csv_output_dir,
                        "history",
                        window.window_start_jst.strftime("%Y%m%d"),
                        cu_batch_id,
                    )
                    cu_history_complete = any(
                        _has_published_evaluation(
                            os.path.join(cu_history_root, batch_dir),
                            cu_outcome_id,
                            cu_forecast_ids,
                            (cu_origin_dir,),
                        )
                        for batch_dir in (cu_batch_id, cu_normal_batch_id)
                    )

                if cu_existing_complete and (not config.write_csv_exports or cu_history_complete):
                    # Fully recovered and already published — idempotent no-op.
                    continue

                if cu_existing_complete:
                    # Database recovery succeeded on an earlier run but history
                    # publication did not. Reuse persisted records and retry only
                    # the missing file publication; never duplicate evaluations.
                    assert cu_existing_outcome is not None
                    assert cu_existing_evals is not None
                    cu_outcome = cu_existing_outcome
                    cu_evaluations = cu_existing_evals
                else:
                    cu_request = build_outcome_request_for_window(
                        window,
                        pair=config.pair,
                        market_data_provenance=snapshot.market_data_provenance,
                        schema_version=config.schema_version,
                        protocol_version=config.protocol_version,
                    )
                    # Repository workflows flush internally. A failed flush puts
                    # SQLAlchemy's current transaction into a failed state, so each
                    # catch-up candidate gets its own savepoint. Rolling back that
                    # savepoint leaves today's forecast and the outer transaction
                    # usable for later candidates and Step 5 exports.
                    with session.begin_nested():
                        cu_result = run_daily_outcome_evaluation_workflow(session, cu_request)
                    cu_outcome = cu_result.outcome
                    cu_evaluations = cu_result.evaluations

                cu_outcome_csv_path: str | None = None
                cu_evaluation_csv_path: str | None = None
                if config.write_csv_exports:
                    from ugh_quantamental.fx_protocol.csv_exports import (
                        export_daily_evaluation_csv,
                        export_daily_forecast_csv,
                        export_daily_outcome_csv,
                        publish_csv_to_history_only,
                    )

                    cu_outcome_csv_path = export_daily_outcome_csv(
                        cu_outcome,
                        window.window_end_jst,
                        config.pair.value,
                        config.csv_output_dir,
                    )
                    cu_evaluation_csv_path = export_daily_evaluation_csv(
                        cu_evaluations,
                        window.window_end_jst,
                        config.pair.value,
                        config.csv_output_dir,
                    )
                    # Re-export the batch's own forecast rows from the
                    # persisted DB records too, so the end-date directory is
                    # self-contained (forecast + outcome + evaluation) — see
                    # publish_csv_to_history_only's forecast_path docstring.
                    # This batch's forecast.csv may already exist under its
                    # own start-date directory (written the day the forecast
                    # was generated); collect_evaluated_forecast_rows dedupes
                    # by forecast_id, so the same rows appearing in both
                    # directories is safe.
                    cu_forecast_csv_path = export_daily_forecast_csv(
                        cu_batch.forecasts,
                        window.window_end_jst,
                        config.pair.value,
                        config.csv_output_dir,
                    )
                    # History-only: never touches latest/, which must keep
                    # pointing at the current day's batch.
                    publish_csv_to_history_only(
                        config.csv_output_dir,
                        cu_date_str,
                        cu_batch_id,
                        cu_outcome_csv_path,
                        cu_evaluation_csv_path,
                        forecast_path=cu_forecast_csv_path,
                    )

                catchup_results.append(
                    CatchupWindowResult(
                        window_start_jst=window.window_start_jst,
                        window_end_jst=window.window_end_jst,
                        forecast_batch_id=cu_batch_id,
                        outcome_id=cu_outcome.outcome_id,
                        evaluation_count=len(cu_evaluations),
                        outcome_csv_path=cu_outcome_csv_path,
                        evaluation_csv_path=cu_evaluation_csv_path,
                    )
                )
            except Exception:
                logger.warning(
                    "Outcome catch-up: window %s -> %s failed; skipping "
                    "(other catch-up windows and today's forecast are unaffected).",
                    window.window_start_jst.isoformat(),
                    window.window_end_jst.isoformat(),
                    exc_info=True,
                )
                continue

    # --- Step 4c: execution-layer evaluation scan (non-fatal) ---
    # Archive-wide and independent of Steps 4 / 4b: every complete
    # history/*/*/execution.csv without a complete sibling
    # execution_evaluation.csv is evaluated as soon as its window's outcome is
    # in the DB.  The immediately-preceding window, catch-up windows and any
    # window whose earlier evaluation write failed are all covered by this one
    # scan, with no lookback bound; a pending window is skipped silently.
    # Evaluations land in the evaluated window's own batch directory (Steps
    # 5b / 6b inside the helper).  Failures are non-fatal, per window and as a
    # whole.
    execution_evaluation_windows: tuple[ExecutionEvaluationWindowResult, ...] = ()
    if config.write_csv_exports and config.run_execution_layer:
        try:
            execution_evaluation_windows = _evaluate_execution_archive(session, config, now_utc)
        except Exception as exc:
            logger.warning(
                "Execution layer evaluation step failed (non-fatal): %s", exc, exc_info=True
            )
            execution_evaluation_windows = ()
    execution_evaluation_csv_path = (
        execution_evaluation_windows[-1].evaluation_csv_path
        if execution_evaluation_windows
        else None
    )
    execution_evaluations_recorded = sum(w.evaluation_count for w in execution_evaluation_windows)

    # --- Step 5: CSV exports ---
    forecast_csv_path: str | None = None
    outcome_csv_path: str | None = None
    evaluation_csv_path: str | None = None

    if config.write_csv_exports and forecast_batch_id is not None:
        from ugh_quantamental.fx_protocol.csv_exports import (
            export_daily_evaluation_csv,
            export_daily_forecast_csv,
            export_daily_outcome_csv,
        )
        from ugh_quantamental.persistence.repositories import (
            FxForecastRepository,
            FxOutcomeEvaluationRepository,
        )

        batch = FxForecastRepository.load_fx_forecast_batch(session, forecast_batch_id)
        if batch is not None and batch.forecasts:
            forecast_csv_path = export_daily_forecast_csv(
                batch.forecasts,
                as_of_jst,
                config.pair.value,
                config.csv_output_dir,
            )

        if outcome_id is not None:
            outcome_rec = FxOutcomeEvaluationRepository.load_fx_outcome_record(session, outcome_id)
            outcome_csv_path = export_daily_outcome_csv(
                outcome_rec,
                as_of_jst,
                config.pair.value,
                config.csv_output_dir,
            )
            eval_batch = FxOutcomeEvaluationRepository.load_fx_evaluation_batch(session, outcome_id)
            evaluation_csv_path = export_daily_evaluation_csv(
                eval_batch,
                as_of_jst,
                config.pair.value,
                config.csv_output_dir,
            )

    # --- Step 6: publish to latest/ + history/ layout and write manifest ---
    manifest_path: str | None = None
    manifest_data: dict[str, object] | None = None

    if config.write_csv_exports and forecast_csv_path is not None:
        from ugh_quantamental.fx_protocol.csv_exports import (
            publish_csv_to_layout,
            write_latest_manifest,
        )

        date_str = as_of_jst.strftime("%Y%m%d")
        layout = publish_csv_to_layout(
            config.csv_output_dir,
            date_str,
            forecast_batch_id,  # type: ignore[arg-type]  # not None when forecast_csv_path set
            forecast_csv_path,
            outcome_csv_path,
            evaluation_csv_path,
        )
        manifest_data = {
            "as_of_jst": as_of_jst.isoformat(),
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "forecast_batch_id": forecast_batch_id,
            "outcome_id": outcome_id,
            "evaluation_count": evaluation_count,
            "forecast_csv_path": layout["latest_forecast"],
            "outcome_csv_path": layout["latest_outcome"],
            "evaluation_csv_path": layout["latest_evaluation"],
            "protocol_version": config.protocol_version,
            "theory_version": config.theory_version,
            "engine_version": config.engine_version,
            "schema_version": config.schema_version,
        }
        manifest_path = write_latest_manifest(config.csv_output_dir, manifest_data)

    # --- Step 7: observability artifacts ---
    input_snapshot_path: str | None = None
    run_summary_path: str | None = None
    daily_report_path: str | None = None
    scoreboard_path: str | None = None
    provider_health_path: str | None = None

    if config.write_csv_exports and forecast_batch_id is not None:
        from ugh_quantamental.fx_protocol.observability import (
            PROVIDER_HEALTH_FIELDNAMES,
            SCOREBOARD_FIELDNAMES,
            append_csv_row,
            build_daily_report_md,
            build_input_snapshot,
            build_provider_health_row,
            build_run_summary,
            build_scoreboard_rows,
            collect_all_evaluations_from_history,
            publish_observability_to_layout,
            write_csv_artifact,
            write_json_artifact,
            write_md_artifact,
        )
        from ugh_quantamental.persistence.repositories import (
            FxForecastRepository as _FxFR2,
            FxOutcomeEvaluationRepository as _FxOER2,
        )

        obs_now = datetime.now(timezone.utc)
        date_str_obs = as_of_jst.strftime("%Y%m%d")
        obs_base = os.path.join(os.path.abspath(config.csv_output_dir), "observability")

        # Determine lag and fallback
        newest_end = snapshot.completed_windows[-1].window_end_jst
        _snapshot_lag = 0
        _used_fallback = False
        if newest_end != requested_as_of_jst:
            _snapshot_lag = 1
            _used_fallback = True

        _run_status = "ok"
        if not forecast_created and forecast_batch_id is not None:
            _run_status = "idempotent_skip"

        # 7a. input_snapshot.json
        # Preserve the exact market snapshot used when the forecast batch was created.
        # Market data is fetched before the idempotency check, so rebuilding this
        # artifact on a retry would replace the forecast-time spot with the retry spot.
        snap_path = os.path.join(obs_base, f"{date_str_obs}_input_snapshot.json")
        history_snap_path = os.path.join(
            os.path.abspath(config.csv_output_dir),
            "history",
            date_str_obs,
            forecast_batch_id,
            "input_snapshot.json",
        )
        if not forecast_created:
            if os.path.isfile(history_snap_path):
                os.makedirs(obs_base, exist_ok=True)
                shutil.copy2(history_snap_path, snap_path)
                input_snapshot_path = os.path.abspath(snap_path)
            else:
                # A retry cannot reconstruct the forecast-time market snapshot.
                # This occurs when the original supported run used
                # write_csv_exports=False, so no immutable history artifact exists.
                # Mark it unavailable rather than fabricating provenance from the
                # retry-time fetch.
                input_snapshot_path = None
                _run_status = "idempotent_skip_snapshot_unavailable"
        else:
            snap_data = build_input_snapshot(snapshot, obs_now)
            input_snapshot_path = write_json_artifact(snap_path, snap_data)

        # 7b. run_summary.json
        summary_data = build_run_summary(
            as_of_jst=as_of_jst,
            provider_name=snapshot.market_data_provenance.vendor,
            forecast_batch_id=forecast_batch_id,
            outcome_id=outcome_id,
            forecast_created=forecast_created,
            outcome_recorded=outcome_recorded,
            evaluation_count=evaluation_count,
            forecast_csv_path=forecast_csv_path,
            outcome_csv_path=outcome_csv_path,
            evaluation_csv_path=evaluation_csv_path,
            manifest_path=manifest_path,
            snapshot_lag_business_days=_snapshot_lag,
            used_fallback_adjustment=_used_fallback,
            run_status=_run_status,
            theory_version=config.theory_version,
            engine_version=config.engine_version,
            schema_version=config.schema_version,
            protocol_version=config.protocol_version,
            generated_at_utc=obs_now,
        )
        summary_file = os.path.join(obs_base, f"{date_str_obs}_run_summary.json")
        run_summary_path = write_json_artifact(summary_file, summary_data)

        # 7c. daily_report.md
        _forecasts: tuple = ()
        _outcome = None
        _evals: tuple = ()

        batch2 = _FxFR2.load_fx_forecast_batch(session, forecast_batch_id)
        if batch2 is not None:
            _forecasts = batch2.forecasts

        if outcome_id is not None:
            _outcome = _FxOER2.load_fx_outcome_record(session, outcome_id)
            eval_batch2 = _FxOER2.load_fx_evaluation_batch(session, outcome_id)
            if eval_batch2:
                _evals = eval_batch2

        report_md = build_daily_report_md(
            as_of_jst=as_of_jst,
            forecast_batch_id=forecast_batch_id,
            forecasts=_forecasts,
            outcome=_outcome,
            evaluations=_evals,
            manifest_data=manifest_data,
            generated_at_utc=obs_now,
        )
        report_file = os.path.join(obs_base, f"{date_str_obs}_daily_report.md")
        daily_report_path = write_md_artifact(report_file, report_md)

        # 7d. scoreboard.csv (from all history evaluations)
        all_evals = collect_all_evaluations_from_history(config.csv_output_dir)
        if all_evals:
            sb_rows = build_scoreboard_rows(all_evals, obs_now)
            sb_file = os.path.join(obs_base, f"{date_str_obs}_scoreboard.csv")
            scoreboard_path = write_csv_artifact(sb_file, sb_rows, SCOREBOARD_FIELDNAMES)

        # 7e. provider_health.csv (append)
        health_row = build_provider_health_row(
            as_of_jst=as_of_jst,
            generated_at_utc=obs_now,
            provider_name=snapshot.market_data_provenance.vendor,
            newest_completed_window_end_jst=newest_end,
            snapshot_lag_business_days=_snapshot_lag,
            used_fallback_adjustment=_used_fallback,
            run_status=_run_status,
            notes="",
        )
        health_file = os.path.join(os.path.abspath(config.csv_output_dir), "provider_health.csv")
        provider_health_path = append_csv_row(health_file, health_row, PROVIDER_HEALTH_FIELDNAMES)

        # Publish observability artifacts to latest/ + history/
        publish_observability_to_layout(
            config.csv_output_dir,
            date_str_obs,
            forecast_batch_id,
            input_snapshot_path=input_snapshot_path,
            run_summary_path=run_summary_path,
            daily_report_path=daily_report_path,
            scoreboard_path=scoreboard_path,
            provider_health_path=provider_health_path,
        )

    # --- Step 8: annotation + analytics (non-fatal) ---
    annotation_analytics: dict[str, str | None] = {}
    if config.write_csv_exports:
        try:
            from ugh_quantamental.fx_protocol.analytics_annotations import (
                run_annotation_analytics,
            )

            annotation_analytics = run_annotation_analytics(
                config.csv_output_dir,
                as_of_jst,
                generated_at_utc=datetime.now(timezone.utc),
            )
        except Exception:
            logger.warning(
                "Annotation/analytics layer failed (non-fatal); existing artifacts are unaffected.",
                exc_info=True,
            )

    return FxDailyAutomationResult(
        as_of_jst=as_of_jst,
        forecast_batch_id=forecast_batch_id,
        outcome_id=outcome_id,
        forecast_created=forecast_created,
        outcome_recorded=outcome_recorded,
        evaluation_count=evaluation_count,
        data_commit_created=False,  # set by the script after git operations
        forecast_csv_path=forecast_csv_path,
        outcome_csv_path=outcome_csv_path,
        evaluation_csv_path=evaluation_csv_path,
        manifest_path=manifest_path,
        input_snapshot_path=input_snapshot_path,
        run_summary_path=run_summary_path,
        daily_report_path=daily_report_path,
        scoreboard_path=scoreboard_path,
        provider_health_path=provider_health_path,
        annotation_analytics=annotation_analytics if annotation_analytics else None,
        catchup_windows=tuple(catchup_results),
        execution_csv_path=execution_csv_path,
        execution_evaluation_csv_path=execution_evaluation_csv_path,
        execution_decisions_recorded=execution_decisions_recorded,
        execution_evaluations_recorded=execution_evaluations_recorded,
        execution_evaluation_windows=execution_evaluation_windows,
    )
