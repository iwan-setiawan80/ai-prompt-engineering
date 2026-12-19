import unittest

from src.evaluation.reporting import render_csv, render_html
from src.evaluation.validation import DIMENSIONS


class ReportingTests(unittest.TestCase):
    def test_csv_contains_headers_and_annotation_scores(self):
        record = {"sample_id": "s1", "response_id": "A", "reviewer": "r1",
                  "review_date": "2026-12-19", "scores": {d: 4 for d in DIMENSIONS},
                  "rationale": "clear", "error_tags": ["omission"]}
        output = render_csv([record])
        self.assertIn("sample_id,response_id,reviewer", output)
        self.assertIn("omission", output)
        self.assertIn(",4,4,4,4,4,", output)

    def test_html_escapes_report_content(self):
        output = render_html({"message": "<script>alert(1)</script>"})
        self.assertNotIn("<script>alert(1)</script>", output)
        self.assertIn("&lt;script&gt;", output)


if __name__ == "__main__":
    unittest.main()
