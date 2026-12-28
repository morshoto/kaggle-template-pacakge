---
name: kaggle-experiment-plan
description: Turn a Kaggle issue or research question into a controlled comparison and a runnable first test in this repository.
---

# Plan the comparison

Read the related finding and inspect existing runs before allocating compute.
Identify which cached artifacts are reusable. A feature change requires
fresh predictions downstream of the changed feature. A decoder-only change
may reuse predictions if the split, output order and upstream code match.

Write down the scoring unit, direction, split identity, training-only steps,
control and one change per comparison. State the smallest useful effect,
critical slices and cost limit before inspecting results. Reserve independent
evaluation for decisions made after tuning.

Give each condition a command, seed, required assets and expected outputs.
Distinguish a pilot with a stopping rule from a fixed matrix that must finish.
Record the allowed backend, budget and any pending external actions in the
[handoff](../../../CONTRIBUTING.md). A planning request ends with the plan.
