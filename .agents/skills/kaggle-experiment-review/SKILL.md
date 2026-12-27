---
name: kaggle-experiment-review
description: Assess a completed Kaggle comparison or submission candidate against its control, evidence and predeclared decision rule.
---

# Review the evidence

Reconcile planned and observed conditions. Flag missing folds, timeouts,
fallbacks and unscored submissions explicitly. Check row keys, targets,
output order, split identity and scoring stage before calculating deltas.
Check which rows informed preprocessing, selection and calibration.

Report both arms, direction, coverage, critical slices and resource use.
Assess uncertainty using independent units such as users or time blocks.
Label results from reused tuning folds as exploratory. Explain any change
to the original decision rule and record the retained control or successor
in a [finding](../../../docs/findings/findings_template.md).

For submission candidates, complete the [audit](../../../docs/findings/submission_audit_template.md).
A clean run can still use a fallback model. Trace the actual output producer
and state whether quality evidence covers that exact recipe. Keep missing
scores missing and identify the next check that would resolve a hold.
