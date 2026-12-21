# Four long rows in ordinary Foulkes multiplicities

Research draft of 20 December 2026. Independent mathematical review and formal verification are pending.

We study partitions in which the fourth row has positive limiting share of the area. We propose the ordinary comparison throughout this range, without a bound on the number or size of the remaining rows. The key is to test a permutation trace at a succession of ranks. Failure at every rank would require too few entries in each of several disjoint intervals of a single tableau row.

## 1. The comparison

Work over $\mathbb C$. Let $1\le a<b$, $\lambda\vdash ab$ and write
$$
                  S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem 1.** Fix $\delta>0$. For all sufficiently large $b$, uniformly in $a$ and $\lambda$,
$$
                  \boxed{\quad\lambda_4\ge\delta ab
                                   \ \Longrightarrow\ T\ge S.\quad}        \tag{1}
$$
For each fixed $B>1$, if also $b\le Ba$ and $\ell(\lambda)\le a$, we have
$$
                         T\ge a^{3(b-a)/2} S>0 .                         \tag{2}
$$
In particular every sequence of counterexamples with $b\to\infty$ would have $\lambda_4/(ab)\to0$. The proof gives no numerical onset.

The [earlier result on intermediate rows](../intermediate-rows/Comparison.md) assumes only a third row of positive share but requires $\sum_{i>R}\lambda_i^2=O(a^3)$ for some fixed $R$. In (1) all the lower parts are free. For example, at $b=a+1$ give the first four rows equal shares, up to rounding, of half the area. Divide the remaining area equally up to rounding among $\lfloor\log\log a\rfloor$ more rows. Beyond every fixed $R$ the sum of squares is of order $a^4/\log\log a$. The [clipped variance test](../clipped-variance/Clipping.md) also misses this example. With $H=\log b$ its statistic is $O(H^{80}\log H)=o(H^{84})$.

## 2. A trace estimate with a cycle count

At rank $n$ let $\nu\vdash nd$, $\ell(\nu)\le n$, and put
$$
        D_n(\nu)=\dim\mathbf S_\nu\mathbb C^n,\qquad
        K_n(\nu)=\dim(\mathbf S_\nu\mathbb C^n)_{(d^n)} .
$$
Let $\chi_\nu(\pi)$ be the trace of the coordinate permutation $\pi$ on this balanced weight space. Write $k$ for the number of moved sites and $r=n-\#\mathrm{cycles}(\pi)$, counting fixed points as cycles. Thus $k/2\le r\le k$. The balanced multiplicity is maximal by the two-coordinate strings, and the number of weak compositions of $nd$ into $n$ parts is at most $(Cd)^{n-1}$ for $n\ge2$. In particular
$$
         D_n(\nu)/K_n(\nu)\le(Cd)^{n-1},\qquad
         [s_\nu]h_n[h_d]=\frac1{n!}\sum_\pi\chi_\nu(\pi).           \tag{3}
$$
The identity follows from matrix Cauchy by taking equal degrees in the columns and then permutation invariants.

**Proposition 2.** Fix $p\ge2$, $\delta>0$, $0<\epsilon<1/2$. For $n,d$ sufficiently large, if $\nu_p\ge\delta nd$, then for every permutation with $k\ge2$,
$$
               \frac{|\chi_\nu(\pi)|}{K_n(\nu)}
                         \le d^{-(p-1-\epsilon)r}.                 \tag{4}
$$
The thresholds depend only on $p,\delta,\epsilon$. No comparison of the growth rates of $n$ and $d$ is needed.

In particular, at $p=4$, $n\le d^{13/10}$, the ordinary multiplicity is $(1+o(1))K_n/n!$. Indeed take $\epsilon=1/10$ and sum over at most $n^k$ permutations for each $k$. The excess of the exponent $29/20$ over $13/10$ makes the sum tend to zero. At $p=3$ this argument loses its margin for products of transpositions at comparable ranks.

**Proof plan.** The normalized trace averages exactly under balanced restriction when the deleted sites are fixed. Section 3 brings the rank down to at most $A k\log d$. At that rank we change to an ordinary tableau measure once. Sections 4 and 5 show that the $p$th part is large enough at some smaller rank, except on an event of negligible probability. Sections 6 and 7 estimate the trace there by expanding the Weyl determinant along its largest exponents. Section 8 chooses the constants. The rank comparison follows in Sections 9 and 10.

## 3. Moving the first few rows

A balanced step deletes a fixed coordinate of weight $d$ at rank $j$. Its children are the interlacing labels $\mu$ of size $(j-1)d$, with probabilities $K_{j-1}(\mu)/K_j(\nu)$. Branching has multiplicity one. Hence $\chi_\nu/K_j$ is the conditional expectation of the corresponding normalized child trace. This holds at any bounded stopping time before a moved site is deleted, by iterated expectation. All normalized traces have absolute value at most one.

**Lemma 3.** If $\nu_p\ge\delta nd$, the label $\omega$ at rank $M\le n$ satisfies
$$
                  \Pr\{\omega_p<\delta Md/2\}\le C e^{-c M}       \tag{5}
$$
for sufficiently large $M,d$. Here $C,c$ may depend on $p,\delta$.

Use the [balanced polynomial identity](../balanced-compression/Polynomial.md). For a fixed $h$ and current label $\alpha$, the martingale in decreasing rank $j\ge h$ is given by
$$
  Z_h(\alpha)=\frac{1}{d^h\binom jh}
       \sum_{i_1<\cdots<i_h}\prod_{l=1}^h(\alpha_{i_l}+h-l).
$$
Indeed the numerator before normalization is the scalar of the sum of the principal Capelli minors of size $h$. On the balanced space all such minors have the same trace by permutation symmetry. Restricting the sum to a prescribed set of $j-1$ coordinates proves the conditional expectation identity, as in the linked derivation.

With $x_i=\alpha_i/(jd)$, uniformly for $j\ge2h$,
$$
            Z_h=h!\,e_h(x)+O_h(1/d+1/j),\qquad
                   |\Delta Z_h|\le C_h/j .                         \tag{6}
$$
For the approximation, the terms involving shifts in the numerator sum to at most $C_h\sum_{l<h} j^{h-l}(jd)^l$ by forgetting the order of the indices. The denominator is $(jd)^h(1+O_h(1/j))/h!$. For the increment pad the child by a last zero, which contributes nothing when selected. All entries decrease by a total of $d$. Telescoping the products costs at most $C_h d(jd+jh)^{h-1}$ in the numerator, and the normalization changes by a relative $O_h(1/j)$. This proves (6).

Choose a continuous function $g$ on $[0,1]$ valued in $[0,1]$, zero up to $\delta/2$ and one from $\delta$ on. We can suppose $p\delta\le1$. Approximate $g(x)/x$, extended by zero, uniformly to $1/10$ by a polynomial $P$. Since $\sum x_i=1$, the sum of $g(x_i)$ differs from $\sum x_i P(x_i)$ by at most $1/10$. The latter sum is a fixed polynomial in finitely many elementary symmetric functions by Newton's identities. Those functions lie in a fixed compact box. The increment bound and the exponential inequality for bounded martingale differences give probability at most $C e^{-cM}$ of changing any required $Z_h$ by more than a sufficiently small fixed amount, since $\sum_{j>M}j^{-2}\le1/M$. By (6) the change in the sum of $g(x_i)$ is then less than one. Its starting value is at least $p$, whereas failure in (5) gives at most $p-1$. This proves the lemma.

## 4. One change of measure

At rank $M$ write $\omega=(L,\tau)$ and assume $\omega_p\ge\delta Md/2$. An ordinary path from $\tau$ in rank $M-1$ chooses a uniform semistandard tableau with entries at most $M-1$. At rank $u$ its label is the shape of the entries at most $u$. Equivalently a step has probabilities given by the dimension of the interlacing child divided by that of the parent.

For each full balanced step the change in the tail determines the first part by total size. Conversely an ordinary tail path lifts uniquely if all these first parts give valid interlacings, and otherwise has no lift. At the end the full rank-one label must be $(d)$. All complete paths of either law are equiprobable within that law. Thus the balanced probability of a tail event is at most its ordinary probability multiplied by
$$
            \frac{D_{M-1}(\tau)}{K_M(\omega)}
                          \le \exp(C_\delta(M+\log d)).             \tag{7}
$$
The path identity also gives $K_M(\omega)\le D_{M-1}(\tau)$. This is the [single-row path description](../logarithmic-traces/Separated.md). For the bound use (3) and
$$
 \frac{D_M(\omega)}{D_{M-1}(\tau)}
   =\prod_{i=2}^M\left(1+\frac{L-\omega_i}{i-1}\right).
$$
At most $4/\delta$ parts exceed $L/2$, by total size. Each remaining factor is at least $\delta d/4$. The loss from possible ties at the top is included in the $\log d$ term of (7). The bound applies to joint events at any number of ranks.

**Comparison with a rectangle.** Put $q=p-1$, $P=\lfloor\delta Md/2\rfloor$ and $\zeta=(P^q)$. The ordinary paths of $\zeta$ and $\tau$ can be coupled with containment at every rank, since $\zeta\subseteq\tau$. We recall the [horizontal strip coupling](../clipped-variance/Clipping.md#3-coupling-the-two-restrictions). Connect the two diagrams by successive box additions. For each addition use the unitary embedding of the larger module in the tensor product of the smaller one with the defining representation. The normalized projection onto the larger module has maximally mixed partial trace on the first factor by invariance and trace one. The isotypic projections for the smaller unitary group on that factor commute with the diagonal subgroup action, hence with its isotypic projections on the product. Their joint measurement gives the ordinary restriction laws of both labels. Pieri and the restriction of the defining representation show that the larger child differs from the smaller by one box or none.

Glue these finite joint laws along the common marginal at each intermediate label. Given the resulting chain of nested children, repeat at the next rank, dropping repetitions as needed. Each endpoint has the correct conditional ordinary law regardless of the intermediate labels. This proves simultaneous containment. Only the ordinary paths are coupled this way.

## 5. Missing every rank

Let $m_1>\cdots>m_J$ be proposed full ranks with $m_1\le M$, and put $m_{J+1}=\lfloor m_J/2\rfloor$. Assume $s_i=m_i-m_{i+1}\ge m_i/3$ for $1\le i\le J$. Take $0<f_i\le1$ and $f_i d\ge1$. Write $\omega^{(m)}$ for a balanced descendant.

**Lemma 4.** With the hypothesis at the start of Section 4, for sufficiently large $M,d$,
$$
 \Pr\{\omega^{(m_i)}_p<f_i m_i d\ \text{for all }i\}
    \le \exp(C_{p,\delta}(M+\log d))\prod_{i=1}^J f_i^{s_i}.        \tag{8}
$$
The constant is independent of $J$ and of the $f_i$.

By (7) and containment it suffices to count tableaux of $\zeta$. At full rank $m_i$ the tail rank is $m_i-1$. Hence in the bottom row of this rectangle the number of letters strictly below $m_i$ must be less than $f_i m_i d$. In particular this is true for the letters in the disjoint intervals $[m_{i+1},m_i)$. Each interval permits at most
$$
         \binom{\lfloor f_i m_i d\rfloor+s_i}{s_i}
                              \le (C f_i d)^{s_i}
$$
choices of multiplicities. The assumption on $f_i d$ absorbs the additive one in the binomial bound. Forget column strictness and allow each row to have at most $P$ entries in its remaining alphabet. For $l$ unrestricted letters this gives at most $\binom{P+l}{l}\le e^{C M}d^l$ choices, using $l\le M$ and $l\log(M/l)\le M$, with one choice at $l=0$. Sorted rows are determined by these counts. There are at most
$$
            e^{C_p M}d^{q(M-1)}\prod_i f_i^{s_i}
$$
tableaux in the event. On the other hand the rectangle has dimension at least $(c_\delta d)^{q(M-1-q)}$ by using the $q(M-1-q)$ cross factors of Weyl dimension. This proves (8). The saving from the intervals accumulates while the conditioning cost in (7) occurs once.

## 6. Separating the largest exponents

We need an estimate at a trial rank $m$. Let $\alpha\vdash md$ satisfy $\alpha_p\ge fmd$ with $0<f\le1/p$. The same $k$ sites are moved and $r=m-\#\mathrm{cycles}(\pi)$ is unchanged. For $m$ sufficiently large in terms of $f$ there exists $t$ with
$$
             p\le t\le\lceil2/f\rceil,\qquad
             \alpha_t-\alpha_{t+1}\ge f^2 md/6.                   \tag{9}
$$
Indeed the part after $\lceil2/f\rceil$ is at most $fmd/2$. Telescope from part $p$ and use $\lceil2/f\rceil\le3/f$.

Denote the cycles, including fixed points, by $C$ with lengths $l_C$. Use one independent uniform rotation for each cycle on its set of $l_C$th roots of unity. This gives unit eigenvalues $z_i$, $1\le i\le m$. On cycle $C$ change their common radius to $\exp(x_C/d)$, where $x_C$ is the midpoint of an interval of length $l_C/m$ in a subdivision of $[0,1]$ by these lengths. Write $w_i$ for the resulting eigenvalues. We have
$$
      \frac{|\chi_\alpha(\pi)|}{D_m(\alpha)}
         \le \mathbb E\,\frac{|s_\alpha(w)|}{D_m(\alpha)} .         \tag{10}
$$
Indeed on the permutation times a diagonal matrix the character is a polynomial in the diagonal entries. Only weights constant on each cycle contribute. Give all entries of a cycle the same phase and radius. Extracting degree $l_C d$ in that variable selects precisely weight $d$ on this cycle. The eigenvalues are the rotated roots just described and the inverse radial factor in the coefficient integral is at most one.

Let $A_i=\alpha_i+m-i$. Expand the alternating numerator along its first $t$ exponents. For a choice $I$ of $t$ eigenvalues the remaining indices are $J'$. Cancel both internal Vandermondes. The resulting two Schur polynomials have total degree $md+t(m-t)$ after subtracting their respective staircases. By nonnegative coefficients their product in absolute value is at most its dimension times $\exp(m+tm/d)$. The ratio of this product dimension to $D_m(\alpha)$ is
$$
                \prod_{i\le t<j}\frac{j-i}{A_i-A_j}
                          \le (6/(f^2 d))^{t(m-t)} .               \tag{11}
$$
Each term still has the cross denominator $\prod_{i\in I,j\in J'}|w_i-w_j|$.

**Control of the radii.** For each $i$, uniformly in the rotations and in a subset $B$ of the other indices,
$$
             \prod_{j\in B}\frac{1+d|z_i-z_j|}{d|w_i-w_j|}
                                    \le e^{C m}.                   \tag{12}
$$
Indeed for different cycles $C,E$, the squared distance after radial change is the squared difference of the radii plus their product times $|z_i-z_j|^2$. The quotient is at most $2/|x_C-x_E|$. For $x$ in interval $E$, $|x_C-x|\le2|x_C-x_E|$. Summing the log costs with weights $l_E$ is bounded by $m\int_0^1\log(4/|x_C-x|)\,dx\le C m$. For the same cycle of length $l$ the quotient is at most $1+1/|z_i-z_j|$. The $h$th nearest other root is at distance at least $c h/l$, giving the bound by $l!\ge(l/e)^l$. This also proves that all denominators are nonzero.

Put $U=m-r$. From (10) through (12), summing at most $2^m$ choices, we obtain
$$
 \frac{|\chi_\alpha(\pi)|}{D_m(\alpha)}
 \le e^{Ctm\log(e/f)}
       \max_{|I|=t}\mathbb E
              \prod_{i\in I,\ j\notin I}(1+d|z_i-z_j|)^{-1}.       \tag{13}
$$
The coefficient $C$ here is absolute. This dependence on $f$ will matter at the last trials.

## 7. Integrating the cycles

**Lemma 5.** For each fixed $t\ge2$ and $\eta>0$, for $m,d$ sufficiently large and any $t$-set $I$, the expectation in (13) is at most
$$
               e^{Ctm} d^{-(U-1)-tr+\eta r},                      \tag{14}
$$
with $C$ absolute. Here $r>0$.

Call the points indexed by $I$ selected. For a cycle of length $l$ and one selected point outside the cycle, omit the nearest root. The product of the remaining $l-1$ factors is at most $C^l d^{-(l-1)}$ by root spacing. For detail, an arc of angular radius $s\le\pi$ contains at most $1+ls/\pi$ of the roots, so the $h$th closest root has chordal distance at least $c(h-1)/l$. This bound on the product continues to hold with $d^{-(l-1)}$ replaced by $d^{-(l-h_0)}$ if only $l-h_0$ factors are used and all are at least as far as the second closest.

A cycle with no selected point can be integrated conditionally on the rotations of all cycles containing selected points. For each selected point keep its nearest factor and use the preceding estimate on the others. The integral of the $t$th power of a nearest factor is at most $C l/d$, by summing over the possible roots and integrating $(1+d|1-e^{i\theta}|)^{-2}$. Hölder with $t$ equal exponents bounds the integrated product for the entire cycle by
$$
                           C^{tl} d^{-t(l-1)-1}.                   \tag{15}
$$
These bounds are independent of the selected angles.

First suppose $r\ge (t^2+t)/\eta$. In each cycle containing $h_0\ge1$ selected points, we retain the factors to its $l-h_0$ other points. For each selected point anywhere, dropping one nearest remaining factor if necessary gives exponent at least $l-h_0-1$, with cost $C^l$ by spacing. This loses at most $t h_0+1$ against the exponent in (15) for the entire cycle. The total loss is at most $t^2+t$. As the sum of the exponents in (15) over all cycles would be $tr+U$, (14) follows.

In the other case $k\le2r$ is bounded in terms of $t,\eta$. Choose a small constant $s>0$ such that roots in the same nontrivial cycle have distances greater than $4s$. Suppose first that every two selected points are within $s$. They are in different cycles. Every unselected point of a selected cycle has distance at least $3s$ from every selected point. The factors from these cycles therefore give exponent $t\sum(l-1)$ over the selected cycles, with a constant depending only on $t,\eta$. Reserve one unselected fixed point, which exists for large $m$. Apply (15) to the other unselected cycles. For the reserved point keep its $t$ edges to the selected points. After the preceding bounds, drop the closeness condition and integrate those selected rotations independently with the reserved point fixed. The cost is at most $(C\log(ed)/d)^t$ by the circle integral of the first power. The combined exponent is $tr+(U-t-1)+t=tr+U-1$. The fixed constant and the logarithms are absorbed by $d^{\eta r}$.

Finally, if two selected points are more than $s$ apart, each unselected fixed point is at distance at least $s/2$ from one of them. Its conditional integral using just the two factors is at most $C_s\log(ed)/d^2$, by splitting according to the farther point. This applies independently to at least $m-k-t$ points, with a union over at most $t^2$ pairs. For sufficiently large $d$ the cost per point is at most $d^{-3/2}$. Since $k,r,t$ are bounded here and $m\to\infty$, this is sufficient for (14). This proves the lemma. All constants depending on $t,\eta$ in the two bounded cases were absorbed by enlarging the onset.

**Terminal estimate.** Combining (3), (13) and (14), and using $m-U=r$, gives
$$
       \frac{|\chi_\alpha(\pi)|}{K_m(\alpha)}
        \le \exp(C_0tm\log(e/f))\,
                           d^{-(t-1-\eta)r}.                       \tag{16}
$$
The constant $C_0$ is absolute. The onset can depend on $f,p,\eta$, since $t$ is bounded in terms of $f$. In particular the factor $t$ in the cost is accompanied by the factor $t$ in the exponent gained from the largest rows.

## 8. Choosing the rank

We prove Proposition 2. Write $H=\log d$ in this proof and set $\eta=\epsilon/4$. By (16), choose a constant $u>0$ so small that whenever
$$
                   m\log(e/f)\le 2u k H,                           \tag{17}
$$
and $\alpha_p\ge fmd$, the normalized trace is at most $d^{-(p-1-\epsilon/2)r}$ for sufficiently large $m,d$. Indeed $k\le2r$ and it suffices that $4 C_0 u\le\epsilon/(4p)$, since $t\ge p$.

Start at $n$ and restrict to
$$
                         M=\min(n,\lceil A k H\rceil).
$$
If $M<n$, Lemma 3 ensures the $p$th part is at least $\delta Md/2$ except with probability at most $d^{-(p+2)k}$ by taking $A$ sufficiently large. For $M=n$ the assertion is automatic. Assume this first test succeeds. Choose $0<\gamma<u$ with $\gamma\log(2e/\delta)\le2u$ and $\exp(-u/\gamma)\le1/p$. If $M\le\gamma k H$, use (17) immediately with $f=\delta/2$.

Otherwise use $J$ trial ranks and thresholds
$$
             m_i=\lfloor 2^{1-i}\gamma k H\rfloor,\qquad
             f_i=\exp(-u k H/m_i),\qquad 1\le i\le J .
$$
Stop at the first trial for which the $p$th part is at least $f_i m_i d$. These choices satisfy (17). At fixed $J$, all $m_i$ exceed $k$ for sufficiently large $d$, all the $f_i$ are bounded below by a positive constant, and $f_i d\ge1$. Thus (16) applies uniformly, since $t$ takes values in a fixed finite set and the bound (13) is uniform. The rank differences in Lemma 4 are at least $m_i/3$.

Conditional on any successful initial label at rank $M$, (8) bounds the probability of missing all trials by
$$
         \exp\left(C_{p,\delta}(M+H)-J u k H/3\right).
$$
Choose $J$ large enough, after $A,u,\gamma$ and before the onset in $n,d$, to make this at most $d^{-(p+2)k}$. This order is possible because the constant in (8) is independent of $J$. The number of trials can be very large but is fixed. Average the normalized trace using the stopping rule, bounding it by one on both failure events. We find
$$
       \frac{|\chi_\nu(\pi)|}{K_n(\nu)}
           \le d^{-(p-1-\epsilon/2)r}+2d^{-(p+2)k}
           \le d^{-(p-1-\epsilon)r}
$$
for large $d$. This proves Proposition 2.

## 9. Adding a coordinate

We give a fixed-size version of the [ordered minor estimate](../logarithmic-traces/Minors.md). It uses the same polynomial as Lemma 3 and allows all intermediate ranks. Let $\ell(\lambda)\le a$ and $\lambda_4\ge\delta ab$. For $a\le j<b$ set $D=ab/j$ and let $K_j^\ast$ be the maximum weight multiplicity for $\lambda$ at rank $j$. For sufficiently large $a$ we claim
$$
                  K_{j+1}^\ast\ge c_\delta D^3 K_j^\ast .           \tag{18}
$$

**Choosing the coordinates.** Fix a most balanced weight, with each entry within one of $D$. From a rank $v$ label with specified weights, choose a uniformly random coordinate and branch it off with its assigned weight. Choose the child proportionally to the multiplicity of the remaining specified weights. The polynomial $Z_h$ of Section 3 with fixed denominator scale $d=D$ is still a martingale. Indeed every principal minor belongs to the retained set with probability $(v-h)/v$. Taking normalized traces of the retained sum on the current weight and using its scalar on each child proves the identity. No permutation symmetry of this weight is necessary.

The increment proof in (6) applies with removed size at most $D+1$. The normalized parts now sum to $1+O(1/D)$, and we use the same approximation on $[0,2]$, with error $1/20$ for the polynomial approximation to the quotient. Thus for a sufficiently large **fixed** $s=s(\delta)$, the local label $\mu$ at rank $s$ has $\mu_4\ge\delta s D/2$ with probability at least $1/2$. The bound follows by the proof of (5), first choosing $s$ large and then $D\ge a$ large. In particular $\mu_1-\mu_s\ge c_\delta D$, since $\mu_s\le D+1$.

Some fixed set of $s$ coordinates therefore has at least half the original multiplicity on such local labels. Indeed iterating branching along a fixed deletion order is restriction to these coordinates with the complementary weights prescribed. For a given local label its contribution is its own weight multiplicity times the multiplicity of the complementary weight in the skew Schur function $s_{\lambda/\mu}$.

**Local dimension.** For clarity we recall the fixed-$s$ [rounding argument](../logarithmic-traces/Enlargement.md#1-the-rounding-estimate). With $P=\mu_1-\mu_s$ the largest local weight multiplicity is at most $C_s D_s(\mu)/(1+P)^{s-1}$. In the real interlacing polytope the weight image contains the convex hull of permutations of $\mu$, since these weights occur. It contains the box of radius $P/(2s)$ about the mean in the fixed-sum hyperplane. Indeed the sum of the first $l$ parts exceeds $l$ times the mean by at least $P\min(l,s-l)/s$ for $1\le l<s$. This follows by summing the cross differences, using $(1,s)$ and pairing $(1,j')$ with $(i,s)$ for $\min(l-1,s-l-1)$ distinct pairs of indices. These partial-sum bounds imply containment by sorting linear functionals and summing by parts.

Vary the first $s-1$ partial sums independently within $P/(4s)$ of the constant-weight partial sums on a grid of spacing $4s$, centered there. Consecutive differences are in the box. For each grid point choose a real pattern $Y$ with these partial sums. Send the integral patterns $X$ of a largest weight class to $\lfloor(X+Y)/2\rfloor$ entrywise. Interlacing and the top row are preserved. At most $2^{\binom{s}{2}}$ inputs give one output for fixed $Y$. The partial sums are pattern row sums and each rounding loss is less than $s$, so different grid points give disjoint outputs. Counting the grid proves the bound.

**Enlargement.** On $s+1$ coordinates choose the same most balanced weight of the local total for all these $\mu$. There are at most $C_s D^s$ possible weights. Its multiplicity divided by the old local multiplicity is at least
$$
        c_s D^{-s}(1+P)^{s-1}\frac{D_{s+1}(\mu)}{D_s(\mu)}
          =c_s D^{-s}(1+P)^{s-1}
                         \prod_{i=1}^s(1+\mu_i/(s+1-i))
          \ge c_\delta D^3 .
$$
Each old label retains its skew Schur factor on the complementary weights. Extra labels of length $s+1$ can occur and only increase the new multiplicity. Sum over the good old labels and maximize at rank $j+1$. This proves (18).

**Ordinary multiplicities.** For $\ell(\lambda)>a$ the source vanishes by Pieri. For $b\ge a^2$ use [OpenAI's quadratic stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex). Hence we may assume $a\to\infty$. Suppose first $b\le2a^{6/5}$. Both endpoint ranks are eventually at most $d^{13/10}$ for the respective inner degrees. By Proposition 2 with $p=4$,
$$
          S=(1+o(1))K_a^\ast/a!,\qquad T=(1+o(1))K_b^\ast/b!.      \tag{19}
$$
Both are positive. Multiplying (18) and using $b!/a!\le b^{b-a}$ gives
$$
            T/S\ge(1-o(1))(c_\delta a^3/b)^{b-a}
                                       \ge a^{3(b-a)/2} .
$$
This proves (2), since this range eventually includes every fixed $B$.

## 10. A block retaining the short rows

It remains to consider $2a^{6/5}<b<a^2$. We give the details since the sum of the lower parts may be a positive fraction of $ab$. We adapt the [reserved block construction](../intermediate-rows/Comparison.md#4-larger-gaps-with-a-reserved-last-block). Reserve the first $L=\lfloor a^{11/10}\rfloor$ columns of the entire partition for the last block. Write
$$
  \xi_i=\min(L,\lambda_i),\qquad E=|\xi|\le a L,\qquad
  y_i=\lambda_i-\xi_i,\qquad h_i=y_i-y_{i+1}\quad(1\le i\le a),
$$
with $y_{a+1}=0$. Let $t$ count the parts at least $L$ and write $\rho=(\lambda_{t+1},\ldots)$. Then $t\ge4$ for large $a$.

There is a $j\ge4$, bounded in terms of $\delta$, with $h_j\ge c_\delta ab$. Indeed $y_4\ge\delta ab/2$, and $y_{1+\lceil4/\delta\rceil}\le\delta ab/4$ by total size, padding by zeros. Telescope between these indices.

Put $v=j\lceil a^{6/5}/j\rceil$ and $s=\lfloor b/v\rfloor$. Take block ranks $n_l=v$ for $l<s$ and $n_s=b-(s-1)v$. These lie in $[v,2v)$. With $N_l=\sum_{z\le l}n_z$, define for $i\ne j$
$$
 \begin{aligned}
 H_{i,0}&=0,\qquad H_{i,s}=h_i,\\
 H_{i,l}&=j\left\lfloor\frac{N_l h_i}{bj}\right\rfloor\quad(0<l<s),
          &h_{i,l}&=H_{i,l}-H_{i,l-1}\quad(1\le l\le s).
 \end{aligned}
$$
These differences are nonnegative and differ from $n_l h_i/b$ by at most $j$. Solve for the last height $j$ in each block by
$$
                  \sum_{i=1}^a i h_{i,l}=a n_l-\mathbf1_{l=s}E.     \tag{20}
$$
The solutions are integers for $l<s$ by divisibility and for $l=s$ by summation, since $\sum_l h_{j,l}=h_j$. Subtracting the proportional allocation gives
$$
         |h_{j,l}-n_l h_j/b|\le E/j+\sum_{i=1}^a i
                                   =o(a n_l).
$$
Thus $h_{j,l}\ge c'_\delta a n_l$ for all blocks and large $a$. Form $\nu^{(l)}$ with consecutive differences $h_{i,l}$ and add $\xi$ rowwise in block $s$. The resulting partitions have sizes $a n_l$, sum rowwise to $\lambda$ and all have fourth part at least $c'_\delta a n_l$. All the corresponding target multiplicities at ranks $n_l$ are positive by Proposition 2. Here $2v\le a^{13/10}$ eventually.

**Paying for the upper rows.** Put $m=n_s$, $\nu=\nu^{(s)}$. By the domain property of the symmetric algebra on $\operatorname{Sym}^a\mathbb C^b$, multiplication by fixed nonzero highest vectors for the other blocks injects the highest space for this block into the target. The weights add and raising operators obey the product rule. Thus
$$
              T\ge [s_\nu]h_m[h_a]
                     \ge \frac{D_m(\nu)}{2(Ca)^{m-1}m!} .           \tag{21}
$$
Parts $t+1$ through $a$ of $\nu$ are exactly $\rho$, since $y_i=0$ there. In comparing $D_m(\nu)$ with $D_{a-t}(\rho)$, use the latter's internal factors and the pairs with $i\le t$, $a<j'\le m$. Omit other factors, all at least one. For $i\le4$ these pairs contribute at least $(1+c'_\delta a)^{4(m-a)}$. For $5\le i\le t$ they contribute at least $(1+L/m)^{(m-a)(t-4)}$. We set $D_0(\varnothing)=1$. As $m/a\to\infty$, $L/m\to0$ and $\log m\le(13/10)\log a$, (21) gives for large $a$
$$
                 T\ge D_{a-t}(\rho)
                    \exp\big(m\log a+(t-4)L/4\big).                \tag{22}
$$
On the source side $S\le D_a(\lambda)\le D_{a-t}(\rho)(1+ab)^{ta}$ by keeping the same internal factors. The exponent $ta\log(1+ab)$ is dominated by the gain in (22), since both $m\log a$ and $L$ grow faster than $a\log a$. This proves (1).

The proof leaves diagrams with $\lambda_4=o(ab)$ unresolved in general. In particular a finite number of very large rows below the fourth-row threshold can still coexist with many smaller rows. Neither the estimate at three leading rows nor the shape restrictions alone settle the unrestricted ordinary conjecture.
