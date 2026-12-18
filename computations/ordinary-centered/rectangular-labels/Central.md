# The comparison near a short rectangle

Research draft. Write $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$ for $\lambda\vdash ab$, $a<b$. For
$3\le r\le a^{1/100}$ pad to $r$ coordinates, assuming $\ell(\lambda)\le r$. Define
\[
 D(d)=\binom{d+r-1}{r-1},\quad B(n,d)=\binom{D(d)+n-1}{n},\quad
 V(n,d)=\frac{nd(d+r)}{r(r+1)}(1+n/D(d)),\quad
 y_i=\lambda_i-ab/r+(r+1-2i)/2.
\]

**Theorem.** For sufficiently large $a$, $a<b\le a^2$, a sufficient condition for $T\ge e^{c(b-a)} S$ and $S,T>0$ with an absolute $c>0$ is
\[
                          \|y\|^2\le V(b,a)\log a/100 .            \tag{1}
\]
In particular this holds for a rectangle of any such height dividing $ab$. The onset is not explicit.

## 1. The scalar factors

Set $p=r^2-1$, $V_T=V(b,a)$, $V_S=V(a,b)$. The following rough bound is uniform:
\[
            \frac{V_T}{V_S}=\frac{a+r}{b+r}
                      \frac{1+b/D(a)}{1+a/D(b)}
                           \le 1+b/D(a)\le3,\qquad
                  (V_T/V_S)^{p/2}\le C.                           \tag{2}
\]
For $r=3$ use $D(a)\ge a^2/2$. For $r\ge4$ use $D(a)\ge a^3/6$ and $p\le a^{1/50}$.

Take $q=b-a$. By first increasing the outer parameter at fixed $D(a)$ and then correcting for the other inner dimension, we have
\[
 \begin{split}
   \log\frac{B(b,a)}{B(a,b)}
      &\ge \sum_{j=a+1}^b\log(1+(D(a)-1)/j)
                           -a\log(D(b)/D(a))\\
      &\ge q\log(1+(D(a)-1)/b) - a(r-1)\log(b/a).
 \end{split}                                                       \tag{3}
\]
Indeed every factor $(D(b)+i)/(D(a)+i)$ costs at most $D(b)/D(a)$, which is at most $(b/a)^{r-1}$ by the product formula. For $r\ge4$ divide (3) by $q$ and use $D(a)\ge (a/(r-1))^{r-1}$. The quotient is at least
\[
                 (r-1)(0.99\log a-1)-2\log a
                         \ge \tfrac12\log a
\]
for sufficiently large $a$. For $r=3$ and $b\le100a$ the quotient is also at least $\tfrac12\log a$ eventually by $D(a)\ge a^2/2$. For $r=3$, $100a<b\le a^2$ it is at least
$\log(3/2)-2\log(100)/99>1/4$
since $D(a)-1\ge a^2/2$ and $\log x/(x-1)$ decreases on $x>1$.

## 2. Apply the local estimate

At each endpoint the hypotheses of [Local](Local.md) hold. Condition (1) gives a target Gaussian of at least $a^{-1/200}$ and by (2) a source Gaussian of at least $a^{-3/200}$. Thus the uniform $O(a^{-1/25})$ errors inside the parentheses in Local (1) are $o(1)$ relative to both Gaussians. In particular both multiplicities are positive. The factor $s_\lambda(1^r)c_r$ cancels, and we get
\[
            T/S\ge c' a^{-1/200}\,B(b,a)/B(a,b)
\]
by using one as an upper bound for the source Gaussian. The logarithmic gains from (3) imply the claim, using $q>99a$ in the last case. On a rectangle $y=\rho$, $\|y\|^2=r(r^2-1)/12$ whereas $V_T\ge a^3/(r(r+1))$. This proves the rectangular assertion.

