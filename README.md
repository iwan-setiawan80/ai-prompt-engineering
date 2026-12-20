# AI Response Evaluation & Benchmarking Framework

A reproducible, human-in-the-loop framework for validating reviewer annotations, evaluating LLM responses, comparing candidate responses, and producing transparent evaluation reports.

> **Project status:** Portfolio implementation complete for the documented scope. The framework provides annotation validation, descriptive analytics, paired response comparisons, reviewer-agreement analysis, reviewer-assigned error taxonomy, JSON/CSV/HTML reporting, and a FastAPI service. Results describe only the submitted annotations; they do not establish general model performance or model superiority.

## Project overview

LLM response quality is multidimensional. A response can be factually correct but incomplete, relevant but unclear, or fluent while failing an explicit instruction. This project provides a structured workflow for collecting human reviewer judgments, validating annotation data, and generating reproducible evaluation summaries.

The framework is **human-in-the-loop**: reviewers assign scores, rationales, and optional error tags. The software validates and analyzes those annotations; it does not automatically determine whether an LLM response is correct or high quality.

## Evaluation dimensions

| Dimension | Evaluation question |
|---|---|
| Factual accuracy | Are claims correct and supported by the available reference? |
| Completeness | Does the response address all required parts? |
| Relevance | Does it directly address the user request? |
| Clarity | Is it understandable for the intended audience? |
| Instruction following | Does it satisfy explicit constraints and requested format? |

Each dimension uses an ordinal 1–5 rubric. Scores are human reviewer judgments, not automated model judgments.

## Key capabilities

- JSONL-based pilot evaluation dataset and formal annotation schema.
- Validation of required fields, ISO review dates, score ranges, and supported error tags.
- Descriptive mean and median aggregation of reviewer-provided scores.
- Pairwise response comparison within eligible sample/reviewer groups.
- Pairwise Cohen's kappa on overlapping independent reviewer annotations.
- Reviewer-assigned error taxonomy counts and material-disagreement indicators.
- JSON summaries and CSV/HTML report exports.
- FastAPI endpoints for health checks, annotation validation, analytics, and report exports.
- Interactive OpenAPI documentation through Swagger UI.
- Automated unit/API tests and GitHub Actions CI.

## Architecture at a glance

```text
Human reviewers
      |
      v
Annotation records (JSONL / API JSON)
      |
      +-----------------------+
      |                       |
      v                       v
CLI workflow             FastAPI routes
      |                       |
      +-----------+-----------+
                  v
          Validation layer
                  |
                  v
            Analytics layer
      +-----------+-----------+
      |           |           |
 Descriptive  Pairwise   Agreement
  metrics   comparison   analysis
      |           |           |
      +-----------+-----------+
                  |
       Error taxonomy and
      disagreement analysis
                  |
                  v
          Reporting layer
             JSON / CSV / HTML
```

See [Architecture Overview](docs/architecture.md) for module responsibilities, processing flow, and operational boundaries.

## API demonstration

The FastAPI service exposes five endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Service health check |
| POST | `/validate` | Validate reviewer annotation records |
| POST | `/evaluate` | Generate descriptive evaluation analytics as JSON |
| POST | `/reports/csv` | Export validated annotations as CSV |
| POST | `/reports/html` | Generate a self-contained HTML report |

The following screenshots were captured from the locally running API through Swagger UI.

### Swagger UI — API overview

![Swagger UI showing the five API endpoints](docs/screenshots/swagger-overview.png)

### Health check — successful response

![Health check endpoint returning HTTP 200](docs/screenshots/health-check.png)

### Annotation validation — successful responses

![Annotation validation returning a valid result](docs/screenshots/validation-success_1.png)

![Additional annotation validation result](docs/screenshots/validation-success_2.png)

For a step-by-step walkthrough, see the [API Demo Guide](docs/demo.md). The interactive API documentation is available at `http://127.0.0.1:8000/docs` while the service is running locally.

## Installation

Requires Python 3.10 or newer.

```bash
git clone https://github.com/iwan-setiawan80/ai-prompt-engineering.git
cd ai-prompt-engineering
python -m pip install -e ".[test]"
python -m unittest discover -s tests -v
```

## Run the API locally

Start the service:

```bash
python -m uvicorn src.api:app --reload
```

Then open:

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI schema: `http://127.0.0.1:8000/openapi.json`

POST endpoints accept a JSON object containing an `annotations` array. Each annotation must match [the annotation schema](dataset/schemas/annotation.schema.json). Invalid records return HTTP 422 with validation details.

Example request:

```json
{
  "annotations": [
    {
      "sample_id": "EV001",
      "response_id": "A",
      "reviewer": "reviewer_01",
      "review_date": "2026-12-19",
      "scores": {
        "factual_accuracy": 4,
        "completeness": 4,
        "relevance": 5,
        "clarity": 4,
        "instruction_following": 5
      },
      "rationale": "The response addresses the request and follows the stated constraints."
    }
  ]
}
```

## CLI quick start

Reviewer annotations are local working data and are intentionally excluded from version control.

```bash
python src/evaluate.py --annotations annotations/reviewer_annotations.jsonl
python src/evaluate.py --annotations annotations/reviewer_annotations.jsonl --csv-output reports/annotations.csv --html-output reports/evaluation_report.html
```

## Analytics and interpretation

The JSON report includes descriptive score means/medians, pairwise comparisons, reviewer agreement, reviewer-assigned error-tag counts, and score-spread flags for material disagreements. CSV exports contain one row per annotation. HTML output is self-contained.

Pairwise comparison requires exactly two response annotations for a sample/reviewer group. Inter-rater agreement requires at least two reviewers with overlapping sample/response items. Cohen's kappa is reported as null when undefined. See [Advanced Analytics](docs/advanced_analytics.md) for definitions and caveats.

These statistics describe only the annotations supplied. They do not establish statistical significance, model superiority, or generalization to a broader population.

## Verification

The current implementation has passed the following checks:

- **Automated tests:** 32 unit and API tests passed locally.
- **Continuous integration:** GitHub Actions passed on Python 3.10, 3.11, 3.12, 3.13, and 3.14.
- **API smoke tests:** All five endpoints were manually exercised through Swagger UI and returned successful responses for valid test inputs.
- **Input validation:** Negative tests confirmed HTTP 422 responses for an out-of-range score, a missing required field, an invalid date format, and an unsupported error tag.

These checks demonstrate tested behavior within the current scope. They are not a claim of production readiness or exhaustive security validation.

## Quality principles

1. Keep source evaluation cases separate from reviewer annotations.
2. Preserve traceability through sample IDs, response IDs, reviewer IDs, and dates.
3. Require evidence-based rationales for human judgments.
4. Validate input data before computing metrics.
5. Report sample sizes, coverage, and undefined statistics.
6. Never present illustrative or uncollected results as empirical findings.

## Repository layout

```text
dataset/       Evaluation cases, schemas, and dataset documentation
docs/          Rubric, annotation protocol, architecture, methodology, and demo
src/           Evaluation implementation, CLI, and FastAPI application
tests/         Automated unit and API tests
annotations/   Local reviewer annotations (not committed)
reports/       Generated summaries and exports
.github/       Continuous integration workflow
```

## Roadmap

- [x] Pilot dataset and human evaluation rubric
- [x] Annotation validation and descriptive aggregation
- [x] Pairwise response comparison
- [x] Inter-rater agreement analysis (Cohen's kappa)
- [x] Error taxonomy and disagreement analysis
- [x] CSV and HTML reporting
- [x] Benchmark sampling methodology documentation
- [x] FastAPI service and automated API tests
- [ ] Expanded benchmark dataset with documented sampling and reviewer coverage
- [ ] Reviewer calibration and adjudication workflow

## Limitations and future work

The pilot dataset is small and illustrative. Human annotations are required. Agreement metrics are meaningful only when multiple independent reviewers assess overlapping items. Cohen's kappa is sensitive to score prevalence and sample size; interpret it alongside overlap counts and qualitative review.

The current project is a portfolio implementation, not a production deployment. Authentication, rate limiting, operational monitoring, a larger calibrated benchmark dataset, and reviewer calibration/adjudication remain future work.

## License

MIT License. See [LICENSE](LICENSE).
