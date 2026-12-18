# The signed integral at a smaller residual degree

Local research draft for review, 15 December 2026. Let $r\ge3$ be fixed, $n\asymp d\to\infty$, $\lambda=(\alpha,\beta)\vdash nd$ with upper list $\alpha$ of length $r$ and $\ell(\beta)\le N=n-r$. Put
\[
              m=|\beta|,\quad \mu=m/N,\quad D=d-\mu,\quad
              J=s_\beta(1^N),\qquad
              R(X)=[s_\beta(Y)]\prod_{i,j}(1-Y_j/X_i)h_n[h_d(X,Y)] .
\]
The denominator in $\mu$ is $N$. Assume
\[
                D\ge c\sqrt n,\qquad
                           \kappa_N(\beta)\le C nD^2               \tag{1}
\]
as defined in [Weights](Weights.md). In particular $|\alpha|=nD+r\mu\sim nD$.

Pass to subsequences with converging upper proportions relative to $|\alpha|$ and all pairwise ratios having extended limits. The first $h\ge1$ proportions are positive, possibly $h=r$. Take $d_i=D$ for $i\le h$. Group the remaining rows by positive finite limiting ratios, and let $d_i=A_i$ be the first part of each such group divided by $n$ on the whole group. Set
\[
      B=\frac{D^{h-1}}{(h-1)!}\prod_{i>h} A_i,\qquad
      P=\max_{1\le i\le r} D/d_i .
\]
We require $B/n\to\infty$ and $P=o(\sqrt n)$, so every $d_i\to\infty$. Put $X_i=e^{w_i/d_i}$ on the gauge $\sum_{i\le h}w_i=0$, with real parameters in a compact set satisfying $w_i<0$ for $i>h$. Allow bounded imaginary parts.

## 1. Contours and true degree rules

Use the contour $\mathcal D,H=\mathcal D(1)$ of [Contour, (2)](../intermediate-rows/Contour.md) with exponent $D+r-1$ and log coordinate $z=-\log u$. The estimates there use the first scale $D$ in the exponential and are unchanged after replacing the absolute log bound and moment by
\[
       |z|\le C P/D,\qquad
                      \int e^{cD|z|}\,d|\mathcal D|(z)\le C B.       \tag{2}
\]
Indeed the circle near one has diameter $O(1/D)$ and variation $O(B)$. Each secondary contour of scale $A$ has $|z|\le C/A$ and variation $\le C B e^{-cD/A}$ by the same pole distances, since $D/A\to\infty$. These estimates hold also for $h=1,2$ as in [Extension](../volume-gain/Extension.md); for $h=r$ only the first circle occurs. On compact sets the limit with derivatives is
\[
        H/B\longrightarrow g(w)=
         \mathbb E e^{\sum_{i\le h} w_i U_i}\prod_{i>h}(-w_i)^{-1},
\]
where $U$ is uniform on the simplex of $h$ parts. This follows by scaling $u-1$ by $D$ in the first circle.

For integer $0\le k\le d$ the actual rule is $h_{d-k}(X^l)$ for a cycle of length $l$, and it is zero for $k>d$. Put $v(k)=|k-\mu|/D$. Uniformly over all phases at the given real radii,
\[
             |h_{d-k}(X^l)|\le C^l B\,e^{C l v(k)}.               \tag{3}
\]
The degree $t=d-k$ is $\le D(1+v(k))$. The first $h$ letters therefore cost at most $e^{C l(1+v(k))}$ per monomial and there are at most $C D^{h-1}(1+v(k))^{h-1}$ choices for them once the intermediate exponents are fixed. Sum the latter geometrically. This proves (3), which allows $d/D$ to be unbounded. At a root cycle the degree $k$ is the average of the corresponding $l$ ordinary exponents $K_i$ whenever the total is divisible by $l$. Hence $l v(k)\le\sum_{i\ {\rm on\ cycle}} v(K_i)$. Nonintegral powers cancel under cyclic rotation.

For a fixed site the extended rule $\mathcal D(e^{(k-\mu)z})$ agrees with the actual one for $k\le d$. The difference $\Delta(k)$, actual minus extended, has bound $C B e^{C P v(k)}\mathbf1_{v(k)>1}$ by (2).

## 2. A normalization also valid at zeros of the contour integral

Take a nonzero complex $H_0$ with $|H_0|\asymp B$. Use any $a_0=O(1/D)$. Let $c_H=H/H_0$ and $b_j=-\log X_j-a_0$, with local log choices. On $\Sigma=\{t_j\ge0,\ \sum t_j\le1\}$ put
\[
 \begin{split}
     q_k(t)&=H_0^{-1}e^{-a_0(k-\mu)}h_{d-k}(X)
                                -c_H\sum_j t_j e^{(k-\mu)b_j},\\
     g_l(k)&=H_0^{-l}e^{-l a_0(k-\mu)}h_{d-k}(X^l) \quad(l\ge2).
 \end{split}
\]
Write $V_K$ for the weight spaces of $\mathbf S_\beta(\mathbb C^N)$, $S_K$ for their stabilizers and $\chi_K$ for the corresponding traces. Then
\[
  \frac{n!R(X)}{H_0^n\prod_i X_i^\mu}
      = \frac{n!}{N!} c_H^r \int_\Sigma
          \sum_K\sum_{\pi\in S_K}\chi_K(\pi)
             \prod_{\pi i=i}q_{K_i}(t)
             \prod_{c:|c|\ge2}g_{|c|}(k_c)\,dt
                                     +O(J e^{-c n}).               \tag{4}
\]
Here $k_c$ is the common content on cycle $c$.

The algebra is [the simplex identity](../signed-integral/Integral.md), Section 1, with the [marked cutoff argument](../tilted-weights/Cap.md). For clarity, a permutation moving $f$ letters and a choice of $s$ marked correction sites leave $F=n-f-s$ extended sites and $M=F-r$. On the extended log letters use the functional $\mathcal D/H_0$ in centered coordinate $z-a_0$. Its mass is $c_H$. In the Taylor identity through degree $M$, this gives a factor $c_H^r$ and each one of the $M$ factors has the positive functional minus $c_H$ times its subtracted part. This follows by first dividing the functional by $c_H$ when nonzero and then by polynomial continuity in its moments, including the case $c_H=0$. Summing the marks recovers the actual rules. The factorial cancellation uses $n^{\underline{f+s}}/N^{\underline{f+s}}$ and $F!/M!$ as before. The centering exponential independent of the marked and moved letters is $e^{a_0(m-N\mu)}=1$. These statements use only exact Taylor coefficients, whose signed translation is determined through the rank by [Translation, Section 1](../linear-tails/Translation.md).

## 3. Error in (4)

We detail the changes to [Cap, Section 1](../tilted-weights/Cap.md) for this scale. The cycle profile with $j$ nontrivial cycles on $f$ moved letters receives the factor $C^f B^{j-f}$ after normalization. The sum over profiles is $e^{O(n^2/B)}=e^{o(n)}$ and its tail at $f\ge n/4$ is $e^{-c n\log(B/n)}$ by inserting $(B/n)^{f/4}$ as in [Extraction, Section 1](../separate-saddles/Extraction.md).

For $F\ge n/2$ the common Taylor cutoff is $M\ge n/3$. On a fixed circle $|x|=R_0>1$ in the log dilation variable, the extended logs after centering and recombining are $a_0+x(z-a_0)$ and $a_0+x b_j$ for the subtracted ones. All have modulus at most $C R_0 P/D$. Expand by the subtracted alphabet last as in [Cycles, Section 3](../square-sum/Cycles.md). This gives ordinary rank-$n$ positive shapes $\nu\subseteq\beta$ with at most $rn$ boxes removed. The subtracted monomials and their twist cost at most $e^{C R_0 nP/D}$, since $\mu=O(n)$. This is $e^{o(n)}$ for fixed $R_0$. On the ordinary positive letters retain the twist by $\mu$ on the extended sites. Together with (3) on moved letters and the error bounds, the cost after extracting scale powers is bounded on each weight by
\[
                           C^n\exp(C R_0 P\sum_i v(K_i)).
\]
This computation uses the deviations on moved letters in (3), avoiding a cost exponential in $nd/D$. By [Weights, Section 3](Weights.md), its expectation in each positive shape is at most $e^{C'n}$ with $C'$ independent of fixed $R_0$ for all sufficiently large $n$, since $P=o(\sqrt n)$. The total contour variation after normalization and the sum of unsigned dimensions divided by $J$ cost $e^{C''n}$ independently of $R_0$ by (2) and the dual Pieri argument of Cycles, Section 3, using $m=O(n^2)$. On the simplex side the same expectation bound uses the rank-$N$ content law of $\beta$ and the direct product bound for the $M$ factors. The scalar $|c_H|^r$ is bounded. Taking $R_0$ sufficiently large, Cauchy's estimate above $M$ therefore gives $e^{-A n}$ for any fixed $A$ eventually before summing the profile bound and all $2^n$ marked subsets.

For $F<n/2$ use the unexpanded estimates at $x=1$. On the original side remove the subtracted alphabet first. For a monomial at an extended site the rule after normalization costs at most $C e^{C P v(K_i)}$ by (2). The inverse factor $\prod X_i^{-\mu}$ costs $e^{O(n P/D)}$. Each marked site must have $v(K_i)>1$, so the same subset estimate on all positive sites leaves an additional saving $e^{-c s\sqrt n}$ by using half its coefficient on the marked coordinates. The simplex expansion by marked sites has the same bound in rank $N$. Thus the total per profile and subset costs $e^{C n-c s\sqrt n}$ besides the profile bound. Either $s\ge n/4$ or $f\ge n/4$, which pays $2^n$ subsets and all remaining costs. This includes cases $M<0$ on the original side. The estimates prove (4).
