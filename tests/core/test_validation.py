import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from src.core.comparison import compare_oof
from src.core.ledger import record_run
from src.core.metrics import rmse
from src.core.splits import Split, file_digest


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.split = Split("a" * 64, {"a": 0, "b": 1, "c": 1})
        self.control = [("a", 0, 2, 3), ("b", 1, 4, 5), ("c", 1, 0, 1)]
        self.trial = [("c", 1, 0, 0), ("b", 1, 4, 4), ("a", 0, 2, 2)]

    def compare(self, rows):
        return compare_oof(self.split, self.control, rows, {"rmse": rmse})

    def test_pooled_pair_in_any_order(self):
        self.assertEqual(
            self.compare(self.trial)["rmse"],
            {"baseline": 1, "candidate": 0, "delta": -1},
        )

    def test_reject_invalid_pairs(self):
        for row in [
            ("b", 1, 4, 4),
            ("x", 0, 2, 2),
            ("a", 1, 2, 2),
            ("a", 0, 3, 2),
            ("a", 0, 2, float("nan")),
            ("a", 0, 2, [2]),
        ]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                self.compare(self.trial[:-1] + [row])
        with self.assertRaises(ValueError):
            self.compare(self.trial[:-1])

    def test_digest_and_reload(self):
        with TemporaryDirectory() as root:
            data = Path(root) / "data"
            data.write_bytes(b"abc")
            split = Split(file_digest(data), {"b": 1, "a": 0})
            self.assertEqual(
                split.digest, Split(file_digest(data), {"a": 0, "b": 1}).digest
            )
            path = Path(root) / "split.json"
            split.save(path)
            self.assertEqual(Split.load(path, data, split.digest), split)
            with self.assertRaises(ValueError):
                Split.load(path, data, self.split.digest)
            data.write_bytes(b"different")
            with self.assertRaises(ValueError):
                Split.load(path, data, split.digest)

    def test_groups_and_folds(self):
        self.split.check_groups({"a": "x", "b": "y", "c": "y"})
        with self.assertRaises(ValueError):
            self.split.check_groups({"a": "x", "b": "x", "c": "y"})
        for folds in [{}, {"a": 0}, {"a": -1, "b": 0}, {"a": True, "b": 0}]:
            with self.assertRaises(ValueError):
                Split("a" * 64, folds)

    def test_run_is_write_once(self):
        with TemporaryDirectory() as root:
            path = Path(root) / "run.json"
            with self.assertRaises(ValueError):
                record_run(path, self.split, "abc", {}, {"score": float("nan")})
            self.assertFalse(path.exists())
            record_run(path, self.split, "abc", {"seed": 42}, self.compare(self.trial))
            before = path.read_bytes()
            self.assertEqual(json.loads(before)["split_sha256"], self.split.digest)
            with self.assertRaises(FileExistsError):
                record_run(path, self.split, "def", {}, {"score": 10})
            self.assertEqual(path.read_bytes(), before)
