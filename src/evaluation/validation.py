"""Input validation for reviewer-provided evaluation annotations."""
from datetime import date
from typing import Any

DIMENSIONS = (
    "factual_accuracy", "completeness", "relevance", "clarity", "instruction_following",
)
ERROR_TAXONOMY = (
    "factual_error", "unsupported_claim", "omission", "irrelevant_content",
    "unclear_expression", "instruction_violation", "reasoning_error",
    "formatting_error", "safety_issue", "other",
)
REQUIRED_FIELDS = {"sample_id", "response_id", "reviewer", "review_date", "scores", "rationale"}


def validate_annotation(record: dict[str, Any], line_number: int = 1) -> None:
    """Raise ValueError when an annotation violates the documented schema."""
    if not isinstance(record, dict):
        raise ValueError(f"annotation line {line_number}: record must be an object")
    missing = REQUIRED_FIELDS - record.keys()
    if missing:
        raise ValueError(f"annotation line {line_number}: missing fields: {', '.join(sorted(missing))}")
    for field in REQUIRED_FIELDS - {"scores"}:
        if not isinstance(record[field], str) or not record[field].strip():
            raise ValueError(f"annotation line {line_number}: {field} must be a non-empty string")
    try:
        date.fromisoformat(record["review_date"])
    except ValueError as exc:
        raise ValueError(f"annotation line {line_number}: review_date must use YYYY-MM-DD") from exc

    scores = record["scores"]
    if not isinstance(scores, dict):
        raise ValueError(f"annotation line {line_number}: scores must be an object")
    missing_dimensions = set(DIMENSIONS) - scores.keys()
    extra_dimensions = scores.keys() - set(DIMENSIONS)
    if missing_dimensions:
        raise ValueError(f"annotation line {line_number}: missing dimensions: {', '.join(sorted(missing_dimensions))}")
    if extra_dimensions:
        raise ValueError(f"annotation line {line_number}: unknown dimensions: {', '.join(sorted(extra_dimensions))}")
    for dimension, score in scores.items():
        if isinstance(score, bool) or not isinstance(score, int) or not 1 <= score <= 5:
            raise ValueError(f"annotation line {line_number}: {dimension} must be an integer from 1 to 5")

    if "error_tags" in record:
        tags = record["error_tags"]
        if not isinstance(tags, list) or any(not isinstance(tag, str) or tag not in ERROR_TAXONOMY for tag in tags):
            raise ValueError(f"annotation line {line_number}: error_tags must be a list of supported taxonomy values")
        if len(tags) != len(set(tags)):
            raise ValueError(f"annotation line {line_number}: error_tags must not contain duplicates")
