# Provenance

## New standalone work

This repository was assembled as a fresh, standalone paper repository on
2026-07-25. It is not a continuation of the Git history of either source
repository, and no existing repository was modified during assembly.

Title:

> *Reflected-Packet Weil Kernels: Zero Expansions, Growth Criteria, and
> Infinite Oscillation*

Author: Leonard van Hemert  
Version: 1.0.0

## Prior published result

The exact prime–pole interaction, zero-only expansion, and unconditional
oscillation theorem were first published in:

- Leonard van Hemert, *Reflected-Packet Interactions in the Semilocal Weil
  Form: An Exact Zero Expansion and Unconditional Infinite Oscillation*,
  version 1.0.0, Zenodo (2026).
- Version DOI:
  [10.5281/zenodo.21512462](https://doi.org/10.5281/zenodo.21512462)
- Concept DOI:
  [10.5281/zenodo.21512461](https://doi.org/10.5281/zenodo.21512461)
- Source tag: `v1.0.0`
- Source commit: `aa7a6f8`
- Current historical repository head inspected during extraction:
  `4a9aaa888829acfa561c58f5890c3c265842160f`

The copied reflected-packet source records under
`research/source_records/` preserve the original notation and links as
historical snapshots. The paper itself resolves the historical pole-moment
notation collision by using

$$
P_h=\int_{\mathbb R}h(x)e^{x/2}\,dx.
$$

## Growth-criterion provenance

The boundedness and positive-definiteness criterion had appeared in the
combined repository `smoothed-zeta-spectral-kernels`, tag `v1.0.0`, commit
`26563b781bde2389564456b3e10a01f18cba73f6`.

The stronger exact exponential-strip theorem and its polynomial,
quantified-subexponential, and logarithmic-envelope corollaries were not in
that released paper. Their complete proof was reconstructed in the local
research record

`research/smoothed_stieltjes_20260723/agents/GROWTH_CRITERIA.md`

with source SHA-256

`26969ee8373ae63bb681ca41b5bdf2e470e90a1d6bb61ead454252ebd250d8ec`.

That exact record is preserved here as
`research/source_records/GROWTH_CRITERIA_PROOF.md`, together with two
independent analytic audit snapshots.

## Source-normalization provenance

The semilocal Weil normalization is reconstructed from the primary
mathematical sources cited in the paper:

- Connes and Consani, *Spectral triples and zeta-cycles* (2023),
  doi:10.4171/LEM/1049.
- Connes, Consani, and Moscovici, *Zeta Spectral Triples* (2025),
  arXiv:2511.22755.

Every prime power carries coefficient

$$
-(\log p)p^{-m/2}
=-\Lambda(p^m)(p^m)^{-1/2}.
$$

At finite semilocal scale, the cutoff is inclusive:
$p^m\le\lambda^2$, with no endpoint half weight.

## Rights

All copied and newly authored material is by the same stated author. Public
availability and provenance do not grant reuse rights. No license has been
added or inferred.
