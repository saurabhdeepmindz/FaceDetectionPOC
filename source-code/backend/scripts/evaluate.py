"""
@file     scripts/evaluate.py
@module   Accuracy and speed dashboard
@description
  The evaluation command: reads a file of labelled scores of one tenant's data set and stores the run (FAR, FRR, APCER, BPCER and the two curves) as counts only.
  In plain words: `python scripts/evaluate.py --tenant <id> --scores scores.csv --dataset "ABC set" --model-version m1 --operator you` writes one run that the
  Accuracy and Speed Dashboard then shows. The file holds two columns, `kind` (genuine, impostor, attack, bona_fide) and `score` (0 to 1), made by the
  recognition pipeline's trial runner; no picture or template is read or kept. Results are written with the owner role (EVALUATION_DATABASE_URL), never through the console or the API.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-006
@subtask  ST-TEN10-006-IN-01
@contract C-TEN10-02
@owasp   A04 A08 A09 AC-SEC-TEN-17-11 AC-SEC-TEN-17-12 AC-SEC-TEN-17-13
"""
import argparse
import asyncio
import csv
import os
import sys
import uuid
from pathlib import Path
from typing import Any

BACKEND = str(Path(__file__).resolve().parents[1])  # runs as a plain script
if BACKEND not in sys.path:
    sys.path.insert(0, BACKEND)

from config.security_settings import SecuritySettings
from libs.audit import AuditAction, AuditChainService, SessionAuditWriter
from libs.common import ClockService
from libs.database import UnitOfWorkService, create_session_factory
from libs.telemetry import EvaluationRunService, EvaluationWriteDatabaseRepository, Trial

MAX_ROWS = 1_000_000


def read_trials(path: Path) -> list[Trial]:
    """Reads `kind,score` rows; any other column, a bad number or a very large file is refused."""
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None or sorted(reader.fieldnames) != ["kind", "score"]:
            raise ValueError("The file must have exactly two columns: kind and score.")
        trials = []
        for n, row in enumerate(reader, start=2):
            if n > MAX_ROWS:
                raise ValueError("The file has too many rows.")
            try:
                trials.append(Trial(str(row["kind"]).strip(), float(row["score"])))
            except (TypeError, ValueError):
                raise ValueError(f"Line {n}: the score is not a number.") from None
    return trials


async def evaluate(args: argparse.Namespace, settings: SecuritySettings, owner_url: str, platform_factory: Any = None) -> int:
    clock = ClockService()
    platform = platform_factory or create_session_factory(settings.platform_database_url.get_secret_value() if settings.platform_database_url else "")
    writer = SessionAuditWriter(platform, AuditChainService(settings), clock)

    async def audit(operator: str, tenant: uuid.UUID, event: str, details: dict[str, Any]) -> None:
        await writer.record(actor=operator, action=AuditAction.ADMIN_ACTION, target=str(tenant), result="success", tenant_id=tenant, details={"event": event, **details})

    service = EvaluationRunService(UnitOfWorkService(create_session_factory(owner_url)), EvaluationWriteDatabaseRepository, audit, clock)
    return await service.run(args.operator, uuid.UUID(args.tenant), args.dataset, args.model_version, read_trials(Path(args.scores)), args.threshold, args.liveness_threshold)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Store one evaluation run as counts only.")
    parser.add_argument("--tenant", required=True)
    parser.add_argument("--scores", required=True)
    parser.add_argument("--dataset", required=True)
    parser.add_argument("--model-version", required=True)
    parser.add_argument("--operator", required=True)
    parser.add_argument("--threshold", type=float, default=0.5)
    parser.add_argument("--liveness-threshold", type=float, default=0.5)
    args = parser.parse_args(argv[1:])
    owner_url = os.environ.get("EVALUATION_DATABASE_URL", "")
    if not owner_url:
        sys.stderr.write("EVALUATION_DATABASE_URL (the owner role) is not set.\n")
        return 2
    try:
        run_id = asyncio.run(evaluate(args, SecuritySettings.from_environment(), owner_url))
    except (ValueError, OSError) as problem:
        sys.stderr.write(f"Not stored: {problem}\n")
        return 1
    sys.stdout.write(f"Stored evaluation run {run_id}.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
