# API Demo Guide

This guide demonstrates the local FastAPI service using a small illustrative reviewer-annotation payload. The data is synthetic and is provided only to demonstrate the API workflow; it is not a benchmark result.

## 1. Start the service

Install the project and test dependencies, then start the API:

```bash
python -m pip install -e ".[test]"
python -m uvicorn src.api:app --reload
```

Open the interactive API documentation at `http://127.0.0.1:8000/docs`.

## 2. Check service health

Send a GET request to `/health`.

```bash
curl http://127.0.0.1:8000/health
```

Expected successful status: HTTP 200.

## 3. Validate an annotation

Use `POST /validate` with the following illustrative payload:

```json
{
  "annotations": [
    {
      "sample_id": "DEMO001",
      "response_id": "A",
      "reviewer": "reviewer_01",
      "review_date": "2026-12-20",
      "scores": {
        "factual_accuracy": 4,
        "completeness": 4,
        "relevance": 5,
        "clarity": 4,
        "instruction_following": 5
      },
      "error_tags": [],
      "rationale": "The response addresses the request and follows the stated constraints."
    }
  ]
}
```

A valid record should return HTTP 200 with a validation result. Invalid records return HTTP 422 with validation details.

## 4. Generate evaluation analytics

Send the same payload to `POST /evaluate`. The response contains descriptive summaries derived from the submitted reviewer annotations. Depending on the available records, it can also include pairwise comparisons, inter-rater agreement, error-tag summaries, and disagreement indicators.

Do not interpret a small illustrative payload as evidence of general model performance. Agreement statistics require sufficient overlap between independent reviewers.

## 5. Export reports

Send the annotation payload to:

- `POST /reports/csv` to download a CSV export.
- `POST /reports/html` to generate a self-contained HTML report.

The endpoints return downloadable report responses when the request is valid.

## 6. Try a validation failure

Change `factual_accuracy` from `4` to `6` and submit the record to `POST /evaluate` or `POST /validate`. The score is outside the allowed 1–5 range, so the API should reject the record with HTTP 422.

## Demo scope

This is a local API demonstration. It does not provide a hosted public endpoint, authentication, production monitoring, or a live benchmark dataset. Start the server locally to interact with the API.
