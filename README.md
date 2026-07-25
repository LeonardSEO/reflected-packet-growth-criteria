# Reflected-Packet Weil Kernels

**Zero Expansions, Growth Criteria, and Infinite Oscillation**

Version 1.0.0 — Leonard van Hemert — 2026-07-25

> **This paper does not prove the Riemann hypothesis.**
>
> It proves fixed-packet scalar criteria that are equivalent to RH, but it
> does not prove that any criterion holds. It also proves an unconditional
> infinite-oscillation theorem for the frozen reflected-packet interaction.
> The work does not determine the parity of an actual semilocal ground state
> and proves no cross-parameter spectral convergence theorem.

## Main results

For one explicit real, even packet $h\in C_c^\infty(\mathbb R)$, define

$$
K_h=h*h,
\qquad
L_h(w)=\int_{-1}^{1}K_h(r)e^{wr}\,dr.
$$

The exact transform divisor is

$$
Z(L_h)=4\pi i\mathbb Z\setminus\{0\}.
$$

After the prime–pole and archimedean cancellations are carried out with
every prime power present, the complete reflected interaction is

$$
Q_h(y)=
\sum_{\rho}^{\mathrm{dist}}
m_\rho L_h\!\left(\rho-\frac12\right)
e^{2(\rho-1/2)y}.
$$

The paper proves, for every fixed $\kappa\ge0$,

$$
Q_h(y)=O(e^{\kappa y})
\quad\Longleftrightarrow\quad
\Re\rho\le\frac12+\frac{\kappa}{2}
\quad\text{for every nontrivial zero }\rho.
$$

Consequently RH is equivalent to boundedness, polynomial tail growth,
quantified subexponential tail growth, the precise envelope

$$
\log(1+|Q_h(y)|)=o(y),
$$

and continuous positive definiteness of $Q_h$. These are criteria, not an
RH proof.

Unconditionally, the centered arithmetic interaction, $Q_h$, and the
even-minus-odd splitting $\Delta_h=2Q_h$ take both strict signs arbitrarily
far to the right.

## Repository contents

- `paper/main.tex` — standalone LaTeX paper
- `paper/main.pdf` — compiled paper, when the build succeeds
- `paper/sections/` — paper sections
- `research/` — proof ledger, exact source snapshots, and internal audits
- `tests/` — structural and scope-regression tests
- `PROVENANCE.md` — source and prior-publication provenance
- `REPRODUCIBILITY.md` — clean build and validation instructions
- `EXTERNAL_REVIEW.md` — external review status
- `SHA256SUMS` — SHA-256 manifest for the recorded files

## Prior publication

The exact zero expansion and unconditional oscillation theorem were first
deposited as:

Leonard van Hemert, *Reflected-Packet Interactions in the Semilocal Weil
Form: An Exact Zero Expansion and Unconditional Infinite Oscillation*,
Zenodo, version 1.0.0 (2026),
[doi:10.5281/zenodo.21512462](https://doi.org/10.5281/zenodo.21512462).

The present paper adds the exact exponential strip theorem and the complete
growth and positive-definiteness criteria. See [PROVENANCE.md](PROVENANCE.md)
for the exact source ledger.

## Quick validation

```text
python3 -m unittest discover -s tests -v
shasum -a 256 -c SHA256SUMS
```

For the paper build, see [REPRODUCIBILITY.md](REPRODUCIBILITY.md).

## Rights

No license is granted. See [NOTICE](NOTICE).
