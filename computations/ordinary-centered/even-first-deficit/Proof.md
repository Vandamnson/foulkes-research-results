# Even height at the first deficit in the tail bound

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## 1. Result

Let $a$ be even, $b=a+g$ with $g\ge1$, and $\lambda\vdash ab$ have exactly $a$ positive parts. Put
$$
  q=\lambda_2=a+s,\qquad P=\sum_{i=2}^a(\lambda_i-a)_+ .
$$

**Theorem (proposed).** For $s\ge3$, the condition
$$
                              P+s\le a+1
$$
suffices for the ordinary comparison
$$
                  [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
The gap $g$ and first row are unrestricted subject to the hypotheses. The theorem concerns multiplicities. The unrestricted conjecture remains open in this work.

The [two-added-sites draft](../two-added-sites/Proof.md) (TS) gives the result for $P+s\le a$. At equality $P+s=a+1$ two difficulties appear. In the positive-surplus part a single missing letter allows a skew-matrix kernel. An extra occurrence of a letter in the coefficient tests gives new exchange equations that remove this kernel. At zero surplus a Schur summand of width $q+1$ can survive the first test. Restriction on tensor positions forces this summand to have a repeated site. We use this fact together with tests at up to three added sites, a mixed character argument and finite comparisons.

## 2. Reduction and notation

Assume $P+s=a+1$ throughout. Use [One excess box](../one-over/Proof.md) (OE), [Centered coefficients](../centered-coefficients/Proof.md) (CC) and TS. Write
$$
\begin{aligned}
 e&=\lambda_1-q,& B&=ag-e,& L&=a-B,& \ell&=q-B=s+L,\\
 h&=\max(0,s-g),& H&=s-1,& \rho&=(q-\lambda_a,\ldots,q-\lambda_2),&
 \epsilon&=\operatorname{sgn}^q .
\end{aligned}
$$
Let $T$ be the number of tail parts at most $a$ and $S=\sum_{i=2}^a(\lambda_i-a-1)_+$. Thus $P=a-1-T+S$, giving $T-S=s-2$. Since $P\ge s$ and $a$ is even, $a\ge2s$. The size condition gives
$$
 |\rho|=as-B,\qquad
 L=-1+\sum_{i=2}^a(a-\lambda_i)_+\ge-1,\qquad
 \lambda_a\ge B-1,\qquad \rho_1\le\ell+1.
$$

As in [TS, Section 2](../two-added-sites/Proof.md#2-the-spaces-and-the-filtration), the source is the highest space of ordinary type $\rho$ on $a$ sites of character $\epsilon$ in the kernel of simultaneous derivatives at threshold $h$. Terms crossing below the threshold are discarded. The description includes $h=0$. Write $J_w$ for the analogous highest space at threshold $s$ on $a+w$ sites of character $\epsilon$ and type $(q^w,\rho)$. The target is $J_g$. A functional on $J_w$ is represented by a highest polynomial with the prescribed site character and degrees at least $s$. It is zero precisely when it vanishes on the centered hyperplane, by the factorial pairing and the lifting in [TS, Section 4](../two-added-sites/Proof.md#4-testing-the-zero-surplus-part-with-one-added-site). Use these assertions when $aw-B\ge0$. Each such $J_w$ with $1\le w\le g$ is a quotient of $J_g$ by the top-symbol derivative $\partial_Z^{g-w}$ in odd letters, with determinant twists suppressed. In particular when $L=-1$ we use $w\ge2$.

Filter the source first by the least number $j$ of low sites of degrees $d_i$ in $[h,s-1]$, then by greatest total low degree at this count. The leading space is bounded by the product of the low sites with the joint kernel at threshold $s$ on the $k=a-j$ active sites, taking the overall highest type and the site character in each group as in TS. Put
$$
 r_i=s-d_i,\qquad D'=\sum_i(r_i-1),\qquad R=\sum_i r_i=j+D',
 \qquad n=a-R=k-D'.
$$
The active surplus is $R-B$. Negative surplus gives zero. At $j=0$, $B\le0$ the contribution is supplied in $J_1$ by the top-symbol derivative, as in CC.

**Positive surplus with low sites.** At $j>0$, $R>B$, the column count in [TS, Section 3](../two-added-sites/Proof.md#3-bounding-the-sizes-in-the-positive-surplus-construction) gives
$$
      n\ge T-S+1=s-1,\qquad \gamma_1\le n+H-(T-S)=n+1
$$
for every ordinary low-site label $\gamma$. Thus $n\ge2$ and $\gamma_1<s+n=q-R$. This permits the insertions and corrections of CC, Sections 3–6. As explained in TS, zero-degree low sites cause no change in the coefficient calculation. The [positive-surplus argument](Positive.md) proves independence in $J_1$, including the case of active surplus one. Every insertion has its site carrying the last odd letter of size below $q$, so the outputs are independent of the contribution at $j=0$. This finishes $B\le0$. When $B>0$, the [degree bound](Positive.md#1-degree-bound) keeps all sites in these outputs strictly below $\ell$.

**Zero surplus.** Now let $B>0$. At $R=B$ the active sites have size $s$. Summing over all low counts gives precisely the following upper bound $\mathcal C$. Take all ordinary highest polynomials $f$ of type $\rho$ and character $\epsilon$ on $a$ old sites, with
$$
 f(Y)=\sum_{\mathbf r} f_{\mathbf r}(Y),\qquad
 \deg_{Y_i} f_{\mathbf r}=s-r_i,\quad 0\le r_i\le\min(s,g),\quad
 \sum_i r_i=B.
$$
Use $a-2$ lower rows $Y$, enough for $\rho$. It remains to supply this many dimensions beyond the positive contributions.

Form the polynomial
$$
           A(t,Y)=\sum_{\mathbf r}t^{\mathbf r}f_{\mathbf r}(Y)
$$
and project for the letter action on the rows $t,Y$ onto the sum of isotypic components with first part at most $q$. Write $A'$ for the result. This preserves degree $s$ at each site, the character, the degree $B$ in $t$, and lower highest type $\rho$. The bound $r_i\le g$ need not survive. The map $f\mapsto A$ itself is injective.

By horizontal Pieri the first part is at most $\rho_1+B\le q+1$. The kernel of $f\mapsto A'$ can therefore occur only at $\rho_1=\ell+1$, equivalently $\lambda_a=B-1$. It lies in the single type
$$
                         \eta=(q+1,\rho_2,\rho_3,\ldots).
$$
The lower highest line at the specified degree occurs exactly once in that Schur module. The missing dimension is therefore bounded by the multiplicity of $\eta$ at site degrees $s$ and character $\epsilon$. In this case $B\ge2$, and $\lambda_a$ exhausts the deficit $L+1$, so $\rho_2\le s$. By the [support lemma](Support.md), any nonzero input in this kernel has some $r_i\ge2$ in a nonzero profile. In particular $g=1$ precludes the kernel.

## 3. The case of smaller L

If $L\le s-1$, positive-surplus contributions are impossible since they would require $s-1\le n<L$. We have $B\ge s+1$ and $\lambda_a\ge B-1\ge s\ge3$. At $g=1$ use [the disjoint-transfer comparison, Theorem 2](../disjoint-transfer/Surplus.md).

Let $g\ge2$. If $\lambda_a\ge B$ then $L\ge0$ and $\rho_1\le\ell$. Use the [asymmetric two-site test](../odd-two-rows/Proof.md#6-two-added-sites) on $\mathcal C$. For clarity this part of that proof uses only $a>s+2$, $B\ge s+1$, $L\ge0$, $\rho_1\le\ell$ and $g\ge2$ here. The initial minors clear denominators also at equality. The two unit tags on distinct slots exist since $B>s$. On the diagonal with the two old upper rows equal, the test yields an identity with exponent $a-2>s$ if it vanishes. The least individual lower-column degree is at most $s-1$. The degree obstruction there is independent of parity, since the two wanted orientations have relative sign $(-1)^{\ell+B+q}=1$. Thus this test injects into the dual of $J_2$.

If $\lambda_a=B-1$ and $B\ge12$, use the same disjoint-transfer theorem at $g=2$ since $\lambda_a\ge6$. At $g\ge3$ the [three-site tests](Three.md) supply $\mathcal C$ directly in the dual of $J_3$. If $B\le11$, the [first finite comparison](Finite.md#1-the-smaller-values-of-l) handles the whole source for every $g\ge2$.

## 4. The case of larger L

Let $L\ge s$. For one new site $0$, take the character projection of
$$
 x_0^q A'\left((x_i/x_0)_{i=1}^a,(Y_i-x_iY_0/x_0)_{i=1}^a\right).
$$
This is polynomial. The polar part at $x_0=0$ has rank one, so every minor has at most a simple pole. A matrix coefficient of type $\theta$ is spanned by products of $\theta_1$ minors by matrix Cauchy and row and column changes. The projection defining $A'$ ensures $\theta_1\le q$. The result has highest type $(q,\rho)$ and site degrees $\ell,s,\ldots,s$ before character projection. It annihilates the positive contributions by the degree bound.

By [TS, Section 4](../two-added-sites/Proof.md#4-testing-the-zero-surplus-part-with-one-added-site) the map from these $A'$ to functionals on $J_1$ is injective. Indeed the argument after polynomiality uses only the profile degrees $0\le r_i\le s$ and $B>0$, so the least lower-column degree would have to be at once at most $s-1$ and at least $2L-3\ge s$. This proves the comparison except for the possible kernel identified in Section 2. In particular the adjacent case is complete.

Assume then $g\ge2$, $\lambda_a=B-1$ and $B\ge2$.

* For $B\ge12$ use the disjoint-transfer theorem at $g=2$. For $g\ge3$, the [three-site test](Three.md) detects the kernel independently of the image of the dual map $J_1^*\hookrightarrow J_3^*$.
* For $B\le11$ and $a\le20$, the [second finite comparison](Finite.md#2-the-larger-values-of-l) bounds the entire source by $\dim J_1$.
* For $a\ge22$ and $2\le B\le6$, the [mixed character construction](Mixed.md) bounds the missing dimension by $\dim J_2-\dim J_1$.
* For $a\ge22$ and $7\le B\le11$, use the disjoint-transfer theorem at $g=2$, and [the last part of the three-site argument](Three.md#5-fewer-tags) at $g\ge3$.

These alternatives exhaust the possible parameters. Since the target maps onto each intermediate space used in its case, this gives the comparison. $\square$
