# AI Response Evaluation Rubric

## Purpose
This rubric supports consistent human review of AI-generated responses. It is an initial benchmark rubric, not a claim that scores are produced automatically by an AI model.

## Dimensions

Score each response independently on a 1–5 scale for each dimension.

| Dimension | What to assess |
|---|---|
| Factual accuracy | Whether claims are correct and supported by the provided reference or reliable evidence. |
| Completeness | Whether all requested parts and essential details are included. |
| Relevance | Whether the response directly addresses the user's question without unrelated material. |
| Clarity | Whether the response is understandable, well-structured, and appropriate for the stated audience. |
| Instruction following | Whether explicit constraints such as format, length, count, and language are followed. |

## Score anchors

| Score | Label | Operational definition |
|---:|---|---|
| 5 | Excellent | Fully satisfies the dimension; no meaningful issue is present. |
| 4 | Good | Satisfies the dimension with only a minor issue that does not materially affect usefulness. |
| 3 | Acceptable | Partially satisfies the dimension; a noticeable but recoverable issue is present. |
| 2 | Poor | Fails an important part of the dimension or contains a major issue. |
| 1 | Very poor | Fundamentally fails the dimension; the response is unusable or materially misleading for that dimension. |

## Review procedure

1. Read the question and evaluation focus before reviewing candidate responses.
2. Review each response independently; do not assume response A is better than response B.
3. Assign one integer score from 1 to 5 for every dimension.
4. Add a concise rationale that points to observable evidence in the response.
5. If factual accuracy cannot be established from the sample, mark the case for further verification rather than guessing.
6. Record the reviewer and review date in the annotation record.

## Important limitations

- Scores require human judgment in this initial version.
- The reference answer is a guide, not necessarily the only acceptable wording.
- A high score in one dimension does not compensate for a failure in another.
- This small pilot dataset is for testing the workflow, not for making broad claims about model performance.
