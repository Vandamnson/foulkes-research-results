# A strict comparison of two interval integrals

This lemma supplies the sign for the ordinary comparison when the two longest rows have positive limiting fractions of the area and the determinant twist is zero. It is a statement about minimized generating functions with one count constraint. No conjectural multiplicity inequality is used.

Fix $w\ge0$, $r>1$, $y_0=1$, and a finite or countable list of further numbers $0<y_j\le1$ with $\sum_j y_j<\infty$. Use
\[
 \begin{aligned}
       g(x)&=\sum_j -\log(1-xy_j),\qquad 0<x<1,\\
       U(l,n)&=\min_{0<z<1}
          \left(\int_0^l g(ze^{-wt})\,dt - n\log z\right).
 \end{aligned}
\]
The optimum is unique. Indeed the count
\[
             \sum_j\int_0^l\frac{zy_j e^{-wt}}{1-zy_j e^{-wt}}\,dt
\]
increases continuously from zero to infinity by the $j=0$ summand, and must equal $n$. On compact subsets of $0<z<1$ all needed derivatives converge locally uniformly.

**Lemma.** If the list has at least one further entry, then
\[
                U(1,r)>U(r,1).                                     \tag{1}
\]
At $r=1$, if $z$ is the minimizing parameter for $U(1,1)$, then
\[
                  \log z+g(ze^{-w})<0 .                              \tag{2}
\]
With only $y_0$, equality holds in both comparisons (with the corresponding minimizers).

## 1. Comparing the two minimizing parameters

Write $z_T,z_S$ for the respective minimizers in (1) and
\[
 K=\frac{\int_0^r e^{-wt}\,dt}{\int_0^1 e^{-wt}\,dt}>1 .
\]
We show $z_T\ge Kz_S$. For $w>0$ put $A=e^{-w}$, $B=e^{-wr}$, so $K=(1-B)/(1-A)$. At $x_j=z_T y_j$ put
\[
     \beta_j=\frac{1-x_j}{1-Ax_j},\qquad
     \alpha_j=\frac{1-x_j/K}{1-Bx_j/K}.
\]
The target equation gives $\sum_j(-\log\beta_j)=wr$. On evaluating the source count at $z_T/K$ we obtain $w^{-1}\sum_j(-\log\alpha_j)$. Direct substitution gives
\[
 1-\alpha_j=\frac{1-\beta_j}{1+C(1-\beta_j)},\qquad
 C=\frac{A-B}{(1-A)(1-B)}>0 .
\]
If $\beta=e^{-s}$, the function $F(s)=-\log\alpha$ so defined has $F(0)=0$ and derivative
\[
          F'(s)=\frac1{(1+C(1-e^{-s}))(1+C(e^s-1))}.
\]
It is strictly concave and increasing, hence subadditive, with strict inequality on two positive inputs. Also $F(wr)=w$ by substituting $\beta=B$. Thus the proposed source parameter gives count at least one, proving the bound.

At $w=0$, $K=r$. Put $h_j=x_j/(1-x_j)$ so that $\sum h_j=r$. The proposed source count is
\[
          \sum_j\frac{h_j}{1+(1-1/r)h_j}\ge
                    \frac{r}{1+(1-1/r)r}=1
\]
by the same concavity argument. Both proofs are strict when there are further entries.

## 2. Adding the other entries

With only the unit entry and $w>0$ the minimizers are
\[
       z_T=\frac{1-B}{1-AB},\qquad z_S=\frac{1-A}{1-AB}.
\]
At $w=0$ use their limits $r/(1+r)$ and $1/(1+r)$. In this case $1-z_S e^{-wr}=z_T$, so the derivatives in $r$ of the two minima agree by stationarity. They agree at $r=1$, proving equality throughout for this list.

Now multiply all additional $y_j$ by $h\in[0,1]$. Differentiate the two minima with respect to $\log h$ for $h>0$. The terms involving derivatives of the minimizers vanish. The two derivatives are the counts on the additional entries alone. For each such entry the target count exceeds the source count, since for integers $k\ge1$,
\[
    z_T^k\int_0^1 e^{-kwt}\,dt
       \ \ge\ z_S^k\int_0^r e^{-kwt}\,dt ,
\]
strictly for $k\ge2$. Indeed the ratio of the longer integral to the shorter is at most $K$ by comparing the interval $[1,r]$ to $[0,1]$ after multiplying by the decreasing function $e^{-(k-1)wt}$. Use $K^k\ge K$ and expand the occupation in a geometric series. This proves (1) by continuity from $h=0$. Differentiation is justified also for countably many entries by summability, the positive derivative of the count with respect to $z$, and the uniform upper bound on the minimizers given by the unit entry alone.

## 3. A strict derivative at the square

Write $g(x)=-\log(1-x)+g_1(x)$ and $A=e^{-w}$. For $0<A<1$ the count equation at $r=1$ is
\[
  g_1(z)-g_1(Az)=\log\frac{1-z}{A(1-Az)}.
\]
Since $g_1(Az)\le A g_1(z)$ by convexity,
\[
  \log z+g(Az)
       \le \frac{(1-A)\log z+A\log((1-z)/A)-\log(1-Az)}{1-A}
       \le 0 .
\]
The last inequality is weighted arithmetic-geometric mean. It is strict because the additional entries force $z<1/(1+A)$ by the count equation. At $A=1$ put $h=z/(1-z)<1$. The remaining count is $1-h$ and $g_1(z)\le1-h$ by the termwise geometric bound. Then $\log z+g(z)\le\log h+1-h<0$. With just the unit entry the equalities follow directly.

