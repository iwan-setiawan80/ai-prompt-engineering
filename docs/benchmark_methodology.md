# Benchmark Methodology and Sampling Protocol

## Unit of evaluation

An evaluation item is a user request paired with a defined evaluation focus and, where applicable, reference material. Candidate responses are identified by stable response IDs. Preserve the original request, reference, model/version metadata, and sampling rationale alongside the dataset; do not put sensitive or confidential prompts into a public repository.

## Sampling

Define the target task population before collecting cases. Use a documented sampling frame and record inclusion/exclusion rules. Separate representative sampling from challenge-set sampling. Challenge cases are useful for stress testing but must not be presented as representative prevalence estimates.

## Review design

Use a written rubric with observable anchors for every score. Reviewers should score candidate responses independently. For pairwise work, randomize or counterbalance presentation order and blind model identity where feasible. Preserve reviewer IDs and item IDs so overlap can be measured.

## Analysis

Report annotation count, item count, reviewer count, per-dimension descriptive statistics, pairwise comparison counts, and agreement coverage. Report missing overlap and undefined statistics explicitly. Avoid significance claims unless a suitable sampling design and inferential method have been specified.

## Reproducibility

Version the dataset, rubric, schema, and code. Record the evaluation date, code commit, and any preprocessing. Keep raw reviewer annotations immutable; generate reports as derived artifacts.
