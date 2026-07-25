# Analytic audit 1: growth, Laplace poles, Montel, and classification

Date: 2026-07-24.

Files audited:

- `agents/GROWTH_MONTEL.md`;
- `GROUND_DIVISOR_DEPENDENCE.md`;
- the related dependency claims in `agents/GROUND_EQUATION_PROBE.md`
  and `agents/SAFE_DEFECT.md`;
- the prospective final classification.

## Verdict

\[
\boxed{
\begin{array}{ll}
\texttt{GROWTH\_MONTEL.md}:&\textbf{PASS},\\[2mm]
\text{conditional RH implication}:&\textbf{PASS},\\[2mm]
\text{classification G as presently worded}:&\textbf{FAIL},\\[2mm]
\text{audited principal classification}:&\textbf{I. INCONCLUSIVE}.
\end{array}}
\]

The analytic theorem is sound: full right-half-plane local boundedness
plus identification on one safe uniqueness set forces RH.  Neither
load-bearing input is proved.

The ground-divisor reports prove an exact dependency reduction and an
injectivity theorem for *equality* of transforms.  They do not prove the
impossibility assertion required by classification G.  In particular,
injectivity of the smoothed Cauchy transform does not imply a stable
inverse for convergent families and does not rule out a new semilocal
trace identity or a direct estimate of the transform.

## 1. Exponential-growth correspondence

Write

\[
w_\rho=\rho-\frac12,\qquad
c_\rho=m_\rho L_h(w_\rho).
\]

The report correctly establishes

\[
\sum_\rho^{\rm dist}|c_\rho|<\infty .
\tag{1.1}
\]

Uniform rapid decay of \(L_h(\sigma+it)\) for
\(-1/2\leq\sigma\leq1/2\), combined with
\(N_\zeta(T)=O(T\log T)\) with multiplicity, is sufficient for (1.1).
It also justifies local uniform convergence of the zero series and all
fixed real derivatives.

For

\[
F_Y(s)=\int_Y^\infty Q_h(y)e^{-2sy}\,dy,
\]

the domain derived from

\[
Q_h(y)=O(e^{\kappa y})
\]

is exactly

\[
\Re s>\frac{\kappa}{2}.
\tag{1.2}
\]

On compact subsets of that half-plane, the integral and every
\(s\)-derivative are dominated by \(y^je^{-\delta y}\).  Thus the
genuine transform is holomorphic there.

Initially, in the unconditional absolute-convergence region
\(\Re s>1/2\),

\[
F_Y(s)
=\frac12\sum_\rho^{\rm dist}
\frac{c_\rho e^{-2(s-w_\rho)Y}}{s-w_\rho}.
\tag{1.3}
\]

The factor \(1/2\) is correct.  The residue at \(s=w_{\rho_0}\) is

\[
\frac12m_{\rho_0}L_h(w_{\rho_0}).
\tag{1.4}
\]

The normally meromorphic right side of (1.3) is the meromorphic
continuation of the genuine transform.  If

\[
\Re\rho_0>\frac12+\frac{\kappa}{2},
\]

then \(w_{\rho_0}\) lies inside the holomorphy domain (1.2), while

\[
L_h(w_{\rho_0})\neq0
\]

by the exact packet divisor.  This gives a genuine contradiction,
without a rightmost-zero assumption.

Conversely, if

\[
\Re w_\rho\leq\frac{\kappa}{2}
\]

for every zero, (1.1) gives

\[
|Q_h(y)|
\leq e^{\kappa y}\sum_\rho|c_\rho|
\qquad(y\geq0).
\]

Therefore

\[
\boxed{
Q_h(y)=O(e^{\kappa y})
\iff
\Re\rho\leq\frac12+\frac{\kappa}{2}
\text{ for every }\rho .
}
\tag{1.5}
\]

This part passes without correction.

## 2. Polynomial, subexponential, and \(e^{o(y)}\) criteria

The following equivalences are correctly proved:

\[
\mathrm{RH}
\iff Q_h\text{ is bounded on one positive tail}
\iff Q_h\in L^\infty(\mathbb R),
\tag{2.1}
\]

\[
\mathrm{RH}
\iff
|Q_h(y)|\leq C(1+y)^A
\text{ eventually for some finite }A,
\tag{2.2}
\]

\[
\mathrm{RH}
\iff
\forall\varepsilon>0,\
|Q_h(y)|\leq C_\varepsilon e^{\varepsilon y}
\text{ eventually},
\tag{2.3}
\]

and

\[
\mathrm{RH}
\iff
\log(1+|Q_h(y)|)=o(y).
\tag{2.4}
\]

For an off-critical zero
\(\rho=1/2+\delta+i\gamma\), choose
\(\varepsilon<2\delta\) and apply (1.5).  Functional-equation symmetry
then treats the left half of the critical strip.  The quantified
condition (2.3), rather than an unspecified use of the word
“subexponential,” is essential.

The report also correctly avoids the ambiguous signed statement
\(Q_h=e^{o(y)}\).  Formula (2.4) is the appropriate version when the
function may change sign or vanish.

Under RH,

\[
\nu_h
=\sum_\gamma^{\rm dist}
m_{1/2+i\gamma}|\widehat h(\gamma)|^2\delta_\gamma
\]

is a finite positive symmetric measure.  Its Fourier transform, with
the frozen factor \(2\),

\[
Q_h(y)=\int e^{2ity}\,d\nu_h(t),
\]

is continuous and positive definite.  Conversely,
\(|Q_h(y)|\leq Q_h(0)\) for a positive-definite function, so the
boundedness criterion applies.  Multiplicities and zero packet weights
on the critical line cause no problem.

## 3. Laplace domains, factors, and residues

The audit finds the following complete factor ledger:

1. Auxiliary transform without the leading factor two:
   \[
   F_Y(s)=\int_Y^\infty Q_h(y)e^{-2sy}\,dy.
   \]
   Its zero pole residue is
   \[
   \frac12m_\rho L_h(w_\rho).
   \]

2. Frozen relative Stieltjes convention:
   \[
   2\int_Y^\infty e^{-2sy}Q_h(y)\,dy.
   \]
   Its zero pole residue is
   \[
   m_\rho L_h(w_\rho).
   \]

3. The deleted-free-zero correction is
   \[
   +\frac{M_h^2e^{-2sY}}s.
   \]
   Its only pole is at \(s=0\), on the boundary of
   \(D=\{\Re s>0\}\).

4. Unconditionally the arithmetic target is holomorphic on
   \[
   \Re s>\frac12,
   \]
   because every \(w_\rho\) has real part strictly between
   \(-1/2\) and \(1/2\).

At an off-critical zero with \(\Re\rho>1/2\),

\[
\operatorname*{Res}_{s=w_\rho}\mathcal S_{h,Y}(s)
=m_\rho L_h(w_\rho)\neq0.
\tag{3.1}
\]

The exponential numerator equals one at the pole.  A functional-equation
partner produces a pole at \(-w_\rho\), not at \(w_\rho\), so it cannot
cancel (3.1).  The multiplicity is aggregated into the nonzero residue
and creates no higher-order pole of \(\zeta'/\zeta\).

No factor, sign, domain, or residue correction is required.

## 4. Montel--Vitali and uniqueness-set argument

Let

\[
D=\{\Re s>0\},\qquad
D_{\rm safe}=\{\Re s>1/2\}.
\]

Assume:

1. every \(\mathcal S_{\lambda,Y}\) is holomorphic on \(D\);
2. the family is locally bounded on every compact subset of \(D\);
3. it converges pointwise to \(\mathcal S_{h,Y}\) on a set
   \(E\subset D_{\rm safe}\) having an accumulation point in
   \(D_{\rm safe}\).

The report's proof is correct:

- Montel supplies a locally uniformly convergent subsequence with
  holomorphic limit \(H\);
- full-family convergence on \(E\) gives
  \(H=\mathcal S_{h,Y}\) there;
- the meromorphic identity theorem makes them identical as meromorphic
  functions on connected \(D\);
- an off-critical zero would make the target have the nonremovable pole
  (3.1), contradicting holomorphy of \(H\);
- hence RH follows;
- after RH, the target is holomorphic throughout \(D\), and uniqueness
  of every cluster limit upgrades subsequential convergence to
  full local uniform convergence.

Thus

\[
\boxed{
\begin{gathered}
\{\mathcal S_{\lambda,Y}\}\text{ locally bounded on all of }D,\\
\mathcal S_{\lambda,Y}\to\mathcal S_{h,Y}
\text{ on one safe uniqueness set}
\end{gathered}
\Longrightarrow\mathrm{RH}.
}
\tag{4.1}
\]

The interval \([3/4,1]\) is sufficient.  Local uniform convergence on a
safe open set is stronger than necessary.  One point or any finite set
is insufficient.  The sharp general condition for the unrestricted
holomorphic class is an identification set with an accumulation point
inside \(D\).

Local boundedness must hold near every point of the full right
half-plane.  Compactness only on sets selected to avoid possible poles
would not support the argument.

## 5. Ground-divisor report: exact results that survive audit

The following statements pass:

1. For a locally finite integer divisor of polynomial count, the
   smoothed transform determines each packet-visible atom under exact
   equality:
   \[
   w_h(\tau_0)m(\tau_0)
   =
   \lim_{\varepsilon\downarrow0}
   \varepsilon e^{2\varepsilon Y}
   {\cal T}_{Y}\mu(\varepsilon+i\tau_0).
   \tag{5.1}
   \]

2. Equality of two transforms on a safe uniqueness set determines the
   weighted divisor \(w_h\mu\).

3. The transform is blind exactly at
   \[
   4\pi\mathbb Z\setminus\{0\}.
   \]

4. Expanding the currently tested ground equation leaves the nonlinear
   boundary quotient involving \(\phi_\lambda\).

5. The finite commutator reduction replaces the Ritz line by an odd
   reduced-resolvent vector which is projectively information-equivalent
   to it.

6. The divergent norms of the finite Dirichlet vectors block a naive
   passage of that finite rank-two identity to a bounded-operator
   identity at \(N=\infty\).

These are useful dependency and domain audits.  They show exactly why
the attempted ground-equation calculation has not proved safe-axis
identification.

## 6. Why classification G does not survive

Classification G asserts:

> The safe-axis identification cannot be proved without an uncontrolled
> cross-\(\lambda\) ground-vector or ground-divisor convergence input.

The current injectivity theorem is not such an impossibility theorem.
It concerns exact equality of transforms for a fixed divisor.  The
desired statement concerns convergence of a sequence or net of
transforms on an interior safe interval.

The inverse operation (5.1) approaches the boundary
\(\Re s=0\).  No uniform boundary control follows from convergence on
\([3/4,1]\).  Consequently:

- convergence of the smoothed transforms need not imply convergence of
  the full divisor or projective ground vector;
- the invisible lattice already prevents full divisor recovery;
- high-frequency atoms are strongly suppressed by the Schwartz weight;
- an exact semilocal trace identity could encode the visible divisor
  arithmetically without first proving ground-vector convergence;
- a direct estimate of the boundary quotient could establish the
  desired transform convergence without an independently supplied
  ground-divisor limit.

The reports themselves acknowledge the decisive limitations:

- their compact-support counterexamples are not semilocal ground
  states;
- they do not prove that safe-axis convergence fails for the semilocal
  family;
- they do not prove equivalence with full determinant or ground-state
  convergence;
- a distributional infinite commutator identity is not excluded.

The sentence in `GROUND_DIVISOR_DEPENDENCE.md` asserting that no exact
replacement can eliminate the active divisor without retaining
“equivalent visible-divisor information” is defensible only as an
information-content statement about exact equality.  It must not be
promoted to an obstruction to convergence or to all possible
source-derived estimates.

Likewise, calling convergence on the safe interval “ground-divisor
convergence in a Hausdorff topology” merely names the topology induced
by the desired transform functionals.  It does not supply an
independent obstruction; otherwise the conclusion would restate the
missing estimate as its own prerequisite.

## 7. Required classification correction

None of A--H is established:

- normality is open;
- safe-axis defect convergence is open;
- no infinite defect elimination is proved;
- no divergence or failure of normality is proved;
- no impossibility theorem establishes G;
- no equivalence with full determinant or spectral convergence
  establishes H.

Therefore the principal classification surviving this audit is

\[
\boxed{\textbf{I. INCONCLUSIVE}.}
\]

The strongest theorem to report remains the conditional implication
(4.1), together with the exact growth criteria and the exact
source-boundary dependency formula.  The first two unresolved estimates
remain:

\[
\sup_{\lambda\in\Lambda}\sup_{s\in K}
|\mathcal S_{\lambda,Y}(s)|<\infty
\qquad(K\Subset D),
\tag{7.1}
\]

and

\[
\sup_{s\in[3/4,1]}
|\mathcal D_{\lambda,Y}^{\rm spec-arith}(s)|
\longrightarrow0.
\tag{7.2}
\]

They are route-specific and presently unclassified.  Their conjunction
is sufficient for RH, but neither estimate separately, nor their
conjunction, has been proved equivalent to RH or stronger than RH.

## 8. Corrections required in the final synthesis

1. Preserve `GROWTH_MONTEL.md` as a passed conditional theorem.
2. State explicitly that the factor-\(2\) target has the full residue,
   while the auxiliary transform has the half residue.
3. State that a safe interval is a uniqueness set, not that one point
   suffices.
4. Do not classify the exact dependency ledger as a convergence
   obstruction.
5. Replace prospective classification G by I unless an additional
   theorem proves genuine impossibility or instability for the actual
   semilocal family.
6. Describe the ground-divisor conclusion narrowly:
   current ground-equation and finite-commutator manipulations retain
   the packet-visible divisor information and do not prove (7.2).
