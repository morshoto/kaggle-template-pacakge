"""Persist a single partition of stable row IDs into held-out folds."""

from collections.abc import Mapping
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import re
from types import MappingProxyType


def file_digest(path: Path) -> str:
    digest = sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


@dataclass(frozen=True)
class Split:
    data_sha256: str
    folds: Mapping[str, int]

    def __post_init__(self) -> None:
        if not re.fullmatch("[0-9a-f]{64}", self.data_sha256):
            raise ValueError("Expected a lowercase SHA-256 digest")
        for key, fold in self.folds.items():
            if not isinstance(key, str) or not key or type(fold) is not int or fold < 0:
                raise ValueError(
                    "Use nonempty string IDs and nonnegative integer folds"
                )
        if len(set(self.folds.values())) < 2:
            raise ValueError("Expected at least two folds")
        object.__setattr__(self, "folds", MappingProxyType(dict(self.folds)))

    def check_groups(self, groups: Mapping[str, str]) -> None:
        if groups.keys() != self.folds.keys():
            raise ValueError("Group coverage differs from split")
        seen: dict[str, int] = {}
        for key, fold in self.folds.items():
            group = groups[key]
            if (
                not isinstance(group, str)
                or not group
                or seen.setdefault(group, fold) != fold
            ):
                raise ValueError("Missing group or group spans folds")

    def _payload(self) -> bytes:
        return json.dumps(
            {"data_sha256": self.data_sha256, "folds": dict(self.folds)}, sort_keys=True
        ).encode()

    @property
    def digest(self) -> str:
        return sha256(self._payload()).hexdigest()

    def save(self, path: Path) -> None:
        with path.open("xb") as stream:
            stream.write(self._payload())

    @classmethod
    def load(cls, path: Path, data: Path, expected_digest: str) -> "Split":
        raw = path.read_bytes()
        if sha256(raw).hexdigest() != expected_digest:
            raise ValueError("Split digest mismatch")
        split = cls(**json.loads(raw))
        if split.data_sha256 != file_digest(data):
            raise ValueError("Dataset digest mismatch")
        return split
