# Analytic audit 3: growth, Laplace domains, Montel uniqueness, and the status of visible-divisor injectivity

Date: 2026-07-24.

Audited gate: `../FROZEN_SPECIFICATION.md`.

Reports checked:

- `../agents/GROWTH_MONTEL.md`;
- `../agents/SAFE_ARITHMETIC.md`;
- `../agents/INFINITE_NORMALITY.md`;
- `../GROUND_DIVISOR_DEPENDENCE.md`;
- `RECONSTRUCTION_1.md` through `RECONSTRUCTION_5.md`.

This is an analytic audit.  It does not infer a cross-\(\lambda\)
operator estimate from the scalar formulas.

## 1. Verdict

\[
\boxed{\textbf{PASS: the scalar growth criteria and conditional
Montel--pole implication are correct.}}
\]

\[
\boxed{\textbf{FAIL: static visible-divisor injectivity, by itself,
does not justify the literal universal assertion in classification G.}}
\]

The exact fixed-divisor recovery theorem is valid.  Its inverse uses a
boundary limit and is discontinuous for the compact-open topology in
which the Stieltjes transforms are meant to converge.  It therefore
does not prove that safe-axis convergence requires atomwise divisor,
projective ground-vector, or full determinant convergence.  Combined
with the source quotient and finite commutator formulas, it proves that
the two audited algebraic elimination attempts retain ground
information; it does not exclude a direct semilocal estimate of the
smoothed transform.

Under the literal wording

> safe-axis identification cannot be proved without an uncontrolled
> cross-\(\lambda\) ground-vector or ground-divisor convergence input,

classification G is not proved.  The strict classification supported
by the present analytic results is therefore

\[
\boxed{\textbf{I. INCONCLUSIVE}.}
\]

If G is deliberately redefined to mean only the narrower bookkeeping
statement that the current exact ledger still contains the weighted
active-divisor transform, then that narrower statement is true, but it
is not an impossibility theorem and must be qualified accordingly.

## 2. Zero-series convergence and visibility

Write

\[
D=\{s:\Re s>0\},\qquad
w_\rho=\rho-\frac12,\qquad
c_\rho=m_\rho L_h(w_\rho).
\tag{2.1}
\]

The packet product is

\[
L_h(w)
=\|g\|_2^{-2}
\prod_{n\ge1}
\left(
\frac{\sinh(2^{-n-1}w)}
{2^{-n-1}w}
\right)^2.
\tag{2.2}
\]

The tail product converges normally because
\(\sum_n2^{-2n-2}<\infty\).  Its exact divisor is

\[
Z(L_h)=4\pi i\mathbb Z\setminus\{0\},
\qquad
\operatorname{ord}_{4\pi ik}L_h
=2(v_2(|k|)+1).
\tag{2.3}
\]

Thus

\[
\boxed{\Re w\ne0\Longrightarrow L_h(w)\ne0.}
\tag{2.4}
\]

Since \(K_h\in C_c^\infty([-1,1])\), repeated integration by parts
gives, uniformly for \(|\sigma|\le1/2\),

\[
L_h(\sigma+it)=O_{h,A}((1+|t|)^{-A})
\tag{2.5}
\]

for every \(A\).  The standard count
\(N_\zeta(T)=O(T\log T)\), with multiplicity, therefore gives

\[
\sum_\rho |c_\rho|<\infty.
\tag{2.6}
\]

Consequently

\[
Q_h(y)=\sum_\rho c_\rho e^{2w_\rho y}
\tag{2.7}
\]

and every fixed real derivative converge absolutely and locally
uniformly on \(\mathbb R\).  Conjugation and functional-equation
symmetry make the resulting function real and even.  These
convergence assertions used in `GROWTH_MONTEL.md` pass.

The contour reconstruction preceding (2.7) also has the correct
singularities:

\[
s=\rho-\frac12,\qquad s=-2n-\frac12,
\tag{2.8}
\]

and the real-place series cancels the complete trivial-zero series,
including the residual \(n=0\) pole term.  No pole, gamma, or
trivial-zero term remains in (2.7).

## 3. Exact exponential-growth correspondence

### Theorem 3.1

For every \(\kappa\ge0\),

\[
\boxed{
Q_h(y)=O(e^{\kappa y})\quad(y\to+\infty)
\iff
\Re\rho\le\frac12+\frac{\kappa}{2}
\quad\text{for every nontrivial zero }\rho.
}
\tag{3.1}
\]

### Proof audit

Assume the growth bound from some \(Y_0\) onward and define

\[
F_{Y_0}(s)
=\int_{Y_0}^{\infty}Q_h(y)e^{-2sy}\,dy.
\tag{3.2}
\]

On each compact subset of

\[
\Re s>\frac{\kappa}{2},
\tag{3.3}
\]

the integrand and all \(s\)-derivatives have a common integrable
majorant.  Thus (3.2) is genuinely holomorphic there.

Initially, for \(\Re s>1/2\), Tonelli and (2.6) give

\[
F_{Y_0}(s)
=\frac12
\sum_\rho
\frac{
c_\rho e^{-2(s-w_\rho)Y_0}
}{
s-w_\rho
}.
\tag{3.4}
\]

The factor \(1/2\) is forced by

\[
\int_{Y_0}^{\infty}e^{-2(s-w)y}\,dy
=\frac{e^{-2(s-w)Y_0}}{2(s-w)}.
\tag{3.5}
\]

The series in (3.4) is normally meromorphic.  At a distinct zero
\(\rho_0\), after its multiplicity has been aggregated, its residue is

\[
\operatorname*{Res}_{s=w_{\rho_0}}F_{Y_0}^{\rm mer}(s)
=\frac12m_{\rho_0}L_h(w_{\rho_0}).
\tag{3.6}
\]

If

\[
\Re\rho_0>\frac12+\frac{\kappa}{2},
\tag{3.7}
\]

then \(w_{\rho_0}\) lies in the genuine holomorphy domain (3.3), and
(2.4) makes (3.6) nonzero.  Equality in the initial overlap and
meromorphic uniqueness contradict genuine holomorphy at that point.
This treats every offending zero separately and uses no rightmost
zero.

Conversely, the zero-location bound in (3.1) and (2.6) give, for
\(y\ge0\),

\[
|Q_h(y)|
\le e^{\kappa y}\sum_\rho|c_\rho|.
\tag{3.8}
\]

This proves (3.1).  Cancellation among zeros having equal real part is
irrelevant because the forward proof isolates their distinct complex
pole locations.  Multiplicity only scales a nonzero residue.

Verdict on Theorem 3.1: **PASS**.

## 4. Polynomial and subexponential criteria

The following statements are each equivalent to RH:

1. boundedness on one positive tail;
2. global boundedness;
3. polynomial growth of some finite order on one positive tail;
4. quantified subexponential growth
   \[
   \forall\varepsilon>0\quad
   |Q_h(y)|\le C_\varepsilon e^{\varepsilon y}
   \quad(y\ge Y_\varepsilon);
   \tag{4.1}
   \]
5. the unambiguous signed-function formulation
   \[
   \log(1+|Q_h(y)|)=o(y);
   \tag{4.2}
   \]
6. continuity and positive definiteness on \(\mathbb R\).

Indeed, polynomial growth implies (4.1).  If a zero has
\(\Re\rho=1/2+\delta\), choose
\(\varepsilon<2\delta\) and apply Theorem 3.1.  Functional-equation
symmetry then rules out zeros to the left as well.  Conversely RH makes
every exponential unimodular and (2.6) gives a global bound.

Conditions (4.1) and (4.2) are equivalent by taking logarithms and
then letting the chosen exponential rate tend to zero.  The notation
\(Q_h=e^{o(y)}\) should not be used literally because \(Q_h\) is
signed and may vanish.

Under RH,

\[
\nu_h
=\sum_\gamma^{\rm dist}
m_{1/2+i\gamma}|\widehat h(\gamma)|^2\delta_\gamma
\tag{4.3}
\]

is a finite positive symmetric measure, and

\[
Q_h(y)=\int_{\mathbb R}e^{2ity}\,d\nu_h(t).
\tag{4.4}
\]

Thus \(Q_h\) is continuous and positive definite.  Conversely,
positive definiteness gives

\[
|Q_h(y)|\le Q_h(0),
\tag{4.5}
\]

so the boundedness criterion applies.

Verdict on all polynomial, quantified-subexponential, logarithmic, and
positive-definiteness criteria: **PASS**.

## 5. Domain and residue ledger

The domains must be distinguished as follows.

| Object | Genuine initial domain | Continuation/status |
|---|---|---|
| \(F_Y(s)=\int_Y^\infty Q_h(y)e^{-2sy}dy\), unconditionally | \(\Re s>1/2\) | normally meromorphic through \(\mathbb C\) via the zero series |
| \(F_Y\) under \(Q_h=O(e^{\kappa y})\) | \(\Re s>\kappa/2\) | genuinely holomorphic there |
| \(\mathcal S_{h,Y}\), including the factor \(2\) and deleted mode | \(\Re s>1/2\) as a transformed physical formula | meromorphic through \(\mathbb C\); holomorphic on \(\Re s>1/2\); under RH holomorphic on \(D\) |
| Euler/prime-power representation | \(\Re(s+1/2)>1\), i.e. \(\Re s>1/2\) | used only in that absolute-convergence half-plane before continuation |
| each \(\mathcal S_{\lambda,Y}\) | \(D\) | genuinely holomorphic on \(D\) from the separately convergent smoothed divisors |
| \(\mathcal A_{\lambda,Y}=L_\lambda L_h(s)/(e^{sL_\lambda}-1)\) | \(D\) | holomorphic on \(D\); possible continuation poles lie on \(\Re s=0\) |
| \(\mathcal T_Y\mu\) for a polynomial-count divisor | \(D\) | holomorphic on \(D\), with a meromorphic atomic continuation and boundary poles at \(s=i\tau\) |

The arithmetic target is

\[
\mathcal S_{h,Y}(s)
=
\sum_\rho
\frac{
c_\rho e^{-2(s-w_\rho)Y}
}{
s-w_\rho
}
+
\frac{M_h^2e^{-2sY}}s.
\tag{5.1}
\]

Its residue at an off-critical pole is

\[
\boxed{
\operatorname*{Res}_{s=w_{\rho_0}}\mathcal S_{h,Y}(s)
=m_{\rho_0}L_h(w_{\rho_0}).
}
\tag{5.2}
\]

This is the full residue.  The factor \(1/2\) belongs only to the
auxiliary transform (3.2), which lacks the leading factor \(2\).  The
deleted-zero correction has residue \(M_h^2\) at the boundary point
\(s=0\), and it cannot cancel an off-critical pole.  A
functional-equation partner is located at \(-w_{\rho_0}\), not at
\(w_{\rho_0}\).  Distinct zeros do not share a pole; multiplicity is
already aggregated.

Changing the tail threshold changes \(F_Y\) by a finite-interval
integral, which is entire in \(s\), so it cannot change any residue.

Verdict on all audited domains, the factor \(2\), and residues:
**PASS**.

## 6. Safe arithmetic ledger

The analytic signs and domains in `SAFE_ARITHMETIC.md` pass:

\[
\mathcal A_{\lambda,Y}(s)
=\frac{L_\lambda L_h(s)}{e^{sL_\lambda}-1},
\qquad L_\lambda\ge2Y+1,
\tag{6.1}
\]

and deleting the reference \(j=0\) mode forces the relative correction

\[
+\frac{M_h^2e^{-2sY}}s.
\tag{6.2}
\]

Every retained \(p^m\le\lambda^2\), endpoint included, occurs with
coefficient

\[
(\log p)p^{-m(s+1/2)}.
\tag{6.3}
\]

For omitted prime powers,

\[
R_{\lambda,h,Y}^{\rm prime}(s)
=-L_h(s)\sum_{n>\lambda^2}
\frac{\Lambda(n)}{n^{s+1/2}}.
\tag{6.4}
\]

On \(I=[3/4,1]\), both this tail and (6.1) tend uniformly to zero.
Therefore

\[
\mathcal S_{\lambda,Y}-\mathcal S_{h,Y}
=
\mathcal D_{\lambda,Y}^{\rm spec-arith}
-\mathcal A_{\lambda,Y}
-R_{\lambda,h,Y}^{\rm prime}
\tag{6.5}
\]

has exactly one uncontrolled safe-axis term, the neutral
spectral--arithmetic defect.

Verdict: **PASS**, with no implication that the defect is small.

## 7. Montel, Vitali, uniqueness sets, and pole exclusion

Assume:

1. each \(\mathcal S_{\lambda,Y}\) is holomorphic on \(D\);
2. the family is locally bounded on every compact subset of \(D\);
3. for every point of a set
   \(E\subset\{\Re s>1/2\}\) having an accumulation point in that
   half-plane,
   \[
   \mathcal S_{\lambda,Y}(s)\to\mathcal S_{h,Y}(s).
   \tag{7.1}
   \]

Take any sequence \(\lambda_n\to\infty\).  Montel gives a subsequence
converging locally uniformly on \(D\) to \(H\in\mathcal O(D)\).
Equation (7.1) gives \(H=\mathcal S_{h,Y}\) on \(E\).  The meromorphic
identity theorem then identifies them as meromorphic functions
throughout the connected domain \(D\).

If RH fails, functional-equation symmetry supplies a zero with
\(\Re\rho_0>1/2\).  Formula (5.2) gives a nonremovable pole of the
arithmetic target at \(w_{\rho_0}\in D\), whereas \(H\) is holomorphic
there.  This is impossible.  Hence RH follows.

After RH, all zero-series poles and the deleted-mode pole lie on
\(\Re s=0\), so the target is holomorphic on \(D\).  Every Montel
cluster limit is the same.  A standard subsequence contradiction then
gives local uniform convergence of the full cofinal family.

The interval \(I=[3/4,1]\) is therefore more than sufficient.  Any set
with an interior accumulation point suffices.  One point, or any
finite set, does not suffice for the unrestricted holomorphic class:
alternating between \(0\) and a nonzero holomorphic function vanishing
on that finite set gives a locally bounded counterexample.

This is equally the specialized Vitali--Porter argument.  Local
boundedness must hold near every unknown candidate pole in all of
\(D\), not merely on compacta selected to avoid such points.

Verdict on the conditional Montel/Vitali and pole contradiction:
**PASS**.

## 8. Static visible-divisor recovery

For a locally finite pure-point divisor \(\mu\) with polynomial
counting growth, put

\[
\mathcal T_Y\mu(s)
=\int_{\mathbb R}
\frac{w_h(t)e^{-2(s-it)Y}}{s-it}\,d\mu(t).
\tag{8.1}
\]

Schwartz decay makes \(w_h\mu\) finite.  At an atom \(\tau_0\),

\[
\boxed{
w_h(\tau_0)\mu(\{\tau_0\})
=
\lim_{\varepsilon\downarrow0}
\varepsilon e^{2\varepsilon Y}
\mathcal T_Y\mu(\varepsilon+i\tau_0).
}
\tag{8.2}
\]

The selected atom contributes exactly the left side.  Local finiteness
separates every other atom by a punctured gap, and the remaining
weighted total mass is finite, so its scaled contribution is
\(O(\varepsilon)\).

Therefore equality of two transforms on a uniqueness set determines
all multiplicities except at

\[
Z(w_h)=4\pi\mathbb Z\setminus\{0\}.
\tag{8.3}
\]

Verdict on this fixed-parameter injectivity theorem: **PASS**.

## 9. Why the injectivity theorem does not prove classification G

Formula (8.2) approaches the boundary \(\Re s=0\).  Compact-open
convergence inside \(D\), including uniform convergence on the frozen
safe interval, gives no bound uniform in
\(\varepsilon\downarrow0\).  Thus atom recovery cannot be interchanged
with the cross-\(\lambda\) limit.

For a concrete stability counterexample, take visible
\(\tau_n\to\tau\), with \(\tau_n\ne\tau\).  Then

\[
\mathcal T_Y\delta_{\tau_n}
\longrightarrow
\mathcal T_Y\delta_\tau
\quad\text{locally uniformly on }D,
\tag{9.1}
\]

but

\[
\delta_{\tau_n}(\{\tau\})=0,
\qquad
\delta_\tau(\{\tau\})=1.
\tag{9.2}
\]

Likewise, if visible \(t_n\to\infty\), then

\[
\mathcal T_Y\delta_{t_n}\to0
\quad\text{locally uniformly on }D
\tag{9.3}
\]

by the rapid decay of \(w_h(t_n)\), although every raw divisor has one
unit of mass.

Consequently transform convergence is strictly weaker than:

- atomwise divisor convergence;
- total-variation divisor convergence;
- projective ground-vector convergence;
- full determinant convergence.

An injective observable can still admit a direct estimate without a
stable estimate for its inverse.  The exact source quotient proves
that one weak-equation test has not removed the ground state.  The
finite odd-reduced-resolvent formula proves that one finite commutator
reparameterizes the projective ground line and lacks a justified
bounded-operator infinite passage.  Neither theorem excludes a direct
weighted trace estimate, a distributional identity, or a
semilocal-specific cancellation for the transform itself.

Therefore the exact visible-divisor theorem is a **static theorem and
dependency ledger**, not a universal ground-divisor-convergence
necessity theorem.  It supports classification G only under a narrowed
meaning not stated literally in the classification list.  Under the
printed wording, this analytic audit supports classification I.

## 10. Exact unresolved statements

Normality still requires, for every \(K\Subset D\),

\[
\boxed{
\sup_{\lambda\in\Lambda}\sup_{s\in K}
\left|
\int_0^\infty
\bigl(g_{s,Y}'(t)-g_{s,Y}'(-t)\bigr)
\mathfrak X_\lambda(t)\,dt
\right|<\infty.
}
\tag{10.1}
\]

Safe-axis identification still requires

\[
\boxed{
\sup_{s\in[3/4,1]}
\left|
\mathcal D_{\lambda,Y}^{\rm spec-arith}(s)
\right|\longrightarrow0.
}
\tag{10.2}
\]

Neither statement is proved for the genuine semilocal family, and
neither is proved false.  They are route-specific and presently
unclassified; neither is known here to be RH-equivalent or stronger
than RH.  Their conjunction is sufficient for RH by Section 7, but the
reverse implication is not established.

