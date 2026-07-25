# Proof ledger

## Frozen inputs

1. Fourier transform:
   \[
   \widehat f(z)=\int_{\mathbb R}f(x)e^{-izx}\,dx.
   \]
2. Packet:
   \[
   a_n=2^{-n-1},\quad
   g=*_{n\ge1}(2a_n)^{-1}\mathbf1_{[-a_n,a_n]},\quad
   h=g/\|g\|_2.
   \]
3. Kernel and transform:
   \[
   K_h=h*h,\qquad
   L_h(w)=\int_{-1}^1K_h(r)e^{wr}\,dr.
   \]
4. Zero sums are over distinct nontrivial zeros, with exact multiplicity
   \(m_\rho\) written once.
5. The full prime-power measure is
   \[
   d\Psi=\sum_{n\ge2}\Lambda(n)\delta_n.
   \]

## Load-bearing chain

### Packet divisor

The normally convergent product

\[
L_h(w)=\|g\|_2^{-2}
\prod_{n\ge1}
\left(\frac{\sinh(2^{-n-1}w)}{2^{-n-1}w}\right)^2
\]

has divisor

\[
Z(L_h)=4\pi i\mathbb Z\setminus\{0\}.
\]

Therefore all off-critical zeros are visible.

### Exact interaction

The pole and continuous prime main terms are combined before estimation.
The base-1 Stieltjes primitive is \(\psi(x)-(x-1)\), eliminating a spurious
endpoint delta. The contour formula gives nontrivial and trivial zero
series. The real-place series cancels the complete trivial-zero series and
the residual pole moment. This yields the zero-only \(Q_h\).

### Convergence

Rapid vertical decay of \(L_h\) plus von Mangoldt zero counting gives
absolute summability of

\[
m_\rho L_h(\rho-\tfrac12)
\]

and of the differentiated coefficient sums. This justifies the canonical
real \(C^\infty\) extension and all termwise real derivatives.

### Growth theorem

The tail Laplace transform is genuinely holomorphic in
\(\Re s>\kappa/2\) under an \(O(e^{\kappa y})\) bound. Its normally
meromorphic continuation has a nonzero residue at every off-line zero.
This excludes such a zero from that half-plane without selecting a
rightmost zero. The reverse implication is the direct absolutely convergent
zero-series estimate.

### Positive definiteness

Under RH, \(L_h(i\gamma)=|\widehat h(\gamma)|^2\ge0\), producing a finite
positive symmetric measure. Conversely, a two-point Gram determinant
implies boundedness, which invokes the already proved scalar criterion.

### Oscillation

Conrey's theorem provides enough simple critical-line zeros that infinitely
many avoid the packet's \(O(T)\)-sized invisible lattice. Their genuine
nonreal transform poles, together with the self-contained Landau lemma,
exclude either eventual sign for the centered and complete interactions.

## Scope locks

- no RH assumption in the exact expansion or oscillation theorem;
- no simplicity assumption in the growth or positive-definiteness criteria;
- no inference from finite numerical data;
- no physical overlapping-packet claim for \(y\le1/2\);
- no actual-ground-state parity claim;
- no cross-parameter determinant or spectral convergence claim.
