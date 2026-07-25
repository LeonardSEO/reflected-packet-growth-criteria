# Reproducibility

This repository separates analytic proof from validation. No numerical
experiment or finite computation is a premise of a theorem.

## Requirements

- Python 3.10 or newer
- A TeX distribution containing `pdflatex` and the standard packages used in
  `paper/main.tex`
- `latexmk` is recommended
- macOS `shasum` or GNU `sha256sum` for checksum verification

No Python package installation is required.

## Build the paper

From the repository root:

```text
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The local Codex validation used the bundled compiler wrapper:

```text
python3 /Users/leonard/.codex/plugins/cache/openai-bundled/latex/0.2.4/scripts/compile_latex.py \
  /Users/leonard/reflected-packet-growth-criteria/paper/main.tex
```

The output is `paper/main.pdf`.

## Run the tests

```text
python3 -m unittest discover -s tests -v
```

The tests check repository structure, theorem wording, factor conventions,
the distinct-zero/multiplicity convention, the quantified subexponential
condition, and prominent scope disclaimers.

## Verify checksums

On macOS:

```text
python3 scripts/verify_checksums.py
```

On GNU systems:

```text
python3 scripts/verify_checksums.py
```

`SHA256SUMS` deliberately does not hash itself. Build logs and auxiliary TeX
files are not publication artifacts and are excluded.

## Clean-checkout protocol

1. Obtain a clean copy of the repository.
2. Verify `SHA256SUMS`.
3. Run the Python tests.
4. Compile `paper/main.tex`.
5. Run the tests again.
6. Confirm that the PDF opens and that the title, author, version, and scope
   box are visible.

The PDF hash can vary across TeX engines because of embedded metadata. The
recorded manifest authenticates the PDF produced for this repository
snapshot; source and test hashes independently authenticate the inputs.

## Build release artifacts

The release builder copies the frozen PDF and creates deterministic source
archives:

```text
python3 scripts/build_release_artifacts.py
cd dist
sha256sum -c reflected-packet-growth-criteria-v1.0.0-SHA256SUMS
```

On macOS, replace the final line with:

```text
shasum -a 256 -c reflected-packet-growth-criteria-v1.0.0-SHA256SUMS
```
