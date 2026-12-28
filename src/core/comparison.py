"""Compare predictions on one complete out-of-fold partition."""

from collections.abc import Iterable, Mapping

import numpy as np

from src.core.evaluation import Metric, evaluate
from src.core.splits import Split

Row = tuple[str, int, object, object]


def _align(split: Split, rows: Iterable[Row]) -> tuple[np.ndarray, np.ndarray]:
    values = {}
    for key, fold, target, prediction in rows:
        if key in values or type(fold) is not int or split.folds.get(key) != fold:
            raise ValueError("Duplicate, unknown or incorrectly assigned row")
        values[key] = (target, prediction)
    if values.keys() != split.folds.keys():
        raise ValueError("Incomplete prediction coverage")
    truth, predictions = zip(*(values[key] for key in sorted(values)))
    y, pred = np.asarray(truth), np.asarray(predictions)
    for array in (y, pred):
        if array.dtype.kind not in "biuf" or not np.isfinite(array).all():
            raise ValueError("Expected finite numeric targets and predictions")
    return y, pred


def compare_oof(
    split: Split,
    baseline: Iterable[Row],
    candidate: Iterable[Row],
    metrics: Mapping[str, Metric],
) -> dict[str, dict[str, float]]:
    """Pool aligned rows. Deltas are candidate minus baseline."""
    y, a = _align(split, baseline)
    other, b = _align(split, candidate)
    if not np.array_equal(y, other) or a.shape != b.shape:
        raise ValueError("Targets or prediction shapes differ")
    control = evaluate(y, a, metrics)
    trial = evaluate(y, b, metrics)
    return {
        name: {
            "baseline": control[name],
            "candidate": trial[name],
            "delta": trial[name] - control[name],
        }
        for name in metrics
    }
