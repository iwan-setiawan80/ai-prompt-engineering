import unittest

from src.evaluation.validation import DIMENSIONS, validate_annotation


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.record = {
            "sample_id": "EV001", "response_id": "A", "reviewer": "reviewer_01",
            "review_date": "2026-12-19",
            "scores": {dimension: 4 for dimension in DIMENSIONS},
            "rationale": "Scores are supported by observable response evidence.",
        }

    def test_valid_annotation(self):
        validate_annotation(self.record)

    def test_rejects_missing_dimension(self):
        del self.record["scores"]["clarity"]
        with self.assertRaises(ValueError):
            validate_annotation(self.record)

    def test_rejects_out_of_range_score(self):
        self.record["scores"]["clarity"] = 6
        with self.assertRaises(ValueError):
            validate_annotation(self.record)

    def test_rejects_boolean_score(self):
        self.record["scores"]["clarity"] = True
        with self.assertRaises(ValueError):
            validate_annotation(self.record)


if __name__ == "__main__":
    unittest.main()
