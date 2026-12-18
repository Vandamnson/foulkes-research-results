# Ordinary Foulkes at a product of order $a^{3/2}$

Local research draft, 15 December 2026. The proof awaits independent review. In characteristic zero, write
\[
            S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a],
                      \qquad 1\le a<b,\quad\lambda\vdash ab .
\]
Missing parts are zero. Fix an integer $R\ge3$ and constants $\delta,C,c>0$.

**Theorem.** There exist $M,b_0$ depending on the fixed parameters such that $T\ge S$ for $b\ge b_0$ if
\[
 \begin{gathered}
               \lambda_1\ge\delta ab,\qquad
                         \sum_{i>R}\lambda_i^2\le C a^3,\\
       \text{for some } 3\le k\le R,\qquad
               \lambda_k\ge M b\sqrt a,\qquad
               \prod_{i=2}^k\frac{\lambda_i}{b}\ge c a^{3/2}.      \tag{1}
 \end{gathered}
\]
For fixed $K>1$ and $0<\theta<1/2$, if also $b\le K a$ and $\ell(\lambda)\le a$, one can choose the constants depending also on $K,\theta$ so that
\[
                            T\ge a^{\theta(b-a)} S>0.               \tag{2}
\]
No quantitative onset is asserted. The unrestricted comparison remains unresolved here.

Two consequences help locate the bound.

* If $R\ge4$, the first line and $\lambda_4\ge M b\sqrt a$ suffice, taking $c=1$ and $M\ge1$. Sortedness gives the product with $k=4$. Arbitrarily many smaller parts are allowed under the square sum.
* Under the first line, $\lambda_2\lambda_3\ge c b^2 a^{3/2}$ and $\lambda_3\ge M b\sqrt a$ suffice. For example at $b=a+1$ one may take the second and third parts to be $\lfloor a^{19/10}\rfloor,\lfloor a^{8/5}\rfloor$. Their product divided by $b^2a^{3/2}$ tends to one. The two parts can have different orders.

This changes the product threshold of the [earlier comparison](../volume-gain/Comparison.md) from $a^2$ to $a^{3/2}$ with the same square-sum hypothesis. The improvement is at $k=3,4$, since $k\ge5$ already gives a product of order at least $a^2$ for $M\ge1$.

## 1. Comparable parameters

For height above $a$ the source is zero. Otherwise argue by contradiction along sequences with $b\to\infty$, the first line and product of (1), and $\lambda_k/(b\sqrt a)\to\infty$. This suffices because a failure of the existence of $M,b_0$ would supply such a sequence by taking both lower bounds to infinity. We may fix $k$ on a subsequence. In particular $a\to\infty$.

For $b/a$ bounded take further subsequences as in [the earlier product proof](../volume-gain/Comparison.md). Let $h\ge1$ count the first $R$ parts with positive limiting fractions of $ab$, and $r\ge k$ those whose ratios to $a^{3/2}$ tend to infinity. All ratios are assumed to have extended limits. Write $\alpha$ for the first $r$ parts and $\beta$ for the remainder. Thus $\sum\beta_i^2=O(a^3)$ since the extra $R-r$ parts cost $O(a^3)$. If $h\ge3$ use [the third-row comparison](../intermediate-rows/Comparison.md), which gives (2) for these sequences. Otherwise $1\le h<r$. At $n=a,b$ and $d=ab/n$ the [separated upper scales](../intermediate-rows/Contour.md) then satisfy
\[
           D_n=|\alpha|/n\asymp n,\qquad P=o(\sqrt n),\qquad
           B_n\asymp\prod_{i=2}^r(\lambda_i/n)\gg n^{3/2}
\]
where $\gg$ means bounded below by a fixed positive multiple. Indeed every extra factor after $k$ exceeds one, the first block scales are comparable to $n$, and the intermediate groups have sizes comparable to their chosen common scales. Hence $n^2/B_n=O(\sqrt n)$, also in the case where the product has precisely order $a^{3/2}$.

By [the capped integral and extraction](Cap.md), after taking the indicated subsequences both multiplicities have the estimate
\[
      [s_\lambda]h_n[h_d]\asymp
          \frac{Z_{n-r}(z_n)}{n!}\,
          H_n^n\prod X_i^{-\alpha_i-r+i+|\beta|/n}
                  D_n^{-(h-1)}\prod_{i>h} A_i^{-1}
                        n^{-(r-1)/2}\Delta(X)>0                     \tag{3}
\]
at the corresponding finite saddles. Here $z_n=H_{2,n}/H_n^2$, and $Z$ is the unnormalized [transposition trace](Transfers.md). In particular the implicit constants can depend on the chosen subsequence. This suffices for the sequence argument.

For $q=b-a$ we compare these expressions using [the finite-tilt and trace comparison](../signed-integral/Comparison.md), Sections 2–3. The proof there still applies since the upper contour has the same scale separation, the total lower area is $O(a^2)$ and the estimate for transfer of rank uses only $\|T_K\|\le n^2/2$. To spell out the bounds, $z_a,z_b$ are positive, changing the saddle coordinate costs $O(q/a)$, and $|z_a-z_b|\le C q/(a B_a)$. At fixed argument, adjoining zeros to each weight contributes a nonnegative scalar to its transposition operator. Thus $Z_{b-r}(z_b)/Z_{a-r}(z_a)\ge e^{-O(q a/B_a)}$. At the target radii the source minimized factor is bounded above by its test value there. The log degree derivative of $H$ at those fixed letters is $O(1/a)$ by the contour moment. The finite minima therefore give at least $q\log B_b-O(q)$ gain in logs. Vandermondes and scale powers have bounded positive ratios as in the cited argument. The factorial costs at most $q\log b$. In total
\[
                \log(T/S)\ge q\log(B_b/b)-O(q)
                             \ge \tfrac12 q\log a-O(q),
\]
contradicting any failure of (2) along the subsequence.

## 2. Larger ratios

Let $\nu$ denote the tail below the first $R$ parts. For inner degree $a$ and outer $n$ between fixed multiples $K_1 a,K_2 a$ with $1<K_1<K_2$, on sequences satisfying (1) with $b=n$ and $\lambda_k/(n\sqrt a)\to\infty$, height at most $a$, we have eventually
\[
                   [s_\lambda]h_n[h_a]
                       \ge s_\nu(1^a)\exp(n\log a/3).              \tag{4}
\]
To see this use the same subsequence argument. For $h\ge3$ apply [the third-row block estimate](../intermediate-rows/Comparison.md). In (3) for $h<3$, $H_n\gg a^{3/2}$, and the factorial costs $n\log a+O(n)$ in logs. The upper powers cost $O(n)$ and the remaining powers and alternant cost $O(\log n)$ by [Contour, (7)](../intermediate-rows/Contour.md). Finally
\[
           Z_{n-r}(z_n)\ge e^{-C\sqrt n}s_\beta(1^{n-r})
                   \ge e^{-C\sqrt n}s_\nu(1^a)
\]
by the operator norm, successive interlacing on deleting the $R-r$ extra parts and $n-R\ge a$. These give (4). A sequence of failing blocks would yield a contradicting subsequence, so the estimate applies to any collection with uniformly diverging ratio and fixed constants.

Use [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) at $b\ge a^2$. It remains to treat sequences with $b/a\to\infty$, $b<a^2$. Use [the reserved subdivision](../volume-gain/Comparison.md), Section 3 with these same $R,k$. The construction of the blocks does not use the product bound. Choose the fixed $K_0$ there also satisfying $K_0/3>2(R-1)$. The first $k$ parts in every block of outer degree $n_l\in[K_0a,(2K_0+1)a]$ are at least $n_l\lambda_i/(3b)$ by (5) there, and the tail after row $R$ is empty except in the last block where it is $\nu$. Hence the product has lower bound $c\,3^{1-k}a^{3/2}$ in every block and the required ratio diverges uniformly. Apply (4) in every block. Multiplying the last highest weight space by a fixed nonzero highest vector from each other block gives an injection into the target. Therefore with last size $n_*$ we have
\[
   T\ge s_\nu(1^a)e^{n_*\log a/3},\qquad
   S\le s_\nu(1^a)\binom{b+R-1}{R-1}^a
\]
by [the upper bound for the source](../virtual-tails/Comparison.md). This proves the comparison by $n_*\ge K_0a$ and $b<a^2$.

For a limitation, take $b=a+1$, $\lambda_2=\lambda_3=\lfloor a^{5/3}\rfloor$, all $a-3$ lower rows of length $\lfloor a/2\rfloor$ and the remaining area in the first row. Then $B_n$ is of order $a^{4/3}$ and $n^2/B_n$ of order $a^{2/3}$. The bounded correction and bounded Gaussian translation used in [Fourier](../signed-integral/Fourier.md) are no longer guaranteed.
