---
name: "🧪 Experiment"
about: Test a hypothesis against a fixed baseline and make an adoption decision.
title: "[Experiment] "
---

## Question and hypothesis

<!-- What change might improve which failure mode? Link the parent issue and supporting evidence. -->

- **Experiment type** <!-- Cross-cutting comparison, ensemble, or postprocessing. For work centered on a dataset, a model, a feature, or a Kaggle run, use the corresponding Data, Model, Feature, or Submission template. -->
- **Decision** <!-- What evidence would make us adopt, revise, or drop this candidate? -->

## Baseline and comparison

| Arm | Configuration or artifact | What changes |
| --- | --- | --- |
| Baseline | <!-- Link a reproducible run, commit, or config. --> | — |
| Candidate | <!-- Describe the proposed config. --> | <!-- Name the one change being tested. --> |

<!-- State what stays fixed across arms. For a model or training change, record the checkpoint, input format, training recipe, seed, and any compute differences. Add a separate arm for each ablation. -->

## First run

- **Starting point** <!-- Link the branch or commit, notebook cell or command, and required assets. Indicate which artifacts are local. -->
- **Pilot and next step** <!-- Specify the fold or sample size, runtime budget, stop condition, and when to advance to full evaluation. Record blockers or approvals if applicable. -->

## Evaluation

<!-- Pin split IDs and scoring code. Identify fold-local fitting and inference-time inputs. -->

- **Primary metric and decision threshold** <!-- Define what result would justify adoption. -->
- **Secondary evidence** <!-- List failure slices, secondary metrics, and cost to record. -->

## Done when

- [ ] Baseline and candidate are compared on matching inputs and splits.
- [ ] Code/config versions, predictions, metrics, runtime, and rerun instructions are linked.
- [ ] The adoption decision and its evidence are recorded, or the specific blocker is documented.
