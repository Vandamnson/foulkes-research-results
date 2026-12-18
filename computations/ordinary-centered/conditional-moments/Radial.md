# Two exact radial identities for one restriction

Local research draft. This note continues the investigation after the [degree-cap estimates](../logarithmic-traces/README.md). It uses differential operators only on symmetric characters.

Let $\lambda$ be a rank-$n$ polynomial label with mean $d$, $n\ge3$, and $x=v_n(\lambda)>0$. Give each interlacing child $\mu$ of rank $m=n-1$ probability $D_m(\mu)/D_n(\lambda)$. Put
\[
 X=|\lambda|-|\mu|-d,\quad x'=v_m(\mu),\quad c=(n^2-1)x,\quad
       D=c-(m^2-1)x'-X^2/m,\qquad Z(z)=\mathbb E e^{zX}.
\]
Thus $D$ is the difference of the two quadratic Casimirs with the **same** scalar shift $d$ in every variable. The mean of the child after shifting is $-X/m$. Write $\partial=d/dz$ and $h=\coth(z/2)$. With removable singularities interpreted by continuation,
\[
\begin{split}
 \mathbb E[D e^{zX}]&=Z''+n h Z',\\
 \mathbb E[D^2 e^{zX}]&=Z^{(4)}+2n h Z^{(3)}
       +(n^2 h^2+2n h')Z''+2 n^2 h h' Z'-2 c h' Z.                \tag{1}
\end{split}
\]
The second identity controls the conditional square of the child variance change. It includes a term from the noncommutation of the smaller radial operator with the mixed terms of the larger one.

## Proof

For variables $y_1,\ldots,y_m$ put
\[
 C_y=\sum_i\partial_i^2+
       \sum_{i<j}h(y_i-y_j)(\partial_i-\partial_j).
\]
The operator at rank $n$ on $y,z$ is $C_y+L$ with
\[
              L=\partial^2+\sum_i h(z-y_i)(\partial-\partial_i).
\]
On a Schur character in exponentiated variables, twisted by the negative of its mean, the full operator has eigenvalue $(n^2-1)x$. Indeed conjugate the sum of second derivatives by the Weyl denominator $\prod_{i<j}2\sinh((y_i-y_j)/2)$ at the given rank, including $z$ when appropriate. Its logarithmic derivatives give the displayed first-order coefficients. It is an alternant of centered staircase exponents, so the zero-order term is their sum of squares. Subtract that constant and apply the result to the Weyl numerator. Its exponents are the centered parts plus the centered staircase. The same computation for a twist differing from the mean adds rank times the squared difference of those means.

Let $f$ be the normalized rank-$n$ character with twist $-d$ as a function of $y,z$. It is invariant under simultaneous translation and $f(0,z)=Z(z)$. By branching,
\[
                  [(c-C_y)^k f]_{y=0}=\mathbb E[D^k e^{zX}] .
\]
Also $(c-C_y)f=Lf$. For every function invariant under simultaneous translation, $L$ at $y=0$ acts as $A=\partial^2+n h\partial$ on its restriction. This proves the first identity.

For the second, at $y=0$ the operator $C_y$ depends only on the Taylor expansion through degree two in $y$. This follows from symmetry and $h(u)=2/u+O(u)$. In computing $[C_y Lf]_{y=0}$, the constant terms of the coefficients of $L$ give $A[C_y f]_{y=0}$. The first-degree contribution is
\[
  -h'\left[C_y\left(\Big(\sum y_i\Big)\partial f-\sum y_i\partial_i f\right)\right]_{y=0}
                           =2h'(Z''+[C_y f]_{y=0}).
\]
For the first summand use $\sum\partial_i f=-\partial f$. For the second use the Euler operator, multiplying the quadratic Taylor term by two. The second-degree contribution is $m n h'' Z'$ because $C_y(\sum y_i^2)|_{y=0}=2m^2$, and each $\partial_i f$ at zero equals $-Z'/m$. Therefore
\[
   [(c-C_y)^2 f]_{y=0}
             =A^2 Z-2h'(cZ-nhZ')-m n h''Z'.
\]
Use $h''=-h h'$ and expand $A^2$ to obtain (1).

## Checks

[radial.py](radial.py) multiplies by $(q-1)$ and $(q-1)^3$ respectively, for $q=e^z$, removes the common mean twist and verifies every coefficient by rational arithmetic. The grid includes 4,047 labels and 29,688 levels, including nonintegral means and constant labels. See [the recorded output](radial.txt).

