#!/usr/bin/env python3
"""Report structurally identical Python function implementations for review.

The audit is deliberately advisory: identical bodies can be intentional when
functions implement compatibility shims, protocol adapters, or repeated
business rules that have not yet been factored into a shared service.
"""
from __future__ import annotations

import argparse
import ast
import copy
import hashlib
from collections import defaultdict
from pathlib import Path

IGNORED_DIRS = {".git", ".venv", "venv", "__pycache__", "node_modules", "dist", "build", "coverage"}


def canonical_function(node: ast.FunctionDef | ast.AsyncFunctionDef) -> str:
    normalized = copy.deepcopy(node)
    normalized.name = "__duplicate_candidate__"
    # Decorators change runtime behavior (routes, auth, caching, validation),
    # so they must remain part of the structural fingerprint.
    return ast.dump(normalized, annotate_fields=True, include_attributes=False)


def find_duplicate_implementations(root: Path) -> tuple[list[tuple[str, list[str]]], list[str]]:
    groups: dict[str, list[str]] = defaultdict(list)
    parse_errors: list[str] = []
    for path in sorted(root.rglob("*.py")):
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        try:
            source = path.read_text(encoding="utf-8")
            tree = ast.parse(source, filename=str(path))
        except (OSError, UnicodeError, SyntaxError) as error:
            parse_errors.append(f"{path}: {error}")
            continue
        for node in tree.body:
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            # Tiny wrappers and one-line accessors are common and low-signal.
            if len(node.body) < 3:
                continue
            canonical = canonical_function(node)
            digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
            groups[digest].append(f"{path}:{node.lineno} ({node.name})")
    duplicates = [(digest, locations) for digest, locations in groups.items() if len(locations) > 1]
    return duplicates, parse_errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path.cwd())
    args = parser.parse_args()
    duplicates, parse_errors = find_duplicate_implementations(args.root.resolve())
    print(f"Scanned Python implementation bodies under {args.root.resolve()}.")
    if duplicates:
        print(f"WARN {len(duplicates)} structurally identical function-body group(s); review before refactoring:")
        for _, locations in duplicates:
            print("  " + " = ".join(locations))
    else:
        print("PASS no structurally identical top-level Python function implementations detected.")
    if parse_errors:
        print("FAIL Python files that could not be parsed:")
        for error in parse_errors:
            print(f"  {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
