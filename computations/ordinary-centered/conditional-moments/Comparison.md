# Ordinary Foulkes with variation of order $(\log b)^{4/3}$

Local proof draft, 14 December 2026. Independent review pending. This improves the power in the sufficient condition of [the squared-logarithm comparison](../logarithmic-traces/Comparison.md).

For $1\le a<b$, let $\lambda\vdash ab$, $\ell(\lambda)\le a$, and pad by zeros to $b$ parts. Put
\[
     u_b=\frac{\sum_i(\lambda_i-a)^2+\sum_{i<l}(\lambda_i-\lambda_l)}
                 {(b^2-1)\max(1,(\lambda_1-a)/b)^2} .
\]
**Theorem.** There is an absolute $A$ such that for all sufficiently large $b$,
\[
         u_b\ge A(\log b)^{4/3}
      \quad\Longrightarrow\quad
         [s_\lambda]h_b[h_a]\ge b^{b-a}[s_\lambda]h_a[h_b],
                    \qquad [s_\lambda]h_b[h_a]>0.                  \tag{1}
\]
The comparison is ordinary and in characteristic zero. This is a partial asymptotic result with no explicit onset.

## 1. Rank change of the correction

Write $N=ab$, $H=\log(4b+4)$, $P=1+\lambda_1/b$, $q=b-a$. At rank $j$ write $v_j$ for the variance parameter, $F_j$ for the normalized width, $R_j$ for the correction in [Correction](Correction.md) and $d_j=N/j$. At the endpoints, where the mean is integral, let $M_j=[s_\lambda]h_j[h_{d_j}]$, $D_j$ the full Schur dimension and $K_j^*$ the maximum weight multiplicity. Write $u_j=v_j/F_j^2$.

We need a bound for the correction along a chain with $a>2b/3$, $F_j\asymp P$, $v_j\asymp v_b$ and $v_b\gg1$. In this range
\[
         |R_{j+1}-R_j|\le C P^3/v_b^2,\qquad |R_j|\le C P^2/v_b.    \tag{2}
\]
Indeed the variance numerator at rank $j$ is
\[
       \sum_i\lambda_i^2-N^2/j+\sum_i(j+1-2i)\lambda_i .
\]
Adding one zero increases it by $N+N^2/(j(j+1))=O(b^2)$. Thus $|v_{j+1}-v_j|\le C(1+v_b/b)\le C' P$ using $v_b\le C b P$. For the centered shifted list of [Potential, Section 1](Potential.md) the existing entries change by $O(1)$ and a single entry of size $O(b)$ is added. The list has entries bounded by $C bP$, and the sum of their absolute values is $O(b^2)$ since the partition has total $N$. Therefore the changes of the power sums $S_h$, $h=2,3,4$, are $O(b^h P^{h-2})$, and $|S_h|\le C b^{h+1}P^{h-1}$. These estimates also hold for the staircase. In the cumulant formulas of Potential the coefficient of $S_2^2-(S_2^0)^2$ has size $O(b^{-5})$ and change $O(b^{-6})$ by the explicit rational expression. It follows that $|\Delta c_3|\le C P^2$, $|\Delta c_4|\le C P^3$. Insert these, the variance change and $|c_h|\le C v_b P^{h-2}$ into
\[
            R_j=\frac{c_4}{24 v_j^2}-\frac1{24 v_j}
                          -\frac{c_3^2}{12 v_j^3}.
\]
This proves (2). The centered moments here are defined also at nonintegral means.

## 2. A modest adjustment to local enlargement

In the range $a>2b/3$, $a\le j<b$, write $s=\lceil\log b\rceil$. For fixed $c_0>0$, whenever
\[
                 c_0 s^{31/6}\le v_j\le \delta d_j^2              \tag{3}
\]
with sufficiently small fixed $\delta>0$, one has $K_{j+1}^*/K_j^*\ge b^{10}$ eventually. For $v_j>d_j^2/s^2$ use the fixed subset proof of [Changing-rank, Section 1](../logarithmic-traces/Changing-rank.md). Below this cutoff use [Enlargement](../logarithmic-traces/Enlargement.md). The only change needed in its proof is that the spread of the selected local label in (4) there is bounded below by $c\sqrt{s v_j}\ge c' s^{37/12}$. The selection uses $v_j\gg s$ and $v_j s/d_j^2=o(1)$, both valid. Since $37/12>3$ the ratio in the small-spread part of Section 3 there still has last factor at least $\exp((s-1)(\log s)/12-O(s))$. This absorbs both the first two factors and the selection cost. The large-spread calculation there is unchanged. This proves (3)'s consequence.

## 3. Endpoints

As in the squared-logarithm comparison, $P/3\le F_b\le P$,
\[
           v_b\le C aP,\qquad u_b\le C a/P,\qquad
                     v_j/d_j^2\le C/u_b\quad(a\le j\le b).
\]
Use (1) of [Iteration](Iteration.md) at $b$. It gives $M_b=(1+o(1))K_b^*/b!>0$. Since the number of weights is at most $(1+b^2)^b$ we have $\log M_b\ge\log D_b-C b H$. Weyl dimension gives
\[
                          \log(D_b/D_a)\ge q a/P                   \tag{4}
\]
by summing the lower bounds $\lambda_i/(b+\lambda_1)$ for the logarithmic factors on each new coordinate.

For $q\ge a/2$ the gain in (4) is at least $c b u_b$. For $q<a/2$ with $q\ge P H^{4/3}$ it is at least $a H^{4/3}$. In both cases $M_a\le D_a$ proves (1). Otherwise $a>2b/3$ and $q<P H^{4/3}$. The numerator of $v_j$ increases by exactly $2qN$ over the whole range, so
\[
                  v_a\ge v_b-C q\ge v_b/2,\qquad v_a\le C v_b
\]
by $v_b\ge P^2 u_b/9$ and the choice of $A$. At every intermediate rank $v_j\asymp v_b$ by numerator monotonicity and $F_j\asymp P$ by comparison with the largest part and the mean. Thus $u_j\asymp u_b$ and (2) holds. Apply Iteration to the source as well with a fixed multiple of $H$ as size parameter if necessary. We have
\[
                  M_b/M_a=(1+o(1))(K_b^*/K_a^*)\,a!/b! .           \tag{5}
\]

If $P\le H^{23/12}$, apply [Potential, (1)](Potential.md) to the endpoint probabilities. The Gaussian contribution in logarithms is at least $-C q H-C b q/v_b$ because $\log(v_a/v_b)\ge-C q/v_b$. By (2) the correction changes by at most $C q P^2/v_b+C b q P^3/v_b^2$. Including both estimate errors, the factorial ratio and (4) yields
\[
 \log(M_b/M_a)\ge q a/P-
        C\big(qH+bq/v_b+bqP^3/v_b^2+b/H^2+u_b/H^{1/6}\big).
\]
Every subtracted term is $o(q a/P)$. In particular the third has relative size $O(P^4/v_b^2)=O(1/u_b^2)$, the fourth has relative size $O(H^{-1/12})$ and the fifth uses $u_b\le C a/P$. The remaining gain exceeds $q\log b$.

If $P>H^{23/12}$, then at every intermediate rank
\[
                  v_j\ge c u_b P^2\ge c' H^{31/6},
                   \qquad v_j/d_j^2\le C/u_b=o(1).
\]
Use Section 2 at each rank. Equation (5) gives $M_b/M_a\ge(1-o(1))b^{10q}a!/b!$, which proves (1).

For example, if $\lambda_1\le C b$ then $\sum_i|\lambda_i-a|\ge C' b(\log b)^{4/3}$ suffices by the pairwise linear sum. For a rectangle of height $l\le b/2$ dividing $ab$ with $l\le a$, the quadratic sum alone gives $u_b\ge l/2$, so a sufficiently large multiple of $(\log b)^{4/3}$ in height suffices. Near a single row and near certain other rectangles the hypothesis can still fail.

