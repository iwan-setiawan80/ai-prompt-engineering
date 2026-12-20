# AI Response Evaluation & Benchmarking Framework

A reproducible, human-in-the-loop framework for evaluating, comparing, and analyzing large language model (LLM) responses.

> **Project status:** Core implementation complete; portfolio validation and documentation in progress. The framework supports annotation validation, descriptive metrics, paired response comparisons, reviewer agreement analysis, reviewer-assigned error taxonomy, JSON/CSV/HTML reporting, and a FastAPI service. Outputs describe the submitted sample and do not establish general model performance.

## Why this project exists

LLM response quality is multidimensional. A response can be factually correct but incomplete, relevant but unclear, or fluent while failing an explicit instruction. This project provides a structured workflow for collecting reviewer judgments, validating annotation data, and producing transparent evaluation summaries.

## Evaluation dimensions

| Dimension | Evaluation question |
|---|---|
| Factual accuracy | Are claims correct and supported by the available reference? |
| Completeness | Does the response address all required parts? |
| Relevance | Does it directly address the user request? |
| Clarity | Is it understandable for the intended audience? |
| Instruction following | Does it satisfy explicit constraints and requested format? |

Each dimension uses an ordinal 1–5 rubric. Scores are reviewer judgments, not automated model judgments.

## Current capabilities

- JSONL-based pilot evaluation dataset and formal annotation schema.
- Validation of required fields, ISO review dates, score ranges, and optional error tags.
- Descriptive mean and median aggregation of reviewer-provided scores.
- Pairwise response comparison within each sample/reviewer group.
- Pairwise Cohen's kappa on overlapping independent reviewer annotations.
- Reviewer-assigned error taxonomy counts and material disagreement flags.
- JSON summary plus optional flat CSV and self-contained HTML exports.
- FastAPI endpoints for health checks, annotation validation, analytics, and CSV/HTML exports.
- Interactive OpenAPI documentation through Swagger UI.
- Automated unit/API tests and GitHub Actions CI.

## Repository layout

```text
dataset/       Evaluation cases, schemas, and dataset documentation
docs/          Rubric, annotation protocol, architecture, and methodology
src/           Evaluation implementation, CLI, and FastAPI application
tests/         Automated unit and API tests
annotations/   Local reviewer annotations (not committed)
reports/       Generated summaries and exports
.github/       Continuous integration workflow
```

## Installation

Requires Python 3.10 or newer.

```bash
git clone https://github.com/iwan-setiawan80/ai-prompt-engineering.git
cd ai-prompt-engineering
python -m pip install -e ".[test]"
python -m unittest discover -s tests -v
```

## REST API

Start the local API server:

```bash
uvicorn src.api:app --reload
```

Available endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Service health check |
| POST | `/validate` | Validate reviewer annotation records |
| POST | `/evaluate` | Generate descriptive evaluation analytics as JSON |
| POST | `/reports/csv` | Export validated annotations as CSV |
| POST | `/reports/html` | Export a self-contained HTML analytics report |

Interactive API documentation is available at `http://127.0.0.1:8000/docs` while the server is running. The OpenAPI schema is available at `/openapi.json`.

POST endpoints accept a JSON object with an `annotations` array. Each annotation must match [dataset/schemas/annotation.schema.json](dataset/schemas/annotation.schema.json). Invalid annotation records return HTTP 422 with validation details.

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

## Run the API demo

Follow the [API Demo Guide](docs/demo.md) for a step-by-step walkthrough of the local service, including health checks, annotation validation, analytics, report exports, and a validation-failure example.

## CLI quick start

The annotation file is a local working artifact and is intentionally excluded from version control.

```bash
python src/evaluate.py --annotations annotations/reviewer_annotations.jsonl
python src/evaluate.py --annotations annotations/reviewer_annotations.jsonl --csv-output reports/annotations.csv --html-output reports/evaluation_report.html
```

## Analytics and interpretation

The JSON report includes descriptive score means/medians, pairwise comparisons, reviewer agreement, reviewer-assigned error-tag counts, and score-spread flags for material disagreements. CSV exports contain one row per annotation. HTML output is self-contained.

Pairwise comparison requires exactly two response annotations for a sample/reviewer group. Inter-rater agreement requires at least two reviewers with overlapping sample/response items. Cohen's kappa is reported as null when undefined. Review [docs/advanced_analytics.md](docs/advanced_analytics.md) for definitions and caveats.

These statistics describe only the annotations provided. They do not establish statistical significance, model superiority, or generalization to a broader population.

## Verification

The current implementation has passed the following checks:

- **Automated tests:** 32 unit and API tests passed locally.
- **Continuous integration:** GitHub Actions passed on Python 3.10, 3.11, 3.12, 3.13, and 3.14.
- **API smoke test:** All five endpoints were manually exercised through Swagger UI and returned successful responses for valid test inputs.
- **Input validation:** Negative tests confirmed HTTP 422 responses for an out-of-range score, a missing required field, an invalid date format, and an unsupported error tag.

These checks demonstrate the tested behavior of the current implementation; they are not a claim of production readiness or exhaustive security validation.

## Quality principles

1. Keep source evaluation cases separate from reviewer annotations.
2. Preserve traceability through sample IDs, response IDs, reviewer IDs, and dates.
3. Require evidence-based rationales for human judgments.
4. Validate input data before computing metrics.
5. Report sample sizes, coverage, and undefined statistics.
6. Never present illustrative or uncollected results as empirical findings.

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
- [ ] Calibration study and adjudication workflow

## Limitations

The pilot dataset is small and illustrative. Human annotations are required. Agreement metrics are meaningful only when multiple independent reviewers assess overlapping items. Cohen's kappa is sensitive to score prevalence and sample size; it should be interpreted with overlap counts and qualitative review.

## License

MIT License. See [LICENSE](LICENSE).
