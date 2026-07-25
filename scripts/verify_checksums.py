#!/usr/bin/env python3
"""Verify every entry in the committed SHA-256 manifest."""

from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "SHA256SUMS"
EXCLUDED_PARTS = {".git", ".venv", "__pycache__", "dist"}
EXCLUDED_SUFFIXES = {
    ".aux",
    ".fdb_latexmk",
    ".fls",
    ".log",
    ".out",
    ".pyc",
    ".synctex.gz",
    ".toc",
}
SHA256_PATTERN = re.compile(r"^[0-9a-f]{64}$")


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def included(path: Path) -> bool:
    relative = path.relative_to(ROOT)
    if path == MANIFEST:
        return False
    if any(part in EXCLUDED_PARTS for part in relative.parts):
        return False
    return not any(path.name.endswith(suffix) for suffix in EXCLUDED_SUFFIXES)


def main() -> int:
    if not MANIFEST.is_file():
        print("missing SHA256SUMS", file=sys.stderr)
        return 1

    failures: list[str] = []
    recorded: set[str] = set()
    for number, raw_line in enumerate(
        MANIFEST.read_text(encoding="utf-8").splitlines(), start=1
    ):
        if not raw_line.strip():
            continue
        try:
            expected, relative = raw_line.split("  ", 1)
        except ValueError:
            failures.append(f"line {number}: malformed")
            continue
        if not SHA256_PATTERN.fullmatch(expected):
            failures.append(f"line {number}: malformed SHA-256")
            continue
        relative_path = Path(relative)
        if relative_path.is_absolute() or ".." in relative_path.parts:
            failures.append(f"line {number}: unsafe path {relative}")
            continue
        normalized = relative_path.as_posix()
        if normalized in recorded:
            failures.append(f"line {number}: duplicate path {normalized}")
            continue
        recorded.add(normalized)
        path = ROOT / relative
        if not path.is_file():
            failures.append(f"{relative}: missing")
            continue
        actual = digest(path)
        if actual != expected:
            failures.append(
                f"{relative}: expected {expected}, observed {actual}"
            )

    expected_paths = {
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*")
        if path.is_file() and included(path)
    }
    for relative in sorted(expected_paths - recorded):
        failures.append(f"{relative}: missing from manifest")
    for relative in sorted(recorded - expected_paths):
        failures.append(f"{relative}: unexpected manifest entry")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
        return 1
    print(f"PASS: verified {len(recorded)} SHA-256 entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
