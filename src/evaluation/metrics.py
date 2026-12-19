"""Descriptive statistics for human evaluation scores."""
from statistics import mean, median
from typing import Any

from .validation import DIMENSIONS, validate_annotation


def aggregate_scores(annotations: list[dict[str, Any]]) -> dict[str, Any]:
    """Summarize validated reviewer scores without implying automated judgment."""
    if not annotations:
        return {
            "annotation_count": 0,
            "overall_mean": None,
            "overall_median": None,
            "dimension_means": {},
            "dimension_medians": {},
        }

    for index, annotation in enumerate(annotations, start=1):
        validate_annotation(annotation, index)

    all_scores = [annotation["scores"][dimension] for annotation in annotations for dimension in DIMENSIONS]
    dimension_means = {
        dimension: round(mean([item["scores"][dimension] for item in annotations]), 3)
        for dimension in DIMENSIONS
    }
    dimension_medians = {
        dimension: median([item["scores"][dimension] for item in annotations])
        for dimension in DIMENSIONS
    }
    return {
        "annotation_count": len(annotations),
        "overall_mean": round(mean(all_scores), 3),
        "overall_median": median(all_scores),
        "dimension_means": dimension_means,
        "dimension_medians": dimension_medians,
    }
