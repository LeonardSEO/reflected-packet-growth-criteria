#!/usr/bin/env python3
"""Regenerate the committed repository SHA-256 manifest."""

from __future__ import annotations

import hashlib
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


def included(path: Path) -> bool:
    relative = path.relative_to(ROOT)
    if path == MANIFEST:
        return False
    if any(part in EXCLUDED_PARTS for part in relative.parts):
        return False
    return not any(path.name.endswith(suffix) for suffix in EXCLUDED_SUFFIXES)


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def main() -> None:
    files = sorted(
        path for path in ROOT.rglob("*") if path.is_file() and included(path)
    )
    lines = [
        f"{digest(path)}  {path.relative_to(ROOT).as_posix()}"
        for path in files
    ]
    MANIFEST.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {MANIFEST} with {len(lines)} entries")


if __name__ == "__main__":
    main()
