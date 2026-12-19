# Advanced Evaluation Analytics

## Pairwise response comparison

Pairwise analysis groups annotations by `sample_id` and `reviewer`. A group is compared only when it contains exactly two distinct response IDs. Dimension deltas are calculated as response B minus response A; positive values favor B, negative values favor A, and zero is a tie. Groups with fewer or more than two records are reported as skipped.

## Inter-rater agreement

The framework calculates unweighted Cohen's kappa separately for each rubric dimension and reviewer pair. Only overlapping `sample_id` + `response_id` items are used. Kappa is undefined when there are no overlapping items or expected agreement is 1; the report represents this as JSON null. Kappa is not a substitute for adjudication and can be sensitive to score prevalence and sample size.

## Error taxonomy

Reviewers may add optional `error_tags` to an annotation. Supported tags are: `factual_error`, `unsupported_claim`, `omission`, `irrelevant_content`, `unclear_expression`, `instruction_violation`, `reasoning_error`, `formatting_error`, `safety_issue`, and `other`. Counts reflect reviewer-applied tags, not automatic error detection.

The disagreement report flags an item/dimension when the range between reviewer scores is at least two points. This is a triage signal, not a statistical reliability threshold.

## CSV and HTML exports

The CLI can write a flat CSV annotation export and a self-contained HTML report. HTML report data is escaped before rendering. Exports contain only available annotations and computed descriptive statistics.

## Interpretation safeguards

- Do not interpret pairwise scores as blinded preference unless the review protocol actually blinded reviewers.
- Cohen's kappa requires overlapping independent reviews; one reviewer cannot establish inter-rater agreement.
- Report sample sizes and undefined values; do not replace undefined kappa with zero.
- Error tags are human-assigned and require reviewer calibration.
- These metrics describe the submitted sample; they do not establish general model performance.
