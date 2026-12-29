from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.audit_duplicate_python_implementations import find_duplicate_implementations


class DuplicatePythonImplementationAuditTests(unittest.TestCase):
    def test_reports_identical_function_bodies_across_files(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "one.py").write_text(
                "def calculate(value):\n    first = value + 1\n    second = first * 2\n    return second\n",
                encoding="utf-8",
            )
            (root / "two.py").write_text(
                "def transform(value):\n    first = value + 1\n    second = first * 2\n    return second\n",
                encoding="utf-8",
            )
            duplicates, errors = find_duplicate_implementations(root)
            self.assertFalse(errors)
            self.assertEqual(len(duplicates), 1)
            self.assertEqual(len(duplicates[0][1]), 2)

    def test_does_not_group_different_function_bodies(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "one.py").write_text(
                "def calculate(value):\n    first = value + 1\n    second = first * 2\n    return second\n",
                encoding="utf-8",
            )
            (root / "two.py").write_text(
                "def transform(value):\n    first = value - 1\n    second = first * 2\n    return second\n",
                encoding="utf-8",
            )
            duplicates, errors = find_duplicate_implementations(root)
            self.assertFalse(errors)
            self.assertEqual(duplicates, [])


    def test_does_not_group_functions_with_different_decorators(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "one.py").write_text(
                "@router.get('/items')\\ndef calculate(value):\\n    first = value + 1\\n    second = first * 2\\n    return second\\n",
                encoding="utf-8",
            )
            (root / "two.py").write_text(
                "@router.post('/items')\\ndef transform(value):\\n    first = value + 1\\n    second = first * 2\\n    return second\\n",
                encoding="utf-8",
            )
            duplicates, errors = find_duplicate_implementations(root)
            self.assertFalse(errors)
            self.assertEqual(duplicates, [])

    def test_ignores_nested_helpers_and_tiny_wrappers(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "one.py").write_text(
                "def outer(value):\n    def inner():\n        return value\n    return inner()\n"
                "def tiny(value):\n    return value\n",
                encoding="utf-8",
            )
            duplicates, errors = find_duplicate_implementations(root)
            self.assertFalse(errors)
            self.assertEqual(duplicates, [])


if __name__ == "__main__":
    unittest.main()
