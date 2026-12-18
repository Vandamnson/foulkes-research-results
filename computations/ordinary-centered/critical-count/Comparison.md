# A block of equal even rows

Local research draft, 15 December 2026. The arguments below and in the linked notes await independent mathematical review. They concern the ordinary characteristic-zero Foulkes inequality.

## 1. Statement

Fix integers $q\ge1$ and $k\ge0$, put $b=a+q$ and write
\[
                     S=[s_\lambda]h_a[h_b],\qquad
                     T=[s_\lambda]h_b[h_a].
\]
For all sufficiently large $a$ depending on $q,k$, the proposed result is
\[
  \boxed{\quad S\le T\quad\text{if at least }a-k\text{ of the }a
              \text{ padded rows have the same even length }0\le c\le b.\quad}
\]
Here $\lambda\vdash ab$ has at most $a$ rows. Equivalently allow $r\ge1,l\ge0$ fixed and
\[
        \lambda=(c+\alpha_1,\ldots,c+\alpha_r,c^{a-r-l},
                               c-\beta_l,\ldots,c-\beta_1),
\]
where the two lists are weakly decreasing and nonnegative, with $\beta_1\le c$ if present. Allowing zero entries gives the first formulation by a finite union over choices of $r,l$, including $r=1$ with a zero upper difference when needed.

No estimate of the threshold is obtained. The even-length hypothesis includes $c=0$ by a separate fixed-height theorem. For $0<c=o(a)$ even there is the stronger conclusion $T>0$ eventually and $S/T\to0$ whenever $\max(c,\alpha_2)\to\infty$, with missing $\alpha_2$ taken as zero.

## 2. The intermediate product and the count

Write $m=\alpha_2$, $\mu=(\alpha_2,\ldots,\alpha_r)$, $\gamma=(c^q,\beta)$ and
\[
        B=\prod_{i=2}^r(1+\alpha_i/a),\qquad
        N=\prod_{p_i\in(\mu,\gamma)}(1+p_i/N).
\]
Consider first $0<c=o(a)$ even, $B\asymp a$, $m=o(a^2)$ and $R_*\log a=o(a)$ for $R_*=1+\max(m,c)/N$. Then $N\asymp a$, since the decreasing product on the right at $a$ is $(1+o(1))B\asymp a$. Thus [Tilt](Tilt.md) applies. Use [the local limit](Limit.md) and [the alternating extraction](Extraction.md) on subsequences with their specified limits. At fixed $c,\beta$ both coefficients are eventually positive, with
\[
    \frac TS\sim z_*^{-q}(N C(z_*))^{qc}
                            \frac{f^\gamma/|\gamma|!}{f^\beta/|\beta|!}.
                                                                    \tag{1}
\]
Indeed the two expansions of [Extraction, (1)](Extraction.md) have matching active data. Their relative count factor tends to one even when the constrained count has limiting mean exactly at the cutoff. The final positive-letter factors agree, and the two final deficit lists differ in size by $qc$.

For growing $c=o(a)$ use the same target expansion and a weight bound on the source. The target is bounded below by
\[
        a^{-C}\,P_{\rm full}(z,V)\, z^{-b} V^{-p},
\]
where $V$ here includes final circles at their real radii and $P_{\rm full}$ is the nonempty product in all those letters. This follows from [Extraction](Extraction.md), since the final-letter expansion costs at most a subpower in the real majorant and the densities, count factor and alternants cost at most fixed powers. Take the same radii on source letters. The weight coefficient upper bound before contractions is at most
\[
               P_{\rm full}(z,V)\,z^{-a} V_{\rm old}^{-p_{\rm old}}
\]
by positivity, ignoring the cap and using [Tilt, (4)](Tilt.md). Every new radius is comparable to $c/N$, by the active or final equations. Hence
\[
           S/T\le a^C (C c/N)^{qc}\longrightarrow0.
\]
Indeed $c\log(N/c)/\log a\to\infty$ by splitting at $\sqrt N$. This proves the needed divergence without a uniform bounded-deficit approximation.

## 3. Two positive fractions of the area

Suppose $0<c=o(a)$ even, $B\asymp a$ and $m\asymp a^2$. There are exactly two positive limiting fractions of the total area in the upper list after taking subsequences. Every remaining upper difference is $O(a)$ by the product bound. We verify the interior hypothesis of [the small-base ratio](../small-base-rate/Comparison.md), where $s$ is finite positive, the simplex is a segment and all secondary main coordinates have discrete measures with positive mesh. This uses the symmetric sign.

Write $u_i=v_i+\log s$ for the two principal log parameters in that formula, so $u_i<0$ in the interior. Secondary parameters $w$ are strictly negative. Minimize
\[
 \frac1s \int\!\int_0^1
    -\log(1-\exp(tu_1+(1-t)u_2+w\cdot y))\,dt\,d\nu(y)
                   - u\cdot x-w\cdot\zeta ,
\]
where $x_1,x_2$ and all $\zeta_j$ are strictly positive, and $\nu$ is the discrete product measure in that formula. The minimum on $u_i\le0,w_j\le0$ is attained using the extended value of the nonnegative integral. Lower semicontinuity follows by Fatou, and positive slopes force coercivity on the closed negative orthant. At $w_j=0$ the integral diverges by summing over that index. If both $u_i=0$ it diverges on the positive-mass slice $y=0$. If just $u_1=0$, the one-sided derivative of the integral in $u_1$ from the interior is infinite. Indeed on $y=0$ it dominates a positive multiple of the integral of $1/(1-t)$ near one in the limit. This follows by monotone convergence of the derivative, or directly of the one-sided difference quotient. Decreasing $u_1$ slightly therefore lowers the objective. Similarly for $u_2$. The solution is interior, including with no secondary coordinates. Strict convexity follows by spanning. The small-base ratio now gives positivity and $S/T\to0$.

## 4. Exhaustion of the even cases

Take a sequence of failures and pass to subsequences throughout.

* At $c=0$ the height is at most $r$, so invoke [Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1). This is the only case here deduced from the fixed-height theorem.
* When $c/a$ has positive limit use [the comparison for linear common row lengths](../unequal-rows/README.md), which also applies to odd common lengths.
* It remains to take $0<c=o(a)$ even. At $B/a\to\infty$ use [the small-base ratio](../small-base-rate/Comparison.md). At $B/a\to0$ use [the dominant-row result](../finite-colors/Scales.md), including [the unrestricted slice](../free-deficits/Slice.md) if all differences outside the first stay bounded.
* In the remaining case $B\asymp a$, use Section 3 when $m\asymp a^2$. Otherwise take $m=o(a^2)$. Since $N\asymp a$ and $c=o(a)$, the largest scale is $A=1+m/N$ eventually, as some scale must diverge. Thus $H=a/A\to\infty$. If $H=O(\log a)$ use [the finite count calculation](../finite-colors/Scales.md) with $c=o(N)$. Otherwise take $H/\log a\to\infty$ and apply Section 2.

Each case contradicts failure, and each branch for $0<c=o(a)$ gives the stated stronger result when $\max(c,m)\to\infty$. This proves the proposed statement subject to the linked arguments.

## 5. Limits of the reduction

Within $0\le c\le b$ at fixed numbers of exceptional rows and fixed gap, the remaining possible sequences of failures have
\[
                     c\ \text{odd},\qquad c=o(a),\qquad B\asymp a
\]
along a subsequence. The distinct-mode count gives eventual source vanishing at $B=o(a)$ and the large-product estimate covers the opposite extreme. The [interior estimate](../small-base-rate/Comparison.md) also applies to the exterior sign with an interior solution. The possible obstruction here is loss of such a solution at the boundary of the limiting set of sums of **distinct** modes. The count proof in this folder uses geometric occupations and applies to the symmetric sign.

The result makes no assertion for an unbounded number of exceptional rows or an unbounded gap. A repeated row length can also exceed $b$ even at fixed exceptional count. Some of that range is covered by [the reversed calculation](../unequal-rows/Reverse.md), with no general deduction here.

