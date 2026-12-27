---
name: "📊 Data"
about: Acquire, audit, clean, split, or augment a dataset.
title: "[Data] "
---

## Data change and expected outcome

<!-- Describe the dataset and the problem or proposed change. Name the affected rows, classes, or downstream consumers. Link the current dataset version and the evidence that motivates the work. -->

## Data and provenance

| Source and version | Row and target provenance | Counts and coverage | Usage terms |
| --- | --- | --- | --- |
| <!-- Link the dataset or specify the generator, model version, and generation settings. --> | <!-- Explain label mapping and link rows to their source or group when available. --> | <!-- Record row counts and class coverage. If mixing sources, give the sampling method and weight. --> | <!-- Link applicable license and competition terms. --> |

## Preparation and quality checks

- **Schema and integrity** <!-- Specify expected columns, types, IDs, null handling, label coverage, and duplicate policy. -->
- **Preparation** <!-- Give the input version, command or notebook, transformations, expected output, and where to find it. -->
- **Split isolation, if applicable** <!-- Link the versioned split definition. Describe overlap checks and which rows inform filtering, matching, resampling, or weighting. Record exact and near duplicates, derivatives of held-out rows, and exclusions as relevant. -->

## Verification

<!-- Define the expected before/after counts or quality metrics. If testing training impact, compare the current training data with the proposed data on the same model and evaluation rows. For augmentation, record source mix, target-class recall, and generation or training cost as applicable. -->

## Done when

- [ ] Input versions, provenance, and the preparation recipe are recorded.
- [ ] Quality checks, changed row counts, and any fold-specific exclusions are linked.
- [ ] The versioned output or audit result is linked with its intended downstream use.
