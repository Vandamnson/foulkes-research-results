# An independent coefficient calculation with two sites over the cap

This calculation checks [an instance of the new range](Incidence.md#1-the-ordinary-comparison). It does not use the incidence proof to compute either ordinary multiplicity.

## 1. Removing the cap by exterior powers

Use $n\ge3$ sites of degree $c$ and a partition $(nc-|\tau|,\tau)$, where $\tau=(B,q,\ldots)$, $q\le c$ and $\tau_1+\tau_2+\tau_3<3(c+1)$ with missing parts zero. Let $I_m(\sigma)$ be the invariant dimension for $\mathbf S_\sigma$ on the sum-zero representation of $\mathfrak S_m$. The uncapped first-row extraction is $I_n(\tau)$. Indeed set the first variable to one in the Weyl formula. The remaining variables $Y$ give the Schur coefficient at $\tau$ after multiplying by $\prod_{y\in Y}(1-y)$. At a site the remaining monomials have degree at most $c$. Removing this cap and the mean gives exactly the centered character, as in [the one-site check](../binary-pairs/REVIEW.md#direct-ordinary-checks).

The generating series in the site count is corrected by multiplying by the alternating exterior series of $V=\bigoplus_{j>c}\operatorname{Sym}^j Y$. All computations can be truncated in degree at $|\tau|$. An exterior order at least three lies in a tensor product with at least three such factors. By Pieri the first three strips form a subdiagram with at most three rows and at least $3(c+1)$ boxes. This is impossible in $\tau$.

Thus the desired multiplicity is $C_0-C_1+C_2$. Here $C_0=I_n(\tau)$, $C_1$ uses the product of the centered character at $n-1$ with $V$, and $C_2$ uses the centered character at $n-2$ with $\bigwedge^2 V$. Explicitly $C_1$ is the sum of the average skew characters $s_{\tau/(h)}$ at $n-1$ for $c<h\le B$.

## 2. The second correction

For each $(h,l)\subset\tau$ with $N=h+l\ge 2c+2$, the coefficient of $s_{(h,l)}$ in $\bigwedge^2 V$ is
$$
           \frac{N-2c-1-\mathbf1_{\{N\ {\rm even}\}}(-1)^l}{2}.                 \tag{1}
$$
Only shapes with at most two rows can occur. In the ordered square the number of choices $j,j'>c$, $j+j'=N$ is $N-2c-1$. Each contains this shape once by Pieri, since $l\le q\le c$. The trace of exchange vanishes on unequal degrees paired with their reversal. At equal degrees the summand of second part $l$ has sign $(-1)^l$ by the highest vector with $l$ brackets and equal remaining powers of the two first coordinates. Taking the antisymmetric part gives (1). Thus $C_2$ is the sum of the average skew characters $s_{\tau/(h,l)}$ at $n-2$ weighted by (1).

For the average at $m$ over a permutation of cycle lengths $\alpha$, the complete characters $H_j$ on the sum-zero representation have series $(1-z)\prod_{t\in\alpha}(1-z^t)^{-1}$. Use [skew Jacobi–Trudi](https://www.symmetricfunctions.com/schur.htm) with matrix entries $H_{\tau_i-i+j-\eta_j}$ for $\eta=(h)$ or $(h,l)$. Since $h>c\ge q$, the first column has only the top entry $H_{B-h}$. The remaining minor depends only on $l$ through its first column, so the weighted sum over all $h,l$ needs just one determinant per permutation class. This explains the implementation in [two_sites.py](two_sites.py).

## 3. An example past the former cutoff

Take $a=23$, $b=25$, $L=18$, $q=6$, $v=2$, $B=52$ and
$$
                         \lambda=(455,52,6,6,4^{14}).
$$
The old sufficient cutoff in P (2) was $51$, and $2B=104\le108=L(L-2q)$. Both orientations satisfy the three-strip condition. The [exact values](two_sites.txt) are

| $(n,c)$ | $C_0$ | $C_1$ | $C_2$ | Ordinary |
| --- | ---: | ---: | ---: | ---: |
| $(23,25)$ | 681683408102665 | 2637818641333 | 1843936 | 679045591305268 |
| $(25,23)$ | 39504365838146373 | 147694334594746 | 568546273 | 39356672072097900 |

The difference is $38677626480792632$. The lower estimate from [the improved correction](Incidence.md#5-two-interacting-corrections-with-no-extra-cost) is $20036$. Evaluating the earlier polynomial estimate directly on this example gives $20034$. This distinguishes an extension of a uniform sufficient criterion from an instance that already passed the older numerical test.

The [direct enumeration](enumerate_sites.py) also compares this extraction with multisets of monomials and the full Weyl alternant for 600 smaller labels. The second correction is nonzero in 203 of them. See [the transcript](enumerate_sites.txt).
