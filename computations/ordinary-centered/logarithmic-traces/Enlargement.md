# Enlargement for a near-diagonal comparison

Use $N=ab$, $a\le j<b$, $a\ge 2b/3$, $d=N/j$ and $s=\lceil\log b\rceil$. For a label $\lambda$ of size $N$ and length at most $a$, write $K_j^*$ for its maximum weight multiplicity on $j$ coordinates. This is attained at any weight with coordinates differing by at most one. Write $v_j$ for the variance parameter at rank $j$.

**Lemma.** For any fixed $c_1,C_1>0$ and sufficiently large $b$, if
\[
                     c_1 s^{11/2}\le v_j\le C_1 d^2/s^2,             \tag{1}
\]
then $K_{j+1}^*\ge e^{c s\log s}K_j^*$ for an absolute $c>0$.

## 1. The rounding estimate

For a local label $\mu$ on $s$ coordinates of spread $P=\mu_1-\mu_s$ one has
\[
                D_s(\mu)/K_s^*(\mu)\ge
                                ((1+P)/(C s^3))^{s-1}.             \tag{2}
\]
Here is a modification of Section 1 of [Ordered](../balanced-flags/Ordered.md). The interlacing polytope with top row $\mu$ projects by successive row sum differences onto a set containing the box of radius $P/(2s)$ around the mean in the hyperplane of fixed sum, by the partial-sum argument there. Choose each of the first $s-1$ **partial sums** independently within $P/(4s)$ of its value at the constant weight, using a grid of spacing $5s/t$ with $t=1/(8s)$. The final sum is fixed. Consecutive differences then lie in the required box. Choose one real pattern $Y$ for each grid point. Map the largest integral weight class to integral patterns by
\[
                         X\longmapsto \lfloor(1-t)X+tY+\theta\rfloor
\]
entrywise with common uniform $\theta\in[0,1)$. Interlacing and the top row are preserved. For one input entry, the probability of an ambiguous output at that position is at most $2t$, by checking its two integer neighbors. An output entry has at most two possible inputs since $1-t>1/2$. For each $Y$ choose a shift for which the average number of ambiguous entries over the class is at most $2t\binom{s}{2}$. At least half the inputs then have at most $s$ ambiguous entries. Ambiguity here is defined for the scalar map on all integers, so any such output has at most $2^s$ preimages. Thus at least $2^{-s-1}K_s^*$ distinct patterns result at this grid point. Each partial sum of the output weight is the sum of one row of the pattern. It is therefore within $s$ of the corresponding convex combination of partial sums. Different grid points therefore give disjoint sets. Counting the grid yields (2), absorbing the exponential loss in $C$.

## 2. Selection of a local label

Fix a most balanced weight $\eta$ at rank $j$. By the disjoint-pair argument in Section 2 of Ordered, some fixed set $I$ of $s$ coordinates has at least $c b^{-4}$ of the weight space in local labels $\mu$ satisfying
\[
 \begin{split}
  c v_j\le Y\le 12 d^2/s,\qquad
  s(s-1)Y=\sum_i\mu_i^2+\sum_{i<l}(\mu_i-\mu_l)-\sum_{i\in I}\eta_i^2.
 \end{split}                                                       \tag{3}
\]
To check its hypotheses, $d\asymp b$ and the mean subset energy $\xi$ is between $v_j/2$ and $2v_j$ by the Casimir formula there. The estimate for discarded high energies is $O(\xi^2 s/d^2)=o(\xi)$ by (1). These are the only size requirements in that selection argument, together with $s\to\infty$, $j\ge s$, $v_j\ge1$ and $d\le b^2$. In particular the stronger powers in the statement of Ordered are unnecessary here.

As in Section 3 of Ordered, at least $s/32$ parts of $\mu$ are at least $d/4$, by Cauchy–Schwarz and $\sum_i\mu_i^2\le14s d^2$. Also $Y\le C(P+P^2/s)$ by subtracting the square of the mean. Since $v_j\gg s$, this yields the stronger spread bound
\[
                           P\ge c\sqrt{s v_j}\ge c' s^{13/4}.       \tag{4}
\]

## 3. The enlarged local weight

Pad $\mu$ by zero and choose a most balanced weight on $s+1$ positions at the given local total. If $P\le d/\sqrt s$, the variance parameter of this padded label is at most $C d^2/s^2$. Indeed its centered sum of squares is bounded by $sP^2+(d+1)^2$ using the previous local mean as center. Its linear sum is at most $s^2 P+s(d+1)=O(d^2)$ since $d\asymp b$. Entropy bound (4) of [Lower](Lower.md) and Weyl dimension give
\[
 \frac{K_{s+1}^*(\mu)}{K_s^*(\mu)}
    \ge (s/(C d))^{s+1}
       \prod_{i=1}^s\left(1+\frac{\mu_i}{s+1-i}\right)
                    \left(\frac{1+P}{C s^3}\right)^{s-1}.
\]
All parts are at least $d/3$ for large $b$. Thus the first two factors together are at least $e^{-O(s)}$ since $\log d=O(s)$. By (4) the last factor gives $\exp(\Omega(s\log s))$.

If $P>d/\sqrt s$, use (7) of Ordered, valid without a variance hypothesis. Its first factor is at least $(Csd)^{-s}$, its product is at least $(d/(4s))^{s/32}$, and its last factor is at least $(d/(C s^{11/2}))^{s-1}$. The resulting growth is even larger because $\log d\asymp s$.

The local total is fixed across all selected labels. Choose the same enlarged content on those positions in all summands, retaining the other positions' weights. The coefficients in the Schur expansion in the local alphabet persist on appending a slot by the Littlewood–Richardson rule. The estimates therefore add, as in the last paragraph of Ordered. The loss $c b^{-4}$ in selection is $e^{-O(s)}$. Rebalancing globally can only increase multiplicity. This proves the lemma.

