# Three or more long rows with a lower partition of growing height

Local research draft, 14 December 2026. Work in characteristic zero. Let
\[
       S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
             \qquad \lambda\vdash ab,\quad 1\le a<b .
\]
We may suppose $\ell(\lambda)\le a$ since otherwise $S=0$ by the tensor power bound. In both theorems fix $r\ge3$, $C>0$, $0<\delta<1/r$. There is no fixed bound on the number of remaining parts.

**Theorem 1.** For all sufficiently large $b$, the ordinary comparison $T\ge S$ holds when
\[
              \lambda_r\ge\delta ab,\qquad
                    \sum_{i>r}\lambda_i\le C a^{3/2}.              \tag{1}
\]
For each fixed $K>1$ and $b\le K a$ we have $T\ge a^{(b-a)/2} S>0$ for sufficiently large $a$. The lower partition can have every height through $a-r$, and there is no separate bound on its first part.

**Theorem 2.** Fix also $0<\eta<1$. Suppose $q=b-a$, $0\le c\le (1-\eta)a$ is an integer, and, padding to $a$ parts, write
\[
   \lambda=(c+\alpha_1,\ldots,c+\alpha_r,
                      c-\beta_{a-r},\ldots,c-\beta_1),
    \qquad \beta_1\le c ,
\]
with partitions $\alpha,\beta$ padded as indicated. Assume
\[
             \alpha_r\ge\delta|\alpha|,\qquad
                      |\beta|+q c\le C a^{3/2}.                   \tag{2}
\]
Then $T\ge S$ for all sufficiently large $b$, with the same stronger conclusion at $b\le K a$. Either parity of $c$ is allowed. For example, when $c=\lfloor a/2\rfloor$, this includes $q=O(\sqrt a)$ and deficits of order $\sqrt a$ on every shorter row, with no constant middle block required.

The conclusions are proposed asymptotic results. The thresholds are implicit. These hypotheses are sufficient conditions and leave the unrestricted conjecture unresolved.

## 1. The two extractions

Use [Cycles, (1)](Cycles.md). In Theorem 1 put $\alpha=(\lambda_1,\ldots,\lambda_r)$, $\beta=(\lambda_{r+1},\ldots)$, $\tau=-1$ and $\epsilon=1$. We have $[s_\alpha]R=[s_\lambda]h_n[h_d]$ for $(n,d)=(a,b),(b,a)$. Indeed split the Weyl alternant on $X,Y$ into two alternants and the cross product $\prod_{i,j} X_i(1-Y_j/X_i)$. The extra powers of $X_i$ cancel against the upper staircase shifts. This is [the split identity](../row-scales/Radii.md) with a fixed outer degree and no bound on the lower height.

In Theorem 2 set $\tau=1$, $\epsilon=(-1)^c$. By the [rational Cauchy identity and site character calculation](../mixed-center/Mixed.md) the coefficient $[s_\alpha]R$ is $S$ or $T$ with the data below. In either theorem use $\beta_S,\beta_T$ to distinguish the lower partitions at the two endpoints.

| Case | Source $(n,d,\beta_S)$ | Target $(n,d,\beta_T)$ |
|---|---|---|
| (1) | $(a,b,\beta)$ | $(b,a,\beta)$ |
| (2) | $(a,b-c,\beta)$ | $(b,a-c,(c^q,\beta))$ |

In particular $L=|\alpha|=nd+\tau|\beta_*|$ is common to the two endpoints and the number of lower rows is at most $n-r$ at each one. The dimension factors satisfy $J_{b-r}(\beta_T)\ge J_{a-r}(\beta_S)$ by ordinary rank inclusion for (1) and interlacing at every prepended part $c$ for (2).

## 2. Comparable parameters

Take $b\le K a$. The degrees and ranks are all comparable to $a$. In [Fourier, (1)](Fourier.md) the common $\alpha$ and $L$ give the identical tilt $h$, $x$, Hessian and $\Delta(h)$, even for ties. The bounded positive factors, including the Gaussian correction, cost $O(1)$ in log ratio. The $g$ powers and the exponentials involving $L$ cost at most $O(q)$ since $L=O(a^2)$ and the degrees differ by $q$.

Write $d$ for the target degree and $t_d$ for $h_{d+\tau}(e^{h/d})/h_d(e^{h/d})$. Uniformly on the fixed tilt ball
\[
                  \log t_d=\frac{B_\tau(h)}d+O(d^{-2})             \tag{3}
\]
with a bounded function independent of $d$. To see this directly in (3) of Cycles, set $u=1+y/d$ on a fixed large circle in $y$. After division by $d^{r-1}$, the integrand with $k=0$ is $e^y/\prod_i(y-h_i)+O(d^{-1})$. The limiting integral is $g(h)/(r-1)!>0$ by the same Riemann sum as in Cycles. For the difference $k=1$ minus $k=0$ the extra factor is $\tau y/d+O(d^{-2})$. Taking the ratio yields (3). Thus
\[
        \big|\,|\beta_T|\log t_d-|\beta_S|\log t_{d+q}\,\big|
           \le C'\left(qc/a+(q+1)a^{3/2}/a^2\right)=O(q)
\]
with $c=0$ in case (1).

With $D(d)=\binom{d+r-1}{r-1}$, all multiplicities are positive for sufficiently large $a$ by Fourier. The estimates give
\[
       \log(T/S)\ge q\log(D(d)/b)-a(r-1)q/d-O(q+1)
                  \ge (r-2)q\log a-O(q+1)
\]
by the product formula for $D$. This proves the stronger claims.

## 3. Larger gaps in Theorem 1

Use [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) for $b\ge a^2$ and equality for $a=1$. In the remaining range $a\to\infty$. It suffices to treat $20a<b<a^2$ by Section 2.

A source bound retaining the lower dimension is
\[
                              S\le D(b)^a J_a(\beta).              \tag{4}
\]
Indeed restrict the ordered tensor power $(\operatorname{Sym}^b(X\oplus Y))^{\otimes a}$ to the two alphabets. The copy of $s_\lambda$ contributes $s_\alpha(X)s_\beta(Y)$ by the Littlewood–Richardson rule, and the symmetric power is a summand. Set $X=1^r$ and take the $s_\beta(Y)$ coefficient. Each slot contributes $\sum_{k=0}^b D(b-k) h_k(Y)$, whose coefficients are bounded by those of $D(b)\sum_{k\ge0} h_k(Y)$ in Schur order. Their product yields (4) by Cauchy.

Split $b$ into $n_i$ of sizes between $10a$ and $21a$ with $n_i$ divisible by $r$ except possibly the last. Explicitly take $u=r\lceil10a/r\rceil$, $k=\lfloor b/u\rfloor$, $n_i=u$ for $i<k$, $n_k=b-(k-1)u$. Put the entire $\beta$ in the last block and use no lower rows for the others. To divide the top $r$ parts let $g_j=\alpha_j-\alpha_{j+1}$ for $j<r$ and set
\[
   g_j^{(i)}=r\left\lfloor n_i g_j/(br)\right\rfloor\quad(i<k),
       \qquad g_j^{(k)}=g_j-\sum_{i<k}g_j^{(i)} .
\]
The last top part of block $i$ is
\[
        \alpha_r^{(i)}=\left(n_i a-\mathbf1_{i=k}|\beta|
                                -\sum_{j<r} jg_j^{(i)}\right)/r .
\]
This is integral for $i<k$ by construction and for $i=k$ by summing the identities. All the gaps are nonnegative. By the formula, $\alpha_r^{(i)}\ge n_i\alpha_r/b$ except possibly at $i=k$, where the loss is at most $|\beta|/r+O_r(k)=o(a^2)$ since $k\le a$ and $m=|\beta|\le C a^{3/2}$. Thus each top block has last part at least $(\delta/2)n_i a$, and the last block accommodates $\beta_1$ since $\beta_1=o(a^2)$. The resulting labels sum rowwise to $\lambda$.

By Fourier every target block in degree $n_i$ of $\operatorname{Sym}(\operatorname{Sym}^a\mathbb C^b)$ has a nonzero highest vector for large $a$. The last block alone has multiplicity at least
\[
              J_{n_k-r}(\beta)\exp\left((r-2)n_k\log a-O(a)\right).
\]
Indeed $D(a)\gg a^{r-1}$, the factorial costs $n_k\log a+O(a)$ in the logarithm, the tilt terms cost $O(a)$, $m\log t=O(\sqrt a)$, and the remaining powers and alternant cost $O(\log a)$. Multiplying by a fixed nonzero highest vector from every other block preserves this dimension by the integral domain property and the product rule for raising operators. Since $n_k-r\ge a$, the retained dimension is at least $J_a(\beta)$. The scalar bound dominates (4) by $10(r-2)>2(r-1)$ and $b<a^2$. This proves Theorem 1.

In (2) when $b>2a$, one has $c\le C\sqrt a$ and the actual lower tail has at most $ac\le C a^{3/2}$ boxes. Also $|\alpha|\ge a(b-c)\ge ab/2$. Apply Theorem 1 with $\delta/2$ to complete Theorem 2.

