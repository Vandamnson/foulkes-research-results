# Comparing the two site degrees

Use [the target calculation](Target.md), including the interior hypothesis (1). Thus $H\gtrsim b$, $m=p+u=o(b)$. Put $\bar z,\bar X$ at the averaged target point in the chart with first letter one. In particular $\bar X_i\le1$ by ordering. The source needs $a$ sites of degree $f+q$ and smaller labels $\sigma,\beta$, the target $b$ sites of degree $f$ and labels $\sigma,\eta$.

## 1. Small gaps

Assume $q=o(b)$, so $a\sim b$. Put $M_S=M^{f+q}_{\sigma,\beta}$. As in [the marked bounds](../disjoint-cycles/Bounds.md), on a small scaled complex neighborhood of the center,
\[
          \left|\frac{M_S}{M_T}\right|
             \le (C/H)^{qc}
                   \exp\left(O(mq/a+m^2q/(ba)+qc\,m/b)\right).
                                                                    \tag{1}
\]
For $c=0$ the ratio has a log of modulus $o(q)$. To verify the cap change in this setting, the site sums in (2) of Target change by at most $C^\ell q H/a$. If $k\ge2$, on each extra layer fix the first simplex index using the others and sum over the remaining variables, saving a factor $a$. If $k=1$ the cap is of order $a$ even after shifts by at most $m=o(a)$. At least one exponent $\alpha_i$ is then at least a fixed multiple of $a$. Fix it from the others and sum their geometric series. This costs at most
\[
                C H\sum_{i=1}^d A_i^{-1}e^{-\delta a/A_i}=o(H/a)
\]
per layer, for some $\delta>0$. The same estimates apply to $E_{F\pm1}$ and hence give a relative change $O(q/a)$ there. Use the linear interpolation bound of [Subsets, Section 3](../disjoint-cycles/Subsets.md) with $B=b$ for the change of cap, then the $qc$ one-box steps for the larger deficit label. This gives (1). Far from the center the same upper comparison holds relative to the **real** target value with the extra factor $\exp(O(m^2/b))$, by (1) at the real point and the full-torus estimate for $M_S$.

The ratio of pure products is exactly the product on the new layers $f<|\alpha|\le f+q$, including as a multiplicative identity at zeros. Its maximum modulus is bounded by its positive real value $R_{\rm cap}$. By the same layer estimates at $\ell=1$, and the uniform gap from the geometric pole when $\epsilon=1$,
\[
                \log R_{\rm cap}=O(q),\qquad
                \log R_{\rm cap}=o(q)\ \text{if } k=1 .             \tag{2}
\]
Here the arguments include $\bar z\asymp b/H$. Apply the near and far integral estimates of Target to the symmetrized source, with its extra count phase of modulus one. Since $D_\beta/D_\eta\le m^{qc}$ for $c>0$ by filling the new rows first, we obtain
\[
       S/T\le C\,\bar z^q R_{\rm cap}
                     (C m/b)^{qc}\exp(o(q)+O(qc\,m/b)).             \tag{3}
\]
At $c=0$ take the power to be one. Indeed the count shift is $q(c-1)$ and $\bar z H\asymp b$. Thus $S/T\to0$ if $s=0$ or if $c\ge1$. In the latter case constants to the power $q$ are absorbed by the $qc$ powers of $m/b$.

## 2. Zero common length and finite positive density

Suppose $c=0$, $s>0$ and still $q=o(b)$. Then $k\le2$ since $H=O(a)$. We have $\bar z\to z_0=s e^\theta\in(0,1)$. For $k=1$ put $J=0$. For $k=2$ all other scales are bounded. Put
\[
       w=-\kappa_1\ge0,\quad y_\alpha=
          \exp\left(\sum_{i=2}^d h_i\kappa_i\alpha_i\right),
       \qquad g(x)=\sum_{\alpha\in\mathbb N^{d-1}}-\log(1-xy_\alpha),
       \qquad J=g(z_0 e^{-w}).
\]
There is a unit term and at least one further term since $d\ge2$. We have
\[
                q^{-1}\log R_{\rm cap}\to J,\qquad
                \log z_0+J<0.                                      \tag{4}
\]
For $k=1$ use (2). For $k=2$ on each layer the first simplex index divided by $a$ tends to one at fixed secondary indices, uniformly in the new layers. Dominated convergence follows from the strictly negative secondary tilts. The count equation in (1) of Target reads
\[
              \int_0^1\sum_\alpha
                \frac{z_0 y_\alpha e^{-wt}}{1-z_0 y_\alpha e^{-wt}}\,dt=1.
\]
Indeed the mesh mass $\prod_{i\ge2}h_i$ cancels $s=\lim b/H$ here. Thus the second claim is exactly [the strict derivative at the square](Interval.md).

For $q\to\infty$, (3)–(4) give $S/T\to0$. For fixed $q$ the sharper conclusion is
\[
                      S/T\ \longrightarrow\ (z_0 e^J)^q<1.        \tag{5}
\]
To see this use (1) to replace $M_S/M_T$ by $1+o(1)$ on the near part of the integral. The extra count phase tends to one on compact scaled sets. The extra pure layers tend to $e^{qJ}$ there by the same domination as at the real point, since the scaled phase of a fixed secondary term tends to zero. For $k=1$ the layer product is $1+o(1)$ uniformly by the bound on the sum of its arguments. Apply the integrable bounds after symmetrization from Target, using the same Gaussian transform and positive factors as for $T$. This gives (5) including tied main rows.

## 3. A gap of order $b$

Pass to $q/b$ with positive limit. Necessarily $c=0$, $u=0$, $m=p=o(b)$. In this case we can use a different real count radius $z_S$ for the source, retaining the target spatial radii. For clarity the following estimates use the original count exponents $a,b$ before division by $z^p$.

Let $r_b=b/a$. For $0<z_S\le1-\delta$ with $z_S H r_b^d=O(b)$ the source bound is
\[
     S\le D_\sigma b^p e^{o(b)}\,
                \mathcal P_b(z_S,\bar X)\,z_S^{-a}\bar X^{-\Lambda'},
     \qquad \Lambda'=(\Lambda_1,\ldots,\Lambda_d).                   \tag{6}
\]
Indeed $E_{b-i}(\bar X^\ell)\le C H r_b^{k-1}\le C H r_b^d$ by counting simplex indices through $b$ and summing over the other indices. In [the trace construction](../disjoint-cycles/Subsets.md) scale each smaller positive letter by $1/b$, leaving the linear site terms with coefficients of modulus $O(1)$ per unused label. In degree $l\ge2$ each activity is bounded by $l!C^l b^{1-l}$ and the prefactor gives $O(1/b)$ at degree one. Summing norms of all disjoint families costs at most $\exp(O(p+p^2/b))=e^{o(b)}$. Taking the trace, restoring $b^p$, bounding the Weyl factors by constants and using the positive pure majorant proves (6). For the target, (3) of Target and $\bar z E_{a-1}(\bar X)\asymp b$ give
\[
      T= D_\sigma b^p e^{o(b)}\,
               \mathcal P_a(\bar z,\bar X)\,\bar z^{-b}\bar X^{-\Lambda'} .
                                                                    \tag{7}
\]
This retains the common factor even when $p\log b$ is large.

If $s=0$ take $z_S=\bar z r_b^{-d}$. Then $\log\mathcal P_b(z_S,\bar X)=O(b)$ and the log of the count ratio is $q\log\bar z+da\log r_b$. Since $a\log r_b=O(b)$ and $\bar z\to0$, we obtain $S/T\to0$.

If $s>0$ and $r_b\to\infty$, use $z_S=r_b^{-(d+1)}$. Then $\log\mathcal P_b(z_S,\bar X)=O(a)$ and $-a\log z_S=o(b)$. On the target $\bar z\to z_0<1$, so (6)–(7) give exponential decay. This case assumes the interior solution.

It remains to take $s>0$ and $r_b\to r\in(1,\infty)$. For $k=1$ take $z_S=\bar z$. The log of all additional layers is $o(b)$ by the estimate in Section 1, which still holds for degrees between $a$ and $b=O(a)$. The count ratio tends to zero exponentially. For $k=2$ use $w,y_\alpha,g$ from Section 2. The pure target log objective in (7), omitting the common spatial factor and dividing by $a$, tends to
\[
                \int_0^1 g(z_0 e^{-wt})\,dt-r\log z_0=U(1,r).
\]
Indeed the target count equation now prescribes $r$ on this interval, and the Riemann sum along the first simplex coordinate has mesh $1/a$. In (6) take $z_S$ equal to the optimizer in $U(r,1)$. The analogous log objective divided by $a$ tends to $U(r,1)$, since that coordinate now runs to $b/a\to r$. The secondary tails are uniformly summable in both calculations and $z_S$ satisfies the hypotheses of (6). By [the interval comparison](Interval.md), $U(r,1)<U(1,r)$. Thus $S/T\to0$ also in this case. Larger $k$ are impossible when $r_b$ stays bounded and $s>0$.

