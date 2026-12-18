# Ordinary Foulkes from one row of intermediate index

Local research draft, 14 December 2026. This argument concerns multiplicities over characteristic zero. It needs independent review.

Let $1\le a<b$ and $\lambda\vdash ab$ have at most $a$ parts. Write $H=\log b$,
\[
                 S=[s_\lambda]h_a[h_b],\qquad
                 T=[s_\lambda]h_b[h_a].
\]

**Theorem.** For each fixed $\delta>0$ there are positive constants $A,\kappa$ such that for sufficiently large $b$, if **some** integer $m$ satisfies
\[
                A H^2\le m\le a^\kappa,\qquad m\lambda_m\ge\delta ab,
                                                                    \tag{1}
\]
then
\[
                            T\ge b^{b-a} S,\qquad T>0.              \tag{2}
\]
There is no condition on the distribution of boxes in the earlier rows. Neither $A$ nor the onset is explicit, and $\kappa$ can be small. The result is complementary to [the logarithmic estimate](../logarithmic-bound/Comparison.md) and [the estimate below the first row](../tail-compression/Comparison.md).

## Proof

Take $\gamma_0=1,\alpha_0=\delta$ in [Traces](Traces.md) and use the resulting constants, choosing $\kappa\le1/3$. At both $(n,d)=(a,b)$ and $(b,a)$ we have $m\le d^\kappa$ and $n\ge2\Theta m$ eventually. The row count at either rank follows directly from (1) and $nd=ab$. Hence, writing $K_j^*$ for the maximum weight multiplicity at rank $j$ and $D_j$ for the full Schur dimension,
\[
                 S=(1+o(1))K_a^*/a!,\qquad T=(1+o(1))K_b^*/b!.     \tag{3}
\]
In particular both are positive, since the balanced weight has maximum multiplicity by the two-coordinate strings.

Write $q=b-a$. For $q\ge b/3$, each coordinate added in the Weyl formula increases the log dimension by at least
\[
                    \sum_{i=1}^m\log(1+\lambda_i/b)
                          \ge m\log(1+\delta a/m)\ge m
\]
for large $b$. Thus $\log(D_b/D_a)\ge qm$. We have $\log T\ge\log D_b-C b H$ by (3) and the bound $(1+b^2)^b$ on the number of weights, while $S\le D_a$. This proves (2).

Let $a>2b/3$. At each $a\le j<b$ put $d_j=ab/j$. By (1) we have
\[
 \sum_{i>\lceil H\rceil}\lambda_i\ge
           (m-\lceil H\rceil)\lambda_m\ge\delta ab/2,\qquad
              v_j(\lambda)\ge c_\delta b^2/m .
\]
For the latter, the first $m$ parts exceed $2d_j$ eventually, so their centered squares alone suffice. In particular the hypotheses of [Minors, (2)](../logarithmic-traces/Minors.md) hold uniformly. With exponent ten that result gives $K_{j+1}^*/K_j^*\ge b^{10}$. Multiply over $j$ and use (3) and $a!/b!\ge b^{-q}$ to get $T/S\ge (1-o(1))b^{9q}$. This proves (2).

## An example with several much larger parts

Take $a=b-1$, $N=ab$, $m=\lfloor H^3\rfloor$, $l=\lfloor\sqrt H\rfloor$. Divide $\lfloor N/2\rfloor$ boxes as evenly as possible among the first $l$ parts. Divide the rest as evenly as possible among the next $m$ parts, and append zeros. This is a partition for all large $b$. Then $m\lambda_m/N\to1/2$, so (1) holds. The variation parameters $w_t$ of [the earlier estimates](../tail-compression/README.md) satisfy $w_t=O(l)$ for every $0\le t<l$. Indeed the remaining largest part is comparable to $N/l$, and the quadratic sum is at most $C N^2/l$ while the linear sum is at most $bN$. At $t=l$ the remaining block has $w_l\asymp m$, still only polylogarithmic. For all fixed $t$, the ratio $w_t/\log b$ tends to zero. The first group can also be replaced by an arbitrary partition of its mass into $l$ parts each at least the largest part of the second group, without affecting the limiting value of $m\lambda_m/N$.

The theorem does not require a choice of how many larger rows to remove. It does require a group carrying mass at one scale. For instance a single row and a rectangle with all $a$ rows of length $b$ both fail (1) when $a$ tends to infinity. There is no implication for all remaining shapes.

