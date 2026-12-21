# Row lengths and products in ordinary Foulkes multiplicities

Research draft of 20 December 2026. Independent review and formal verification are pending.

We propose two bounds on the shape of any counterexample. For each fixed positive power of the smaller parameter, only a bounded number of rows can exceed that power times the larger parameter. For the first few rows we obtain a further restriction on the product of their lengths. Together they bound the number of boxes by which the diagram below the first two rows can differ from a rectangle.

## 1. Two comparisons

Work over $\mathbb C$ with $1\le a<b$, $\lambda\vdash ab$. Write
$$
              S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
We may take $\ell(\lambda)\le a$ since otherwise $S=0$ by Pieri. Pad by zeros to length $b$. In the two theorems assume $a<b<a^2$. Beyond this range [OpenAI's quadratic stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) already gives the ordinary comparison.

**Theorem 1.** Fix $0<\epsilon<1$. There exists an integer $P$ such that for all sufficiently large $b$,
$$
        \boxed{\qquad \lambda_P\ge b a^\epsilon
           \quad\Longrightarrow\quad T\ge b^{b-a} S,\quad T>0.\qquad}       \tag{1}
$$
There is no assumption on the share of the first row. In particular for any fixed $\epsilon>0$ there are $R,C$ such that in every sufficiently large counterexample, for some integer $0\le c\le2a$,
$$
                        \sum_{i>R}|\lambda_i-c|\le C b a^\epsilon.           \tag{2}
$$

**Theorem 2.** For every fixed $r\ge3$ and $\epsilon>0$, for all sufficiently large $b$,
$$
 \boxed{\quad \frac{\lambda_1}{b}\ge a^{1/2+\epsilon},
       \qquad \prod_{i=2}^r\frac{\lambda_i}{b}\ge a^{1+\epsilon}
                         \quad\Longrightarrow\quad T\ge S .\quad}           \tag{3}
$$
For any fixed bound on $b/a$ the proof also gives $T>0$ and $T\ge a^{\epsilon(b-a)/4}S$ with the onset allowed to depend on that bound. All thresholds are implicit.

**Corollary 3.** Along every sequence of counterexamples as $b\to\infty$,
$$
           \lambda_2\lambda_3\le b^2 a^{1+o(1)},\qquad
                \sum_{i=3}^b|\lambda_i-c|\le b a^{1/2+o(1)}.                 \tag{4}
$$
If $\lambda_2\ge\delta ab$ for a fixed $\delta>0$ then the last bound improves to $b a^{o(1)}$. The integer $c$ can be taken from the same median rule throughout.

Indeed if $\lambda_2\lambda_3\ge b^2a^{1+2\epsilon}$ then $\lambda_1/b\ge a^{1/2+\epsilon}$, so (3) applies with $r=3$. Thus $\lambda_3\le b a^{1/2+o(1)}$, and $\lambda_3\le b a^{o(1)}$ under the extra hypothesis. Combine with (2) at any fixed small exponent and use $c\le2a$. As usual the upper bounds with $o(1)$ in the exponent mean that every fixed positive slack is allowed eventually.

The [preceding shape theorem](../limiting-shape/Shape.md) gives total deviation $o(ab)$. To see the difference, take $b=a+1$, $\lambda_2=\lfloor ab/4\rfloor$, $\lambda_3=\lfloor b a^{1/4}\rfloor$ and all remaining rows after the third through position $a$ of length $\lfloor a/3\rfloor$. Put all unassigned boxes in the first row. The previous shape restriction holds. The improved bound in (4) excludes such a sequence since the third row alone differs from any permitted $c$ by order $b a^{1/4}$. No conclusion about the unrestricted conjecture is claimed here.

## 2. Ordinary and balanced paths

We use two laws on interlacing rows. At rank $j$ write $D_j(\alpha)$ for the dimension of $\mathbf S_\alpha\mathbb C^j$. At integral mean $d=|\alpha|/j$, let $K_j(\alpha)$ denote the weight multiplicity at $(d^j)$, and $\chi_\alpha(\pi)$ the trace of a permutation $\pi$ on that space. Matrix Cauchy and maximality of the balanced multiplicity give
$$
   [s_\alpha]h_j[h_d]=\frac1{j!}\sum_\pi\chi_\alpha(\pi),\qquad
                 D_j/K_j\le(Cd)^{j-1}                                    \tag{5}
$$
for $d\ge1$. Use two-coordinate strings for maximality and count weak compositions.

Ordinary restriction chooses an interlacing child with probability its dimension divided by the parent dimension. Balanced restriction requires the child to have mean $d$ and uses the ratio of balanced multiplicities. Deleting fixed coordinates preserves the normalized trace $\chi/K$ in conditional expectation by branching. This works up to any stopping rule retaining the moved sites. Both path laws are uniform on their respective complete patterns.

For a decreasing list of real numbers define
$$
 \bar\alpha=\frac1j\sum_i\alpha_i,\qquad
 v_j(\alpha)=\frac{\sum_i(\alpha_i-\bar\alpha)^2+
                         \sum_{i<l}(\alpha_i-\alpha_l)}{j^2-1}.
$$
The sum of squares in the numerator equals $j^{-1}\sum_{i<l}(\alpha_i-\alpha_l)^2$. In particular clipping to an interval cannot increase $v_j$.

Put $H=\log b$. The earlier [clipped variance theorem](../clipped-variance/Clipping.md#1-a-test-at-every-gap) proves the conclusion of (1) if the list $\beta_i=\min(\lambda_i,bH^{40})$ has $v_b(\beta)\ge C_\star H^{84}$. We use that result directly on this region. In the remaining region we prove the following estimate.

**Proposition 4.** Suppose $b\to\infty$, $v_b(\beta)<C_\star H^{84}$ and $\lambda_p\ge b a^\epsilon$ for an index $p\to\infty$. At rank $n=b$ with $d=a$, and also at rank $n=a$ with $d=b$ if $a\ge2b/3$, for every fixed $D>0$ eventually
$$
        \frac{|\chi_\lambda(\pi)|}{K_n(\lambda)}\le b^{-Dk}
                     \qquad (k=|\operatorname{supp}\pi|\ge2).               \tag{6}
$$
We may suppose $0<\epsilon<1$. The idea is to change the number of tracked row differences at each halving. We omit one row at each end of the list. This permits the choice of either end in the comparison of the path laws.

## 3. A reference list with bounded variance

We first keep a bound on the parts outside a short list of possible exceptions. Set $B=H^{40}$ and $V=H^{86}$. At a retained rank $j$ we shall have an auxiliary partition $\nu$ of that rank, of arbitrary mean, with
$$
        \nu_1-\nu_j\le 4jB,\qquad v_j(\nu)\le V.                           \tag{7}
$$
The actual label $\alpha$ is obtained from it by at most $H^8$ additions or removals of horizontal strips. This means a chain with fixed directions once its labels have been chosen. If $t$ strips suffice, interlacing gives $\nu_{i+t}\le\alpha_i\le\nu_{i-t}$ whenever the respective indices exist.

At the initial rank take the list clipped at $\lfloor bB\rfloor$. Removing terminal zeros at $a\ge2b/3$ only decreases the two variance numerators. Rounding the cutoff down reduces all pair differences since the original parts are integers. Hence the initial variance is at most $V/4$ eventually. There are $O(H^4)$ shortened rows by [the clipping bound](../clipped-variance/Clipping.md#1-a-test-at-every-gap). Restore these from the top down, one horizontal strip per row.

**One halving.** Take $l=\lfloor j/2\rfloor$, $l\ge3$. First restrict the reference by the ordinary law. Until its variance has increased by $V/H^2$ from the start of the split, its one-step variance increments have conditional log moments bounded by
$$
          C z^2 B^2 V/j^2,\qquad |z|\le c j/B^2 .
$$
Indeed the variance is an ordinary martingale by the [traceless trace pairing](../balanced-flags/Chain.md#4-following-the-variance). At every intermediate rank the spread is at most $4jB$. A unit change in a child entry changes the variance by at most $CB/j$ by differencing its formula. Apply [the interlacing moment bound](../balanced-flags/Chain.md#3-positive-association), equation (5), with this Lipschitz constant and current variance at most $2V$. This use allows small starting variance.

Stop immediately after crossing, including the step of crossing. With $z=c_1 j/(B^2 H^2)$ small enough, the exponential inequality on the stopped increments bounds the crossing probability by
$$
             \exp(-c jV/(B^2 H^4))=\exp(-c jH^2).
$$
On success clip the reference child to the integer points in the interval of radius $lB$ about its mean. This preserves nonnegativity, reduces pair differences and requires at most $2V/B^2=2H^6$ individual row changes, since every changed term had deviation at least $lB$. Each change uses one horizontal strip in the appropriate order.

The [strip coupling](../clipped-variance/Clipping.md#3-coupling-the-two-restrictions) transports the current chain to ordinary children at rank $l$. For each addition this follows from the Pieri embedding into a tensor product with a symmetric power. Project onto the larger summand, normalize to trace one and measure the two smaller-rank labels. The marginal on the first factor is maximally mixed by unitary invariance, and the commuting isotypic projections give an ordinary coupling with a horizontal strip between the labels. Glue the successive couplings along their common marginals, reversing when necessary. One may then fill intermediate ordinary steps conditionally on the endpoints.

Reweight this joint law by the likelihood ratio of the actual balanced endpoint to its ordinary law. This ratio is at most $D_j(\alpha)/K_j(\alpha)\le e^{2jH}$ by counting complete patterns and (5). It changes the actual marginal to the required balanced law. The reference failure probability is still at most $e^{-c'jH^2}$. Over at most $3H$ splits the total permitted increase is at most $3V/H$ and the strip count at most $O(H^4)+6H^7$. These bounds prove (7) and the strip assertion inductively. The reference is needed only on successful prefixes.

## 4. Choosing how many differences to follow

Set $q_0=\min(p-1,\lceil\log H\rceil)$, $Q=\lfloor H^{10}\rfloor$. Thus $q_0\to\infty$. Fix large constants $A,F_0$ to be specified. For $a_i=\alpha_i+j-i$ and $q_0\le q\le\min(Q,\lfloor j/A\rfloor)$ define
$$
 \begin{aligned}
  U_j(q)&=\frac1q\sum_{i,l=2}^{q+1}\log^+
        \frac{a_i-a_{j+1-l}+1+2j}{F_0 j},\\
  P_j&=\max_q\{\log q+U_j(q)/q\},\qquad
            F=1+(\alpha_1-\alpha_j)/j .
 \end{aligned}                                                              \tag{8}
$$
Here $\log^+ x=\max(0,\log x)$. The statistic is unchanged by adding a constant to the label or taking a rectangular complement, which reverses and negates the parts up to translation. The indices start at two on both sides. The factor $1/q$ occurs twice in $P_j$ so we are adding $\log q$ to an average over pairs.

At the original rank the choice $q=q_0$ gives $P_n\ge\epsilon H/2-O(1)$. The upper entries used are at least $b a^\epsilon$ and the lower ones are at most $2d$ by total size, while $a>\sqrt b$. At any retained rank with $P_j\ge\epsilon H/3$ and maximizing $q$, we have
$$
                     e^{P_j}\le C qF,\qquad F\ge b^{\epsilon/4}             \tag{9}
$$
eventually, since $q\le H^{10}$.

**Variance and large entries.** Suppose (7) and its strip assertion hold and $P_j\ge\epsilon H/3$. Then
$$
         v_j(\alpha)\le C_{A,F_0} q F^2,\qquad
         \#\{i\le j/2:\alpha_i-\alpha_{j+1-i}\ge jF/4\}
                      \le C_{A,F_0} q.                                     \tag{10}
$$
Here and in the following estimates $A,F_0$ are fixed before taking the limit. To prove this, put $G_i=(\alpha_i-\alpha_{j+1-i})/j$ for $1\le i\le\lfloor j/2\rfloor$. We first have
$$
             G_i\le C_{A,F_0}F\min(1,q/i)\qquad
                       (i\le\min(Q,\lfloor j/2\rfloor)).                    \tag{11}
$$
Indeed for $i>q$ take $z=\min(i-1,\lfloor j/A\rfloor)$ in (8). Then $z\ge q_0$, $z\ge c_A i$ and every pair in that average has difference at least $jG_i$. Thus $zG_i/F_0\le e^{P_j}$ and (9) applies. For $i\le q$ use $G_i\le F$.

Write $G_i^\nu=(\nu_i-\nu_{j+1-i})/j$. For $i>Q$, the strip inequality gives $G_i\le G^\nu_{i-t}$ where $t\le H^8$. For any decreasing list, the sum of squared opposite differences is at most twice the centered sum of squares. Also the sum of opposite differences is the sum of absolute deviations from a median, at most twice the pair sum divided by $j$ by averaging over centers. Thus
$$
                  \sum_{i>Q}(G_i^2+G_i)\le C V .
$$
Conversely $v_j(\alpha)\le C\sum_i(G_i^2+G_i)$, by testing a median for the quadratic term and using the triangle inequality for the linear term. Sum (11), using $\sum_{i\le Q}1/i=O(\log H)$ and $F\ge b^{\epsilon/4}$. This proves (10).

**Deleting the more distant end.** Take a median $m_0$ and, if needed, replace $\alpha$ by $(\alpha_1-\alpha_{j+1-i})_{i=1}^j$ so the top part is at least half the range above the corresponding median. This duality takes balanced restriction to balanced restriction, by interlacing and the determinant twist of the dual representation. The mean changes by the same complement. The normalized traces agree in absolute value. Use the original labels for the reference construction.

For this orientation write the label as $(L,\tau)$. Apart from $O_{A,F_0}(q)$ indices, $L-\alpha_i\ge jF/8$. Indeed parts closer to $L$ lie at least $jF/4$ above the median for large $F$ and are counted in (10). The Weyl quotient and the [entropy bound on the largest weight](../logarithmic-traces/Lower.md#3-an-entropy-estimate-for-the-end-of-the-recursion) therefore give
$$
 \begin{aligned}
 \frac{D_j(\alpha)}{D_{j-1}(\tau)}
       &=\prod_{i=2}^j\left(1+\frac{L-\alpha_i}{i-1}\right)
                                           \ge (F/8)^{j-1-C q},\\
 \frac{D_j(\alpha)}{K_j(\alpha)}
       &\le (C\sqrt{1+v_j(\alpha)})^j,\\
 \frac{D_{j-1}(\tau)}{K_j(\alpha)}
       &\le \exp\{C_0[j\log(2q)+qH]\}.
 \end{aligned} \tag{12}
$$
We used $F\le1+b^2$, since the original full labels have size at most $b^2$ and taking complements preserves their range. The final ratio bounds the cost of using ordinary tail paths for a balanced event. Indeed projecting complete balanced paths to their tails is injective, since the first part at each rank is forced by the total. A particular ordinary tail path may have no valid lift. This argument uses the more favorable orientation separately at each split.

## 5. A moment inequality with one omitted index

Delete the first part of the oriented label. In the tail, of rank $R=j-1$, compare the first $q$ upper parts with the lower parts numbered $2,\ldots,q+1$ from the bottom. Let $V_R(q)$ denote the sum in (8) with these index ranges, using the tail rank and shifted tail entries. The shifted entries are unchanged by first-part deletion. Consequently
$$
                |U_j(q)-V_{j-1}(q)|\le C q/j.                             \tag{13}
$$
Indeed the numerator changes by two and the denominator by a factor $j/(j-1)$, and the numerators are at least twice their rank. In this section $V_R(q)$ denotes a score and $V$ without indices remains the variance ceiling.

On one ordinary step from $R$ put $M=R-1-2(q+1)$. For positive integers $g$ with $2g\le M$ we claim
$$
 \log\mathbb E\exp\big(g(V_R(q)-V_{R-1}(q))\big)
     \le gq\left(\frac1{M-2g+1}-\frac1R+\frac1{F_0(R-1)}\right)
                          +\frac{g}{M-2g+1}.                               \tag{14}
$$
The expectation is conditional on the parent. The last summand pays for the missing bottom index.

Here are details using the [prefix moment bound](../three-long-rows/Three.md#4-the-two-ends-of-an-ordinary-restriction). Let $a_i,b_i$ be the shifted parent and child, so $a_{i+1}\le b_i<a_i$. Condition on the child entries remaining after omitting the first and last $q+1$ entries. Write $c$ for the floor of their mean. Set
$$
 \begin{aligned}
 x_i&=a_i-c+R,& x_i'&=b_i-c+R,\\
 y_l&=1-a_{R+1-l}+c+R,& y_l'&=-b_{R-l}+c+R.
 \end{aligned}
$$
Each log loss $\log(x_i/x'_i)$ and $\log(y_l/y'_l)$ is nonnegative. For either list, the exponential moment at $2g$ of the sum of its first $h$ losses is at most $\exp(2gh/(M-2g+1))$ for $h\le q+1$. The bound follows from the exact interlacing sum and positive association in the linked argument and holds at varying $q$.

For an active pair $x_i+y_l>F_0 R$ the child numerator is $x_i'+y_l'-1$. As in [the paired estimate](../three-long-rows/Three.md#5-a-logarithmic-measure-of-spread), concavity of the logarithm bounds its decrement by
$$
   \frac{x_i}{x_i+y_l}\log(x_i/x_i')
       +\frac{y_l}{x_i+y_l}\log(y_l/y_l')
                       -\frac1R+\frac1{F_0(R-1)} .
$$
For the cutoff correction use $z+1\le\max(z,F_0(R-1))(1+1/(F_0(R-1)))$ on the child numerator $z$. Inactive pairs contribute nonpositively.

Sum over active pairs and divide by $q$. Each list of coefficients on the selected indices is decreasing and lies in $[0,1]$. The sum over both lists is the number of active pairs divided by $q$, say $B_0\le q$. Extend the lower list by giving index one the coefficient of index two. This increases the expression since the omitted loss is nonnegative, and adds at most one to the coefficient sum. Each completed list is a convex combination of prefix indicators, allowing the empty prefix. By convexity of the log moment and Cauchy–Schwarz the two weighted sums together have log moment at $g$ at most $g(B_0+1)/(M-2g+1)$. The deterministic terms still have coefficient $B_0$. This gives (14) since the bracket is positive.

## 6. Stopping at a rank with enough spread

Fix $\eta=\epsilon/100$. Take the smallest maximizing index $q$ in (8). Stop when $j\le\max(3A q,2k)$. Otherwise take $l=\lfloor j/2\rfloor$ and keep the same $q$ for this split. It remains admissible at $l$, and $l\ge k$. The next split may use a new maximizer and a new orientation.

Use $g=\lfloor c_2\eta j\rfloor$ on the ordinary tail down to $l-1$. The sum of the brackets in (14) over the split is bounded by
$$
                     C\big((q+g+1)/j+1/F_0\big).
$$
Choose $A,F_0$ large and $c_2$ small so this is below $\eta/4$. Then $2g\le M$ throughout. The sum of the last terms in (14) is $O(g)$ and (13) costs $O(g q/j)$ in the exponent. Since $q\ge q_0\to\infty$, together these give a log moment at most $g\eta q/2$ for the score loss with the endpoint corrections included. For ordinary paths one can always use the deterministic corrections in (13) as upper bounds on liftable paths.

By (12) and the exponential inequality, the balanced probability that
$$
                 P_l<P_j-\eta-C_3(1+k/q)H/j \,                                \tag{15}
$$
is at most
$$
        \exp\{C_0[j\log(2q)+qH]-g\eta q/2-g C_3(q+k)H/j\}
                    \le e^{-(D+5)kH}.
$$
Indeed $g\ge c_2\eta j/2$ eventually. Take $C_3$ sufficiently large after fixing the earlier constants. The term $g\eta q/2$ absorbs $C_0j\log(2q)$ as $q_0\to\infty$. The argument tests the chosen index at the child and then takes the maximum. The two probability bounds use different couplings for the same actual balanced transition. They may be added by a union bound.

Summing the allowed losses in (15) over successful splits gives at most
$$
          3H\eta+C_3 H\sum_{\mathrm{splits}} (1+k/q)/j
                          \le 3H\eta+O(C_3 H/q_0).
$$
For the last inequality sum reciprocals of ranks backwards from the last split, which starts above both $3Aq_0$ and $2k$. Thus $P_j\ge\epsilon H/3$ throughout for large $b$, justifying (9) and (12) by induction. At the stopping rank $m$ the total exceptional probability is at most $b^{-(D+2)k}$.

**Terminal estimate.** The maximizing index satisfies $U_m(q)/q\ge\epsilon H/4$, as $\log q=O(\log H)$. Put $w=\lfloor\epsilon q/200\rfloor$. Then
$$
                         \alpha_w-\alpha_{m+1-w}\ge m b^{\epsilon/8}.         \tag{16}
$$
Indeed pairs using an index less than $w$ have total contribution at most $2(w-1)(2H+O(1))$ to $U_m(q)$ by the size bound. If the gap fails, the remaining pairs contribute at most $q(\epsilon H/8+O(1))$.

We use two estimates from [Limiting shape](../limiting-shape/Shape.md#6-a-trace-bound-at-small-rank), with $d$ the unchanged degree of the original orientation, $\sqrt b\le d\le b$. Thus $\log d\asymp H$, $m\le d^2$ and (16) gives the required gap with exponent $\epsilon/8$.

* For $m\le 2k$ the [flag estimate (17)](../limiting-shape/Shape.md#7-two-bounds-for-unrestricted-ranks) bounds $|\chi|/D_m$ by $e^{-c_\epsilon w kH}$, taking $A$ large enough for $w/m$ to be small. The cost of (5) is at most $e^{2mH}$.
* Otherwise $m\le 3A q$, so $m=O(H^{10})$ and $m\log H=o(w H)$. The [tree integral bound (13)](../limiting-shape/Shape.md#6-a-trace-bound-at-small-rank) gives $|\chi|/K_m\le e^{-c'_\epsilon w k H}$ directly.

Since $w\to\infty$, average back the normalized traces, bounding them by one on exceptional paths. This proves Proposition 4.

## 7. Proof of the row count

If (1) failed for every $P$, choosing successively larger indices and arbitrarily large failing $b$ would give a sequence as in Proposition 4. The clipped variance bound excludes the other region. Thus (6) and (5) give $T=(1+o(1))K_b/b!>0$, taking $D=4$ and counting at most $b^k$ permutations with support $k$.

When $a<2b/3$, adding a coordinate in Weyl dimension contributes at least $(1+a^\epsilon)^p$ per step from rank $a$ to $b$. Hence
$$
       \log(T/D_a)\ge (b-a)p\epsilon\log a-b\log(Ca)-b\log b-O(1).
$$
This exceeds $(b-a)\log b$ eventually since $p\to\infty$ and $b<a^2$. Use $S\le D_a$.

Otherwise $S=(1+o(1))K_a/a!$. At $a\le j<b$ let $K_j^\ast$ be the largest weight multiplicity and set $d_j=ab/j$. Then $v_j(\lambda)\ge(\lambda_1-d_j)^2/(j^2-1)\ge c b^{2\epsilon}$. For $v_j\le\delta_0 d_j^2$ at sufficiently small fixed $\delta_0$, [ordered enlargement](../logarithmic-traces/Changing-rank.md#1-a-fixed-size-subset) gives $K_{j+1}^\ast/K_j^\ast\ge b^{10}$. For larger variance [the minor estimate](../logarithmic-traces/Minors.md) with fixed $l$ satisfying $(l-1)\epsilon>4$ gives at least $b^3$ eventually, since each of the $l-1$ tail averages is at least $\lambda_p/b\ge a^\epsilon$. These estimates allow nonintegral means. Use $a!/b!\ge b^{-(b-a)}$ to contradict failure.

We will also need the following lower bound. The proof, including the trace estimate on the clipped region, gives for some $P$ and all sufficiently large $b$
$$
    \lambda_P\ge b a^\epsilon
        \quad\Longrightarrow\quad
           T\ge D_b(\lambda)/(2(Ca)^{b-1}b!).                             \tag{17}
$$
Indeed use the [clipped trace proposition](../clipped-variance/Clipping.md#2-reduction-to-permutation-traces) when its hypothesis holds. Otherwise violation of this bound for arbitrarily large indices would contradict Proposition 4 and (5). Increase $P$ to cover both conclusions.

Finally in a counterexample there are $O(H^4)$ rows above $bH^{40}$, and the remaining rows have total absolute deviation at most $C bH^{84}$ from a lower median $c$ of the clipped list, by the clipping theorem. Each exceptional row after the index in (1) for exponent $\epsilon/2$ has length at most $b a^{\epsilon/2}$. Since $a>\sqrt b$, the total beyond that fixed index is at most $C b a^\epsilon$. This gives (2).

## 8. A separate scale for the lower rows

We now turn to (3). This step uses the analytic results of earlier drafts. We explain the change of hypotheses in the extraction estimate, since using the original scale for both purposes would impose an extra square-root threshold on the last large part.

Take $n\asymp d$ and split a label of size $nd$ into a fixed upper list $\alpha$ of length $s\ge3$ and a lower list $\beta$ of length at most $N=n-s$. Put
$$
 \begin{aligned}
 \mu&=|\beta|/N,& D&=d-\mu,& J&=D_N(\beta),\\
 \kappa_N(\beta)&=(N^2-1)v_N(\beta).
 \end{aligned}
$$
Here $D$ denotes the residual degree. Pass to a subsequence with converging upper proportions in $|\alpha|$ and pairwise ratios in the extended sense. Use the scales of [the centered integral](../centered-variance/Integral.md). For the first $h$ positive limiting proportions set $d_i=D$. Group the remaining upper rows by ratios with positive finite limits, using as $d_i$ the first part of each group divided by $n$. Define
$$
                B=\frac{D^{h-1}}{(h-1)!}\prod_{i>h}d_i,\qquad
                P=\frac{D}{\min_i d_i}.
$$
In this and the next section $B,P$ are the contour parameters. Assume $D\ge c\sqrt n$, $B/n\to\infty$, and that for some $s_0\ge1$
$$
    \kappa_N(\beta)\le C n^2 s_0^2,\qquad
    D_0=\sqrt n\,s_0\le D,\qquad s_0=o(\min_i d_i).                         \tag{18}
$$
The lower list may be much shorter than $N$, in which case zeros are included.

**Claim.** Under (18) the conclusion of [centered extraction, Section 4](../centered-variance/Extraction.md#4-local-integration-and-positive-extraction) holds, including its estimate up to bounded factors. To specify that estimate put $X_i=\exp(w_i/d_i)$ on the gauge $\sum_{i\le h} w_i=0$. The real $w_i$ for intermediate rows are negative. Write
$$
 \begin{aligned}
 H_n(w)&=\frac1{2\pi\mathrm i}\int_\Gamma
           \frac{u^{D+s-1}}{\prod_i(u-X_i)}\,du,\\
 f_n(w)&=n\log H_n(w)-\sum_i(\alpha_i+s-i-\mu)w_i/d_i ,
 \end{aligned}
$$
where $\Gamma$ encircles the groups near one as in [the contour construction](../intermediate-rows/Contour.md#1-contours). Let $w_*$ minimize $f_n$ on the small ball about the limiting critical point. Use $\Delta(X)=\prod_{i<j}(X_i-X_j)$. The assertion is
$$
   [s_{(\alpha,\beta)}]h_n[h_d]\asymp
       \frac{\mathcal Z_n}{n!}
       D^{-(h-1)}\prod_{i>h} d_i^{-1}\,
                n^{-(s-1)/2}\Delta(X(w_*))>0,                              \tag{19}
$$
where $\mathcal Z_n$ is the trace of the positive minimized operator below. In particular
$$
 \begin{aligned}
   \log\mathcal Z_n&=\log J+f_n(w_*)+O(n^2/B),\\
   f_n(w_*)&=n\log B+O(n).
 \end{aligned}                                                              \tag{20}
$$
All other factors in (19), except $1/n!$, are bounded above and below by fixed powers of $n$ after removing $\mathcal Z_n$. We give a verification of the substitutions into the earlier proofs.

**The change in the weight estimate.** Use $D$ in every contour and saddle calculation. Apply [the lower-weight proposition](../centered-variance/Weights.md) only with the test scale $D_0$. Its hypotheses are $D_0\ge\sqrt n$, $D_0=O(n)$ and $\kappa_N(\beta)\le C n D_0^2$, all in (18). For a content coordinate $K_i$ put
$$
  v_i=|K_i-\mu|/D,\qquad v_i'=|K_i-\mu|/D_0,\qquad
            P_0=\max(1,P D_0/D)=o(\sqrt n).
$$
Then $v_i\le v_i'$ and $P v_i\le P_0 v_i'$. Thus the exponential moments, the subset estimate with any event, and the high-probability bounds (2) through (4) in that proposition hold for the original $v_i$ and $b_i^\ast=e^{C_2P v_i}-1$. In its bound (3) the last exponential becomes $\exp(C n y P_0/\sqrt n)$ for simplex mass $y$. In particular its coefficient divided by $ny$ tends to zero. The [unsigned expansion](../centered-variance/Weights.md#3-shapes-in-the-unsigned-expansion) also applies at $D_0$ since $|\beta|=O(n^2)$ and removing $sn$ boxes or adjoining $s$ zeros costs $O(n^2)$ in the bound on $\kappa$ in addition to a fixed multiple of the original value.

**The degree cap and the class sum.** On the contours the largest absolute log is $O(P/D)=o(1)$, and the weighted variation satisfies $\int e^{cD|\log u|}\,|d\mathcal D|\le CB$ with $d\mathcal D$ the integrand of $H_n$. The first contour has log size $O(1/D)$, and each secondary contour of scale $d_i$ has variation at most $CB e^{-cD/d_i}$. These bounds use only $\min d_i\to\infty$ and separation of successive groups. Thus the complete homogeneous factors, including their zero value for content $k>d$, satisfy the same bounds (2) and (3) of [the integral proof](../centered-variance/Integral.md#1-contours-and-true-degree-rules).

In [the Taylor remainder](../centered-variance/Integral.md#3-error-in-4), the removed letters and the inverse centering factor now cost $e^{O(R_0 nP/D)}=e^{o(n)}$ at any fixed dilation radius $R_0$. In the remaining exponent replace $C R_0 P\sum_i v_i$ by $C R_0 P_0\sum_i v_i'$. Its exponential moment costs at most $C_1^n$ with $C_1$ independent of fixed $R_0$, since $P_0=o(\sqrt n)$. One can therefore take $R_0$ large to pay for the discarded Taylor coefficients. On a marked site $v_i>1$ implies $v_i'>1$, so the estimate $e^{-c\sqrt n}$ per marked site in the large-mark error is retained. The estimates on the cycle profiles use only $B/n\to\infty$. This verifies the use of the signed integral with the actual degree caps.

For clarity, on each equal-content group use the central class sum with weight one at fixed points and weights
$$
         u_l(k)=\chi(|k-\mu|/D)
                 \frac{h_{d-k}(X^l)}{h_{d-k}(X)^l},\qquad l\ge2,
$$
on cycles of length $l$. Here $\chi$ is the same piecewise linear cutoff at the two small fixed radii of [the minimized class sums](../separate-saddles/Minima.md#2-a-bounded-extension-to-all-weights), set to zero before evaluating outside its support. The central logarithm $L_K$ summed over the groups has norm $O(n^2/B)$ and deleting two sites changes it by $O(n/B)=o(1)$. The estimates use $|u_l|\le C^l B^{1-l}$, by the contour bounds and the lower bound $|h_{d-k}(X)|\ge cB$ on the cutoff in the small complex neighborhood. For each isotypic component $\rho$ of the stabilizer at content $K$ use the scalar $\ell_{K,\rho}$ of this logarithm. The minimized operator on that component is
$$
                W=\exp\big(\min_w (f_n(w)+\ell_{K,\rho}(w))\big)I,
                     \qquad \mathcal Z_n=\operatorname{Tr} W .
$$
The minimization uses the real ball of (19). As in [centered extraction, Section 1](../centered-variance/Extraction.md#1-critical-points-and-the-minimized-weight), the reduced operators formed by excluding two sites commute with the pair transfers and the off-diagonal blocks of the squared coupling. They differ in logarithm from the original by $O(n/B)$ on common eigenvectors. These conditions make the weight estimates at $D_0$ available under $W$.

**Local and exterior estimates.** In [the local amplitude bound](../centered-variance/Extraction.md#2-local-amplitudes), after taking the weight expectation the simplex integral is bounded by a constant times
$$
         \int_0^1 n^s y^{s-1}
                 \exp(-cny+Cny P_0/\sqrt n)\,dy=O(1).
$$
The estimate retains the factor $\Pr_W(\mathcal E)^{1/3}$ for an exceptional event. All good-weight restrictions follow from those for $v_i',P_0$ by the two inequalities after (20). In the compact exterior region the factors involving the lower contents still cost $e^{\eta n+o(n)}$ for arbitrarily small fixed $\eta$, using $C\sum_i v_i\le\eta n+C_\eta\sum_i\min(v_i^2,v_i)$. At larger angles the geometric pair sum uses the actual scales $d_i$ and the same unsigned moment at $D_0$. These give [the exterior estimates](../centered-variance/Extraction.md#3-exterior-angles).

Finally the critical points, logarithm derivatives and amplitude bounds for local Gaussian integration are unchanged. The gauge Hessian of $f_n/n$ stays positive definite by the limiting simplex and exponential factors. The perturbation $L_K/n$ tends to zero with its fixed derivatives on smaller neighborhoods. Within a tied scale group the alternant comparison uses $w_i-w_j\asymp(\alpha_i-\alpha_j+j-i)/(n d_i)$ at ties of the limiting parameters. Between groups the differences multiplied by the smaller scale have positive limits. Thus the same analytic division at ties in the proof of (19) applies, with only polynomial losses since $s$ is fixed and $1\ll d_i=O(n)$. This proves the claim by the cited extraction argument. Equation (20) follows from the logarithm norm and the positive finite limiting value of $H_n/B$ at the critical point.

## 9. Bounded ratios in the product criterion

Take $a<b\le K_1 a$ with fixed $K_1>1$. Suppose (3) holds but the asserted bound or target positivity fails along a sequence. Necessarily $0<\epsilon<1/2$ by total size. Write $g=b-a$ and fix $\xi=\epsilon/(100r)$. We may discard cases where the clipped variance theorem or Theorem 1 with exponent $\xi$ applies, since they give the stronger target conclusions.

**Finding the scales.** For a sufficiently large fixed $R\ge r$ the tail after $R$ has total deviation from $c$ at most $O(b a^{2\xi})$ and maximum deviation at most $O(b a^\xi)$ by the proof of (2). Accordingly at rank $b-R$ its $\kappa$ is $O(a^{2+3\xi})$, by testing $c$ and bounding the pair sum by $b$ times the absolute deviation. Deleting zeros down to $a-R$ cannot increase either numerator.

Pass to a subsequence on which for every $i\le R$ the following limits exist,
$$
                   t_i=\lim\frac{\log\max(1,\lambda_i/b)}{\log a}.
$$
They lie in $[0,1]$, with $t_1\ge 1/2+\epsilon$ and $\sum_{i=2}^r t_i\ge1+\epsilon$. Choose $\tau\in(3\xi,4\xi)$ distinct from all these limits, and let $s$ count those above $\tau$. Then $s\ge3$ and
$$
                         \sum_{i=2}^{s} t_i\ge 1+3\epsilon/4 .               \tag{21}
$$
Indeed the total discarded from the original product in these exponents is at most $4r\xi$. At either rank $n=a,b$ split after $s$. Adjoining the fixed number of entries through $R$ to the lower list gives $\kappa_{n-s}(\beta)=O(a^{2+2\tau})$, by testing the same center $c$ and using their deviations of size $O(a^{1+\tau})$. We may take $s_0=a^\tau$ in (18).

After further subselection the two endpoints have the same scale groups, with $D_n=(|\alpha|-s d)/(n-s)\asymp\lambda_1/n$ for $d=ab/n$, and $\min_i d_i\gg a^\tau$ with diverging ratio. Also
$$
                 B_n\asymp\prod_{i=2}^s(\lambda_i/n)
                      \ge a^{1+3\epsilon/4+o(1)}
$$
up to fixed factors. This verifies (18) and the other assumptions of (19) at both endpoints. The source and target are positive on the sequence now under consideration. The scale factors and the two alternants in (19) have ratios bounded above and below by positive constants. Indeed all scales at one end are comparable to their corresponding scales at the other. The limits of $\alpha_i/(n d_i)$ agree, and the differences $\alpha_i-\alpha_j+j-i$ within scale groups are identical. Use the tie bounds following (20).

**A first row of vanishing share.** Pass to a subsequence on which $\lambda_1/(ab)$ converges. If the limit is zero, (19) gives
$$
                \log(T/S)=\log(J_b/J_a)+o(ag).
$$
To see the error size, $f_n(w_*)/n-\log B_n$ has the same finite limit at the two ranks by the limiting contour and the equal limiting upper ratios. The shifts $\mu/(n d_i)$ tend to zero. Also $\log(B_b/B_a)=O(g/a)$ by the formula for $D_n$ and the intermediate scales. Thus the change of the two saddle values is $O(g\log a)+o(a)$, the factorial cost is at most $g\log b$, and $n^2/B_n=o(a)$. The lower dimension satisfies $\log(J_b/J_a)\ge c_1 ag$ for some $c_1>0$. Indeed $|\beta|\sim ab$ and the estimate on total deviation shows that $c/a\to1$ for the common row length $c$, so $a/b\to1$ by the padding. At least half of the lower entries at rank $a-s$ exceed $a/2$. Each new coordinate gives a factor at least $1+a/(2b)$ per such entry in Weyl dimension. Here the positive constant in the log bound is independent of the row length. This proves the desired factor.

**A first row of positive limiting share.** In this case $D_n\asymp a$. The $O(n^2/B_n)$ error in (20) could exceed $g\log a$. Instead retain the minimized traces in (19). We give the comparison because the centering in (18) uses $\mu=|\beta|/(n-s)$.

Extend a content $K$ of the source lower module by $g$ zero coordinates. Its weight space is unchanged, with its old stabilizer action unchanged and the permutations of all zero coordinates acting trivially. For each target component so obtained test the source minimum at the same letters $X$ as the target minimum, scaling $w_i$ by $d_{i,a}/d_{i,b}$. The gauge is preserved. These points and the source minima lie in a fixed compact convex region of real scaled parameters, the intermediate parameters strictly negative and away from zero. On the segments between them $\log H_a$ has uniformly positive Hessian in the gauge by the limiting formula. The class logarithm divided by $a$ has second derivatives $O(a/B_a)=o(1)$ by the holomorphic bounds, so the test value bounds the source minimum from above. The cutoff may be chosen sufficiently small on this compact region.

The difference of the class logarithms on these components is $O(g a/B_a)$. The [central log estimate](../separate-saddles/Minima.md#1-central-logarithms) gives this for removing $g$ unused coordinates. For the old groups, when $g$ is a positive fraction of $a$ use the two absolute norm estimates. Otherwise take $g/a$ sufficiently small. Whenever either cutoff is nonzero, $k=O(a)$ and at every intervening degree $d-k\asymp a$. Both $\mu$ and $D$ change by $O(g)$, so the cutoff changes by $O(g/a)$. For $v\asymp a$, at the fixed letters,
$$
          |h_v(X^l)-h_{v-1}(X^l)|\le C^l B_a/a .
$$
Indeed $h_v-X_1^l h_{v-1}$ omits letter one in the degree-$v$ rule. For $h\ge2$ sum the remaining first-block monomials at fixed degree, costing $O(C^l a^{h-2})$, and the intermediate letters geometrically. For $h=1$ take out half the exponential decay of the intermediate letters using their largest scale $A_1'$. Determine that letter's exponent from the total and sum the others geometrically, giving $C^l B_a e^{-c a/A_1'}/A_1'\le C'^l B_a/a$. The term from $|X_1^l-1|$ also has the required bound. Telescoping, with the denominator of the cycle ratio bounded below by $(c B_a)^l$, gives changes $O(C^l(g/a)B_a^{1-l})$ in cycle weights. Apply the central log difference estimate as in [the same-letter comparison](../separate-saddles/Comparison.md#2-changing-the-rank-in-the-full-class-sum).

For the unperturbed functions at fixed letters, changing the degree $D$ by $O(g)$ costs $O(g/a)$ in $\log H$. Differentiation of the contour inserts $\log u$, of first absolute moment $O(B_a/a)$, and $H\asymp B_a$ uniformly on the intervening real scales. The linear shift in $f$ costs $O(g)$ because the log letters are bounded. Thus $f_b-f_a\ge g\log B_b-O(g)$. Summing over the included components with positive weights yields
$$
          \mathcal Z_b\ge e^{g\log B_b-O(g)}\mathcal Z_a,\qquad
          \log(T/S)\ge g\log(B_b/b)-O(g)
$$
by (19). In view of (21) this is a contradiction as well. This proves the bounded-ratio assertion of Theorem 2.

## 10. Reserving the lower rows at large gaps

It suffices to treat a sequence of failures of (3) with $b/a\to\infty$. We have $a\to\infty$. Apply (2) with exponent $1/4$. The padded zeros imply $c=O(a^{1/4})$. Hence the total area after a fixed number of rows is $O(b a^{1/4})$, and $\lambda_1\ge\delta ab$ for some fixed $\delta>0$ on the sequence.

Set $\zeta=\epsilon/(100r)$ and $L=\lfloor a^{1+\zeta}\rfloor$. Decrease $r$ for the construction, keeping $\zeta$ fixed, by discarding from the original product the final indices with $\lambda_i/b<a^{8\zeta}$. Pass to a fixed remaining index $r_0$. Then
$$
       3\le r_0\le r,\quad \lambda_{r_0}\ge b a^{8\zeta},\qquad
                  \prod_{i=2}^{r_0}(\lambda_i/b)\ge a^{1+3\epsilon/4}.          \tag{22}
$$
The product loss is at most $a^{8r\zeta}$ and a single factor cannot exceed $a$.

Let $E=\sum_i\min(\lambda_i,L)$, $t=\#\{i:\lambda_i\ge L\}$ and choose a large constant $K$, fixed throughout. Use the following desired rank $m_0$ for the final block.
$$
 m_0=
 \begin{cases}
     \lceil a^{1+2\zeta}\rceil & E\ge a^{1+3\zeta},\\
     \lceil Ka\rceil & E<a^{1+3\zeta}.
 \end{cases}                                                              \tag{23}
$$
When $E\ge a^{1+3\zeta}$ we may assume $b>2a^{1+2\zeta}$. Otherwise the original list clipped at $bH^{40}$ has area at least $\min(1,b/L)E$ and at least $b-a$ zeros. Its variance is at least $(b-a)\min(1,b/L)E/(b^2-1)\ge c_1 a^\zeta$ since $b/a\to\infty$, contradicting failure by the clipping theorem. Thus $b\ge m_0$ in either case for large $a$.

In the first case $E\le aL=o(a m_0)$, and in the second this follows from $3\zeta<1$. In both cases $E=o(ab)$.

Set $\xi_i=\min(\lambda_i,L)$, $y_i=\lambda_i-\xi_i$ and $h_i=y_i-y_{i+1}$ using zero padding. Put $J_0=\lceil4/\delta\rceil$. Since $y_1\ge\delta ab/2$ and $y_{J_0+1}\le\delta ab/4$ eventually, choose $j\le J_0$ with $h_j\ge\delta ab/(4J_0)$. Form blocks of rank $v=j\lceil Ka/j\rceil$ until the remaining rank $m$ lies in $[m_0,m_0+v)$. Write the ranks as $n_l$ with final index $z$, and $N_l=\sum_{u\le l}n_u$. Allocate the differences by
$$
 \begin{aligned}
 H_{i,0}&=0,\quad H_{i,l}=j\left\lfloor\frac{N_l h_i}{bj}\right\rfloor
       \ (0<l<z),\quad H_{i,z}=h_i,\qquad (i\ne j),\\
 h_{i,l}&=H_{i,l}-H_{i,l-1}\quad(i\ne j),\qquad
          \sum_i i h_{i,l}=a n_l-\mathbf1_{l=z}E .
 \end{aligned}                                                              \tag{24}
$$
The last equation determines $h_{j,l}$ integrally by divisibility before the last block and by summation there. The other allocations are nonnegative and differ from $n_l h_i/b$ by at most $j$. Thus
$$
      |j h_{j,l}-j n_l h_j/b|
           \le |n_l/b-\mathbf1_{l=z}|E+j\sum_{i=1}^a i .
$$
The first error is $o(a n_l)$ in every block. The second is a sufficiently small fraction of $a n_l$ by choosing $K$ large. Hence $h_{j,l}\ge n_l h_j/(2b)$.

Take the partitions of successive differences $h_{i,l}$ and add $\xi$ rowwise in the final block. Their areas are $a n_l$ and they sum rowwise to $\lambda$. For every $i\le r_0$ their parts satisfy
$$
             \gamma_i^{(l)}\ge \frac{n_l}{2b}(\lambda_i-L)-ja
                                 \ge\frac{n_l}{3b}\lambda_i \,               \tag{25}
$$
eventually by (22). Each block has first share bounded below and $\prod_{i=2}^{r_0}(\gamma_i^{(l)}/n_l)\ge a^{1+\epsilon/2}$, since the loss $3^{r_0-1}$ is fixed. All blocks of bounded ratio have positive target multiplicity by Section 9. Choosing one highest vector from each earlier block and multiplying in $\operatorname{Sym}(\operatorname{Sym}^a\mathbb C^b)$ gives an injection of the whole last highest vector space into the target, by the domain property. Denote the last partition by $\nu$.

## 11. The dimension left in the last block

Write $\rho=(\lambda_{t+1},\ldots,\lambda_a)$. These entries are unchanged in positions $t+1,\ldots,a$ of $\nu$. Use $D_0(\varnothing)=1$ for the empty dimension. The source satisfies
$$
                 S\le D_a(\lambda)\le D_{a-t}(\rho)(1+ab)^{ta} .             \tag{26}
$$
Keep the Weyl factors internal to $\rho$ and bound all pairs incident to the first $t$ positions separately. We show that the last block alone beats (26).

**Large reserved area.** Here $m\sim a^{1+2\zeta}$. The list obtained from $\nu$ by clipping at $m(\log m)^{40}$ contains the entire reserved diagram, and has at least $m-a$ zeros. Its variance is at least $(m-a)E/(m^2-1)\ge c a^\zeta$ by the linear term. Thus the clipped trace estimate and (5) yield
$$
          T\ge [s_\nu]h_m[h_a]\ge D_m(\nu)/(2(Ca)^{m-1}m!).                 \tag{27}
$$
In Weyl dimension retain the internal factors of $\rho$ and the pairs $i\le t$, $a<j'\le m$. For the first $r_0$ rows use (25) and (22). In particular the first contributes a factor at least $c a$ per new coordinate. Every other one of the first $t$ rows has size at least $L$. Consequently
$$
          D_m(\nu)\ge D_{a-t}(\rho)
            (c a^{2+\epsilon/2})^{m-a}(1+L/m)^{(t-r_0)(m-a)} .
$$
Since $\log m=(1+2\zeta+o(1))\log a$, $a=o(m)$ and $L=o(m)$, this gives
$$
        T\ge D_{a-t}(\rho)\exp\big(\epsilon m\log a/4+(t-r_0)L/4\big).
$$
This exceeds (26) since $r_0$ is fixed, $m/a\to\infty$, $L/(a\log a)\to\infty$ and $b<a^2$.

**Small reserved area and many rows of length at least $L$.** Now $K a\le m\le(2K+1)a$. Fix $P_1\ge 40/\zeta$ large enough for (17) with exponent $\zeta/2$. If $t\ge P_1$ then $\nu_{P_1}\ge L\ge m a^{\zeta/2}$ eventually. Thus (27) again holds. All $t$ upper rows contribute at least $(1+L/m)^{m-a}$ each. Since $\log(1+L/m)\ge(\zeta/2)\log a$ eventually and $m-a\ge m/2$, the log gain over $D_{a-t}(\rho)$ is at least
$$
                       (\zeta t/4-3)m\log a\ge(\zeta t/8)m\log a.
$$
Take $K>40/\zeta$ to beat (26).

**Small reserved area and few rows of length at least $L$.** We are left with $r_0\le t<P_1$. Pass to a fixed $t$ and convergent powers $\log\max(1,\nu_i/m)/\log a$ for the first $t$ rows. Choose $\tau\in(3\zeta,4\zeta)$ distinct from their limits, and let $s$ count the limits greater than $\tau$. Thus $r_0\le s\le t$ by (25) and (22). The first $s$ parts have a first part of positive share and a normalized product from index two of at least $a^{1+\epsilon/2}$ eventually.

The lower partition after $s$ in rank $m-s$ satisfies (18) for $s_0=a^\tau$. Indeed the tail $\rho$ has total at most $E<a^{1+3\zeta}$ and largest part at most $L$, so its quadratic and linear contributions are $O_K(a^{2+4\zeta})$ using zero as center. There are only boundedly many further entries each of size $O_K(a^{1+\tau})$. The full $\kappa$ is therefore $O_K(a^{2+2\tau})$. The upper scales exceed $a^\tau$ by diverging factors, $D\asymp a$ and $B\ge a^{1+\epsilon/2}$ up to a fixed factor. By (19) and (20),
$$
           T\ge J\exp\big((\epsilon/3)m\log a\big),\qquad
                                  J\ge D_{a-t}(\rho).
$$
The last inequality follows by retaining the Weyl factors internal to $\rho$. Choose $K>12P_1/\epsilon$. This also beats (26). All choices of $K$ are compatible since $P_1$ is determined before $K$, and the bounded-ratio conclusions are used only after fixing $K$. This completes Theorem 2.

## 12. What is left

The first conclusion is a bound on the number of rows longer than $b a^\epsilon$ for every fixed $\epsilon>0$. The second also constrains their relative sizes. For example along any subsequence with limits $t_i$ as in Section 9 and $t_1>1/2$, a counterexample must have
$$
                            \sum_{i\ge2} t_i\le1.
$$
Otherwise some fixed partial sum exceeds one. Reducing the positive slack to allow for the convergence gives (3), omitting any terminal zero exponents. This statement concerns the sum of the limiting exponents. It does not exchange the limit with the sum of the row lengths.

There is also a bound starting at any prescribed row $r\ge3$ when $\lambda_1\ge b a^{1/2+\delta}$ for a fixed $\delta>0$. In this regime a sequence of counterexamples must satisfy
$$
                 \sum_{i=r}^b |\lambda_i-c|\le b a^{1/(r-1)+o(1)}.
$$
Indeed if $\lambda_r/b$ exceeds $a^{1/(r-1)}$ by any fixed positive power of $a$, then all $r-1$ factors in (3) do so. Apply (2) with exponent $1/(2r)$ for the entries beyond a fixed index and bound the intervening entries by $\lambda_r+c$.

The estimates allow a long common block with errors of order $b$ or larger, and they neither identify a finite set of residual partitions nor establish positivity in the full remaining region. The unrestricted ordinary conjecture remains open in this work.
