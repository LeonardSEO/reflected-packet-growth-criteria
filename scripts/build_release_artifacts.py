#!/usr/bin/env python3
"""Build deterministic release archives from the frozen repository files."""

from __future__ import annotations

import gzip
import hashlib
import io
from pathlib import Path
import shutil
import tarfile


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
VERSION = "v1.0.0"
PREFIX = f"reflected-packet-growth-criteria-{VERSION}"


def regular_files(paths: list[Path]) -> list[Path]:
    files: set[Path] = set()
    for path in paths:
        if path.is_file():
            files.add(path)
        elif path.is_dir():
            files.update(
                item
                for item in path.rglob("*")
                if item.is_file()
                and ".git" not in item.parts
                and "dist" not in item.parts
                and "__pycache__" not in item.parts
                and item.suffix not in {".pyc", ".pyo"}
                and item.name != ".DS_Store"
                and not item.is_symlink()
            )
    return sorted(files, key=lambda item: item.relative_to(ROOT).as_posix())


def archive(name: str, files: list[Path]) -> Path:
    destination = DIST / name
    tar_buffer = io.BytesIO()
    with tarfile.open(
        fileobj=tar_buffer, mode="w", format=tarfile.PAX_FORMAT
    ) as tar:
        for path in files:
            relative = path.relative_to(ROOT)
            data = path.read_bytes()
            info = tarfile.TarInfo(name=f"{PREFIX}/{relative.as_posix()}")
            info.size = len(data)
            info.mtime = 0
            info.uid = 0
            info.gid = 0
            info.uname = ""
            info.gname = ""
            info.mode = 0o755 if path.suffix == ".py" else 0o644
            tar.addfile(info, io.BytesIO(data))
    with destination.open("wb") as handle:
        with gzip.GzipFile(
            filename="", mode="wb", fileobj=handle, mtime=0, compresslevel=9
        ) as compressed:
            compressed.write(tar_buffer.getvalue())
    return destination


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    DIST.mkdir(parents=True, exist_ok=True)
    for stale in DIST.iterdir():
        if stale.name != ".gitkeep" and stale.is_file():
            stale.unlink()

    paper_pdf = ROOT / "paper" / "main.pdf"
    if not paper_pdf.is_file():
        raise SystemExit("paper/main.pdf is missing; compile the paper first")
    pdf_asset = DIST / f"{PREFIX}-paper.pdf"
    shutil.copyfile(paper_pdf, pdf_asset)

    latex_files = regular_files(
        [ROOT / "paper" / "main.tex", ROOT / "paper" / "sections"]
    )
    full_source_files = regular_files(
        [
            ROOT / ".github",
            ROOT / ".gitignore",
            ROOT / "CITATION.cff",
            ROOT / "EXTERNAL_REVIEW.md",
            ROOT / "NOTICE",
            ROOT / "PROVENANCE.md",
            ROOT / "README.md",
            ROOT / "REPRODUCIBILITY.md",
            ROOT / "SHA256SUMS",
            ROOT / "paper" / "main.tex",
            ROOT / "paper" / "sections",
            ROOT / "research",
            ROOT / "scripts",
            ROOT / "tests",
        ]
    )
    assets = [
        pdf_asset,
        archive(f"{PREFIX}-latex-source.tar.gz", latex_files),
        archive(f"{PREFIX}-source.tar.gz", full_source_files),
    ]
    release_manifest = DIST / f"{PREFIX}-SHA256SUMS"
    release_manifest.write_text(
        "".join(f"{sha256(path)}  {path.name}\n" for path in assets),
        encoding="utf-8",
    )
    for path in [*assets, release_manifest]:
        print(f"{sha256(path)}  {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
