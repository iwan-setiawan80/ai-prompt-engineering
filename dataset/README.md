# Dataset

`evaluation_samples.jsonl` contains five small pilot cases. Each line is an independent JSON object.

The samples are illustrative test material. They are not a representative benchmark dataset and do not establish model performance.

Reviewer annotations should be stored separately as JSONL records. Each annotation must include:
- `sample_id`
- `response_id` (for example, `A` or `B`)
- `reviewer`
- `review_date` (ISO format recommended: YYYY-MM-DD)
- `scores` with all five rubric dimensions, each an integer from 1 to 5
- `rationale` explaining the scores with observable evidence

Do not overwrite the original sample responses when adding reviewer scores.
