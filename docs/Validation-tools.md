# Compare two out-of-fold runs

Use this for a single partition where every row is held out once. The
pipeline chooses folds, fits only on training rows and emits tuples of
(row ID, fold, numeric target, numeric prediction). Both arms must use the
same output column order and scoring stage. For repeated splits or rolling
windows, define a separate evaluation key and coverage policy in the pipeline.

Run this example with
`uv run --no-project --with numpy python -m doctest docs/Validation-tools.md`.

    >>> from pathlib import Path
    >>> from tempfile import TemporaryDirectory
    >>> from src.core.splits import Split, file_digest
    >>> from src.core.comparison import compare_oof
    >>> from src.core.metrics import rmse
    >>> from src.core.ledger import record_run
    >>> tmp = TemporaryDirectory()
    >>> root = Path(tmp.name)
    >>> data = root / "observations.csv"
    >>> _ = data.write_text("id,target\na,1\nb,2\n")
    >>> split = Split(file_digest(data), {"a": 0, "b": 1})
    >>> split.check_groups({"a": "east", "b": "west"})
    >>> split.save(root / "folds.json")
    >>> pinned = split.digest
    >>> checked = Split.load(root / "folds.json", data, pinned)
    >>> control = [("a", 0, 1, 2), ("b", 1, 2, 3)]
    >>> trial = [("b", 1, 2, 2), ("a", 0, 1, 1)]
    >>> scores = compare_oof(checked, control, trial, {"rmse": rmse})
    >>> scores["rmse"]["delta"]
    -1.0
    >>> record_run(root / "run.json", checked, "example-v1", {"seed": 7}, scores)
    >>> tmp.cleanup()

Pin the digest outside the split file before reusing it. Verify unique IDs
before building the mapping. Check training membership separately. Matching
targets between arms cannot detect a shared labeling error. Validate the
metric's expected target and prediction shapes to avoid broadcasting.

Deltas use candidate minus baseline on pooled rows. A negative RMSE delta
is an improvement. This is a point estimate. Assess uncertainty separately
using independent groups when appropriate.

Use a fresh path under `artifacts/` on a local filesystem supporting hard
links. Record actual source revisions, model settings, stage and seed in the
run metadata. Keep row-level predictions private.
