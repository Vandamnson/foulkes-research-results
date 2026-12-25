# A one-sided comparison by putting all row letters on each auxiliary site

Research draft of 25 December 2026, developed with OpenAI Codex. The proposed argument and its earlier project inputs await independent review and formal verification. Work over $\mathbb C$.

## 1. Removing the upper bound

Fix $r\ge2$. Let $b>a$, $g=b-a$, $d=r+g$, $c=b+r-1$. For $\lambda\vdash ab$ with at most $a$ rows pad with zeros and put
$$
   E=\sum_{i=1}^{a-r}(c-\lambda_i)_+,\qquad
   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem 1.** Assume $d\ge4$. There is a constant $\eta_r>0$ such that for all sufficiently large $a$ and all indicated gaps,
$$
                \boxed{\qquad E\le\eta_r a\quad\Longrightarrow\quad S\le T .\qquad}
$$
Only $r$ determines the allowance and the onset. The last $r$ rows are unrestricted, and there is no separate condition on the upper deviations. In particular this holds for every gap if $r\ge3$. Longer shapes have $S=0$ by Pieri. The constants are nonexplicit.

For odd $c$ the [earlier one-sided result](../wide-sites/Proof.md#1-results) already works for every $d\ge3$. The new case here is even $c$ and $d\ge4$. For the remaining ternary quadratic case with $r=2$, $g=1$ and even $c$, the [bound on the first few rows](../short-columns/Proof.md#1-comparison) remains available. The unrestricted ordinary conjecture remains open in this work.

**Why the first row mattered.** Transposing the excesses gives $L=(\lambda_1-c)_+$ different row letters. The earlier operation for imposing the core contractions used as many as $dL$ auxiliary sites. Here we place **all $L$ letters at each of $d$ sites**. The same product of $dL$ operators gives a nonzero determinant on a suitable restriction. A second use of that determinant bounds the variation of the core weights. A [change of the site counts](Counts.md) and a [projection argument](Lift.md) are both needed.

## 2. Reduction

Assume failures with $a\to\infty$ and $E=o(a)$. This suffices for uniformity by taking the allowance $1/j$ and onset $j$ in a negation of Theorem 1. Take $c$ even by the odd-width result. By [the large-gap reduction](../uniform-pairs/Proof.md#2-reductions) we can take $g\le 2\mathrm e^{280}\log b$, so $d=O(\log a)$, $b\sim a$. Pass to a fixed gap or $d\to\infty$. Put
$$
          J=\sum_{i\le a-r}(\lambda_i-c)_+,\qquad
        \delta=(\lambda_{a-r+1},\ldots,\lambda_a),\qquad
                     J+|\delta|=a+r(d-1)+E\sim a .
$$
If $J=o(a)$ use the [fixed band theorem](../all-pairs/Bottom.md#1-statement) with band width three, since the upper tail is bounded by $J$. We may therefore pass to $J\asymp a$. Now $\delta_1\le a-J+o(a)<c$ eventually.

Let $\alpha,\beta$ list the positive excesses and deficits from $c$ through row $a-r$ in decreasing order. Use $\tau=\alpha'$, of length $L$ and size $J$. Write $Y,W$ for the row and deficit alphabets of dimensions $L,\ell(\beta)$. In the [even transposed description](../paired-sites/Proof.md#2-the-two-families), with core dimension $t=r,d$ on $a,b$ sites respectively, the generators of type $(i,j)$ are
$$
     P_{t,i,j}\otimes Z_{ij},\qquad
     P_{t,i,j}=\operatorname{Sym}^{t-1+i-j}\mathbb C^t,\qquad
     Z_{ij}=\operatorname{Sym}^j W\otimes\bigwedge^iY .
$$
Use nonnegative degrees and parity $i$ in the free supercommutative algebra. Take highest types $\tau,\beta$ for the two alphabets. Impose the replacements $A$ from $W$ into the core, the odd contractions $B$ of core letters against $Y$ and the odd contractions $C$ of $W$ letters against $Y$. Tensor with $\mathbb S_\delta\mathbb C^t$ and take special linear invariants on the core. This gives $S,T$. The length test before transposition holds since $r+\ell(\alpha)+\ell(\beta)\le a$. In particular no restriction on $L$ itself is needed.

Call the variables at $(0,0)$ the empty variables $p$, of dimension $G_t=\binom{2t-2}{t-1}$. Call all other sites residual, and call sites with $j=0$ pure. On the source with $r=2$ delete $(0,1)$ by [injective restriction](../paired-sites/Proof.md#3-a-bound-on-the-source). Let $N$ be the dimension of the free residual space in the source, summed over counts up to $a$, keeping the two highest types and omitting the auxiliary. The first two [source bounds](../full-rows/Proof.md#2-reduction-and-the-free-spaces) give
$$
  S\le C_r a^{G_r-1+j_r}N,\qquad
  S\le C_r a^{j_r}N\quad(r=2,3),\qquad j_r=r(r-1)/2 .                \tag{1}
$$
Indeed the auxiliary costs dimension $O_r(a^{j_r})$. Each residual count specifies the empty degree, whose space for $r=2,3$ is multiplicity-free. These upper bounds use no limit on the number of linear sites.

On the target write $F=\mathbb C^d$. As in [the bottom construction](../all-pairs/Bottom.md#2-carrying-a-subpartition-on-the-empty-sites), round consecutive differences of $\delta$ down to multiples of $2(d-1)$, obtaining $\delta^0$ and remainder $\delta^1=\delta-\delta^0$ of size $O_r(d)$. It suffices to use $\mathbb S_{\delta^1} F$ on $b-X_\delta$ sites, with
$$
      X_\delta\le\delta_1,\qquad (d-1)X_\delta+|\delta^0|=d\delta^0_1.
$$
Multiplication by the bottom invariant with Cartan multiplication on auxiliary factors is injective. The desired total core degree before it is $d(c-\delta^0_1)$.

## 3. The two inputs to the comparison

Let $B_*=\lceil a^{3/4}\rceil$. A core type has spread equal to the largest part minus the smallest, using all $d$ parts. A spread bound on a set of vectors applies to every type of their group span.

**Counting lemma.** For fixed $d$ and any fixed $\epsilon>0$ we may choose at least $c_{\epsilon,d}N$ free target residual vectors of the prescribed highest types, of spread at most $\epsilon a$. For $d\to\infty$ we may choose at least $c_r N$ of spread $o(a)$. The constants are positive. Each vector has a definite site count
$$
                     n_0\le J/2+o(a)
$$
and all its pure sites have $i\le B_*$. They remain independent after the restriction described below.

* For fixed $d$, delete the pure powers $x_h^{d-1+i}$ at each pure residual type. At $(0,1)$ delete the $d$ core monomials $x_h^{d-2}$ and at $(1,1)$ delete $x_1^{d-1}$. The deletions are uniform in the two other alphabets.
* For growing $d$, delete all residual coordinates with at most $d/4$ different core letters.

See [the proof of the counting lemma](Counts.md). A single nonzero small auxiliary vector may be adjoined, increasing the spread by at most $O_r(d)$.

**Lifting lemma.** The free vectors can be taken to polynomial solutions of $A=B=C=0$ on $n'=n_0+o(a)$ sites. The increment is common over the counts. Both highest types are preserved. At a common evaluation $p^0$ and after the restriction above, we recover the free restricted inputs times a common nonzero scalar. The spread increases by at most $o(a)$.

See [the proof of the lifting lemma](Lift.md). In the fixed case $p^0$ is chosen for single-form interpolation. In the growing case it is the sum of pure powers. The simultaneous evaluation gives independence over the field of $\mathbb C[p]$ by a nonzero coefficient minor. In both cases
$$
                 X=b-X_\delta-n'\ge J/2-o(a)\ge \kappa a            \tag{2}
$$
for some fixed $\kappa>0$ along the sequence. The reserve used here depends on $J/a$ and is independent of the choice of $\epsilon$.

## 4. Imposing the core condition

For fixed $d$ follow [single-form projection by spread](../full-rows/Proof.md#projecting-to-invariants). For clarity the degree of each input with its small auxiliary is
$$
              e=(d-1)n'+J-E+|\delta^1|,\qquad
               e+(d-1)X=d(c-\delta^0_1) .
$$
Thus $X\equiv e\bmod d$. Reserve the same degree $y$ in all counts, the largest multiple of $d$ at most $\kappa a/2$. In each count multiply by one polynomial of degree $X-y$ in $p$ and project to core invariants. At $p^0$ this preserves the input evaluations since $X-y\ge\kappa a/2$ and $X-y\equiv e\bmod d$, choosing $\epsilon$ sufficiently small. Indeed removing the lowest part of each type leaves the special linear action unchanged and matrix coefficients of degree at most $d(\epsilon a+o(a))$. The compact evaluation kernel extends on the closed free orbit with the indicated congruence and linear cost.

Thus all the original restricted inputs are recovered, even across different $n_0$. In a residual monomial basis, the projected solutions admit a nonzero coefficient minor over $\mathbb C[p]$. The [invariant count](../all-pairs/Bottom.md#fixed-dimension-at-least-four) on the remaining $y$ empty variables gives at least $c' a^{G_d-d^2}$ multipliers for each solution, independently. Restore the bottom invariant. Then
$$
                         T\ge c'' N a^{G_d-d^2}.
$$
At $d=4$ the exponent is four, exceeding $j_r$ for $r=2,3$. From $d=5$ onward it exceeds $G_r-1+j_r$ since $G_d\ge3G_{d-1}$ and $2G_{d-1}>d^2+(d-1)(d-2)/2$. This contradicts (1) on the failures.

For growing $d$, retain a count with at least $c_r N/(2a)$ of the independent solutions. Use [the growing empty-site argument](../full-rows/Proof.md#5-growing-core-dimension) with $u=\lfloor X/2\rfloor$. At least half the empty power in degree $u$ has spread $o(a)$ by the Casimir trace bound. Multiplying the core span by this subspace retains the product lower bound by field independence. The remaining $X-u$ sites meet the [single-form interpolation condition](../all-pairs/Bottom.md#growing-dimension) since the accumulated spread and every fixed polynomial in $d$ are $o(a)$, and the resulting core degree is a multiple of $d$. The solution module over $\mathbb C[p]$ is torsion-free by the ambient monomial basis. Including the bottom invariant this gives
$$
                T\ge\frac{c_r N}{4a(dc+1)^{d^2}}
                              \binom{u+G_d-1}{G_d-1}.
$$
Eventually $G_d-1\ge d^5$ so the binomial is at least $(u/d^5)^{d^5}\ge a^{d^5/2}$. This again contradicts (1) and $S>T$. Theorem 1 follows. $\square$

## 5. A positive source with a linear first-row excess

Take any even $L\ge4$ and set
$$
       n=6L+12,\qquad a=3L+2n-9,\qquad b=a+1,\qquad c=b+2,
$$
$$
             \lambda=((c+L)^3,(c+2)^n,c^{a-6-n},0^3).
$$
Use $r=3$, $d=4$. The width $c$ is even. The size is $ab$ since $J=3L+2n=a+9$. Here $E=0$ while the excess in the first four rows divided by $a$ tends to $1/5$. More generally the fraction of $a$ above any fixed band of width at least two tends to $1/5$.

We have $S>0$ throughout. In the ternary source take three pure sites of row degree $L$, each with the top wedge, and $n$ pure sites of row degree two, each with the first two letters. These commute. The product is row highest of the required type $((n+3)^2,3^{L-2})$. On each triple in the same degree take the determinant of the three vector slots raised to their common core degree, $L+2$ or four. This gives a nonzero symmetric tensor since the exponent is even, hence a nonzero special linear invariant in the degree-three polynomial space on that type. The product stays nonzero in the commuting algebra. There are $a-3-n=9L$ empty sites left. Use $(\det P)^{3L}$ in the symmetric matrix $P$ of empty sites. The [ternary projection](../beyond-pairs/Proof.md#3-passing-from-even-coordinates-to-solutions) now gives a genuine solution with these prescribed types.

In fact $T\ge C a^4 S$ here for some $C>0$ and every sufficiently large even $L$. The source auxiliary is trivial, so $S\le N$ by the multiplicity-free argument of Section 2. Along this family $J\asymp a$ and the fixed-dimensional construction gives $T\ge c'' a^4 N$ directly. Neither the allowance in Theorem 1 nor the onset for the gain is evaluated numerically.
