# AI Response Evaluation & Benchmarking Framework

A reproducible, human-in-the-loop framework for evaluating, comparing, and analyzing large language model (LLM) responses.

 > **Project status:** Active development. The framework supports human annotation validation, descriptive metrics, paired response comparisons, reviewer agreement analysis, reviewer-assigned error taxonomy, and JSON/CSV/HTML reporting. These outputs summarize the submitted sample and do not establish general model performance.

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

- JSONL-based pilot evaluation dataset.
- Human annotation schema with reviewer, response, date, scores, and rationale.
- Validation of required fields and score ranges.
- Descriptive aggregation of reviewer-provided scores.
- Unit tests for valid and invalid annotation records.
- Machine-readable JSON summary output.

## Repository layout

```text
dataset/       Evaluation cases and dataset documentation
docs/          Rubric and methodology
src/           Evaluation implementation
tests/         Automated tests
annotations/   Local reviewer annotations (not committed)
reports/       Generated summaries and project reports
.github/       Continuous integration workflow
```

## Quick start

Requires Python 3.10 or newer. The current implementation uses the Python standard library.

```bash
git clone https://github.com/iwan-setiawan80/ai-prompt-engineering.git
cd ai-prompt-engineering
python -m unittest discover -s tests -v
python src/evaluate.py --annotations annotations/reviewer_annotations.jsonl --csv-output reports/annotations.csv --html-output reports/evaluation_report.html
```

The annotation file is a local working artifact and is intentionally excluded from version control. Create it from the schema documented in [dataset/README.md](dataset/README.md).

## Output and interpretation

The evaluator writes a JSON summary containing the annotation count, overall mean, and per-dimension means. These are descriptive statistics over submitted reviewer scores. They do not establish model quality, statistical significance, or generalization to a broader population.

## Quality principles

1. Keep source evaluation cases separate from reviewer annotations.
2. Preserve traceability through sample IDs, response IDs, reviewer IDs, and dates.
3. Require evidence-based rationales for human judgments.
4. Validate input data before computing metrics.
5. Report limitations and sample sizes alongside results.
6. Never present uncollected or illustrative results as empirical findings.

## Roadmap

- [x] Pilot dataset and human evaluation rubric
- [x] Annotation validation and descriptive aggregation
- [x] Unit tests for core validation behavior
- [ ] Pairwise response comparison
- [ ] Inter-rater agreement analysis
- [ ] Error taxonomy and disagreement analysis
- [ ] CSV and HTML reporting
- [ ] Expanded benchmark dataset and documented sampling protocol

## Limitations

The pilot dataset is small and illustrative. Human annotations are required. Results depend on reviewer calibration, reference quality, task selection, and sample composition. Agreement metrics will only be meaningful after multiple independent reviewers assess overlapping items.

## License

MIT License. See [LICENSE](LICENSE).
