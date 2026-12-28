---
name: kaggle-experiment-execute
description: Run or recover an approved Kaggle experiment on the chosen backend and reconcile its artifacts, resource usage and remaining conditions.
---

# Execute and recover

Match the requested conditions to existing attempts using the source revision,
config, data and split identifiers. Before launching, check ownership, active
jobs, remaining budget and the expected output location. Record the job ID
immediately. Keep a distinct attempt ID for each retry.

Track each condition through completion, failure or a documented stop.
After a disconnect, inspect the scheduler, logs and destination before retrying.
If job state is unknown, preserve the reservation and continue independent
work. Retry a confirmed transient failure only within the approved limits.
Resume checkpoints only when their inputs and configuration match.

Verify output coverage and checksums. For authorized transfers, verify the
destination too. If transfer fails, retain the local files, manifest, exact
error and destination so the transfer can resume without rerunning training.
Release owned resources when finished and record cleanup, cost and remaining
work in the [handoff](../../../CONTRIBUTING.md).
