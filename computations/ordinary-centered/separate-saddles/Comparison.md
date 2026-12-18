# Ordinary Foulkes with a third row above the square-root scale

Local research draft, 15 December 2026. Independent mathematical review is outstanding. In characteristic zero let
\[
      1\le a<b,\qquad \lambda\vdash ab,\qquad
      S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]
Missing parts are zero.

**Theorem.** Fix $\delta,C>0$. There exist $M,b_0$ depending only on the fixed constants such that for $b\ge b_0$
\[
              \lambda_1\ge\delta ab,\qquad
              \lambda_3\ge M b\sqrt a,\qquad
              \lambda_4\le C a
                         \quad\Longrightarrow\quad T\ge S.         \tag{1}
\]
For fixed $K>1$, $0<\theta<1$ and $b\le K a$, at height at most $a$ the constants may be chosen depending also on $K,\theta$ to give
\[
             T\ \ge\ \left(\frac{\lambda_2\lambda_3}{a b^2}
                                           \right)^{\theta(b-a)} S>0. \tag{2}
\]
The thresholds are implicit. At height above $a$ the source is zero. This conclusion concerns ordinary multiplicities.

For example at $b=a+1$ put $\lambda_2=\lambda_3=\lfloor a^{3/2}\log a\rfloor$, with $a-3$ rows of length $\lfloor a/2\rfloor$ below, and the remaining area in $\lambda_1$. The product $(\lambda_2/b)(\lambda_3/b)$ is of order $a\log^2 a$. It is below the [previous product threshold](../tilted-weights/Comparison.md) of order $a^{3/2}$. That criterion continues to allow a larger lower tail.

## 1. Sequences and upper scales

It suffices to rule out failures along sequences with $b\to\infty$, $\lambda_3/(b\sqrt a)\to\infty$, $\lambda_1\ge\delta ab$ and $\lambda_4\le C a$. Indeed a failure of the asserted existence gives such a sequence by taking both $b_0,M$ to infinity. Then $a\to\infty$. We assume height at most $a$.

First assume $b\le K a$, put $r=3$ and split $\lambda=(\alpha,\beta)$ after the third part. Take subsequences with all upper proportions and ratios converging in the extended sense. Set
\[
                U=\lambda_2\lambda_3/(a b^2)\longrightarrow\infty,
                       \qquad q=b-a .
\]
If all three upper parts have positive limiting fractions of $ab$, [the third-row proof](../intermediate-rows/Comparison.md), Sections 1–2, gives positive multiplicities and $\log(T/S)\ge q\log a-O(q)$ along a further subsequence. This gives (2) since $U\le a$. Otherwise $1\le h<3$ upper fractions are positive. For each $n=a,b$ put $d=ab/n$ and use the scales in [Minima](Minima.md). We have
\[
       D_n=|\alpha|/n\asymp n,\quad \beta_1=O(n),\quad
       P_n=o(\sqrt n),\qquad B_n\asymp\lambda_2\lambda_3/n^2
                          \asymp a U .
\]
Thus [Extraction, (1)](Extraction.md) applies at both endpoints. The two products of scale powers and the two alternants at the unperturbed real critical points have bounded positive ratios by [Contour, (7)](../intermediate-rows/Contour.md), since all upper scales change by the same factor and all shifted part differences are unchanged. It remains to compare the minimized operator traces $\mathcal Z_n$ of Minima (4).

## 2. Changing the rank in the full class sum

At rank $a-3$ extend each weight $K$ of $\mathbf S_\beta$ by $q$ zeros to obtain $K'$ at rank $b-3$. The two weight spaces are identical under the coordinate inclusion in the polynomial tensor construction. Their old permutation actions agree, and every permutation of unused coordinates acts trivially. In particular a stabilizer component on the old weight gives the same component at the extended weight with the larger zero group acting trivially. Its dimension is unchanged. We use the same cutoff $\chi$ for both ranks in [Minima, (3)](Minima.md), taking $\epsilon_0$ sufficiently small for the following compact regions.

At any target component minimizer use its upper letters $X$ also at the source, i.e. multiply every target $w_i$ by $b/a$ for the source coordinates. The perturbed source minimum is at most its value at this point. Indeed the segment from its minimizer lies in a fixed compact real convex set on the gauge with all intermediate coordinates bounded away from zero on the negative side. On this set the Hessian of $\log H$ is uniformly positive and the perturbation divided by $a$ has derivatives $O(a/B_a)=o(1)$ by Minima (2). The same estimates hold on small neighborhoods of this compact set. The minimum on the original small ball is an interior critical point, so the test value is an upper bound.

We show that, at these **same** letters, the log eigenvalue of the full class sum changes by $O(q a/B_a)$. Removing the $q$ added letters in the target costs this amount by Minima (2). It remains to compare the weights $u_l(k)$ on old letters. If $q/a$ is bounded below by a sufficiently small fixed positive constant, the separate $O(n^2/B_n)$ norm bounds already suffice. Otherwise the shifts $|k-\mu_n|/n$ differ by $O(q/a)$, uniformly since $k\le\beta_1=O(a)$, $\mu_n=|\beta|/n$. Whenever either cutoff is nonzero, $d-k$ remains between fixed positive multiples of $a$ at both endpoints and all integer degrees in between. Here we use small enough $\epsilon_0$ and small enough fixed threshold for $q/a$.

We need a degree difference bound for $h_t(X^l)$ at $t\asymp a$. We have
\[
            |h_t(X^l)-h_{t-1}(X^l)|\le C^l B_a/a .                \tag{3}
\]
In fact $h_t-X_1^l h_{t-1}=h_t(X_2^l,X_3^l)$ with the same left alphabet. The term from $|X_1^l-1|$ costs $C^l/a$ times $C^l B_a$. For $h=2$ the omitted-letter rule has just one first-block letter, giving $C^l B_a/a$ by the geometric sum bound. For $h=1$ all remaining letters are intermediate. If $A$ is their largest scale, take half the exponential decay out of every monomial, giving a common factor $\le e^{-c a/A}$. Determine the exponent of one letter of scale $A$ by the total, and sum the other geometrically. This gives $C e^{-c a/A}B_a/A\le C' B_a/a$. Thus (3) holds also at $l=1$.

Telescoping (3) over $q$ degrees, using $h_{d-k}(X)\gg B_a$ on the cutoff neighborhood (enlarge the allowed displacement slightly by choosing $\epsilon_0$ small) and the Lipschitz bound on $\chi$, gives
\[
              |u_{l,b}(k)-u_{l,a}(k)|
                        \le C^l B_a^{1-l} q/a .
\]
In the denominator use the mean value bound for a negative integer power on a positive interval with endpoints comparable to $B_a$. The log difference bound in Minima (2) now gives $O(q a/B_a)$ after summing over the old groups. This proves the required comparison, including the artificial extension of the operator on atypical weights.

For the unperturbed functions $f_n$ at these letters we have
\[
         f_b-f_a\ge q\log B_b-O(q).
\]
Indeed the derivative of $\log H$ with respect to the degree at fixed letters is $O(1/a)$ by [the finite-minimum proof](../intermediate-rows/Comparison.md). The degree and the shift $|\beta|/n$ change by $O(q)$, all log letters are bounded, and $H_b\asymp B_b$. Combining the pointwise comparisons at the target minimizer and using the source test value gives
\[
                   \mathcal Z_b\ge e^{q\log B_b-O(q)}\mathcal Z_a.
\]
All omitted target components have positive weights by definition. In Extraction (1) the factorial costs at most $q\log b$. We conclude $\log(T/S)\ge q\log U-O(q)$, giving (2) for $U\to\infty$.

## 3. A sharper source bound

Take now $b/a\to\infty$, $b<a^2$, with $\alpha,\beta$ as before. Set
\[
               W=\lambda_2\lambda_3/a^3,\qquad
               V=\min(\lambda_2,a^2)\min(\lambda_3,a^2)/a^3 .
\]
Both tend to infinity, since $\lambda_3/a^{3/2}\to\infty$. We have $\log W\le6\log V$ eventually. Indeed if $\lambda_2\le a^2$ they agree. Otherwise $V\ge\sqrt a$ eventually and $W\le b^2/a\le a^3$.

We claim
\[
                     S\le s_\beta(1^a)\exp(a\log W+O(a)).         \tag{4}
\]
Use the upper letters $X=(1,e^{-a/\lambda_2},e^{-a/\lambda_3})$. In the restriction to alphabets $X,Y$, the coefficient $[s_\beta(Y)]h_a[h_b(X,Y)]$ is Schur positive and contains $S s_\alpha(X)$ by the Littlewood–Richardson rule. Indeed the shape $\lambda/\alpha$ consists of the lower diagram $\beta$. In particular this evaluation is at least $S X^\alpha=S e^{-2a}$.

For an upper bound expand the permutation cycles of the outer power, without the subtracted alphabet. The root evaluation of [Integral, Section 3](../signed-integral/Integral.md) now applies directly on rank $a$ without any Taylor replacement. For a permutation, sum over the fixed contents $K$ of $\mathbf S_\beta(\mathbb C^a)$, with a weight-space character of modulus at most the space dimension, and a factor $h_{b-k}(X^l)$ per cycle of length $l$ and common content $k$. This follows by evaluating the Schur character on the roots of one variable per cycle, then taking powers in those variables. Each factor is at most $C' \lambda_2\lambda_3/a^2=C'aW$ by two geometric sums, including $k>b$ when it is zero. Hence the quantity before dividing by $a!$ is at most
\[
          s_\beta(1^a)\sum_{\pi\in S_a}(C'aW)^{\#\mathrm{cycles}(\pi)}
                  =s_\beta(1^a)\prod_{i=0}^{a-1}(C'aW+i).
\]
The equality follows by inserting one letter at a time. Divide by $a!$ and use $W\to\infty$ to obtain (4).

## 4. Reserving upper differences in the last block

For the large-gap comparison we need a target estimate that retains the actual row sizes. Take any sequence of labels $\gamma$ of size $na$ at $K_1 a\le n\le K_2 a$, with fixed $1<K_1<K_2$, height at most $a$, $\gamma_1\ge\delta' na$, $\gamma_4\le Ca$, $\gamma_3/(n\sqrt a)\to\infty$. Let $\nu$ be its tail after row three. Then eventually
\[
       [s_\gamma]h_n[h_a]\ \ge\
           s_\nu(1^a)\exp\left(\frac n2\log
                                    \frac{\gamma_2\gamma_3}{a n^2}\right).
                                                                      \tag{5}
\]
Indeed on a subsequence as in Section 1 the case of three macroscopic rows follows from [the third-row block estimate](../intermediate-rows/Comparison.md) since the fraction inside the log is at most $a$. In the other cases apply [Extraction, (1)](Extraction.md). The exponential at the unperturbed tilt contributes $n\log B_n-O(n)$ to the log, because $H_n\asymp B_n\asymp\gamma_2\gamma_3/n^2$ and the linear term is $O(n)$. The logarithms of the class sums cost $O(n^2/B_n)=o(n)$ by [Minima, Section 3](Minima.md). The dimension $s_\nu(1^{n-3})$ is at least $s_\nu(1^a)$, the factorial costs $n\log a+O(n)$, and the determinant and scale powers cost $O(\log n)$. Since the fraction in (5) diverges, this proves (5) by contradiction along any sequence of failures. The same argument applies uniformly to an array of blocks with diverging minimum third-part ratio, since a single failing block can be selected on each failing instance.

Use [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) for $b\ge a^2$. Along the remaining sequences of Section 3 put $v=\beta_1$ or zero for an empty tail, $E_0=|\beta|+3v\le C a^2$ by the height bound. Put
\[
       g_1=\lambda_1-\lambda_2,\quad
       g_2=\lambda_2-\lambda_3,\quad g_3=\lambda_3-v .
\]
Choose $j$ attaining the largest $g_j$, so $g_j\ge\delta ab/6$ eventually. Fix an integer $K_0>12$ so large that $\delta K_0/12>C+7$. Take $u=j\lceil K_0 a/j\rceil$, $t=\lfloor b/u\rfloor$, $n_l=u$ for $l<t$, $n_t=b-(t-1)u$. For all sufficiently large instances $t\ge2$, $t\le a$, and the block sizes lie in $[K_0 a,(2K_0+1)a]$.

In addition to the lower partition, reserve the following upper differences for the last block. For $i\ne j$ set
\[
       e_i=\min(\lfloor g_i/2\rfloor,a^2),\quad
       g_i^{(l)}=j\left\lfloor\frac{n_l(g_i-e_i)}{bj}\right\rfloor
               \quad(l<t),\qquad
       g_i^{(t)}=g_i-\sum_{l<t}g_i^{(l)} .
\]
Thus $g_i^{(t)}\ge e_i+n_t(g_i-e_i)/b$. Determine the remaining difference by
\[
                 j g_j^{(l)}
                     =n_l a-\mathbf1_{l=t} E_0
                                     -\sum_{i\ne j}i g_i^{(l)} .
\]
These numbers are integral by divisibility for $l<t$ and by summing for $l=t$, since $\sum i g_i=ab-E_0$. For $l<t$ the new difference at $j$ is at least $n_l g_j/b$. In the last block,
\[
     j g_j^{(t)}\ge j n_t g_j/b-E_0-\sum_{i\ne j} i e_i-O(t)
                                      \ge j n_t g_j/(2b).
\]
Indeed $\sum_{i\ne j} i e_i\le5a^2$ and $j n_t g_j/(2b)\ge\delta K_0 a^2/12$. In particular $g_j^{(t)}\ge a^2$.

Form $\gamma^{(l)}$ by summing the last $4-i$ gaps from $i$ through $3$ in each upper row $i$. In the last block also add $v$ in each upper row and append $\beta$. This gives partitions of sizes $n_l a$ with rowwise sum $\lambda$. In every block
\[
                  \gamma_i^{(l)}\ge n_l\lambda_i/(3b)
                                      \qquad(1\le i\le3)             \tag{6}
\]
eventually. In fact summing the gap bounds gives at least $n_l(\lambda_i-v)/(2b)-O(1)$, and $v=o(\lambda_3)$ while $n_l\lambda_3/b$ diverges. For the last block we also have
\[
                  \gamma_i^{(t)}\ge \tfrac13\min(\lambda_i,a^2)
                                      \qquad(1\le i\le3).            \tag{7}
\]
If $i\le j$ use $g_j^{(t)}\ge a^2$. Otherwise use the reserved differences to get at least $v+\tfrac12\min(\lambda_i-v,a^2)-3$, by summing the truncated gaps. This implies (7).

Apply (5) to every block using (6). In the last one the argument of the logarithm in (5) is at least $V/(9(2K_0+1)^2)$ by (7). Multiply the entire last block space of highest vectors by a fixed nonzero highest vector from every other block inside the integral domain $\operatorname{Sym}(\operatorname{Sym}^a\mathbb C^b)$. The product has weight $\lambda$, is highest by the product rule, and multiplication is injective. This proves
\[
              T\ge s_\beta(1^a)
                     \exp\left(\tfrac12 K_0 a\log V-O_{K_0}(a)\right).
\]
By $K_0/2>6$, $\log V\to\infty$ and (4), this dominates $S$. This completes the sequence argument for (1).

The argument does not treat a general lower partition larger than the stated linear bound. It also does not handle an arbitrary small constant in place of $M$ when only the first three rows are large. Neither the threshold nor the unrestricted comparison follows from finite examples.
