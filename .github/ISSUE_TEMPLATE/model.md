---
name: "🤖 Model"
about: Build, train, adapt, evaluate, or troubleshoot a model.
title: "[Model] "
---

## Model task and expected outcome

<!-- Describe the change or failure. Link the current model, code, config, checkpoint, and relevant results. State what would count as success. -->

## Model and run configuration

- **Model and inputs** <!-- Pin the architecture or checkpoint, tokenizer or input format, feature schema, and data version as applicable. -->
- **Change and control** <!-- Describe the architecture, head, training recipe, inference settings, or evaluation change. Identify the comparison run and settings shared across arms. -->
- **First run** <!-- Provide a command or notebook entry point, expected output, and smallest useful test. Record runtime, memory budget, and approvals as applicable. -->

## Evaluation and debugging

- **Reference and alignment** <!-- Pin dataset, evaluator, split hashes, row IDs and output order. -->
- **Fit and scoring boundaries** <!-- Describe where training, calibration, weights, and thresholds are fit. Use only information available at prediction time. -->
- **Failure evidence or comparison** <!-- Link a minimal reproduction and expected versus observed behavior, or compare the baseline and candidate on the same rows. Identify folds used for exploration. -->

## Scorecard

| Metric or condition | Baseline | Candidate | Paired delta |
| --- | --- | --- | --- |
| Primary metric | | | |
| Secondary metric | | | |
| Critical slice | | | |
| Wall time and relevant resource use | | | |

<!-- Report support, uncertainty, and raw and postprocessed results where relevant. -->

## Done when

- [ ] Model and input versions, configuration, and rerun steps are recorded.
- [ ] The relevant test outputs, metrics, predictions, or failure logs are linked.
- [ ] The result, checkpoint or code change, and any remaining evidence are recorded.
