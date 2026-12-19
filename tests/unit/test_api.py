import unittest

from fastapi.testclient import TestClient

from src.api import app
from src.evaluation.validation import DIMENSIONS


class EvaluationApiTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)
        self.annotation = {
            "sample_id": "API001",
            "response_id": "A",
            "reviewer": "reviewer_01",
            "review_date": "2026-12-19",
            "scores": {dimension: 4 for dimension in DIMENSIONS},
            "rationale": "The response meets the evaluation criteria.",
        }

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_validate_endpoint_accepts_valid_annotation(self):
        response = self.client.post("/validate", json={"annotations": [self.annotation]})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"valid": True, "annotation_count": 1})

    def test_validate_endpoint_rejects_invalid_annotation(self):
        invalid = {**self.annotation, "scores": {**self.annotation["scores"], "clarity": 8}}
        response = self.client.post("/validate", json={"annotations": [invalid]})
        self.assertEqual(response.status_code, 422)

    def test_evaluate_endpoint_returns_analytics(self):
        response = self.client.post("/evaluate", json={"annotations": [self.annotation]})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["annotation_count"], 1)
        self.assertIn("pairwise_analysis", response.json())

    def test_csv_export_endpoint(self):
        response = self.client.post("/reports/csv", json={"annotations": [self.annotation]})
        self.assertEqual(response.status_code, 200)
        self.assertIn("text/csv", response.headers["content-type"])
        self.assertIn("sample_id,response_id", response.text)

    def test_html_export_endpoint(self):
        response = self.client.post("/reports/html", json={"annotations": [self.annotation]})
        self.assertEqual(response.status_code, 200)
        self.assertIn("text/html", response.headers["content-type"])
        self.assertIn("LLM Response Evaluation Report", response.text)


if __name__ == "__main__":
    unittest.main()
