"""Human-judgment pairwise comparison utilities."""
from collections import defaultdict
from typing import Any

from .validation import DIMENSIONS, validate_annotation


def compare_responses(left: dict[str, Any], right: dict[str, Any]) -> dict[str, Any]:
    """Compare two independently scored responses for the same sample and reviewer."""
    validate_annotation(left)
    validate_annotation(right)
    if left["sample_id"] != right["sample_id"]:
        raise ValueError("pairwise responses must belong to the same sample_id")
    if left["reviewer"] != right["reviewer"]:
        raise ValueError("pairwise responses must have the same reviewer")
    if left["response_id"] == right["response_id"]:
        raise ValueError("pairwise responses must have different response_id values")

    deltas = {d: right["scores"][d] - left["scores"][d] for d in DIMENSIONS}
    mean_delta = round(sum(deltas.values()) / len(DIMENSIONS), 3)
    winner = "B" if mean_delta > 0 else "A" if mean_delta < 0 else "tie"
    return {
        "sample_id": left["sample_id"],
        "reviewer": left["reviewer"],
        "response_a": left["response_id"],
        "response_b": right["response_id"],
        "dimension_deltas_b_minus_a": deltas,
        "mean_delta_b_minus_a": mean_delta,
        "outcome": winner,
    }


def analyze_pairwise(annotations: list[dict[str, Any]]) -> dict[str, Any]:
    """Compare two response records per sample/reviewer group when available."""
    groups: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for annotation in annotations:
        validate_annotation(annotation)
        groups[(annotation["sample_id"], annotation["reviewer"])].append(annotation)

    comparisons = []
    skipped_groups = 0
    for key in sorted(groups):
        records = sorted(groups[key], key=lambda item: item["response_id"])
        if len(records) != 2:
            skipped_groups += 1
            continue
        comparisons.append(compare_responses(records[0], records[1]))

    counts = {"A": 0, "B": 0, "tie": 0}
    for item in comparisons:
        counts[item["outcome"]] += 1
    return {
        "comparison_count": len(comparisons),
        "skipped_group_count": skipped_groups,
        "outcome_counts": counts,
        "comparisons": comparisons,
        "interpretation": "Comparisons summarize paired human scores; they are not a model-quality claim.",
    }
