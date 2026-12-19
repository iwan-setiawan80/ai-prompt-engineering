import unittest

from src.evaluation.error_taxonomy import analyze_errors
from src.evaluation.validation import DIMENSIONS


def record(reviewer, score, tags=None):
    return {"sample_id": "s1", "response_id": "A", "reviewer": reviewer,
            "review_date": "2026-12-19", "scores": {d: score for d in DIMENSIONS},
            "rationale": "Evidence-based test rationale.", "error_tags": tags or []}


class ErrorTaxonomyTests(unittest.TestCase):
    def test_counts_reviewer_tags(self):
        result = analyze_errors([record("r1", 2, ["factual_error", "omission"])])
        self.assertEqual(result["error_tag_counts"]["factual_error"], 1)
        self.assertEqual(result["tagged_annotation_count"], 1)

    def test_flags_material_score_spread(self):
        result = analyze_errors([record("r1", 2), record("r2", 5)])
        self.assertEqual(len(result["material_disagreements"]), 1)


if __name__ == "__main__":
    unittest.main()
