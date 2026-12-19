# Architecture Overview

## Design goals

The framework separates evaluation data, validation rules, metric computation, and command-line orchestration. This separation keeps core logic independently testable and makes future reporting or interface layers possible without coupling them to input parsing.

## Current data flow

```text
Reviewer JSONL
    |
    v
JSONL loader (src/evaluate.py)
    |
    v
Annotation validation (src/evaluation/validation.py)
    |
    v
Descriptive metrics (src/evaluation/metrics.py)
    |
    v
JSON report (reports/evaluation_summary.json)
```

## Module responsibilities

- `validation.py`: required fields, dimension completeness, types, and score bounds.
- `metrics.py`: descriptive mean and median calculations over validated human scores.
- `evaluate.py`: command-line arguments, JSONL parsing, and report serialization.
- `tests/`: regression coverage for valid records, invalid records, and aggregation behavior.

## Data integrity and interpretation

The evaluator rejects malformed or incomplete records before calculating metrics. Scores are ordinal reviewer judgments on a five-point rubric. Means and medians are descriptive summaries; they should be interpreted with sample size, reviewer calibration, and dataset composition in mind.

## Planned extensions

Pairwise comparison, inter-rater agreement, error categorization, and presentation-layer reporting are future capabilities. They are not implemented in the current release.
