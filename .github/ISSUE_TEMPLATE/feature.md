---
name: "🧩 Feature"
about: Design, change, or validate features derived from model input data.
title: "[Feature] "
---

## Feature and hypothesis

<!-- Describe the feature or representation. Link the baseline and name the failure mode or classes it should help. -->

## Inputs and output schema

- **Inputs** <!-- List the raw fields, resources, tokenizer or extractor versions, and which inputs are available at inference. -->
- **Output** <!-- Specify feature names or dimensions, type, normalization, and handling of empty, missing, or unusually long inputs. -->
- **Fit scope** <!-- Identify vocabulary, scalers, reduction, or feature selection fit on training folds. For any feature that depends on other rows, specify the visible batch and when to recompute it after masking. -->

## Implementation and cost

<!-- Link the extractor or notebook entry point. Define a small input/output check and record feature extraction time, memory, and cache version when relevant. -->

## Evaluation

<!-- Compare the current feature set with the same set plus the candidate, or define a replacement ablation. Hold the model, input rows, folds, and scoring fixed unless the issue describes a compatibility change. Record overall and target-slice metrics. -->

## Done when

- [ ] The feature definition, schema, and fit boundary are documented.
- [ ] The extractor runs on representative inputs and the outputs or checks are linked.
- [ ] The ablation or compatibility result supports an adoption decision.
