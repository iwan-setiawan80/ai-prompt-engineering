# Architecture Overview

## Design goals

The framework separates annotation ingestion, input validation, analytics, reporting, and API orchestration. Core evaluation logic is organized into independently testable modules and exposed through both a command-line workflow and a FastAPI service.

The system is human-in-the-loop: reviewers provide scores, rationales, and optional error tags. The framework validates and analyzes those annotations; it does not generate automated judgments of model quality.

## System context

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
(src/evaluate.py)        (src/api.py)
      |                       |
      +-----------+-----------+
                  v
          Validation layer
                  |
                  v
           Analytics layer
    +-------------+--------------+
    |             |              |
Descriptive   Pairwise       Agreement
metrics       comparison     analysis
    |             |              |
    +-------------+--------------+
                  |
         Error taxonomy and
        disagreement analysis
                  |
                  v
           Reporting layer
             JSON / CSV / HTML
```

## Main processing flow

1. **Ingestion:** annotations are loaded from JSONL for the CLI or received as JSON through the API.
2. **Validation:** records are checked for required fields, date format, score types and bounds, and supported error-tag values.
3. **Analytics:** validated reviewer annotations are aggregated into descriptive metrics and optional comparison, agreement, taxonomy, and disagreement analyses.
4. **Reporting:** results are returned as JSON or exported as CSV and self-contained HTML.
5. **Quality checks:** unit and API tests exercise core behavior; GitHub Actions runs the automated test suite across supported Python versions.

## Module responsibilities

| Module | Responsibility |
|---|---|
| `src/evaluate.py` | CLI arguments, JSONL ingestion, orchestration, and report serialization. |
| `src/api.py` | FastAPI application and HTTP endpoints. |
| `src/evaluation/validation.py` | Required fields, value types, date format, score bounds, and error-tag validation. |
| `src/evaluation/metrics.py` | Descriptive means and medians over reviewer-provided scores. |
| `src/evaluation/pairwise.py` | Paired response comparisons within eligible sample/reviewer groups. |
| `src/evaluation/agreement.py` | Inter-rater agreement analysis, including Cohen's kappa on overlapping annotations. |
| `src/evaluation/error_taxonomy.py` | Counts and summaries of reviewer-assigned error tags. |
| `src/evaluation/reporting.py` | CSV and HTML report generation. |
| `tests/` | Unit and API regression tests. |

## API surface

| Method | Endpoint | Responsibility |
|---|---|---|
| GET | `/health` | Service health check. |
| POST | `/validate` | Validate annotation records. |
| POST | `/evaluate` | Return descriptive evaluation analytics. |
| POST | `/reports/csv` | Export validated annotations as CSV. |
| POST | `/reports/html` | Generate a self-contained HTML report. |

The interactive API contract is exposed through Swagger UI at `/docs` when the service is running, and through the OpenAPI schema at `/openapi.json`.

## Data integrity and interpretation

The validation layer rejects malformed or incomplete annotations before analytics are computed. Scores are ordinal reviewer judgments on a five-point rubric. Means and medians are descriptive summaries, not standalone quality labels.

Pairwise comparisons and agreement statistics depend on eligible group structure and overlap. Cohen's kappa may be undefined for some data distributions and should be interpreted alongside overlap counts and the composition of the reviewed sample. Error tags are reviewer-assigned categories, not automatically inferred defects.

All outputs describe only the annotations supplied to the framework. They do not establish statistical significance, general model superiority, or performance on a broader population. Small or illustrative datasets should not be presented as representative benchmarks.

## Testing and operational boundaries

The implementation has been exercised through automated unit/API tests and manual API smoke tests. GitHub Actions provides repeatable CI checks. The current project is a portfolio implementation; production deployment, authentication, rate limiting, operational monitoring, and a larger calibrated benchmark dataset are outside the present scope.

## Future work

- Expand the benchmark dataset with documented sampling and reviewer coverage.
- Add a reviewer calibration and adjudication workflow.
- Evaluate operational controls before any public production deployment.
