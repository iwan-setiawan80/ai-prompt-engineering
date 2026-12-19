import unittest

from src.evaluation.pairwise import analyze_pairwise, compare_responses
from src.evaluation.validation import DIMENSIONS


def record(response, score, reviewer="r1", sample="s1"):
    return {"sample_id": sample, "response_id": response, "reviewer": reviewer,
            "review_date": "2026-12-19", "scores": {d: score for d in DIMENSIONS},
            "rationale": "Evidence-based test rationale."}


class PairwiseTests(unittest.TestCase):
    def test_response_b_wins(self):
        result = compare_responses(record("A", 3), record("B", 5))
        self.assertEqual(result["outcome"], "B")
        self.assertEqual(result["mean_delta_b_minus_a"], 2)

    def test_tie_is_reported(self):
        self.assertEqual(compare_responses(record("A", 4), record("B", 4))["outcome"], "tie")

    def test_different_samples_are_rejected(self):
        with self.assertRaises(ValueError):
            compare_responses(record("A", 3), record("B", 4, sample="s2"))

    def test_group_analysis_skips_unpaired_records(self):
        result = analyze_pairwise([record("A", 3), record("B", 4), record("A", 5, sample="s2")])
        self.assertEqual(result["comparison_count"], 1)
        self.assertEqual(result["skipped_group_count"], 1)


if __name__ == "__main__":
    unittest.main()
