# Ordinary Foulkes allowing finitely many intermediate rows

Local research draft, 14 December 2026. All statements concern characteristic-zero Schur multiplicities and await independent review. Let $1\le a<b$, $\lambda\vdash ab$ and
\[
                   S=[s_\lambda]h_a[h_b],\qquad
                   T=[s_\lambda]h_b[h_a].
\]

**Theorem.** Fix $R\ge3$ and $C,\delta>0$. For all sufficiently large $b$,
\[
        \lambda_3\ge\delta ab,\qquad
              \sum_{i>R}\lambda_i^2\le C a^3
                  \quad\Longrightarrow\quad T\ge S.              \tag{1}
\]
For each fixed $K>1$, if also $\ell(\lambda)\le a$ and $b\le K a$, then for sufficiently large $a$
\[
                            T\ge a^{(b-a)/2} S>0 .                 \tag{2}
\]
Thus any fixed number of rows following the first three can have arbitrary sizes. The number of rows below these can be as large as the parameter permits. The onset is implicit and depends on the fixed parameters.

For example take $b=a+1$, a fourth row of size $\lfloor a^{7/4}\rfloor$ and $a-4$ further parts of length $\lfloor a/2\rfloor$. Split the remaining area as equally as possible among the first three parts. The result applies with $R=4$ and $\delta=1/8$. The fourth part can equally be replaced by an arbitrary number of order $o(a^2)$ at least as large as the fifth. The [earlier square-sum criterion](../square-sum/Comparison.md) at $r=3$ misses the $a^{7/4}$ example, while it has an additional logarithm of allowance when all the excluded parts are macroscopic.

## 1. Comparable parameters

When the height exceeds $a$ the source vanishes. Otherwise assume $a<b\le K a$, and consider a sequence of purported failures of (2) with $a\to\infty$. Pad to at least $R$ parts. Pass to a subsequence where all first $R$ proportions $\lambda_i/(ab)$ converge, and $\lambda_i/a^{3/2}$ have limits in $[0,\infty]$. Let $h\ge3$ count the positive limiting proportions and $r\ge h$ the ratios to $a^{3/2}$ tending to infinity. All parts below $R$ are $O(a^{3/2})$ by the hypothesis. Put $\alpha=(\lambda_1,\ldots,\lambda_r)$, $\beta$ the rest. Then $\sum_i\beta_i^2=O(a^3)$ since only a fixed number of parts have been added to the original tail.

If $r=h$, apply (3) of [the earlier square-sum comparison](../square-sum/Comparison.md). That proof at comparable parameters works at any fixed $K$ here. Indeed $D=|\alpha|/n$ is comparable to $n$ at both endpoints and $G=O(1)$, so [the Fourier formula](../square-sum/Fourier.md) applies with the same tilt and alternant. The dimension ratio is at least one and the gain in logs is at least $(h-2)(b-a)\log a-O(b-a)$. This contradicts failure.

For $r>h$ take the further subsequences of [Contour](Contour.md) at $(n,d)=(a,b),(b,a)$. They have the same groups, and scales at the two ranks differ by the common factor $b/a$. Recall $D=|\alpha|/n$, $A_i=\alpha_{i_0}/n$ for the first member $i_0$ of a group, and $\mu=m/n$ with $m=|\beta|$. Let $H_n(X)$ denote the contour integral of $u^{D+r-1}/\prod_i(u-X_i)$ from (2) of Contour, and let $X^{(n)}$ be its actual critical radii for (6) there. Define
\[
           \mathcal L_n(X)=H_n(X)^n
                          \prod_i X_i^{-\alpha_i-r+i+m/n}.
\]

Both multiplicities are positive by [Fourier, (1)](Fourier.md). In the two formulas the factors $\mathcal V$ have bounded ratio, and so do the two $\Delta(X^{(n)})$ by (7) of Contour and the across-group scale factors. Indeed all within-group shifted part differences $\alpha_i-\alpha_j+j-i$ are identical at both endpoints. All real amplitudes and Hessian determinants are bounded above and below by positive constants. The dimension $J=s_\beta(1^{n-r})$ is nondecreasing in $n$.

## 2. Comparing the finite minima

Use the target radii $X=X^{(b)}$ to upper bound the source value:
\[
                  \mathcal L_a(X^{(a)})\le\mathcal L_a(X).
\]
In source coordinates the target tilt is multiplied in every component by $b/a$. This respects the first-block gauge, stays bounded, and is bounded away from zero on the negative side for all intermediate components. The segment to the source tilt is therefore contained in a fixed real convex compact subset of the parameter domain. The Hessian argument at the end of Contour proves the inequality there.

At these fixed letters vary the degree exponent in the contour integrand continuously from $D_b=|\alpha|/b$ to $D_a=|\alpha|/a$. The argument of Contour applies uniformly on this interval, since all the first-block scaled logarithms change by a bounded positive factor and the same circles enclose the same letters. The intermediate scales can be held at their target values. Thus $H$ is positive throughout, and by differentiating the integrand the log derivative in $D$ is $-L(y)$, of order $O(1/a)$ by (5) of Contour. Since $D_a-D_b=O(q)$ for $q=b-a$,
\[
                    a|\log H_a(X)-\log H_b(X)|=O(q).
\]
Moreover $|m/b-m/a|=O(q)$ and the sum of the log letters is bounded. Consequently
\[
 \begin{split}
   \log\frac{\mathcal L_b(X^{(b)})}{\mathcal L_a(X^{(a)})}
       &\ge q\log H_b(X)-O(q)\\
       &\ge (h-1)q\log a+q\sum_{i>h}^{r}\log A_i-O(q).
 \end{split}
\]
The first-block scale is comparable to $a$ and $H_b/B$ is bounded below at the tilt. The factorial costs at most $q\log b$. Together with Section 1 this proves $\log(T/S)\ge(h-2)q\log a-O(q)$ on the subsequence. This contradicts failure of (2) and proves the uniform statement by subsequences.


## 3. A positive target space retaining the lower dimension

For clarity use $\nu=(\lambda_{R+1},\ldots)$ for the original tail. For any fixed $1<K_1<K_2$ and endpoint $n\in[K_1 a,K_2 a]$ with inner degree $a$, the preceding Fourier estimates give a uniform bound on labels of area $na$ satisfying the corresponding (1) with $b=n$ and height at most $a$. For all sufficiently large $a$,
\[
      [s_\lambda] h_n[h_a]
                       \ge s_\nu(1^a)\exp\big(\tfrac12 n\log a\big). \tag{3}
\]
Indeed on a subsequence as in Section 1 use the target formula there. If $r=h$, the power $B^n$ in [the square-sum formula](../square-sum/Fourier.md) contributes $(h-1)n\log a-O(n)$ in the logarithm. For $r>h$ the same bound holds for $H^n$ in [Fourier](Fourier.md), since all additional $A_i$ exceed one. The factor $\prod X_i^{-b_i}$ costs $O(n)$ in logs because the top parts are $O(nD)$ and each remaining upper part is $O(n A_i)$, with all parameters bounded. The powers of the scales and $\Delta(X)$ cost at most $O(\log n)$ by (7) of Contour. The factorial costs $n\log a+O(n)$, leaving at least $n\log a-O(n)$ before the dimension.

The dimension used by these estimates is $s_\beta(1^{n-r})$ with possibly $r<R$. Deleting each of the first $R-r$ parts of $\beta$ and decreasing the rank by one gives an interlacing step, so this dimension is at least $s_\nu(1^{n-R})\ge s_\nu(1^a)$ eventually. Thus (3) holds on a further subsequence of every sequence of purported failures. This proves uniformity, including positivity even if the lower dimension is one.

## 4. Larger gaps with a reserved last block

Use [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) for $b\ge a^2$, with equality at $a=1$. Otherwise $a\to\infty$. Fix a large integer $K_0$ as specified below. The range $b\le2 K_0 a$ is already proved. As before $\ell(\lambda)\le a$. Use the first $R$ parts $z$ and the remaining $\nu$. By [the retained dimension bound](../virtual-tails/Comparison.md),
\[
                     S\le\binom{b+R-1}{R-1}^a s_\nu(1^a).          \tag{4}
\]
In particular the top dimension costs at most $2(R-1)a\log a+O_R(a)$ in the logarithm.

Let $v=\nu_1$ or zero for an empty tail. Reserve in the last block both $\nu$ and $v$ in each of the $R$ rows above it. The reserved area is
\[
                   E_0=|\nu|+R v\le\sqrt C a^2+R\sqrt C a^{3/2}
                                  \le C' a^2 .
\]
Consider $z_i-v$, $1\le i\le R$, and let $g_i$ be their consecutive differences, including the last entry. Since $\sum_{i=3}^R g_i=z_3-v\ge\delta ab/2$ eventually, some $j\ge3$ has $g_j\ge\delta ab/(2R)$. Take $K_0$ large enough that $C'/K_0<\delta/(8R)$ and $K_0/2>2(R-1)$, also $K_0\ge10$. Set
\[
      u=j\lceil K_0 a/j\rceil,\quad k=\lfloor b/u\rfloor,\quad
      n_l=u\ (l<k),\qquad n_k=b-(k-1)u .
\]
For $b>2K_0 a$ all sizes are in $[K_0 a,(2K_0+1)a]$ for large $a$, and $k\le a$. For $i\ne j$ set
\[
     g_i^{(l)}=j\lfloor n_l g_i/(bj)\rfloor\ (l<k),\qquad
     g_i^{(k)}=g_i-\sum_{l<k}g_i^{(l)}.
\]
They are nonnegative with errors at most $jk$ from the proportional choices. Solve for $g_j^{(l)}$ by imposing
\[
              \sum_{i=1}^R i g_i^{(l)}=n_l a-\mathbf1_{l=k} E_0 .
\]
These solutions are integral by divisibility for $l<k$ and summation for $l=k$. Relative to $n_l g_j/b$, the change is
\[
                  (n_l/b-\mathbf1_{l=k}) E_0/j+O_R(k).
\]
Thus $g_j^{(l)}\ge\delta n_l a/(4R)$ eventually by the choice of $K_0$. This also covers a single block. Form the partitions of these differences and add the reserved $v$ to each upper row and $\nu$ below them in the last block. All are partitions, their sizes are $n_l a$ and they sum rowwise to $\lambda$. Since $j\ge3$, every third part is at least $\delta n_l a/(4R)$, even when some intermediate rows of the original label were small. The square-sum bound beyond $R$ is unchanged or zero.

Now apply (3) in every block, with the fixed modified lower fraction. In degree $b$ of $\operatorname{Sym}(\operatorname{Sym}^a\mathbb C^b)$ multiply the last block's space of highest vectors by a fixed nonzero highest vector from each other block. The domain property and product rule for raising operators give
\[
                      T\ge s_\nu(1^a)\exp\big(\tfrac12 n_k\log a\big).
\]
This dominates (4) by the choice of $K_0$, proving (1).

The theorem does not bound a growing number of intermediate rows. It also leaves open the general case in which $\lambda_3/(ab)$ tends to zero.

