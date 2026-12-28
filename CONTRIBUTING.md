# Reproduce an experiment

Start from [setup](docs/Setup.md). Use a stable run ID and store private
outputs under `artifacts/<run-id>/`. Put shared implementation in `src/`.
Keep small, shareable summaries next to the research question.

## Handoff

| Record | Include |
| --- | --- |
| Identity | Issue, source revision, command, config, data and split digests |
| Comparison | Control, candidate, metric direction, held-out coverage, decision rule |
| Execution | Attempt ID, job owner, backend, elapsed time, cost and cleanup status |
| Recovery | Last verified checkpoint, missing outputs, error and next safe action |
| Decision | Evidence links, limitations and which candidate remains in use |

Copy the [finding template](docs/findings/findings_template.md) for a durable
decision. For a [submission audit](docs/findings/submission_audit_template.md),
record input, execution and quality verdicts separately. Link the scored version
in [the score table](docs/Score.md) when available.
