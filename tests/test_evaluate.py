import unittest

from src.evaluate import DIMENSIONS, build_report, validate_annotation


def make_annotation():
    return {
        "sample_id": "EV001",
        "response_id": "A",
        "reviewer": "reviewer_01",
        "review_date": "2026-12-18",
        "scores": {dimension: 4 for dimension in DIMENSIONS},
        "rationale": "The response satisfies the criteria with a minor issue.",
    }


class EvaluationTests(unittest.TestCase):
    def test_valid_annotation_is_accepted(self):
        validate_annotation(make_annotation(), 1)

    def test_score_outside_range_is_rejected(self):
        record = make_annotation()
        record["scores"]["clarity"] = 6
        with self.assertRaises(ValueError):
            validate_annotation(record, 1)

    def test_boolean_is_not_accepted_as_integer_score(self):
        record = make_annotation()
        record["scores"]["clarity"] = True
        with self.assertRaises(ValueError):
            validate_annotation(record, 1)

    def test_empty_report_has_no_performance_score(self):
        report = build_report([])
        self.assertEqual(report["annotation_count"], 0)
        self.assertIsNone(report["overall_mean"])

    def test_report_calculates_dimension_means(self):
        report = build_report([make_annotation()])
        self.assertEqual(report["annotation_count"], 1)
        self.assertEqual(report["overall_mean"], 4)
        self.assertEqual(report["dimension_means"]["clarity"], 4)


if __name__ == "__main__":
    unittest.main()
