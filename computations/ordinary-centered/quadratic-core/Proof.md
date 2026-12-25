# A quadratic core at the adjacent ordinary Foulkes comparison

Research draft of 25 December 2026, developed with OpenAI Codex. The proof and the earlier project inputs it uses await independent mathematical review and formal verification. Everything is over $\mathbb C$.

## 1. Statement

Let $b=a+1$, $c=b+1=a+2$ and let $\lambda\vdash ab$ have at most $a$ parts, padded with zeros. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 E=\sum_{i\le a-2}(c-\lambda_i)_+,\qquad L=(\lambda_1-c)_+ .
$$

**Theorem 1.** There is an $\eta>0$ such that for every sufficiently large $a$,
$$
                       E+3L\le \eta a\quad\Longrightarrow\quad T\ge S .
$$

**Corollary.** With [the comparison in higher core dimensions](../full-rows/Proof.md#1-a-first-row-bound), this gives the following statement without a gap exception. Fix $r\ge2$. Let $b>a$, $c=b+r-1$, $d=r+b-a$. There are an onset and $\eta_r>0$ depending only on $r$ such that above the onset
$$
 \boxed{\quad\sum_{i=1}^{a-r}(c-\lambda_i)_+ + d(\lambda_1-c)_+
           \le\eta_r a\quad\Longrightarrow\quad
              [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].\quad}    \tag{1}
$$
The last $r$ rows have no supplementary condition. The largest upper deviation is counted once. The constants are nonexplicit and the unrestricted ordinary conjecture remains open in this work.

The missing case in (1) uses a ternary quadratic. Its rotations obstruct interpolation on a free orbit. We keep vectors invariant under those rotations before asking for the full core condition. This requires controlling both the size and parity of two successive weight differences. [The core estimate](Core.md) gives these controls while retaining enough multiplicity.

## 2. Reduction to free spaces

By [the odd-width result](../wide-sites/Proof.md#1-results) it suffices to treat even $c$, thus even $a$. Suppose we have failures with $a\to\infty$ and $E+3L=o(a)$. As in [the first-row reduction](../full-rows/Proof.md#2-reduction-and-the-free-spaces), take
$$
 \delta=(\lambda_{a-1},\lambda_a),\quad
 J=\sum_{i\le a-2}(\lambda_i-c)_+,\qquad J+|\delta|=a+4+E .
$$
On any subsequence with $J=o(a)$ the [fixed-band theorem](../all-pairs/Bottom.md#1-statement) applies with band width three. Its dimension condition is $\binom32<15$. We can therefore assume $J\asymp a$ and $\delta_1<c$ eventually.

We recall the [even transposed harmonic description](../paired-sites/Proof.md#2-the-two-families). Write $\alpha,\beta$ for the positive excesses and deficits from $c$ through row $a-2$, in decreasing order, and take $\tau=\alpha'$. Use alphabets $Y,W$ of dimensions $L,\ell(\beta)$ with highest types $\tau,\beta$. In core dimension $t=2,3$ use $a,b$ sites respectively. The free supercommutative generators of type $(i,j)$ are
$$
    \operatorname{Sym}^{t-1+i-j}\mathbb C^t\otimes Z_{ij},
       \qquad Z_{ij}=\operatorname{Sym}^j W\otimes\bigwedge^i Y,
$$
of parity $i$ for nonnegative indices and nonnegative exponents. Impose replacements $A$ from $W$ to the core, odd contractions $B,C$ against $Y$ of core and deficit letters respectively, tensor with $\mathbb S_\delta\mathbb C^t$ and take core special linear invariants. This gives $S,T$ as the original length test is $2+\ell(\alpha)+\ell(\beta)\le a$.

Set aside the pure empty variables of type $(0,0)$ and on the source delete type $(0,1)$ by [injective restriction](../paired-sites/Proof.md#3-a-bound-on-the-source). Write $N$ for the dimension of the free remaining space with the two highest types over all residual site counts $n_0\le a$, omitting the auxiliary. By the [source estimate](../full-rows/Proof.md#2-reduction-and-the-free-spaces),
$$
                         S\le C a N,\qquad
                         n_0\le J/2+E+3L=J/2+o(a).                 \tag{2}
$$
Indeed pure linear entries anticommute and there are only $3L$ on the source. The empty power at each count is irreducible on the binary core. The auxiliary dimension is $O(a)$.

Use matrix Cauchy to decompose this free dimension as a sum over counts $n_{ij}$ and labels $\nu^{ij}\vdash n_{ij}$. Write $p=2+i-j$ depending on the factor. On every occupied source factor $p\ge1$ and the old core dimension in this type is $p$. Each summand is
$$
          \left(\bigotimes_{ij}\mathbb S_{\nu^{ij}}\mathbb C^p\right)
                                 \otimes M_{\boldsymbol\nu}.       \tag{3}
$$
The last factor takes the required highest vectors on the product of Schur modules of $Z_{ij}$, with labels $\nu^{ij}$ at even $i$ and their transposes at odd $i$. It remains unchanged on passage to the ternary core $F=\mathbb C^3$. Here $\sum i n_{ij}=J$, $\sum j n_{ij}=E$ and $i\le L$ on occupied types. We use only nonzero summands.

On the target write $P$ for the empty variables $\operatorname{Sym}^2 F$ and let $P^0$ be the identity quadratic form. By [the bottom construction](../all-pairs/Bottom.md#2-carrying-a-subpartition-on-the-empty-sites) round the successive differences of $\delta$ down to multiples of four, getting $\delta^0$ with remainder $\delta^1$ of bounded size. We can use just $\mathbb S_{\delta^1}F$ on $b-X_\delta$ sites, where
$$
    X_\delta\le\delta_1,\qquad
    2X_\delta+|\delta^0|=3\delta^0_1,\qquad c'=c-\delta^0_1 .
$$
The desired core rectangle now has width $c'$ even. The operation restoring the other sites and the full auxiliary after taking invariants is injective. Uniformly in (3),
$$
                        b-X_\delta-n_0\ge J/2-o(a)\asymp a .       \tag{4}
$$

## 3. Keeping the rotations

Let $K=\mathrm{SO}(3)$ be the real rotations at $P^0$, acting on complex tensors. Denote by $H_m$ the irreducible of spin $m$, of dimension $2m+1$, realized by traceless symmetric tensors of degree $m$. We use the following elementary restriction facts. For a ternary type $\gamma$ put $u=\gamma_1-\gamma_2$, $v=\gamma_2-\gamma_3$.

* The fixed space for $K$ is one-dimensional if $u,v$ are even and zero otherwise.
* If $u\ge m$, $u\equiv m\bmod2$ and $v$ is even, the restriction contains $H_m$.

For a proof, disregard determinant twists and use the bidegree $(u,v)$ part of $\operatorname{Sym}(F\oplus F^*)$ modulo the pairing $x\cdot y$. This gives the specified special linear type by Pieri, or by subtracting bidegree $(u-1,v-1)$ after multiplication by the pairing. On rotations the two vector spaces are identified. The symmetric power of degree $u$ is the sum of $H_u,H_{u-2},\ldots$, by taking traces. Indeed the traceless kernel has dimension $2u+1$ and contains the highest vector $(x_1+\mathrm i x_2)^u$ of spin $u$. Thus the fixed dimension in the quotient is the number of common spins at $(u,v)$ less the number at $(u-1,v-1)$, proving the first assertion. For the second multiply the traceless harmonics of degree $m$ in $x$ by
$$
                       (x\cdot x)^{(u-m)/2}(y\cdot y)^{v/2}.
$$
They inject into the quotient since the pairing is prime and divides none of these factors.

### The pivot coordinates

Use the [three normalizing systems](../paired-sites/Slice.md#2-the-contraction-and-replacement-equations) with the pivots chosen $K$-stably at $P^0$. The core linear maps to the translation spaces there are equivariant for $K$. Take a stable complement to each kernel, identically on all row and deficit indices. This gives invertible pivot systems which persist on an open chart. The nonpivot spaces can be chosen as the kernels at $P^0$.

| Type | Source core dimension | Ternary dimension | Removed | Retained |
|---|---:|---:|---:|---:|
| $(1,0)$ | 3 | 10 | 3 | 7 |
| $(0,1)$ | omitted | 3 | 3 | 0 |
| $(1,1)$ | 2 | 6 | 1 | 5 |

Indeed the first map differentiates cubics and evaluates at the quadratic. The second uses the nondegenerate quadratic pairing. The third is evaluation on quadratics. No other type needs a pivot.

### Dimension before imposing the equations

Work within one summand (3). Let $N_{\rm small}$ be the product of the two old Schur dimensions at $(1,0),(1,1)$, and let $N_{\rm rest}$ be the product over all other occupied factors. Empty products equal one. Use the two retained spaces in the table with the same labels and tensor with $\mathbb S_{\delta^1}F$. This space has dimension at least $N_{\rm small}$. Its ambient core degree is
$$
                       R=3n_{10}+2n_{11}+|\delta^1|=o(a)
$$
since $n_{10}\le3L$ and $n_{11}\le E$. It is $K$-stable. Each spin has $m\le R$ by weights, so some $H_m$ has multiplicity at least $N_{\rm small}/(R+1)^2$ since $\sum_{j=0}^R(2j+1)=(R+1)^2$.

For the remaining factors set $n=n_{ij}$ and use $p=2+i-j$ as in (3). They satisfy
$$
     \ell(\nu^{ij})\le p,\qquad \max p=o(a),\qquad
      \sum np\asymp a,\qquad \sum_{p<4}np=o(a).
$$
Indeed the full core degree is $2n_0+J-E$ before the auxiliary, and a remaining site of degree below four must have a deficit. Apply the [core estimate](Core.md#1-the-estimate) with this $m$ and a small fixed $\epsilon>0$. The tensor product of the target factors $\mathbb S_{\nu^{ij}}(\operatorname{Sym}^p F)$ contains, for all sufficiently large $a$, at least $a^5 N_{\rm rest}$ copies of a ternary type of spread at most $\epsilon a$ containing $H_m$ on restriction. This assertion is uniform over the summands here. Otherwise a sequence of offending choices would satisfy exactly the hypotheses of that estimate.

For each pair of copies of $H_m$, one from each space, use the fixed line in their tensor product given by self-duality. Tensor with $M_{\boldsymbol\nu}$. We obtain at least
$$
                \frac{a^5}{(R+1)^2}
                     N_{\rm small}N_{\rm rest}\dim M_{\boldsymbol\nu}
$$
independent $K$-fixed inputs on the nonpivot coordinates with spread at most $\epsilon a+R$ in the whole free space. The spread assertion takes the full core span of the small factors at cost at most their degree. These vectors are still independent on setting pivots to zero, including across different (3), by functoriality of matrix Cauchy. Their summed number is at least $a^3N$ eventually.

## 4. From rotations to the full rectangle

Apply [the ordered normalization and clearing argument](../full-rows/Proof.md#normalization-at-a-cost-independent-of-the-total-row-degree) at $P^0$. It requires invertible pivots, which we have. No free affine orbit is required for this step. The word length is at most $3L+E$. A common power of the pivot denominator costs $L_P=O(E+L)$ sites and increases the spread by $O(E+L)$. At fixed $P^0$ and zero pivots, the resulting polynomial solutions recover the inputs up to a common nonzero scalar. Average them over $K$. This preserves the evaluations since the test is $K$-equivariant and the recovered inputs are $K$-fixed.

For a fixed $n_0$ write $V$ for the full core span of these solutions, with
$$
        X=b-X_\delta-n_0-L_P,\qquad e=3c'-2X .
$$
Then $V$ has homogeneous core degree $e$ even. We have $X\ge\kappa a$ for some $\kappa>0$ by (4), uniformly in the counts. Every type $\gamma$ in $V$ has spread at most $\epsilon a+o(a)$. Choose $\epsilon<\kappa/3$. Then
$$
              \gamma_1\le e/3+\epsilon a+o(a)<c'.
$$

Consider evaluation at $P^0$ on the first tensor factor of
$$
          \left(\operatorname{Sym}^X(\operatorname{Sym}^2 F)
                                     \otimes V\right)^{\mathrm{SL}(F)} .
$$
**Its image is all of $V^K$.** For each $\gamma$ contributing a fixed line, Section 3 and the even sum imply that all parts of $\gamma$ are even. Hence the complementary partition
$$
                       (c'-\gamma_3,c'-\gamma_2,c'-\gamma_1)
$$
is nonnegative, all even, and has size $2X$. Its module occurs in the indicated empty power. Indeed products of the three leading principal minors of the symmetric matrix give highest vectors of every even partition by successive differences. They are nonzero at $P^0$. Pair this complementary module with the chosen copy of $\gamma$ to determinant power $c'$. The resulting invariant tensor evaluates to a nonzero $K$-fixed vector in that copy, by the nondegenerate duality and the minor evaluation. This proves surjectivity copy by copy.

Choose lifts under this evaluation for the averaged solutions. Multiply the two tensor factors in the site algebra. This preserves the equations and gives actual core invariants on $b-X_\delta$ sites. Evaluating the resulting products at $P^0$ and zero pivots recovers the same restricted inputs by multiplicativity, including when $V$ already uses empty variables. Counts $n_0$ stay independent because these recovered polynomials have distinct residual degrees. Thus there are at least $a^3N$ independent solutions. Restore the bottom auxiliary as in Section 2. This contradicts (2) along the failures, proves Theorem 1, and finishes (1) by taking common constants with the [higher-dimensional result](../full-rows/Proof.md#1-a-first-row-bound). $\square$

## 5. A family with growing excess width and positive source

Here is a consequence specific to the quadratic case. Let $i\ge4$ and $n\ge12$ both be even integers, and take
$$
  a=in-4,\quad b=a+1,\quad c=a+2,\qquad
  \lambda=((c+i)^n,c^{a-2-n},0^2).
$$
The area is $ab$ since $in=a+4$. We have $E=0$, $L=i$, $J=in$ and $\tau=(n^i)$.

**Proposition.** The source is positive for every such $i,n$. For some $C>0$ and all sufficiently large even $n$, uniformly in all even $i\ge4$,
$$
                              T\ge C a^2 S .
$$

To prove positivity, use the binary core and $n$ pure sites of row degree $i$, each carrying the top exterior power on the $i$ row letters. These sites commute. Their core coordinates have degree $s=i+1$ and the number of empty sites still available is $X=a-n=(i-1)n-4$. In the polynomial algebra on $\operatorname{Sym}^s\mathbb C^2$, take degree-two highest vectors of second parts $j=2,4$. Indeed in two vector slots they are
$$
                 (x_1y_2-x_2y_1)^j(x_1x_2)^{s-j},
$$
symmetric in the slots and nonzero. Multiply one with $j=4$ and $n/2-1$ with $j=2$. The product stays nonzero and has second part $n+2$ and weight difference $sn-2(n+2)=X$. Pair with the empty power $\operatorname{Sym}^X\mathbb C^2$ by special linear duality. This gives a nonzero core invariant with the required row type in the commuting coordinates. Since $X\ge 8i-1$ for the indicated parameters, [the projection on even polynomials](../beyond-pairs/Proof.md#3-passing-from-even-coordinates-to-solutions) in core dimension two with $i$ row letters lifts it to a genuine solution. Hence $S>0$.

For the gain, if the assertion failed one could choose even $n\to\infty$ and varying $i$ with $T/(a^2 S)\to0$. Then $L/a\to0$ uniformly and $J\asymp a$. The construction of Sections 2–4 applies directly since it used no other consequence of failure in this regime. It gives $T\ge a^3N$ and $S\le C' a N$, a contradiction. In particular one may take $i=n\to\infty$ through even values. The fraction of the excess above any fixed additional width $K$ is then $(i-K)/i\to1$. The same argument for the source actually gives the lower bound
$$
           S\ \ge\ [z^{n+2}]\, (1-z)\prod_{j=1}^{n}
                               \frac{1-z^{i+1+j}}{1-z^j} .
$$
Indeed this counts all copies of weight difference $X$ in the degree-$n$ binary site space. Weights count partitions inside an $n$ by $i+1$ rectangle by listing the exponents of the second letter. The product is the generating function by the usual recursion on whether a largest allowed part occurs. Subtracting the preceding coefficient gives the highest multiplicity. Every copy pairs independently with the empty factor and lifts by the same projection. For instance [the binary recurrence](family.py) gives $S\ge 26\,784\,251$ at $i=n=100$, $a=9996$. The onset for the comparison remains nonexplicit. $\square$
