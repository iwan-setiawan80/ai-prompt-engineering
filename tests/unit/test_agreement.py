import unittest

from src.evaluation.agreement import analyze_agreement, cohens_kappa
from src.evaluation.validation import DIMENSIONS


def record(reviewer, score, sample="s1"):
    return {"sample_id": sample, "response_id": "A", "reviewer": reviewer,
            "review_date": "2026-12-19", "scores": {d: score for d in DIMENSIONS},
            "rationale": "Evidence-based test rationale."}


class AgreementTests(unittest.TestCase):
    def test_perfect_agreement(self):
        self.assertEqual(cohens_kappa([1, 2, 3, 4], [1, 2, 3, 4]), 1.0)

    def test_empty_overlap_is_undefined(self):
        self.assertIsNone(cohens_kappa([], []))

    def test_agreement_requires_overlapping_items(self):
        result = analyze_agreement([record("r1"), record("r2")])
        self.assertEqual(result["pairs"][0]["overlap_count"], 1)
        self.assertEqual(result["pairs"][0]["cohens_kappa_by_dimension"]["clarity"], None)

    def test_duplicate_reviewer_item_is_rejected(self):
        with self.assertRaises(ValueError):
            analyze_agreement([record("r1"), record("r1")])


if __name__ == "__main__":
    unittest.main()
