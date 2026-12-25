# A growing range of row lengths in the ordinary Foulkes comparison

Research draft of 25 December 2026, developed with OpenAI Codex. This proposed proof and the earlier project inputs await independent mathematical review and formal verification. Everything is over $\mathbb C$.

## 1. A first-row bound

Fix $r\ge2$. Let $b=a+g$, $g\ge1$, $d=r+g$, $c=b+r-1$. For $\lambda\vdash ab$ with at most $a$ parts, pad with zeros and put
$$
       S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
  \qquad E=\sum_{i=1}^{a-r}(c-\lambda_i)_+,\qquad
                 L=(\lambda_1-c)_+ .
$$
Longer shapes have $S=0$ by Pieri.

**Theorem 1.** Suppose $d\ge4$. There exist $\eta_r>0$ and an onset depending only on $r$ such that for all sufficiently large $a$ and every indicated gap,
$$
                  \boxed{\qquad E+dL\le\eta_r a
                                \quad\Longrightarrow\quad S\le T .\qquad}    \tag{1}
$$
In particular for $r\ge3$ this works for **all** gaps. The last $r$ rows are unrestricted. For any fixed admissible gap the total lower deficit and the largest upper deviation may both grow linearly in $a$. The constants are nonexplicit.

The [earlier band argument](../all-pairs/Bottom.md#8-a-consequence-at-either-parity) allowed a small linear **total** deviation above a bounded band. Here the upper deviation is measured just once, on the first row. For example take $r=3$, $g=1$, and the lower endpoint $c=b+2$. The proposed result allows a positive fraction of $a$ extra columns on the first row with no separate test on the distribution of these extra boxes. The only additional restriction in (1) is the lower deficit through row $a-3$. At odd $c$ [the one-sided result](../wide-sites/Proof.md#1-results) already uses $E$ alone.

The exception $r=2,g=1$ at even $c$ matters. There the target empty coordinates form a ternary quadratic and the single-form interpolation used here is unavailable. The [fixed band](../all-pairs/Proof.md#1-a-band-of-row-lengths) and [half-height](../uniform-pairs/Proof.md#1-results) results still apply under their respective hypotheses. The unrestricted ordinary conjecture remains open.

The argument keeps the entire alphabet of transposed excess letters. One must pay for occurrences of deficit letters, but for the core contractions the number of **distinct** row letters suffices. The large row multiplicities are retained using Cauchy on the individual site types. [The spread estimate](Spread.md) controls the cost of prescribing the final core type. [The growing-core construction](Growing.md) retains that control when the number of directions itself increases.

## 2. Reduction and the free spaces

If the uniform constants did not exist we could take $a\to\infty$ with
$$
                         E+dL=o(a),\qquad S>T .
$$
We may take $c$ even. By [the gap reduction](../uniform-pairs/Proof.md#2-reductions) for $E\le a$, we may also take $g\le2e^{280}\log b$. Thus $d=O(\log a)$ and $b\sim a$. Pass to a fixed gap or to $g\to\infty$. Put
$$
       J=\sum_{i\le a-r}(\lambda_i-c)_+,\qquad
       \delta=(\lambda_{a-r+1},\ldots,\lambda_a),\qquad \Delta=|\delta| .
$$
Then $J+\Delta=a+r(d-1)+E\sim a$. After taking a subsequence the ratio $J/a$ has a limit. If it is zero the [band theorem](../all-pairs/Bottom.md#1-statement) at $K=3$ applies, since the upper tail there is at most $J$. Thus $J\asymp a$ and $\delta_1\le\Delta<c$ eventually.

Let $\alpha,\beta$ list the positive excesses and deficits from $c$ through row $a-r$, in decreasing order. Use $\tau=\alpha'$, so $|\tau|=J$ and $\ell(\tau)=L$. Write $Y,W$ for the row and deficit alphabets of dimensions $L,\ell(\beta)$. By [the even harmonic model](../all-pairs/Proof.md#2-counting-the-residual-sites), use core dimension $t=r,d$ with $a,b$ sites respectively. For $i,j\ge0$ define
$$
       p_t=t-1+i-j,\quad P_{t,i,j}=\operatorname{Sym}^{p_t}\mathbb C^t,
                  \quad Z_{i,j}=\operatorname{Sym}^j W\otimes\bigwedge^i Y .
$$
The generators $P_{t,i,j}\otimes Z_{i,j}$, omitting negative degrees, have parity $i$ in a free supercommutative algebra. We write $[f\,;\,\xi]$ for a generator with $f$ the symmetric product of core and deficit letters. Keep row and deficit highest types $\tau,\beta$. Impose the replacements $A$ from $W$ to the core, and the odd contractions $B,C$ of core and deficit letters, respectively, against rows. Tensor with $\mathbb S_\delta\mathbb C^t$ and take core special linear invariants. This computes $S,T$ since $r+\ell(\alpha)+\ell(\beta)\le a$. The total core degree including the auxiliary factor is $tc$.

Set aside **only** the pure empty variables $p$ of type $(0,0)$, of dimension $G_t=\binom{2t-2}{t-1}$. All other variables are called residual. For $r=2$ first omit the variables of type $(0,1)$ by [injective restriction on the source](../paired-sites/Proof.md#3-a-bound-on-the-source). This respects the core action as the whole type is set to zero. Let $N_{n_0}$ be the dimension in the free residual algebra in the source with $n_0$ sites, keeping highest types $\tau,\beta$ and omitting the auxiliary. Sum over $n_0\le a$ to get $N$. Every occurring count satisfies
$$
              n_0\le J/2+E+\binom{2r-1}r L=J/2+o(a).               \tag{2}
$$
Indeed the pure sites with one row letter anticommute, the sites with deficits use at least one each and the remaining sites use at least two row letters.

With $j_r=r(r-1)/2$ the [source estimates](../all-pairs/Bottom.md#source-estimates) give
$$
       S\le C_r a^{G_r-1+j_r}N,\qquad
       S\le C_r a^{j_r}N\quad (r=2,3).                              \tag{3}
$$
To recall, the auxiliary dimension is $O_r(a^{j_r})$ by Weyl dimension and the empty degree is specified by $n_0$. For $r=2,3$ the empty symmetric power is multiplicity-free for the core special linear group at fixed degree. This is clear on a linear form. On a quadratic it follows from the open triangular orbit on symmetric matrices, so highest polynomials of the same weight are proportional. Pairing with such a module costs at most the dimension of the remaining space. No smallness of $J$ is required for (3).

A profile prescribes the counts $n_{ij}$ of residual sites of all bidegrees. To explain how the comparison will preserve $N_{n_0}$, apply matrix Cauchy on every bidegree. Write the free residual space as the direct sum
$$
          \bigoplus_{\text{profiles},\,\boldsymbol\lambda}
             \left(\bigotimes_{i,j}\mathbb S_{\lambda^{ij}}P_{r,i,j}\right)
                         \otimes M_{\boldsymbol\lambda} .           \tag{4}
$$
Here $|\lambda^{ij}|=n_{ij}$. In $M_{\boldsymbol\lambda}$ take the two highest types on the product of the Schur modules of $Z_{i,j}$, using label $\lambda^{ij}$ for even $i$ and its transpose for odd $i$. In particular the same multiplicity spaces work with any new choices of core coordinates. We always have
$$
           \sum i n_{ij}=J,\qquad \sum j n_{ij}=E,\qquad i\le L
$$
on occupied types. In (4) keep only nonzero summands. These formulas include the case of several large row letters and arbitrary ties.

## 3. Leaving room for the core condition

Use [the determinant construction for bottom parts](../all-pairs/Bottom.md#2-carrying-a-subpartition-on-the-empty-sites). Split $\delta=\delta^0+\delta^1$ by rounding each successive difference down to a multiple of $2(d-1)$ for the first summand. We have $|\delta^1|=O_r(d)$. There is an injective operation of multiplication followed by Cartan multiplication in the auxiliary factor, taking solutions with auxiliary $\mathbb S_{\delta^1}F$ on $b-X_\delta$ target sites to solutions with the full auxiliary on $b$ sites. Here $F=\mathbb C^d$,
$$
       X_\delta\le\delta_1,\qquad
                (d-1)X_\delta+|\delta^0|=d\delta^0_1 .
$$
In particular, if $n_*$ is the largest occurring source residual count, then
$$
                b-X_\delta-n_*\ge J/2-o(a)\asymp a                 \tag{5}
$$
by (2) and $\delta_1\le a-J+o(a)$. The final core degree before this operation is $d(c-\delta^0_1)$. We may include a single fixed nonzero small auxiliary vector in the constructions below before taking the group span.

## 4. Fixed core dimension

Fix the point $p^0$ from [single-form interpolation](../all-pairs/Bottom.md#fixed-dimension-at-least-four). It is a degree-$(d-1)$ form with independent directional derivatives and closed free affine orbit under $\mathrm{SL}(F)$. We will choose a small constant $\epsilon>0$ below. Use the [spread lemma](Spread.md) with the following three pivot deletions, at each residual count $n_0$.

### Normalization at a cost independent of the total row degree

Use only [the contraction and replacement normalization](../paired-sites/Slice.md#2-the-contraction-and-replacement-equations). At $p$ near $p^0$ it zeros $d$ pure linear coordinates per row under $B$, $d$ empty one-deficit coordinates per deficit letter under $A$, and one linear one-deficit coordinate per row and deficit under $C$. The minors are taken identically on all letters. Their product $D(p)$ has bounded degree depending only on $d$, and $D(p^0)\ne0$. The ordered change of variables is equivariant for $\mathrm{GL}(Y)\times\mathrm{GL}(W)$, fixes $p$, and gives rational solutions by uniqueness of normalization. No changes of row basis are needed.

Here the rough cost per row occurrence would be too large. First expand the ordered substitutions treating the parameters as independent constants, including odd exterior parameters. **Only $dL$ different $B$ operators are available**, and any repetition within their exponential gives zero by anticommutation. Every $A$ or $C$ removes one deficit occurrence. Consequently every word acting on the original input has length at most
$$
                             dL+E .                               \tag{6}
$$
Only now substitute the normalizing parameters. Each has denominator dividing a bounded power of $D(p)$ and numerator of bounded core degree, uniformly in the alphabets. Indeed the two first systems invert fixed-size matrices in $p$, and the last uses their values on a single site with one row and one deficit. Expansion in more labels changes the number of summands. It does not increase these degree bounds.

Thus a common power of $D$ of site degree $L_p=O_d(E+L)$ clears all denominators. We have actual polynomial solutions of site count $n_0+L_p$ with the prescribed highest types. Their core spread, with the small auxiliary included, is at most
$$
                            \epsilon a+O_d(E+L+1).                 \tag{7}
$$
To see this without estimating the entire degree of the inputs, take the group span of the words in (6) acting on the selected vectors. Each $A$ has a core argument in $F$, each $B$ one in $F^*$ and each $C$ is core invariant. The resulting span is an image of tensor products with that many arguments. Each contributes at most one to the spread. After clearing, all coefficient polynomials lie in core degrees $O_d(E+L)$, adding at most that much spread. This also handles the non-equivariant core choices of the minors. At zero pivots and $p^0$ the expressions are the restricted inputs times a common nonzero scalar.

### Projecting to invariants

For each $n_0$ separately put
$$
                  e=(d-1)(n_0+L_p)+J-E+|\delta^1|,\qquad
                  X=b-X_\delta-n_0-L_p .
$$
Then $X\ge\kappa a$ for some fixed $\kappa>0$ by (5) on the chosen sequence. Also $e+(d-1)X=d(c-\delta^0_1)$, so $X\equiv e\bmod d$.

The evaluation assertion of [the single-form argument](../all-pairs/Bottom.md#fixed-dimension-at-least-four) applies in degree $x\equiv e\bmod d$ once $x\ge C_d(1+v)$ for inputs of spread at most $v$ and common core degree $e$. To recall the refinement, subtract the smallest part in each core type. On $\mathrm{SU}(F)$ this does not change the representation, and matrix coefficients now use degrees at most $dv$, all congruent to $e\bmod d$. Use [the compact reproducing kernel](../all-pairs/Orbit.md#2-evaluation-in-two-degrees) on the sum of these coefficient spaces. Inverse matrix entries on the free closed orbit extend in bounded degree. Averaging over the center and raising each component to degree $x$ with invariants equal to one at $p^0$ proves the assertion. Thus for one polynomial $A_x$ in the empty entries, simultaneous for the chosen count, we have
$$
          \operatorname{ev}_{p^0}\operatorname{proj}_{\mathrm{SL}(F)}
                                  (A_x f)=\operatorname{ev}_{p^0} f .
$$
Evaluation here keeps the other coordinates free. The core span remains in the solution space.

Choose $\epsilon$ so small that (7) permits such an $x\le X/2$ in each count. Moreover choose the **same remaining degree** $y=X-x$ in all counts, for example the largest multiple of $d$ at most $\kappa a/2$. The interpolation lower bound holds after increasing $x$ in its residue class. This places all projected vectors at the same site count without having to pad any input before projection.

At the chosen evaluation and then zero pivots, independence persists even across counts because the recovered inputs have different residual degrees $n_0$. Hence there is a nonzero coefficient minor over $\mathbb C[p]$ in a basis of all remaining monomials and auxiliary entries. We can multiply independently by core invariants of degree $y$ in $p$. The [single-form count](../all-pairs/Bottom.md#fixed-dimension-at-least-four) gives at least $c_d y^{G_d-d^2}$ such multipliers since $d\mid y$. Apply Section 3 to restore the bottom parts. We get
$$
                            T\ge c' N a^{G_d-d^2}.
$$
For $d=4$ this exponent is $4>j_r$ for $r\le3$. For $d\ge5$ it exceeds $G_r-1+j_r$, since $G_d\ge3G_{d-1}$ and $2G_{d-1}>d^2+(d-1)(d-2)/2$ starting at five. This contradicts (3) and $S>T$.

## 5. Growing core dimension

Take a count maximizing $N_{n_0}$, so it is at least $N/(a+1)$. The [growing-core construction](Growing.md) gives at least $N_{n_0}/2$ solutions independent over the field of $\mathbb C[p]$, with the two prescribed highest types, small auxiliary, common site count $n'=n_0+o(a)$, and spread $o(a)$. By (5), $X=b-X_\delta-n'\asymp a$.

Multiply their core span by the part of spread $o(a)$ in empty degree $u=\lfloor X/2\rfloor$. This part has at least half the dimension by (1) of [the trace estimate](Spread.md#1-a-trace-estimate-with-a-restriction) with $p=d-1$, $B=G_d$, $n=u$, since $d^2/a,d^2/G_d\to0$. Field independence gives dimension at least
$$
                \frac{N}{4(a+1)}\binom{u+G_d-1}{G_d-1}
$$
and spread is still $o(a)$. The full solution space at the prescribed row and deficit types with the small auxiliary, allowing varying site count, is torsion-free over the empty polynomial ring by the ambient monomial basis.

For the remaining $X-u$ sites apply [the growing single-form estimate](../all-pairs/Bottom.md#growing-dimension) to this module. Its cost in degree is bounded by a constant times the spread plus a fixed polynomial in $d$, hence $o(a)$. The required congruence holds since the final core degree before restoring the bottom parts is $d(c-\delta^0_1)$. The invariant dimension loses at most a factor $(dc+1)^{d^2}$. Section 3 then gives
$$
              T\ge \frac{N}{4(a+1)(dc+1)^{d^2}}
                                   \binom{u+G_d-1}{G_d-1} .
$$
Eventually $G_d-1\ge d^5$, so the binomial is at least $(u/d^5)^{d^5}\ge a^{d^5/2}$ since $d=O(\log a)$. This exceeds all losses and (3), even allowing a further factor $a^{d^3}$. This excludes the last possible sequence of failures and proves Theorem 1. $\square$

## 6. A uniform consequence with positive source

Take any $t\ge50$, $n\ge10$, both integers. Put
$$
 p=6t+4,\quad h=\binom{p+4}2,\quad k=1+(p-1)h,\quad
 a=phn-9,\quad b=a+1,\quad c=b+2,
$$
$$
            \lambda=((c+k)^n,(c+1)^{(h-1)n},c^{a-3-hn},0^3).
$$
In this notation $h$ is a parameter and the number of rows above $c$ is $hn$. By [the higher exterior power construction](../beyond-pairs/Proof.md#6-arbitrarily-many-excess-columns) the source is positive throughout this family. At least $(h-56)n$ first letters must occur outside the pairs in the transposed target. The earlier comparison there took $t$ fixed before increasing $n$.

**Corollary.** There is an $n_0$ independent of $t$ such that for every $n\ge n_0$ and every $t\ge50$ we have $T\ge S>0$.

Indeed $r=3$, $d=4$, $c$ is even, $E=0$, $L=k\le ph$ and $4L/a\le 8/n$. Theorem 1 gives the assertion. In particular one may take $t=n\to\infty$. Along that sequence
$$
   \frac{hn}{a}\longrightarrow0,\qquad
   \frac{\sum_{i\le a-3}(\lambda_i-c-K)_+}{a}
      =\frac{n(k-K)}{a}\longrightarrow1\qquad(K\ge1\ \text{fixed}).
$$
Here the equality holds eventually. Almost all the excess lies above every fixed band. Alternatively, with $n$ fixed sufficiently large and $t\to\infty$, $L/a\to1/n$ is **positive**. The corollary gives a uniform comparison, with no specified numerical onset or uniform power gain asserted here.
