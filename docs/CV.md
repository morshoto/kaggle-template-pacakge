# Validation record

Save a dated copy with the run. Describe what will be unseen at inference
and when each label becomes available.

| Situation | Split and verification |
| --- | --- |
| Independent examples | Seed the split and check minority support in each fold. |
| New entities or duplicates | Keep each related group together and check overlap by group. |
| Future outcomes | Advance cutoffs, exclude unavailable labels and purge overlapping horizons. |
| Combined constraints | Check time eligibility and group isolation together. Report exclusions. |

Record the dataset digest, stable row keys, train and validation memberships,
seed or cutoffs, and split digest. State which rows repeat or never receive
a prediction. Fit transforms within each training partition. Use inner
validation for selection and reserve outer predictions for confirmation.

Specify metric code, direction, weighting, pooled versus fold aggregation
and the independent unit for uncertainty. Match held-out keys, targets,
output order and scoring stage before comparing runs. Report support,
per-fold changes and any mismatch with the hidden test population.
