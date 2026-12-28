"""Publish a complete local JSON record without replacing an existing run."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory

from src.core.splits import Split


def record_run(
    path: Path, split: Split, revision: str, config: dict, metrics: dict
) -> None:
    if not revision.strip() or not metrics:
        raise ValueError("Provide a source revision and metrics")
    payload = json.dumps(
        {
            "revision": revision,
            "data_sha256": split.data_sha256,
            "split_sha256": split.digest,
            "config": config,
            "metrics": metrics,
        },
        allow_nan=False,
        sort_keys=True,
        indent=2,
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=path.parent) as tmp:
        staged = Path(tmp) / "record.json"
        staged.write_text(payload + "\n", encoding="utf-8")
        path.hardlink_to(staged)
