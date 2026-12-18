# Growing gaps and growing numbers of small changes

Local research draft for independent review, 15 December 2026. Characteristic zero. This is a separate extension of the [boundary calculation](../exterior-boundary/README.md). The number of large secondary rows is fixed. The number of other exceptional rows, their total change and the gap can all grow.

## 1. Statement

Take $b=a+q$, $q\ge1$, and pad $\lambda\vdash ab$ to $a$ rows. Choose a nonnegative integer $c$ and a fixed $d\ge2$. Write
\[
 \begin{split}
       \mu_i&=\lambda_{i+1}-c\quad(1\le i\le d),\\
       R_i&=\max(1,\mu_i/a),\qquad R=R_1,\quad P=\prod_{i=1}^d R_i,\\
       m&=q(c+1)+\sum_{i=d+2}^a|\lambda_i-c|.
 \end{split}
\]
Suppose $\liminf\mu_d/a>0$, $\mu_1=o(a^2)$, along a sequence with $a\to\infty$. Put $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$.

**Theorem for review.** The ordinary inequality $S\le T$ holds eventually in either range below.

1. The chosen $c$ is odd and $m=o(a^{1/(2d+2)})$. No product hypothesis is needed.
2. $P/a\to\infty$ and $m=o(\sqrt a)$. All nonnegative $c$ are allowed, including zero. In this range $T>0$ eventually and $S/T\to0$.

For example in the first range take $d=2$ and $c=1$. Use two positive differences of order $a^{3/2}$, followed by $\lfloor a^{1/7}\rfloor$ rows of length two and the remaining rows of length one. The gap may be $\lfloor a^{1/7}\rfloor$ too. Fill the first row from the area. The two differences can coincide, and their leading constants can place the label on the boundary of the limiting sums of distinct monomials.

At $c=0$ the second range gives an instance of growing height. It permits $q=o(\sqrt a)$ and $\sum_{i\ge d+2}\lambda_i=o(\sqrt a)$ provided the stated size and product assumptions hold on the first $d$ differences. For an explicit sequence, put $q=\lfloor a^{1/3}\rfloor$, $t=\lfloor a^{2/5}\rfloor$ and $u=\lfloor a^{8/5}\rfloor$. Take $\lambda=(ab-2u-t,u,u,1^t)$. Then $P/a\sim a^{1/5}$, $m=q+t=o(\sqrt a)$ and the height tends to infinity. No fixed-height input is used in this proof.

## 2. Reduction

Below the main list $\mu$, let $\sigma$ be the partition of positive changes from $c$, and $\beta$ the partition of deficits in decreasing order. Write $\eta=(c^q,\beta)$, omitting zero entries, and set
\[
          p=|\sigma|,\quad e=|\beta|,\quad u=|\eta|=qc+e,\qquad
          f=a-c,\quad n=b-p-u.
\]
Then $m=q+p+u$, $n\sim a$, $f\sim a$. Pass to a fixed parity. The [mixed formula](../mixed-center/Mixed.md) uses exterior site powers for odd $c$ and symmetric site powers for even $c$. Specialize the distinguished first positive letter to one as in [the finite calculation](../odd-cap/Cap.md). All remaining letters have nonnegative exponents before applying the Weyl factors.

If $P=o(a)$ in range 1, then $S=0$ eventually. Indeed choose an unsigned Schur contribution giving the prescribed label, keeping all positive changes below the first in one alphabet. Its highest torus weight requires $a$ distinct sites with sums bounded by the prescribed coordinates. At most $p+e=o(a)$ can involve the smaller changes. The remaining sites need distinct main monomials. At least half of all sites then fit in the box of sides $4d R_i$ by the coordinate sums, a contradiction.

For $P\asymp a$ in range 1, use [the finite criterion](../odd-cap/Cap.md). Infeasibility of its necessary condition proves the comparison. Otherwise for any main prices $w_i>0$ we have
\[
                  w\cdot\mu-\Omega_{n-1}(w)
                                 \ge(f+1)\min_i w_i.               \tag{1}
\]
Indeed $\sigma_1\le m$ and $\mu_1/a\to\infty$ in this case, so the entire horizontal strip from the criterion fits on the main rows. At most $p+u$ of the remaining sites use any other letters. Here $\Omega_k$ sums the cheapest $k$ distinct main modes including zero.

It remains to handle the following two cases, passing to subsequences if necessary.
* In the first, $P\asymp a$, $c$ is odd and (1) holds.
* In the second, $P/a\to\infty$ with either parity.

## 3. A uniform estimate for the two coefficients

Use [the main integral](Integral.md) for the $d$ letters with cap $f$ and site number $n$. Denote the real count parameter by $\tau$, main radii after averaging by $x_i$, and put
\[
                 E_k(X)=\sum_{t=0}^k h_t(X),\quad
                 g_\pm=E_{f\pm1}(x),\quad
                 G=\prod_i(1-x_i)^{-1}.
\]
In particular $g_\pm\sim G$, but it is useful to retain the truncated values inside growing powers. Use $D_\xi=f^\xi/|\xi|!$ with $f^\xi$ the number of standard tableaux and $D_\varnothing=1$.

With the positive factor $K$ of Integral, the estimates are
\[
 \begin{split}
        T &\sim K D_\sigma D_\eta\,g_-^p g_+^u,\\
        S &\le C\exp(o(q)) K e^{-q(c-1)\tau}
                                  D_\sigma D_\beta\,g_-^p g_+^e .   \tag{2}
 \end{split}
\]
Here $\exp(o(q))$ denotes a factor whose logarithm divided by $q$ tends to zero, also when $q$ is bounded.

Indeed [the marked-site estimate](Marks.md) gives the normalized main contribution of all singly marked sites, and a geometric upper bound of ratio $o(1)$ for all other assignments after integration. The pure target site number at the leading term is $n$. On the source it is $a-p-e=n+q(c-1)$. The count radius therefore gives exactly the exponential in (2), including the case $c=0$. The different source cap costs $\exp(o(q))$ on the unmarked product, and $1+o(1)$ on the two marked powers by Integral. Only an absolute upper estimate at the target radii is used on the source.

Fill the new $q$ rows of $\eta$ first in row order, then use a shifted tableau of $\beta$. This proves $f^\eta\ge f^\beta$. Hence $D_\beta/D_\eta\le m^{qc}$, including $c=0$. From (2),
\[
       \frac ST\le C\exp(o(q))\,e^{q\tau}
                             \left(\frac m{e^\tau g_+}\right)^{qc}.
\]
In the first case $c\ge1$, $\tau$ is bounded below and $m^2=o(G)$ by Integral, so this tends to zero. In the second case $e^\tau\asymp a/P\to0$, $e^\tau g_+\asymp a$, again giving zero even when $c=0$. This proves the theorem in both ranges.
