# Fixed-packet growth and positive-definiteness criteria

Date: 2026-07-23.

Status: **proved RH-equivalence theorem for the one frozen packet \(h\)**.
This is an equivalence, not a proof of RH.

## 1. Source gate and logical scope

The controlling source is
[`../FROZEN_SPECIFICATION.md`](../FROZEN_SPECIFICATION.md).  In
particular, its packet, Fourier sign, factor-two Laplace convention, and
ordinary absolute zero summation are not changed here.

The zero-only cancellation is independently checked against the permitted
audited chain

- [`../../smoothed_positive_kernel_20260723/FROZEN_SPECIFICATION.md`](../../smoothed_positive_kernel_20260723/FROZEN_SPECIFICATION.md);
- [`../../reflected_packet_arithmetic_20260723/MAIN_THEOREM.md`](../../reflected_packet_arithmetic_20260723/MAIN_THEOREM.md).

The latter is an audited source of the former.  It shows separately that the
arithmetic interaction contains the nontrivial-zero series plus the complete
trivial-zero series, while the archimedean and residual pole sectors are the
negative of that same trivial-zero series.  Thus those sectors cancel before
the kernel below is declared.

There is one notation trap.  In the current Stieltjes phase,

\[
M_h=\int_{\mathbb R}h(x)\,dx,\qquad L_h(0)=M_h^2.
\]

The older reflected-packet calculation used the symbol \(M_h\) for the
different pole moment \(\int h(x)e^{x/2}\,dx\).  No occurrence of that older
symbol is transported into this proof.  The current \(M_h^2\) occurs only in
the deleted-zero correction to the full Stieltjes target and is not needed
for any growth implication.

Everything below is scalar and fixed-\(h\).  No \(\lambda\), finite active
operator, reference operator, determinant, counting shift, limiting ground
vector, or cross-\(\lambda\) estimate occurs.

## 2. Reconstruction of \(L_h\) and its exact divisor

Put

\[
a_n=2^{-n-1},\qquad
b_{a_n}(x)=\frac{\mathbf 1_{[-a_n,a_n]}(x)}{2a_n},\qquad
g=*_{n\geq1}b_{a_n},\qquad h=\frac{g}{\|g\|_2},
\]

\[
K_h=h*h,\qquad
L_h(w)=\int_{-1}^{1}K_h(r)e^{wr}\,dr.
\]

With the frozen Fourier convention,

\[
\widehat b_a(z)=\frac{\sin(az)}{az}.
\]

Since \(\widehat{K_h}=\widehat h^{\,2}\) and
\(L_h(w)=\widehat{K_h}(iw)\),

\[
\boxed{
L_h(w)=\|g\|_2^{-2}
\prod_{n\geq1}
\left(\frac{\sinh(a_nw)}{a_nw}\right)^2 .
}
\tag{2.1}
\]

For a compact set \(C\subset\mathbb C\),

\[
\frac{\sinh(a_nw)}{a_nw}=1+O_C(a_n^2)
\quad (w\in C),
\qquad
\sum_{n\geq1}a_n^2<\infty.
\tag{2.2}
\]

Consequently the tail of (2.1) converges locally uniformly to a
nowhere-zero holomorphic function wherever none of its individual factors
vanishes.  Hence the infinite product introduces no zeros beyond the factor
zeros.

The unsquared factor indexed by \(n\) vanishes precisely when

\[
a_nw=\pi i\ell,\qquad
\ell\in\mathbb Z\setminus\{0\},
\]

or

\[
w=2^{n+1}\pi i\ell.
\tag{2.3}
\]

The union of these lattices is the first lattice
\(4\pi i\mathbb Z\setminus\{0\}\).  At \(w=4\pi ik\), the factor indexed by
\(n\) vanishes exactly when

\[
2^{n-1}\mid k,
\]

so precisely

\[
n=1,\ldots,v_2(|k|)+1
\]

contribute.  Every zero of \(\sinh\) is simple and each factor in (2.1) is
squared.  Therefore

\[
\boxed{
Z(L_h)=4\pi i\mathbb Z\setminus\{0\},\qquad
\operatorname{ord}_{4\pi ik}L_h
=2\bigl(v_2(|k|)+1\bigr).
}
\tag{2.4}
\]

In particular,

\[
\boxed{\Re w\ne0\ \Longrightarrow\ L_h(w)\ne0.}
\tag{2.5}
\]

On the imaginary axis the autocorrelation identity gives

\[
\boxed{L_h(it)=|\widehat h(t)|^2\geq0.}
\tag{2.6}
\]

These two packet-specific properties are respectively the visibility input
for the converse and the positivity input under RH.

## 3. Exact zero-only kernel

Let \(\rho\) range over the distinct nontrivial zeros of \(\zeta\), and let
\(m_\rho\) be the exact multiplicity.  Write

\[
w_\rho=\rho-\frac12,\qquad
c_\rho=m_\rho L_h(w_\rho).
\tag{3.1}
\]

The audited reflected-packet calculation first gives, for \(y>1/2\),

\[
\mathcal I_h(y)
=
\sum_\rho^{\mathrm{dist}}
c_\rho e^{2w_\rho y}
+
\sum_{n\geq1}
L_h\left(2n+\frac12\right)e^{-(4n+1)y}.
\tag{3.2}
\]

Its archimedean plus residual pole sector is exactly the negative of the
second series in (3.2).  The complete interaction is consequently

\[
\boxed{
Q_h(y)=
\sum_\rho^{\mathrm{dist}}
m_\rho L_h\left(\rho-\frac12\right)
e^{2(\rho-1/2)y}.
}
\tag{3.3}
\]

Thus no pole, gamma, or trivial-zero term remains hidden in \(Q_h\).
If the Fourier--Mellin calculation is written initially with
\(e^{-2w_\rho y}\), reindex the complete zero multiset by
\(\rho\mapsto1-\rho\) and use the evenness of \(L_h\); this gives (3.3)
with the frozen positive phase.

The frozen rapid vertical decay

\[
L_h(\sigma+it)=O_{h,A}\bigl((1+|t|)^{-A}\bigr)
\tag{3.4}
\]

uniformly on bounded real parts, together with
\(N_\zeta(T)=O(T\log T)\) with multiplicity, implies

\[
\boxed{
A_0:=\sum_\rho^{\mathrm{dist}}|c_\rho|<\infty.
}
\tag{3.5}
\]

For example, sum (3.4) over dyadic ordinate blocks and choose \(A>2\).
After \(j\) real derivatives, choose \(A>j+2\).  This proves ordinary
absolute and locally uniform convergence of (3.3) and each fixed real
derivative.

The symmetries \(\rho\mapsto\overline\rho\) and
\(\rho\mapsto1-\rho\), together with
\(L_h(\overline w)=\overline{L_h(w)}\) and \(L_h(-w)=L_h(w)\), make
\(Q_h\) real, even, and \(C^\infty\) on \(\mathbb R\).  Formula (3.3) is
the physical interaction for \(y>1/2\) and its canonical zero-series
extension elsewhere.  No claim of an entire extension in the complex
\(y\)-plane is made.

## 4. Complete theorem

Fix any \(Y_0>1/2\).  For the single packet above, the following statements
are equivalent.

1. **RH:** every nontrivial zero of \(\zeta\) has real part \(1/2\).

2. **Bounded positive tail:** there is a constant \(C\) such that

   \[
   |Q_h(y)|\leq C\qquad(y\geq Y_0).
   \tag{4.1}
   \]

3. **Global boundedness:** \(Q_h\in L^\infty(\mathbb R)\).

4. **Polynomial positive-tail growth:** for some
   \(C>0\) and \(A\geq0\),

   \[
   |Q_h(y)|\leq C(1+y)^A\qquad(y\geq Y_0).
   \tag{4.2}
   \]

5. **The meaningful \(e^{o(y)}\) upper-growth condition:**

   \[
   \boxed{
   \lim_{y\to+\infty}
   \frac{\log(1+|Q_h(y)|)}{y}=0.
   }
   \tag{4.3}
   \]

6. **Quantified subexponential positive-tail growth:**

   \[
   \boxed{
   \forall\varepsilon>0\ \exists C_\varepsilon<\infty\
   \forall y\geq Y_0:\quad
   |Q_h(y)|\leq C_\varepsilon e^{\varepsilon y}.
   }
   \tag{4.4}
   \]

7. **Positive definiteness on \(\mathbb R\):** for every
   \(n\), every \(c_1,\ldots,c_n\in\mathbb C\), and every
   \(y_1,\ldots,y_n\in\mathbb R\),

   \[
   \sum_{j,k=1}^n
   \overline{c_j}c_kQ_h(y_k-y_j)\geq0.
   \tag{4.5}
   \]

Continuity need not be added to item 7: Section 3 already proves
\(Q_h\in C^\infty(\mathbb R)\).

The notation \(Q_h(y)=e^{o(y)}\), read literally, is not a suitable
statement for a signed function which may vanish.  Item 5 is the precise
modulus-envelope interpretation used in this theorem.  Thus the literal
wording is rejected as ambiguous; the precise condition (4.3) is proved
RH-equivalent.

The engine behind all the converse implications is the following sharper
statement.

### Exponential-strip lemma

For every fixed \(\kappa\geq0\),

\[
\boxed{
Q_h(y)=O(e^{\kappa y})\quad(y\to+\infty)
\quad\Longleftrightarrow\quad
\zeta(\rho)\ne0
\ \text{whenever}\
\Re\rho>\frac12+\frac{\kappa}{2}.
}
\tag{4.6}
\]

The strict inequality at the boundary is intentional.

## 5. Tail transform, normal continuation, and residues

Choose \(Y\geq Y_0\).  The auxiliary transform in the frozen specification
is

\[
F_Y(s)=\int_Y^\infty e^{-2sy}Q_h(y)\,dy.
\tag{5.1}
\]

If \(\Re s>1/2\), then
\(-1/2<\Re w_\rho<1/2\), and Tonelli--Fubini follows from
(3.5):

\[
\begin{aligned}
\sum_\rho |c_\rho|
\int_Y^\infty
e^{-2(\Re s-\Re w_\rho)y}\,dy
&\leq
\frac{e^{-2(\Re s-1/2)Y}}
{2(\Re s-1/2)}
\sum_\rho|c_\rho|\\
&<\infty.
\end{aligned}
\tag{5.2}
\]

Termwise integration gives

\[
\boxed{
F_Y(s)
=\frac12
\sum_\rho^{\mathrm{dist}}
\frac{
c_\rho e^{-2(s-w_\rho)Y}
}{
s-w_\rho
},
\qquad \Re s>\frac12.
}
\tag{5.3}
\]

The factor \(1/2\) is forced by

\[
\int_Y^\infty e^{-2(s-w)y}\,dy
=\frac{e^{-2(s-w)Y}}{2(s-w)}.
\tag{5.4}
\]

Let \(G_Y(s)\) denote the right side of (5.3) on its maximal meromorphic
domain.  It is normally meromorphic on \(\mathbb C\).  Indeed, on a fixed
compact set the exponential factors have uniformly bounded modulus because
\(-1/2<\Re w_\rho<1/2\); only finitely many zero ordinates are bounded;
for the remaining terms \(|s-w_\rho|^{-1}\leq1\); and (3.5) is a
Weierstrass majorant.

At a distinct zero \(\rho_0\) with \(c_{\rho_0}\ne0\),

\[
\boxed{
\operatorname*{Res}_{s=w_{\rho_0}}G_Y(s)
=\frac12c_{\rho_0}
=\frac12m_{\rho_0}
L_h\left(\rho_0-\frac12\right).
}
\tag{5.5}
\]

The exponential in (5.3) equals \(1\) at its pole.  A zeta zero of
multiplicity \(m_{\rho_0}\) still produces a simple transform pole:
multiplicity scales the residue rather than the pole order.  Distinct zeta
zeros have distinct \(w_\rho\), so they cannot cancel the local principal
part.  Normal convergence makes the sum of all other terms holomorphic in a
neighborhood of \(w_{\rho_0}\).

There are two Laplace normalizations in the frozen gate.  Formula (5.5)
belongs to the unscaled auxiliary transform \(F_Y\).  The factor-two
transform satisfies, initially,

\[
\mathcal L_{2,Y}[Q_h](s)=2F_Y(s),
\]

and its zero part has residue \(c_{\rho_0}\), not \(c_{\rho_0}/2\).  The
full arithmetic Stieltjes target is

\[
\mathcal S_{h,Y}(s)
=2F_Y(s)+\frac{M_h^2e^{-2sY}}s.
\tag{5.6}
\]

The last summand is the frozen deleted-zero correction.  It does not alter
any residue at an off-critical zeta zero.

Changing the tail origin cannot change the pole audit.  If \(Y_2>Y_1\),

\[
F_{Y_1}(s)-F_{Y_2}(s)
=\int_{Y_1}^{Y_2}Q_h(y)e^{-2sy}\,dy,
\tag{5.7}
\]

and the right side is entire in \(s\).

## 6. Proof of the exponential-strip lemma

Assume first that, on some positive tail,

\[
|Q_h(y)|\leq Ce^{\kappa y}.
\tag{6.1}
\]

Increase \(Y\) so that (6.1) holds for \(y\geq Y\).  Then (5.1), and all
of its locally differentiated integrals, converge uniformly on compact
subsets of

\[
D_\kappa=\left\{s:\Re s>\frac{\kappa}{2}\right\}.
\tag{6.2}
\]

Indeed, if \(K\Subset D_\kappa\) and
\(\delta=2\min_{s\in K}\Re s-\kappa>0\), the integrands and their
\(s\)-derivatives are bounded by constants times
\(y^je^{-\delta y}\).  Hence

\[
F_Y\in\mathcal O(D_\kappa).
\tag{6.3}
\]

The meromorphic function \(G_Y\) from Section 5 agrees with \(F_Y\) on the
nonempty open set

\[
D_\kappa\cap\{\Re s>1/2\}.
\]

Since \(D_\kappa\) is connected, the identity theorem for meromorphic
functions gives equality throughout \(D_\kappa\).  Because \(F_Y\) is
holomorphic there, every apparent pole of \(G_Y\) in \(D_\kappa\) must be
removable.

Suppose instead that a nontrivial zero \(\rho_0\) satisfied

\[
\Re\rho_0>\frac12+\frac{\kappa}{2}.
\tag{6.4}
\]

Then \(w_{\rho_0}\in D_\kappa\) and
\(\Re w_{\rho_0}>0\).  By (2.5),

\[
L_h(w_{\rho_0})\ne0.
\]

Thus (5.5) is a nonzero residue at an interior point of \(D_\kappa\), in
contradiction with (6.3).  This proves the forward implication of (4.6).

Conversely, suppose there is no zero in the region (6.4).  Then every
nontrivial zero satisfies

\[
\Re w_\rho\leq\frac{\kappa}{2}.
\]

For \(y\geq0\), absolute summability gives directly

\[
|Q_h(y)|
\leq
\sum_\rho|c_\rho|e^{2\Re w_\rho y}
\leq A_0e^{\kappa y}.
\tag{6.5}
\]

This proves the reverse implication, including the boundary case, and
completes the exponential-strip lemma.

## 7. Proof of all equivalences

### 7.1 Boundedness

Set \(\kappa=0\) in (4.6).  Boundedness on a positive tail excludes every
zero with \(\Re\rho>1/2\).  If a zero had
\(\Re\rho<1/2\), functional-equation and conjugation symmetry would supply
a reflected zero with real part \(>1/2\).  Hence tail boundedness implies
RH.

Under RH, \(w_\rho=i\gamma\), so (3.5) gives

\[
|Q_h(y)|\leq\sum_\rho|c_\rho|=A_0
\qquad(y\in\mathbb R).
\tag{7.1}
\]

Thus RH implies global boundedness.  Global boundedness trivially implies
tail boundedness.  Alternatively, frozen evenness and continuity show
directly that boundedness on one positive tail is equivalent to global
boundedness.

### 7.2 Polynomial growth

For every finite \(A\geq0\) and every \(\varepsilon>0\),

\[
(1+y)^A=O_\varepsilon(e^{\varepsilon y}).
\tag{7.2}
\]

Therefore (4.2) implies the bound in (4.6) for every
\(\kappa=\varepsilon>0\).  If a zero had
\(\Re\rho=1/2+\delta\) with \(\delta>0\), choosing
\(0<\varepsilon<2\delta\) would contradict (4.6).  Functional-equation
symmetry then gives RH.  Conversely, (7.1) proves (4.2) with \(A=0\).

### 7.3 Quantified subexponential growth

Condition (4.4) and (4.6), applied separately for every
\(\varepsilon>0\), exclude every zero with real part \(>1/2\): for an
individual zero \(1/2+\delta+i\gamma\), choose
\(0<\varepsilon<2\delta\).  Symmetry gives RH.  Conversely, (7.1) gives
(4.4) for every \(\varepsilon\).

It is harmless to use the more common quantifier form

\[
\forall\varepsilon>0\ \exists C_\varepsilon,Y_\varepsilon\
\forall y\geq Y_\varepsilon:
\quad |Q_h(y)|\leq C_\varepsilon e^{\varepsilon y}.
\tag{7.3}
\]

Because \(Q_h\) is continuous, each finite interval
\([Y_0,Y_\varepsilon]\) can be absorbed into a larger
\(C_\varepsilon\), giving the common starting point in (4.4).  It also
suffices to impose (4.4) for any sequence
\(\varepsilon_n\downarrow0\).

### 7.4 The \(e^{o(y)}\) envelope

Let

\[
E(y)=\log(1+|Q_h(y)|)\geq0.
\]

If \(E(y)=o(y)\), then for every \(\varepsilon>0\), eventually

\[
|Q_h(y)|\leq e^{\varepsilon y}-1,
\]

which is (7.3).

Conversely, assume (7.3).  Given \(\delta>0\), use it with
\(\varepsilon=\delta/2\).  For all sufficiently large \(y\),

\[
\begin{aligned}
\frac{E(y)}y
&\leq
\frac{\log(1+C_{\delta/2}e^{\delta y/2})}{y}\\
&\leq
\frac{\log(1+C_{\delta/2})}{y}+\frac{\delta}{2}.
\end{aligned}
\tag{7.4}
\]

Thus \(\limsup E(y)/y\leq\delta/2\).  Since \(\delta\) is arbitrary and
\(E(y)\geq0\), (4.3) follows.  Hence items 5 and 6 are exactly equivalent,
and Section 7.3 makes both RH-equivalent.

### 7.5 Positive definiteness

Assume RH and write every zero as

\[
\rho=\frac12+i\gamma.
\]

By (2.6),

\[
c_\rho
=m_\rho L_h(i\gamma)
=m_\rho|\widehat h(\gamma)|^2
\geq0.
\tag{7.5}
\]

Equation (3.5) therefore makes

\[
\nu_h
=\sum_\rho^{\mathrm{dist}}
m_\rho|\widehat h(\gamma)|^2\,\delta_\gamma
\tag{7.6}
\]

a finite positive measure, including multiplicities and allowing zero
weights at invisible critical-line zeros.  Formula (3.3) becomes

\[
Q_h(y)=\int_{\mathbb R}e^{2ity}\,d\nu_h(t).
\tag{7.7}
\]

For arbitrary finite \(c_j,y_j\),

\[
\begin{aligned}
\sum_{j,k}\overline{c_j}c_kQ_h(y_k-y_j)
&=
\int_{\mathbb R}
\sum_{j,k}\overline{c_j}c_k
e^{2it(y_k-y_j)}\,d\nu_h(t)\\
&=
\int_{\mathbb R}
\left|\sum_kc_ke^{2ity_k}\right|^2\,d\nu_h(t)\\
&\geq0.
\end{aligned}
\tag{7.8}
\]

Thus RH implies positive definiteness.

Conversely, suppose \(Q_h\) is positive definite.  Apply (4.5) to the two
points \(0,y\).  The matrix

\[
\begin{pmatrix}
Q_h(0)&Q_h(y)\\
Q_h(-y)&Q_h(0)
\end{pmatrix}
\tag{7.9}
\]

is positive semidefinite.  Hence

\[
|Q_h(y)|^2\leq Q_h(0)^2,
\tag{7.10}
\]

so \(Q_h\) is globally bounded.  Section 7.1 then gives RH.  This proves
the positive-definiteness equivalence without assuming Bochner's theorem
in the converse.

## 8. Quantifier and no-rightmost-zero audit

The following distinctions are load-bearing.

1. A single fixed exponential rate is not the quantified
   subexponential criterion.  Formula (4.6) says exactly what it proves:

   \[
   Q_h(y)=O(e^{\kappa y})
   \quad\Longleftrightarrow\quad
   \Re\rho\leq\frac12+\frac{\kappa}{2}
   \quad\text{for every nontrivial zero}.
   \tag{8.1}
   \]

   In particular, \(Q_h(y)=O(e^y)\) follows unconditionally from
   \(0<\Re\rho<1\) and (3.5).  The assertion
   “there exists one \(\kappa>0\)” is therefore not an RH criterion.
   Full RH requires rates tending to zero, equivalently every
   \(\varepsilon>0\).

2. A bound only along a sequence \(y_n\to\infty\) is insufficient.  It
   does not give a holomorphic tail Laplace transform.  The quantifiers in
   (4.4) or (7.3) control every sufficiently large real \(y\).

3. No rightmost off-line zero is selected.  Each individual zero
   \(\rho_0\) with \(\Re\rho_0>1/2\) lies at its own transform point
   \(w_{\rho_0}\), is visible by (2.5), and has the nonzero local residue
   (5.5).  One such pole contradicts holomorphy.  The proof is unchanged
   if there are infinitely many off-line zeros, if their real parts have
   no maximum, or if their supremum is not attained.

4. Zero multiplicity causes no cancellation.  It is already aggregated
   into the positive integer \(m_\rho\), which multiplies the residue.
   Distinct zeros give distinct pole locations.

5. The only invisible coefficients are possible critical-line positions

   \[
   \rho=\frac12+4\pi ik,\qquad
   k\in\mathbb Z\setminus\{0\}.
   \]

   They are harmless.  Every off-critical zero has
   \(\Re w_\rho\ne0\) and is therefore visible.

6. The factor \(1/2\) in (5.5), and the strip displacement
   \(\kappa/2\) in (4.6), both come from the frozen exponent
   \(e^{-2sy}\).  The factor-two Stieltjes transform removes the former
   but does not change the latter.

## 9. Classification

For this one frozen smoothing packet:

- polynomial positive-tail growth is **proved RH-equivalent**;
- the precise envelope
  \(\log(1+|Q_h(y)|)=o(y)\) is **proved RH-equivalent**;
- full-tail bounds for every \(\varepsilon>0\) are
  **proved RH-equivalent**;
- positive-tail or global boundedness is **proved RH-equivalent**;
- positive definiteness on \(\mathbb R\) is
  **proved RH-equivalent**.

These conclusions do not transfer automatically to another packet:
the exact off-axis nonvanishing (2.5) is essential.  They also make no
assertion about realizing \(Q_h\) as a cross-\(\lambda\) spectral limit.
