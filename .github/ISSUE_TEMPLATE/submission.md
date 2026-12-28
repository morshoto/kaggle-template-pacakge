---
name: "🚀 Submission"
about: Prepare a fixed model or notebook candidate for Kaggle and record its scored result.
title: "[Submission] "
---

## Candidate and submission goal

- **Competition and purpose** <!-- Link the competition, tracking issue, and submission purpose such as baseline, intermediate, or final. -->
- **Candidate and control** <!-- Link the exact commit, notebook, configuration, dataset/model versions, and comparison submission if applicable. -->
- **Evaluation evidence** <!-- Link the locked CV result and state which settings correspond to the submitted change. Note any known CV/inference differences. -->

## Preflight and run plan

- **Runtime and assets** <!-- Record offline dependencies, accelerator, mounted assets, and applicable runtime or quota limits. -->
- **Output contract** <!-- Verify expected file, columns, row keys, order and prediction constraints against the sample submission. -->
- **Runtime evidence** <!-- Link the version-specific smoke or full inference logs, stage timings, resource use, and any fallback taken. -->
- **Authorization** <!-- Record the scope and status of any needed approvals for a notebook push, run, and competition submission. -->

## Scoring record

| Evidence | Value |
| --- | --- |
| Notebook version or `scriptVersionId` | |
| Competition submission ID | |
| Hidden rerun and scoring status | |
| Public leaderboard score and corresponding CV | |

<!-- Record the scored version from Kaggle and link it. If scoring failed or remains pending, link the status or logs and identify the affected stage. -->

## Done when

- [ ] Inputs and exact candidate version are pinned and the preflight evidence is linked.
- [ ] Preview, hidden rerun, and scoring outcomes are recorded with their observed statuses.
- [ ] The result, failure, or blocker is linked to the tracking issue with the next decision.
