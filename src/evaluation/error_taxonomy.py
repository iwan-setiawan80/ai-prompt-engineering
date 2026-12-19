"""Error-tag counts and reviewer disagreement summaries."""
from collections import Counter, defaultdict
from typing import Any

from .validation import DIMENSIONS, validate_annotation

ERROR_TAXONOMY = (
    "factual_error",
    "unsupported_claim",
    "omission",
    "irrelevant_content",
    "unclear_expression",
    "instruction_violation",
    "reasoning_error",
    "formatting_error",
    "safety_issue",
    "other",
)


def analyze_errors(annotations: list[dict[str, Any]]) -> dict[str, Any]:
    """Count reviewer-assigned error tags and identify score disagreements."""
    counts: Counter[str] = Counter()
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for annotation in annotations:
        validate_annotation(annotation)
        counts.update(annotation.get("error_tags", []))
        grouped[(annotation["sample_id"], annotation["response_id"])].append(annotation)

    disagreements = []
    for (sample_id, response_id), records in sorted(grouped.items()):
        if len(records) < 2:
            continue
        ranges = {
            dimension: max(r["scores"][dimension] for r in records)
            - min(r["scores"][dimension] for r in records)
            for dimension in DIMENSIONS
        }
        flagged = {dimension: spread for dimension, spread in ranges.items() if spread >= 2}
        if flagged:
            disagreements.append({
                "sample_id": sample_id,
                "response_id": response_id,
                "reviewer_count": len(records),
                "score_ranges": flagged,
            })

    return {
        "error_tag_counts": {tag: counts.get(tag, 0) for tag in ERROR_TAXONOMY},
        "tagged_annotation_count": sum(bool(a.get("error_tags")) for a in annotations),
        "disagreement_threshold": "score range >= 2 points on a dimension",
        "material_disagreements": disagreements,
        "interpretation": "Tags and disagreement flags are reviewer-derived signals requiring human review.",
    }
