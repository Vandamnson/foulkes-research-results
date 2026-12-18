# Ordinary Foulkes in the interior at every fixed height

Research draft, 14 December 2026. All representations are in characteristic zero. Write
\[
              S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
                    \qquad\lambda\vdash ab,\quad a\le b.
\]

**Theorem 1.** Fix any $r\ge3$ and $0<\delta<1/r$. For all sufficiently large $b$, uniformly for every $1\le a\le b$ and every partition of length $r$ with
\[
                             \lambda_r\ge\delta ab,                \tag{1}
\]
we have $T\ge S$. There is no restriction on the differences between the parts. For $a<b\le20a$ we have the stronger $T\ge a^{(b-a)/2} S>0$ for sufficiently large $a$.

The statement concerns the compact interior of the fixed-height simplex, including its walls of equal parts. The constants are allowed to depend on the distance from the face where a part vanishes. The argument does not give uniformity as $\delta$ tends to zero.

**Theorem 2.** Fix $r\ge3$, $s\ge0$, $q\ge1$, $0<\eta<1$ and $0<\delta<1/r$. Take $b=a+q$, $0\le c\le (1-\eta)a$ and
\[
 \lambda=(c+\alpha_1,\ldots,c+\alpha_r,c^{a-r-s},
                         c-\beta_s,\ldots,c-\beta_1)\vdash ab ,
\]
where $\alpha,\beta$ are partitions padded to the indicated lengths and $\beta_1\le c$ if $s>0$. Instead of (1) assume $\alpha_r\ge\delta|\alpha|$. Then $T\ge a^{q/2}S>0$ for all sufficiently large $a$. This allows arbitrary relative sizes of the long rows within the stated region and arbitrary sizes of the $s$ short rows. The [centered theorem](../mixed-center/README.md) allows the number of rows to grow under a different restriction.

## 1. A common tilt at comparable parameters

For Theorem 2 apply [Mixed](../mixed-center/Mixed.md) and [Saddle](Saddle.md) at these two parameter choices. Put $d=a-c$.

| | Site count | Positive site degree | Lower partition | Upper partition |
|---|---:|---:|---|---|
| Source | $a$ | $d+q$ | $\beta$ | $\alpha$ |
| Target | $b$ | $d$ | $\beta'=(c^q,\beta)$ | $\alpha$ |

For Theorem 1 when $a<b\le20a$, take $c=0$, $\alpha=\lambda$, and both lower partitions empty. In this case $q=b-a$ may grow since the lower alphabets have size zero on both sides. All positive site degrees are comparable with the corresponding site counts. In either case $m=|\alpha|=a(d+q)+|\beta|=bd+|\beta'|$. Thus the same $x=(\alpha+\rho)/m$ and the **same** $h$ apply at both endpoints, including the full staircase shift. The possible smallness of $\Delta(h)$ cancels exactly.

Let $D(t)=\binom{t+r-1}{r-1}$. In (1) of Saddle the factors $H_n$ are bounded above and below by fixed positive constants, as are the ratios of the corresponding powers of the site counts and degrees since $r$ is fixed. Moreover $s_{\beta'}(1^{b-r})\ge s_\beta(1^{a-r})$, by prepending $c$ at each new rank in the mixed case and trivially in the empty case. The exponential terms in the ratio are
\[
             \exp\big(q K(h)-m\langle x,h\rangle
                                    (1/d-1/(d+q))\big).
\]
Their logarithm is bounded in absolute value by $C q$ since $m=O(a^2)$, $d\ge\eta a$ in the mixed case or $d=a$ otherwise, and $h$ is uniformly bounded. Consequently
\[
     \log(T/S)\ge \log\!\left(\frac{D(d)^b a!}{D(d+q)^a b!}\right)
                                                   -C(q+1).
\]
The first term is at least $q\log(D(d)/b)-a(r-1)q/d\ge (r-2)q\log a-O(q)$. Here the largest loss per new site from the factorial is $\log b$ and $D(d+q)/D(d)\le (1+q/d)^{r-1}$. Thus the stated lower bound follows by $r\ge3$. Positivity follows directly from Saddle. This proves Theorem 2 and the comparable range of Theorem 1.

## 2. Subdivision in the outer degree

Consider Theorem 1 with $20a<b<a^2$. We work in the integral domain $\operatorname{Sym}(\operatorname{Sym}^a\mathbb C^r)$. We will write $\lambda$ as a rowwise sum of labels of sizes $n_i a$, with
\[
        b=n_1+\cdots+n_k,\qquad 10a\le n_i\le21a,\qquad
                        \lambda^{(i)}_r\ge (\delta/2)n_i a .        \tag{2}
\]
Take $u=r\lceil 10a/r\rceil$, $k=\lfloor b/u\rfloor$, $n_i=u$ for $i<k$ and $n_k=b-(k-1)u$. Then $u\le n_i<2u\le21a$ for large $a$, and $r\mid n_i a$ for all $i<k$. For $h<r$ let $g_h=\lambda_h-\lambda_{h+1}$. For $i<k$ take
\[
              g_h^{(i)}=r\left\lfloor\frac{n_i g_h}{b r}\right\rfloor ,
              \qquad g_h^{(k)}=g_h-\sum_{i<k}g_h^{(i)}.
\]
These differences are nonnegative, and define a label with the prescribed area by setting
\[
             \lambda_r^{(i)}
                    =\big(n_i a-\sum_{h<r}h g_h^{(i)}\big)/r .
\]
For $i<k$ the numerator is divisible by $r$ because $n_i$ and the differences $g_h^{(i)}$ are multiples of $r$. The last numerator is divisible by $r$ by subtracting the previous ones from $r\lambda_r$. With these sizes the last-row formula gives $\lambda_r^{(i)}\ge n_i\lambda_r/b$ for $i<k$ and $\lambda_r^{(k)}\ge n_k\lambda_r/b-O_r(k)$. Since $k\le a$ and $n_k a\ge10a^2$, (2) holds. This also covers $k=1$. The last rows and the differences sum correctly, so the labels sum to $\lambda$.

By [Saddle](Saddle.md) each block has a nonzero highest vector in degree $n_i$ in the indicated algebra, using $d=a$, $n=n_i$, and $s=c=0$. Choose one such vector in each block except the first. Multiplication by their product injects the highest weight space of the first label into that of $\lambda$. This uses the product rule for raising operators and absence of zero divisors. We only use the dimension of one block.

For that block (1) of Saddle gives
\[
        \log T\ge (r-2)n_1\log a-O_{\delta,r}(n_1).
\]
Indeed $\log D(a)=(r-1)\log a+O_r(1)$, $\log(n_1!)\le n_1\log a+O(n_1)$, the tilt terms cost $O(n_1)$, and $\Delta(h)\ge c (n_1 a)^{-r(r-1)/2}$ by Section 1 of Saddle. All other polynomial costs contribute $O_r(\log a)$. The source on $r$ variables has total dimension at most $D(b)^a$, so
\[
                     S\le\exp(2(r-1)a\log a+O_r(a)).
\]
The lower bound on $T$ dominates since $10(r-2)>2(r-1)$ for $r\ge3$.

## 3. Large parameters

For $b\ge a^2$ and $a\ge2$ we use [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex), which implies the ordinary inequality for $b\ge a(a-1)$. For $a=1$ or $a=b$ the comparison is equality. In the other ranges $a>\sqrt b$ tends to infinity. This completes the uniform statement of Theorem 1.

