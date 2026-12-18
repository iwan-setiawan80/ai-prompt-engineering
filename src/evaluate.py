"""Validate human annotations and summarize AI response evaluation scores.

This tool does not judge model responses automatically. It validates reviewer-
provided scores and calculates descriptive aggregates using Python's standard
library only.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean
from typing import Any

DIMENSIONS = (
    "factual_accuracy",
    "completeness",
    "relevance",
    "clarity",
    "instruction_following",
)


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, raw_line in enumerate(handle, start=1):
            line = raw_line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(
                    f"{path}:{line_number}: invalid JSON: {exc.msg}"
                ) from exc
            if not isinstance(record, dict):
                raise ValueError(f"{path}:{line_number}: each JSONL record must be an object")
            records.append(record)
    return records


def validate_annotation(record: dict[str, Any], line_number: int) -> None:
    required = {"sample_id", "response_id", "reviewer", "review_date", "scores", "rationale"}
    missing = required - record.keys()
    if missing:
        raise ValueError(
            f"annotation line {line_number}: missing fields: {', '.join(sorted(missing))}"
        )

    if not isinstance(record["scores"], dict):
        raise ValueError(f"annotation line {line_number}: scores must be an object")

    missing_dimensions = set(DIMENSIONS) - record["scores"].keys()
    extra_dimensions = record["scores"].keys() - set(DIMENSIONS)
    if missing_dimensions:
        raise ValueError(
            f"annotation line {line_number}: missing score dimensions: "
            f"{', '.join(sorted(missing_dimensions))}"
        )
    if extra_dimensions:
        raise ValueError(
            f"annotation line {line_number}: unknown score dimensions: "
            f"{', '.join(sorted(extra_dimensions))}"
        )

    for dimension, score in record["scores"].items():
        if isinstance(score, bool) or not isinstance(score, int) or not 1 <= score <= 5:
            raise ValueError(
                f"annotation line {line_number}: {dimension} must be an integer from 1 to 5"
            )

    for field in ("sample_id", "response_id", "reviewer", "review_date", "rationale"):
        if not isinstance(record[field], str) or not record[field].strip():
            raise ValueError(f"annotation line {line_number}: {field} must be a non-empty string")


def build_report(annotations: list[dict[str, Any]]) -> dict[str, Any]:
    if not annotations:
        return {
            "annotation_count": 0,
            "overall_mean": None,
            "dimension_means": {},
            "message": "No annotations supplied; no performance scores were calculated.",
        }

    totals: dict[str, list[int]] = defaultdict(list)
    all_scores: list[int] = []
    for line_number, record in enumerate(annotations, start=1):
        validate_annotation(record, line_number)
        for dimension in DIMENSIONS:
            score = record["scores"][dimension]
            totals[dimension].append(score)
            all_scores.append(score)

    return {
        "annotation_count": len(annotations),
        "overall_mean": round(mean(all_scores), 2),
        "dimension_means": {
            dimension: round(mean(totals[dimension]), 2)
            for dimension in DIMENSIONS
        },
        "message": "Descriptive summary of reviewer-provided scores; not an automated quality judgment.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate reviewer annotations and summarize evaluation scores."
    )
    parser.add_argument(
        "--annotations",
        type=Path,
        required=True,
        help="Path to reviewer annotation JSONL file.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("reports/evaluation_summary.json"),
        help="Path for the JSON summary output.",
    )
    args = parser.parse_args()

    try:
        annotations = load_jsonl(args.annotations)
        report = build_report(annotations)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
