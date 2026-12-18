# Third moment of the Casimir difference

Local research draft. Use [Radial](../conditional-moments/Radial.md) and [Two](../conditional-moments/Two.md). Let $\lambda$ have rank $n\ge3$, mean $d$, variance parameter $x>0$ and dimension $D_n$. Give each interlacing child $\mu$ probability $D_{n-1}(\mu)/D_n(\lambda)$. Use the shifted variables
\[
 X=|\lambda|-|\mu|-d,\qquad
 D=c-n(n-2)x'-X^2/(n-1),\qquad c=(n^2-1)x ,
\]
where $x'$ is the child's variance parameter. Write $X_2$ for the next degree minus the **original** $d$. Set
\[
 Z(z)=\mathbb E e^{zX},\qquad F_i(z,t)=\mathbb E[D^i e^{zX+tX_2}],
 \qquad h(z)=\coth(z/2).
\]
For the derivatives below any removable singularities use analytic continuation.

## 1. Two variables from one

We have
\[
 F_0(z,t)=Z(z)Z(t)+
  \frac{2}{(n-1)(h(z)-h(t))}(\partial_z-\partial_t)(Z(z)Z(t)).       \tag{1}
\]
For a proof put $a_i=\lambda_i-d+(n+1-2i)/2$ and
$L(z)=\sum_i e^{za_i}/\prod_{j\ne i}(a_i-a_j)$.
As in [Contour, Section 1](../logarithmic-traces/Contour.md), $Z(z)$ is proportional to $L(z)/(2\sinh(z/2))^{n-1}$. Expanding the Weyl alternant at two distinguished rows instead, the other rows coalesce to a Vandermonde in the remaining $a_i$. After division by the full Vandermonde, the summand indexed by $i,j$ has coefficient proportional to
\[
 \frac{a_i-a_j}{\prod_{l\ne i}(a_i-a_l)\prod_{l\ne j}(a_j-a_l)} .
\]
The sign common to all ordered pairs is immaterial here. Hence $F_0$ is proportional to
\[
 \frac{(\partial_z-\partial_t)(L(z)L(t))}
      {(2\sinh(z/2)\,2\sinh(t/2))^{n-2}\,2\sinh((z-t)/2)}.
\]
Substitution of the one-coordinate formula gives (1) up to a constant independent of both variables. Sending $t$ to zero gives $Z(z)$ on both sides and fixes the constant.

The other identity we need is
\[
 F_3(z,0)=[(c+\partial_z^2)-n(n-1)\partial_t^2]F_2(z,t)\big|_{t=0}. \tag{2}
\]
In fact the conditional mean of $X_2$ given $\mu$ is $-X/(n-1)$ and its variance is $(n-2)x'/(n-1)$. Consequently
$n(n-1)\mathbb E(X_2^2\mid\mu)=c-D+X^2$. Multiply by $D^2e^{zX}$ and average.

## 2. Uniform normalization

Define $u=z\sqrt x,\ v=t\sqrt x,\ a=1/n,\ J(u)=h(u/\sqrt x)/\sqrt x,\ f(u)=Z(u/\sqrt x)$, and $\Phi_i(u,v)=F_i(z,t)/(nx)^i$. All arguments in this section use both variables near the origin on their natural fluctuation scale. From (1),
\[
 \Phi_0=f(u)f(v)+\frac{a}{1-a}\frac{2}{J(u)-J(v)}
                  (\partial_u-\partial_v)(f(u)f(v)).
\]
With
\[
 \begin{split}
 A_*&=J(u)\partial_u+
     a\big(\partial_u^2+(J(u-v)-J(u))(\partial_u-\partial_v)\big),\\
 B_*&=J(v)\partial_v+a\big(\partial_v^2+J(v)(\partial_u-\partial_v)\big)
 \end{split}
\]
equation (1) of Two gives $\Phi_1=A_*\Phi_0$ and
\[
 \begin{split}
 \Phi_2=\big\{A_*^2+[A_*,B_*]
 &-2J'(u)\big(a^2(\partial_u^2+\partial_u\partial_v)
                    +1-a^2-a(A_*+B_*)\big)\\
 &-(1-2a)J''(u)((1-a)\partial_u+a\partial_v)\big\}\Phi_0 .
 \end{split}                                                       \tag{3}
\]
In (2) the operator on $\Phi_2$ becomes
\[
       a^{-1}(1-\partial_v^2)+\partial_v^2+a(\partial_u^2-1).         \tag{4}
\]
The apparent growth with $n$ in (4) can be removed **before** approximation. Treat $f,J$ as given functions when collecting explicit powers of $a$. The two leading operators in $A_*,B_*$ commute, so (3) gives identically
\[
 \Phi_2=(L f)(u) f(v)+a G(u,v),\qquad
              L=(J\partial_u)^2-2J'-J''\partial_u .
\]
Here $G$ is a finite differential expression in the displayed functions with coefficients polynomial in $a,1/(1-a)$. As $f(0)=1,\ f''(0)=1-a$, the first term of (4) evaluated at zero contributes exactly $(L f)(u)+(1-\partial_v^2)G(u,0)$, where the derivative is taken before evaluation. The other two terms of (4) have bounded coefficients in $a$. In particular all terms can be expanded with uniform errors without paying a factor of $n$. Evaluation and differentiation at $v=0$ can be performed on $|v|=1/4$ by Cauchy's formula when $|\Re u|=1$. The expression for $G$ has a removable singularity there at zero by its defining equality.

## 3. Exact checks

[third.py](third.py) clears the common twist and the denominator in (1) in the variables $q=e^z,s=e^t$. It computes both sides independently by one and two interlacing steps and compares every polynomial coefficient. It also compares (2) on every first degree and checks the fifth cumulant used in [Tilt](Tilt.md). [Recorded output](third.txt). The differential formula (3) uses the separately tested [two-variable calculation](../conditional-moments/two.py).

