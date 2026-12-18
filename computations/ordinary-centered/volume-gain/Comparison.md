# A product test with a growing number of lower rows

Local research draft, 14 December 2026. Independent review is outstanding. In characteristic zero let
\[
       S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
                \qquad \lambda\vdash ab,\quad 1\le a<b .
\]
Fix $R\ge3$ and positive constants $\delta,c,C$. Missing parts are interpreted as zero.

**Theorem.** There are constants $M,b_0$ depending only on those choices such that for $b\ge b_0$, the following hypotheses imply $T\ge S$:
\[
 \begin{gathered}
             \lambda_1\ge\delta ab,\qquad
                           \sum_{i>R}\lambda_i^2\le C a^3,\\
     \text{for some }3\le k\le R,\qquad
       \lambda_k\ge M b\sqrt a,\qquad
                      \prod_{i=2}^{k}\frac{\lambda_i}{b}\ge c a^2 .
 \end{gathered}                                                     \tag{1}
\]
For each fixed $K>1$, at height at most $a$ and $b\le K a$ the constants can be chosen to give $T\ge a^{(b-a)/2}S>0$. The constants in this strengthening may also depend on $K$. No onset or numerical $M$ is claimed.

The product is the relevant change from the [earlier third-row test](../intermediate-rows/Comparison.md). The number of lower rows can still be arbitrarily large. When the height exceeds $a$ the source vanishes by restriction from the ordered tensor power.

## 1. A sequence criterion

It suffices to obtain eventual success on a further subsequence of every sequence of instances on which the first line and product of (1) hold, $b\to\infty$ and $\lambda_k/(b\sqrt a)\to\infty$ for some choice of $k$. Indeed otherwise choose failing instances with both $M$ and $b_0$ tending to infinity, and fix $k$ on a subsequence. In particular $a\to\infty$ because $\lambda_k\le ab$. Assume height at most $a$.

For bounded $b/a$ take subsequences as in [Comparison, Section 1](../intermediate-rows/Comparison.md). Let $h\ge1$ count positive limiting proportions in the first $R$ rows, and $r$ count the first $R$ rows whose ratios to $a^{3/2}$ tend to infinity. Arrange that all these ratios have extended limits. Thus $r\ge k$, $h\le r$, and the lower partition $\beta$ following the first $r$ parts satisfies $\sum_i\beta_i^2=O(a^3)$. Write $\alpha$ for the upper partition of length $r$. If $h\ge3$ the earlier third-row result already gives the claim. For $h<3$ we have $r>h$ and use [Extension](Extension.md) at outer ranks $n=b,a$. Take further subsequences so the scales $A_i$ exist at both endpoints. In the notation of [Contour](../intermediate-rows/Contour.md) we have
\[
      B_n=\frac{D_n^{h-1}}{(h-1)!}\prod_{i>h}^{r} A_i
        \asymp\prod_{i=2}^r(\lambda_i/n)
                         \ \ge\ c a^2                              \tag{2}
\]
in the sense that the product on the right has the stated lower bound eventually. Indeed $D_n=|\alpha|/n\asymp a$ by the first part, every further macroscopic part divided by $n$ is of order $a$, and all additional factors after $k$ exceed one. Thus $B_n\gg n^2$ even if $h=1$. In that case there is no first-block scale in the product.

Both multiplicities are positive by Extension. Put $q=b-a$. Comparing the two finite minima exactly as in [the preceding comparison, Section 2](../intermediate-rows/Comparison.md) gives
\[
                \log(T/S)\ge q\log B_b-q\log b-O(q).              \tag{3}
\]
For precision, all log radii are scaled by the common ratio $b/a$ on transferring the target point to source coordinates. The segment joining it to the actual source point is in a fixed compact set of strict convexity of the limiting log integral on the gauge. The source minimum is therefore bounded above by the value at the target point in these coordinates. At the same letters the derivative of the finite log integral in $D$ is $O(1/a)$ by (5) of Contour. The degrees differ by $O(q)$ and the lower mean shift by $O(q)$, giving the error after subtracting the log minima. The scaled Vandermonde ratios, powers and analytic factors have bounded positive ratios by Extension. The lower dimension can only increase. This proves (3), with no need for a positive number of directions in the first simplex. Now (2) gives $\log(T/S)\ge q\log a-O(q)$, proving the strengthening along the subsequence.

## 2. A target bound along sequences

We need the following consequence for sequences of block labels. Suppose $K_1 a\le n\le K_2 a$ for fixed $1<K_1<K_2$, outer degree $n$, inner degree $a$, total size $na$, height at most $a$, and (1) with $b=n$ in its sequence form $\lambda_k/(n\sqrt a)\to\infty$. Write $\nu$ for the tail after row $R$. Then eventually
\[
           [s_\lambda] h_n[h_a]
                       \ge s_\nu(1^a)\exp(\tfrac12 n\log a).       \tag{4}
\]
To check this on any further subsequence take the scales of Section 1. When $h\ge3$, apply [the third-row target estimate](../intermediate-rows/Comparison.md) with a fixed lower fraction supplied by the subsequence. For $h<3$, (2) supplies at least $2n\log a-O(n)$ in the logarithm of the $H^n$ factor of [Fourier](../intermediate-rows/Fourier.md), because $H/B_n$ stays positive and bounded away from zero. The factorial costs $n\log a+O(n)$, the finite tilt powers cost $O(n)$ and all determinant and polynomial factors cost $O(\log n)$ by (7) of Contour. The remaining dimension is $s_\beta(1^{n-r})\ge s_\nu(1^{n-R})\ge s_\nu(1^a)$ by successive interlacing and rank increase. This proves (4) by contradiction on a subsequence. It gives simultaneous applicability to any collection of blocks with the same constants and a uniformly diverging ratio, since a failing block could be chosen along a sequence.

## 3. Larger gaps

Use [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) for $b\ge a^2$. It remains to treat sequences with $b/a\to\infty$, $b<a^2$. Keep the sequence form of (1), and write $z=(\lambda_1,\ldots,\lambda_R)$, $\nu$ for the rest, $v=\nu_1$ or zero, $E_0=|\nu|+R v=O(a^2)$. Use a large fixed integer $K_0$ and the [reserved block construction](../intermediate-rows/Comparison.md), now taking the largest difference **anywhere** among the $R$ upper rows. Include the last difference $z_R-v$. If $g_j$ is the largest, then $g_j\ge(z_1-v)/R\ge\delta ab/(2R)$ for large $a$.

Set $u=j\lceil K_0a/j\rceil$, $t=\lfloor b/u\rfloor$, $n_l=u$ for $l<t$, $n_t=b-(t-1)u$. They lie between $K_0 a$ and $(2K_0+1)a$ eventually. Give every $i\ne j$ its rounded differences $j\lfloor n_l g_i/(bj)\rfloor$ for $l<t$ and the remaining difference in the last block. Solve for $g_j^{(l)}$ by imposing area $n_l a-\mathbf1_{l=t} E_0$. As in the reserved construction all entries are integral, and
\[
 g_i^{(l)}=n_l g_i/b+O_R(t)\quad(i\ne j),\qquad
 g_j^{(l)}=n_l g_j/b+(n_l/b-\mathbf1_{l=t})E_0/j+O_R(t).
\]
Take $K_0$ large enough that $E_0\le(\delta/(8R))K_0a^2$, so $g_j^{(l)}\ge n_l g_j/(2b)$ eventually. Also require $K_0/2>2(R-1)$ and $K_0\ge10$. The last block receives the reserved $v$ on top and $\nu$ below. These partitions sum rowwise to $\lambda$.

Write $z_i^{(l)}$ for the upper entries after reservation. Since $t\le a$ we have simultaneously for $i\le k$
\[
       z_i^{(l)}\ \ge\ \frac{n_l}{2b}(z_i-v)-O_R(t)
                    \ \ge\ \frac{n_l}{3b}\,z_i                    \tag{5}
\]
eventually. Indeed $v=O(a^{3/2})=o(z_k)$ and $n_l z_k/b\gg n_l\sqrt a$ with a diverging ratio. The last inequality is needed even when the balancing difference lies strictly above row $k$.

The block hypotheses now hold with $\delta/3,c/3^{k-1},C$ and with uniformly diverging $z_k^{(l)}/(n_l\sqrt a)$. Apply (4) in every block. Multiplication by a nonzero highest vector from every block except the last injects the last highest weight space into the target by the domain property of the symmetric algebra. Thus
\[
    T\ge s_\nu(1^a)e^{n_t\log a/2},\qquad
    S\le s_\nu(1^a)\binom{b+R-1}{R-1}^a
\]
by the [source bound](../virtual-tails/Comparison.md). The first dominates the second by $n_t\ge K_0a$ and $b<a^2$. This completes the proof.

