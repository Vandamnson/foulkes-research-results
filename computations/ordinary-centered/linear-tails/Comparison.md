# Ordinary comparison with a linearly bounded fourth or later part

Local research draft, 14 December 2026. Work in characteristic zero. Let $1\le a<b$, $\lambda\vdash ab$, and set
\[
                 S=[s_\lambda]h_a[h_b],\qquad
                 T=[s_\lambda]h_b[h_a].
\]

**Theorem.** Fix $r\ge3$, $C>0$ and $\delta>0$. For all sufficiently large $b$, uniformly in $a$ and $\lambda$, we have
\[
              \lambda_r\ge\delta ab,\qquad
              \lambda_{r+1}\le C a
                        \quad\Longrightarrow\quad T\ge S.          \tag{1}
\]
Missing parts are zero. If also $\ell(\lambda)\le a$ and $b\le K a$ for any fixed $K>1$, then for sufficiently large $a$
\[
                 T\ge a^{(b-a)/2}\,S>0 .                           \tag{2}
\]
In particular $r=3$ permits any list below the third row with every entry bounded by $Ca$, including lists of length $a-3$ and total order $a^2$. There is no condition of nearness to a fixed base, nor one on the distribution of the lower entries within the interval. The constants and onset are implicit and can depend on $r,C,\delta$ and, for (2), on $K$.

## 1. Quantitative comparison at comparable parameters

For $\ell(\lambda)>a$ the source vanishes by the ordered tensor power bound. Otherwise separate the top $r$ parts $\alpha$ from $\beta$ below them, and put $L=|\alpha|$, $m=|\beta|$. For either $(n,d)=(a,b)$ or $(b,a)$ the split Weyl identity [Comparison, Section 1](../virtual-tails/Comparison.md) gives $[s_\lambda] h_n[h_d]=[s_\alpha] R$ with $R$ of [Cycles](Cycles.md). Indeed the cross product in the alternant leaves exactly $\prod_{i,j}(1-Y_j/X_i)$ after canceling the upper staircase powers. The lower rank is $N=n-r$, and $\ell(\beta)\le a-r$.

Suppose $b\le K a$ and set $q=b-a$. At both endpoints $D=d-m/n=L/n$ is comparable to $n$ because $L\ge r\delta ab$. Also $\alpha_r\ge\delta L$ and $\beta_1\le C n$. Thus [Fourier, (1)](Fourier.md) holds twice with the identical tilt $h$, $x$, Hessian, and alternant. Both multiplicities are positive and their ratio satisfies the more precise estimate
\[
    \log(T/S)=\log\frac{J_{b-r}(\beta)}{J_{a-r}(\beta)}
                            +(r-2)q\log a+O(q).                   \tag{3}
\]
In fact write $B_n=(L/n)^{r-1}/(r-1)!$. The log difference from these powers is
\[
         b\log B_b-a\log B_a
              =q\log B_b-(r-1)a\log(b/a)
              =(r-1)q\log a+O(q).
\]
The factorial costs $q\log a+O(q)$. The factors $g(h)$ and $e^{-\langle x,h\rangle}$ cost $O(q)$ in log ratio. The remaining powers have bounded ratios, and both analytic factors are bounded above and below by positive constants. The same $\Delta(h)$ cancels even when $\alpha$ has ties. This proves (3). Since $J_{b-r}(\beta)\ge J_{a-r}(\beta)$ by rank inclusion and $q\ge1$, it gives (2).

## 2. All larger gaps

At $b\ge a^2$ use [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex), with equality at $a=1$. Otherwise $a\to\infty$. Choose a fixed integer $K_0$ with
\[
        K_0\ge10,\qquad C/(r K_0)<\delta/4,\qquad
                       K_0(r-2)>2(r-1).
\]
Section 1 covers $b\le 2K_0 a$. Take $2K_0a<b<a^2$.

Use the retained dimension bound and the last-block construction of [Comparison, Section 3](../virtual-tails/Comparison.md). Here is the adjustment when $m$ can be quadratic in $a$. As before
\[
                 S\le \binom{b+r-1}{r-1}^a\, J_a(\beta).          \tag{4}
\]
Indeed restriction to the upper and lower alphabets of the ordered tensor power dominates the desired coefficient, and each site with $j$ lower units contributes an upper dimension at most $\binom{b+r-1}{r-1}$. Summing the lower $h_j$ characters independently gives $J_a(\beta)$.

Put $u=r\lceil K_0 a/r\rceil$, $k=\lfloor b/u\rfloor$, $n_i=u$ for $i<k$, $n_k=b-(k-1)u$. These sum to $b$ and lie between $K_0 a$ and $(2K_0+1)a$ for large $a$. For $j<r$ use the successive differences $g_j=\alpha_j-\alpha_{j+1}$. Give block $i<k$ the differences $g_j^{(i)}=r\lfloor n_i g_j/(br)\rfloor$ and the last block the remaining differences. They are all nonnegative. Give only the last block the tail $\beta$, and set
\[
          \alpha_r^{(i)}
            =\left(n_i a-\mathbf1_{i=k}m-\sum_{j<r}j g_j^{(i)}\right)/r.
\]
The first $k-1$ solutions are integral by the divisibilities, and the last is integral by summation. The blocks sum rowwise to $\lambda$. The last top part is at least $n_i\alpha_r/b$ for $i<k$, and for $i=k$ it is at least
\[
         n_k\alpha_r/b-m/r-O_r(k)
            \ge\delta n_k a-C a^2/r-O_r(a)
            \ge(\delta/2)n_k a
\]
for sufficiently large $a$ by the choice of $K_0$. In particular the lower first part at most $C a$ fits. All block labels satisfy the hypotheses of Fourier for outer degree $n_i$, inner degree $a$, with uniform constants. The last has $\ell(\beta)\le a-r\le n_k-r$.

Multiplying by a fixed nonzero highest vector for each of the first $k-1$ blocks injects the last highest weight space into the full target, by the product rule for raising operators and the domain property of $\operatorname{Sym}(\operatorname{Sym}^a\mathbb C^b)$. All those vectors exist for large $a$ by Fourier. The last block alone gives
\[
       T\ge J_{n_k-r}(\beta)
                \exp\big((r-2)n_k\log a-O(a)\big).
\]
Here $D\asymp a$, the top tilt is bounded and the shifted Vandermonde costs only a fixed power of $a$ by [Fourier](Fourier.md). This dominates (4) by $n_k-r\ge a$, $b<a^2$ and the final inequality for $K_0$. This proves (1).

## 3. Remaining cases

The proof requires at least three macroscopic parts to obtain the factorial gain at $b=a+1$. It does not cover a general intermediate row between order $a$ and order $ab$, or unboundedly many large parts. For example consider $b=a+1$, three nearly equal top parts, one part $\lfloor a^{7/4}\rfloor$ and $a-4$ parts of length $\lfloor a/2\rfloor$, with the top parts chosen to give total $ab$. This is outside (1) for every fixed choice of its constants. The [earlier small-total and deficit criteria](../virtual-tails/Comparison.md) by themselves also miss this example. Exclusion from a criterion does not assert failure of the ordinary inequality.

