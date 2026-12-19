"""Command-line interface for human-in-the-loop LLM response evaluation."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from src.evaluation.metrics import aggregate_scores
from src.evaluation.validation import DIMENSIONS, validate_annotation as _validate_annotation


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    """Load JSONL records and report malformed input with line context."""
    records: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, raw_line in enumerate(handle, start=1):
            line = raw_line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_number}: invalid JSON: {exc.msg}") from exc
            if not isinstance(record, dict):
                raise ValueError(f"{path}:{line_number}: each JSONL record must be an object")
            records.append(record)
    return records


def validate_annotation(record: dict[str, Any], line_number: int) -> None:
    """Backward-compatible validation entry point used by the original tests."""
    _validate_annotation(record, line_number)


def build_report(annotations: list[dict[str, Any]]) -> dict[str, Any]:
    """Build a descriptive report from human-provided annotations."""
    report = aggregate_scores(annotations)
    report["message"] = (
        "Descriptive summary of reviewer-provided scores; "
        "not an automated quality judgment."
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate reviewer annotations and summarize evaluation scores."
    )
    parser.add_argument("--annotations", type=Path, required=True,
                        help="Path to reviewer annotation JSONL file.")
    parser.add_argument("--output", type=Path, default=Path("reports/evaluation_summary.json"),
                        help="Path for the JSON summary output.")
    args = parser.parse_args()

    try:
        report = build_report(load_jsonl(args.annotations))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
