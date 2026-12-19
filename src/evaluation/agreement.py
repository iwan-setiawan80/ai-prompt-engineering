"""Inter-rater agreement statistics for overlapping ordinal annotations."""
from collections import defaultdict
from itertools import combinations
from typing import Any

from .validation import DIMENSIONS, validate_annotation


def cohens_kappa(left: list[int], right: list[int]) -> float | None:
    """Compute unweighted Cohen's kappa; return None when undefined."""
    if len(left) != len(right):
        raise ValueError("reviewer score lists must have equal lengths")
    if not left:
        return None
    if any(isinstance(x, bool) or not isinstance(x, int) or not 1 <= x <= 5 for x in left + right):
        raise ValueError("scores must be integers from 1 to 5")
    n = len(left)
    observed = sum(a == b for a, b in zip(left, right)) / n
    categories = range(1, 6)
    expected = sum(
        (left.count(category) / n) * (right.count(category) / n)
        for category in categories
    )
    if expected == 1:
        return None
    return round((observed - expected) / (1 - expected), 4)


def analyze_agreement(annotations: list[dict[str, Any]]) -> dict[str, Any]:
    """Calculate pairwise Cohen kappa for reviewer pairs on shared items."""
    items: dict[tuple[str, str], dict[str, dict[str, Any]]] = defaultdict(dict)
    for annotation in annotations:
        validate_annotation(annotation)
        key = (annotation["sample_id"], annotation["response_id"])
        reviewer = annotation["reviewer"]
        if reviewer in items[key]:
            raise ValueError(f"duplicate annotation for item {key} and reviewer {reviewer}")
        items[key][reviewer] = annotation

    reviewers = sorted({a["reviewer"] for a in annotations})
    results = []
    for reviewer_a, reviewer_b in combinations(reviewers, 2):
        overlap = [
            (by_reviewer[reviewer_a], by_reviewer[reviewer_b])
            for by_reviewer in items.values()
            if reviewer_a in by_reviewer and reviewer_b in by_reviewer
        ]
        dimensions = {}
        for dimension in DIMENSIONS:
            a_scores = [a["scores"][dimension] for a, _ in overlap]
            b_scores = [b["scores"][dimension] for _, b in overlap]
            dimensions[dimension] = cohens_kappa(a_scores, b_scores)
        results.append({
            "reviewer_a": reviewer_a,
            "reviewer_b": reviewer_b,
            "overlap_count": len(overlap),
            "cohens_kappa_by_dimension": dimensions,
        })
    return {
        "reviewer_count": len(reviewers),
        "reviewer_pair_count": len(results),
        "pairs": results,
        "method": "Unweighted Cohen's kappa on overlapping sample_id/response_id items.",
        "caveat": "Kappa is undefined when expected agreement is 1 or there are no overlapping items; None is reported.",
    }
