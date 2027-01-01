# The logarithmic comparison at width at most $2a$

This note gives a short specialization of [the comparison at logarithmic variation](../logarithmic-bound/Comparison.md) sufficient for [the first reduction](Proof.md#2-first-reduction-by-the-first-row-and-the-variation). It is conditional on the estimates below. It omits the ordered enlargement argument and the change of the fourth cumulant correction between ranks. The trace estimate itself still uses the refined accuracy argument.

## Endpoint estimates used

Assume $a<b,\ |\lambda|=ab,\ \ell(\lambda)\le a,\ \lambda_1\le2a$, so $b\le2a$. Use the notation of the [main proof](Proof.md) and let $H=\log(4b+4)$. At $j=a,b$ put
$$
 d_j=ab/j,\quad F_j=\max\big(1,\max_{i\le j}|\lambda_i-d_j|/j\big),\quad
 v_j=\frac{\sum_{i=1}^j(\lambda_i-d_j)^2+R_j}{j^2-1},\qquad w_j=v_j/F_j^2.
$$
Here $R_j$ denotes the pair sum, unrelated to the cumulant correction of [Parity](../logarithmic-bound/Parity.md). We have $F_b=1$, $F_a\le2$, $H\ge\log(2+j+F_j)$ and $v_j=O(b)$.

Let $M_j=[s_\lambda]h_j[h_{d_j}]$, $D_j=\dim\mathbf S_\lambda\mathbb C^j$, and $K_j$ the weight multiplicity at $(d_j^j)$. For any sufficiently small fixed $\epsilon>0$, if $w_j\ge A_\epsilon H$ and $a$ is large enough, we use
$$
 \begin{split}
 M_j&=(1+o(1))K_j/j!,\\
 \left|\log(K_j/D_j)+\tfrac j2\log(2\pi v_j)\right|
       &\le \epsilon j+O(j/w_j).
 \end{split}                                                       \tag{1}
$$
The first line is [Traces, (2)](../logarithmic-bound/Traces.md). The second is [Accuracy, (2)](../logarithmic-bound/Accuracy.md#1-a-coarse-estimate-with-an-adjustable-constant), since the correction in the normalized logarithm in Parity has modulus $O(1/w_j)$. Increase $A_\epsilon$ to cover both.

## Comparison

By the Weyl formula and $\log(1+t)\ge t/(1+t)$ for $t\ge0$,
$$
 \log(D_b/D_a)=\sum_{l=a+1}^b\sum_{i=1}^a
     \log\left(1+\frac{\lambda_i}{l-i}\right)
       \ge \frac{gab}{b+\lambda_1}\ge\frac{ga}{3}.                    \tag{2}
$$
Suppose $v_b\ge A\log b$, fixing $A$ sufficiently large after choosing $\epsilon$. At rank $b$, (1) applies and $K_b\ge D_b/(1+ab)^b$ by maximality. If $g\ge 40\log b$, then for all large $a$
$$
 T\ge\frac{D_b}{2b!(1+ab)^b}> D_a\ge S .
$$
Indeed $ga/3\ge(20/3)b\log b$, while the log of the denominator is at most $(3+o(1))b\log b$.

Assume $g<40\log b$. The two numerators differ by exactly $2gab$. One $gab$ comes from padding in the pair sum, the other from $ab^2-ba^2$ in the centered squares. Thus
$$
 v_a\ge v_b-\frac{2gab}{a^2-1}\ge v_b-5g\ge v_b/2 ,
$$
with the final step by choice of $A$. In particular $w_a\ge v_b/8$ and both lines of (1) apply at both endpoints. Also $\log(v_b/v_a)\le O(g/v_b)$ by the one-sided estimate just proved. Subtracting the endpoint formulas gives
$$
 \log(T/S)\ \ge\ ga/3-2\epsilon b
    -O(g\log b+bg/v_b+b/w_a+b/w_b)-o(1).
$$
Here the Gaussian terms subtract to $-\frac g2\log(2\pi v_b)-\frac a2\log(v_b/v_a)$ and the log factorial ratio costs at most $g\log b$. Both multiplicities are positive by (1). For fixed $\epsilon<1/100$, the right side is positive eventually since $b\le2a,\ g\ge1$, and the displayed big-O terms are $o(ga)$ uniformly. This proves the specialization. $\square$

## Relation to the paired logarithmic spread

Here is a direct comparison of scales on these bounded-width shapes. Let $n=a$ or $b$, let $m$ be a median of the $n$ rows, and write
$$
   L_n=\frac12\sum_{i=1}^n|\lambda_i-d_n|,\qquad
   V_n=\sum_{i=1}^n|\lambda_i-m|
         =\sum_{i\le n/2}(\lambda_i-\lambda_{n+1-i}).
$$
We have $L_n\le V_n\le 2L_n$. Indeed $n|d_n-m|\le V_n$, and the median minimizes the sum of absolute deviations. Applying $t/(1+t)\le\log(1+t)\le t$ termwise in the definition of $J_n$ yields
$$
             \frac{L_n}{3n}\le J_n\le\frac{2L_n}{n}.
$$
Counting pairs across the mean gives $R_n\ge n L_n$, and bounding each difference by the sum of deviations about the mean gives $R_n\le2(n-1)L_n$. The squares contribute at most $2\lambda_1 L_n$, so
$$
                 nL_n\le(n^2-1)v_n\le6nL_n .
$$
Finally $L_a=E$ and $\max(E,ga)\le L_b\le E+ga$. For the latter use $L_b=\sum_{i\le a}(\lambda_i-a)_+$, and count the $g$ zero rows in its equal deficit. Thus at rank $b$ the two spread statistics and $g+E/a$ agree up to absolute multiplicative constants. This observation alone gives no multiplicity estimate.
