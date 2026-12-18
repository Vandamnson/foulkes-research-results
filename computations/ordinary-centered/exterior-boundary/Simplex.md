# A multiplicity ratio above the filled simplex

The two alternatives in [the theorem](Theorem.md) can be bypassed for a family where the minimum is explicit. This gives an asymptotic with a direct constant, including in ranges with a positive source and real loss from the degree cap.

Fix $d\ge2$, $q\ge1$. For $m\to\infty$ put
\[
 a=\binom{m+d}d,\qquad b=a+q,\qquad B=\binom{m+d}{d+1}=\frac{am}{d+1}.
\]
Let $s$ be an integer with $s/a\to\delta\in(0,\infty)$, of either parity. For
\[
             \lambda=(ab-a+1-d(B+s),\ (B+s+1)^d,\ 1^{a-d-1})
\]
the proposed conclusion is eventual positivity on both sides and
\[
              \boxed{\displaystyle
                 \frac{[s_\lambda]h_b[h_a]}{[s_\lambda]h_a[h_b]}
                     \sim\frac{1}{q!}
                         \left(\frac{6\delta m}{\pi^2}\right)^{dq/2}.} \tag{1}
\]
The first part condition holds eventually. For $d=2,q=1,s=a$ the leading expression is $6m/\pi^2$. The computation concerns fixed $\delta>0$. For $s=0$ both multiplicities are one for large $m$, as explained below.

## 1. The critical point

Use $c=1$, $\mu=((B+s)^d)$, $\sigma=\beta=\varnothing$, $\gamma=(1^q)$, $n=a$. Conditions (1) and (2) of the main theorem hold. For every price list with $p_i\asymp1/R_i$, the set of all monomials of degree at most $m$ gives
\[
              p\cdot\mu-\Omega_a(p)\ge s\sum_i p_i\gtrsim a/R .
\]
This is the only price input required for [Tilt](Tilt.md), so its conclusion and the subsequent extraction apply whether or not the finite test excludes loss. This gives (9) of the main proof, since $c=1$. All spatial prices at the saddle coincide by symmetry. Denote the common price by $w$, so $G=(1-e^{-w})^{-d}$. Write $g(k)=\binom{k+d-1}{d-1}$, $f=a-1$ and $p_k=(1+\exp(wk-\tau))^{-1}$. The exact equations are
\[
  0=\sum_{k=0}^f g(k)(p_k-\mathbf1_{k\le m}),\qquad
  ds=\sum_{k=0}^f (k-m)g(k)(p_k-\mathbf1_{k\le m}).                \tag{2}
\]

By (1) of Tilt, $w\asymp L/m$ and $L=O(\sqrt m)$. In fact $L\to\infty$. Otherwise on a subsequence the occupations on $2m\le k\le3m$ are bounded below, contributing $\gtrsim am$ to the second sum whose terms are all nonnegative. Thus $w\to0$ and $mw\to\infty$.

## 2. The two shell sums

For fixed real $t$ temporarily set $\tau=m w+t$. Multiply the first sum by $w/g(m)$ and the second by $w^2/g(m)$. They tend respectively to
\[
 \int_{\mathbb R} D_t(y)\,dy,\qquad
 \int_{\mathbb R} yD_t(y)\,dy,\qquad
     D_t(y)=\frac1{1+e^{y-t}}-\mathbf1_{y\le0}.
\]
Indeed $y=w(k-m)$ has mesh tending to zero, with endpoints tending to both infinities. The weight ratio $g(k)/g(m)$ tends uniformly to one on compact intervals, and is bounded by $C_d(1+|y|)^{d-1}$ everywhere. The difference has exponentially bounded tails uniformly on bounded sets of $t$. The same limits hold for $t$ converging to the indicated constant.

The first integral is $t$, by translation or differentiation and oddness at $t=0$ off the origin. The count sum increases in $t$. Bracketing the actual tilt at $t=\pm\varepsilon$ therefore gives $\tau-mw\to0$. At zero the second integral is
\[
        2\int_0^\infty\frac y{1+e^y}\,dy
                     =2\sum_{j\ge1}\frac{(-1)^{j-1}}{j^2}
                     =\frac{\pi^2}{6}.
\]
The integrated absolute series converges. The last value follows, for example, by evaluating the cosine series of $x^2$ on $[-\pi,\pi]$ at zero, with coefficients $4(-1)^j/j^2$ by two integrations by parts. Since $g(m)=da/(m+d)$, (2) gives
\[
                  mw^2\longrightarrow\frac{\pi^2}{6\delta}.
\]
Thus $G^q\sim (6\delta m/\pi^2)^{dq/2}$. The remaining tableau factor is $D_{(1^q)}=1/q!$, proving (1).

## 3. The endpoint

At $s=0$ the exterior product on $a$ pure sites has minimum total degree $d B$ with a unique weight of that degree, of exponent $(B^d)$, given by the filled simplex. The source multiplier has singleton factors and the spatial Weyl factors. Only the constant of the singletons and the zero-weight term of the Weyl factors contribute, with coefficient one. On the target every $r>0$ in [the expansion (4)](Theorem.md) requires more than $a$ pure sites, impossible by total degree since there are no $Z$ variables or negative-total-degree factors. For $r=0$ the additional factor $s_{(q)}[E_{f+1}]$ contributes only its constant one. Both caps include the simplex. This explains the endpoint equality and why the positive-$\delta$ assumption matters.
