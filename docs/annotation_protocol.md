# Annotation Protocol

## Purpose

This protocol defines the minimum information required for a traceable human evaluation record.

## Required record fields

Each JSONL line represents one review of one candidate response:

- `sample_id`: identifier of the evaluation case.
- `response_id`: identifier of the candidate response, such as `A` or `B`.
- `reviewer`: stable reviewer identifier. Use pseudonymous IDs in shared datasets.
- `review_date`: date in ISO 8601 format (`YYYY-MM-DD`).
- `scores`: one integer from 1 to 5 for every rubric dimension.
- `rationale`: concise evidence-based explanation supporting the judgment.\n- `error_tags` (optional): zero or more controlled taxonomy labels describing observed issues.

## Reviewer procedure

1. Read the user request, evaluation focus, and reference material.
2. Assess the candidate response independently for each rubric dimension.
3. Record integer scores without using half-points.
4. Explain material deductions with observable evidence.
5. Do not infer correctness when the reference material is insufficient.
6. Keep candidate responses separate; do not allow a preference for one response to influence the other response's independent scores.

## Example

```json
{"sample_id":"EV001","response_id":"A","reviewer":"reviewer_01","review_date":"2026-12-19","scores":{"factual_accuracy":5,"completeness":5,"relevance":5,"clarity":5,"instruction_following":5},"rationale":"The response directly answers the question and matches the supplied reference."}
```

## Optional error taxonomy\n\nUse only supported labels: `factual_error`, `unsupported_claim`, `omission`, `irrelevant_content`, `unclear_expression`, `instruction_violation`, `reasoning_error`, `formatting_error`, `safety_issue`, and `other`. Tags are reviewer-assigned, not automatically detected. Do not infer an error without evidence.\n\n## Quality controls

A valid record is not automatically a reliable judgment. Reliability requires clear rubric anchors, reviewer training, independent overlapping reviews, and adjudication of material disagreements.
