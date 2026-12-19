import unittest

from src.evaluation.metrics import aggregate_scores
from src.evaluation.validation import DIMENSIONS


def annotation(score):
    return {
        "sample_id": "EV001", "response_id": "A", "reviewer": "reviewer_01",
        "review_date": "2026-12-19",
        "scores": {dimension: score for dimension in DIMENSIONS},
        "rationale": "Test fixture rationale.",
    }


class MetricsTests(unittest.TestCase):
    def test_empty_input_returns_no_scores(self):
        result = aggregate_scores([])
        self.assertEqual(result["annotation_count"], 0)
        self.assertIsNone(result["overall_mean"])

    def test_aggregates_multiple_annotations(self):
        result = aggregate_scores([annotation(3), annotation(5)])
        self.assertEqual(result["annotation_count"], 2)
        self.assertEqual(result["overall_mean"], 4)
        self.assertEqual(result["dimension_means"]["clarity"], 4)
        self.assertEqual(result["dimension_medians"]["clarity"], 4)


if __name__ == "__main__":
    unittest.main()
