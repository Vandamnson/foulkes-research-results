# A unitary character bound depending on the diameter of the spectrum

Local research draft, 14 December 2026. Use the notation of [Flow.md](Flow.md) after subtracting the smallest part, so $W=1+(\lambda_1-\lambda_n)/n$. Let $g$ be unitary. Suppose that after multiplication by a scalar of modulus one, $\|g-I\|\le l\le2$. Then
\[
 \boxed{\displaystyle
 \frac{|s_\lambda(g)|}{s_\lambda(1^n)}
       \le \exp\left(-c\,\frac{v E(g)}{1+W^2l^2}\right),\qquad
                              E(g)=n-|\operatorname{tr}g|^2/n .}     \tag{1}
\]
Here $c>0$ is absolute. This estimate does not require the sharp constant $1/2$ of the small-angle estimate. It retains the variation of the mean for diagrams whose width is much larger than $n$.

## 1. An adapted flow

We can assume $\|g-I\|\le l$ and use the deformed flag integral of Flow, Sections 2 and 3. Let
\[
  H_0=U\operatorname{diag}((\lambda_j-d)/n)U^*,\quad H_t=V_t H_0 V_t^{-1},
  \quad D_t=gH_tg^{-1}-H_t,\quad V_t'=\alpha D_t V_t,\quad V_0=I,
  \quad \alpha=\frac{c_0}{1+W^2 l^2}
\]
with sufficiently small absolute $c_0>0$. Put $D=\|D_0\|_2$. The deformation of $U$ is $V_t U$. We use $g^{-1}$ as a fixed matrix during the holomorphic deformation.

The map $Z\mapsto gZg^{-1}-Z$ has norm at most $2l$ in both operator and Hilbert–Schmidt norms by writing it as a commutator followed by $g^{-1}$. Since $H_t'=\alpha[D_t,H_t]$ and $\|H_0\|\le W$, continuation up to time one gives $\|H_t\|\le 2W$ and $\|V_t-I\|+\|V_t^{-1}-I\|\le C\alpha Wl$. Taking Hilbert–Schmidt norms in $D_t'$ and using Gronwall gives
\[
 \|D_t-D_0\|_2\le C\alpha Wl D,\qquad
 \|V_t-I\|_2\le C\alpha D,\qquad
            \|V_1-I-\alpha D_0\|_2\le C\alpha^2 WlD .               \tag{2}
\]
These bounds are uniform since $\alpha Wl\le c_0/2$.

The divergence on $\mathrm{GL}_n$ in right trivialization is the trace of
$-\alpha(\operatorname{Ad}_g-1)\operatorname{ad}_{H_t}$. It equals $\alpha\operatorname{tr}(C_g H_t)$ for
\[
              C_g=\operatorname{tr}(g)g^{-1}-\operatorname{tr}(g^{-1})g .
\]
Indeed the trace of $Z\mapsto L Z R$ is $\operatorname{tr}(L)\operatorname{tr}(R)$. At $t=0$ the divergence is purely imaginary since $C_g$ is skew-Hermitian. Its derivative has modulus at most $C n\alpha^2D^2$ because
\[
      |\operatorname{tr}(C_g[D_t,H_t])|
                  \le\|[H_t,C_g]\|_2\|D_t\|_2\le 2n\|D_t\|_2^2 .
\]
Therefore the logarithm of the modulus of the Jacobian is at most $C n\alpha^2D^2$.

## 2. Compressed determinants

Set $Z=V_1-I$, $M=V_1^{-1}gV_1$. On each of the flag subspaces with projector $P_h$,
\[
  \log|\det(U_h^*M U_h)|
  \le \tfrac12\operatorname{tr} P_h(M^*M-I)
                          -\tfrac12\|(I-P_h)M P_h\|_2^2,             \tag{3}
\]
interpreting a singular compression by continuity of the exponentiated inequality. This is the squared singular value estimate. We have
\[
 M-g=V_1^{-1}[g,Z],\qquad
       \|M-g\|_2\le C l\|Z\|_2,\qquad
       \|M-g-[g,Z]\|_1\le C l\|Z\|_2^2,
\]
where the last estimate is in trace norm and follows from $V_1^{-1}-I=-V_1^{-1}Z$.

The sum of the first terms of (3) with multiplicities uses $\sum m_h P_h=n H_0+dI$. Since $\|n H_0+dI\|\le nW$ after the determinant shift, the sum is
\[
 \begin{split}
  \operatorname{Re}\operatorname{tr}\big((nH_0+dI)g^*[g,Z]\big)
                   +O(nWl\|Z\|_2^2)
     &=-n\operatorname{Re}\operatorname{tr}(D_0 Z)+O(nWl\|Z\|_2^2)\\
     &=-n\alpha D^2+O(n\alpha^2 WlD^2).
 \end{split}
\]
Here $D_0$ is Hermitian and we used (2). For the second terms of (3), $\|x+y\|^2\ge\|x\|^2/2-\|y\|^2$ bounds the sum above by $-F_g/2+C n W l^2\alpha^2 D^2$ with $F_g$ from Flow. Adding the Jacobian estimate, taking $c_0$ small and using $l\le2$, we obtain
\[
                         |\phi(g)|\le
                    \mathbb E\exp(-F_g/2-n\alpha D^2/2).            \tag{4}
\]

## 3. Taking the expectation

The bound (4) of [Relative.md](Relative.md) applies to $F_g$ with $A=C W l^2$, and to $nD^2$ with $A=C W^2l^2$. Indeed in differentiating $(I-P_h)gP_h$ one may replace $g$ by $g-I$. The derivative of $D_0$ has Hilbert–Schmidt norm at most $C W l$ in a unit tangent direction. Thus for the nonnegative variable $F_g+nD^2$ we can use $A=C'W^2 l^2$ by Cauchy–Schwarz.

The mean of $F_g$ is $R E(g)/(2(n^2-1))$ as in Flow. In an eigenbasis of $g$, the off-diagonal entries of $H_0$ have expected squared modulus $L/(n^2(n^2-1))$. The sum of squared pairwise differences of the eigenvalues of $g$ over ordered pairs is $2n E(g)$. Hence $\mathbb E(nD^2)=2 L E(g)/(n^2-1)$. In (4) reduce the coefficient of $F_g$ to $\alpha/2$ and apply the relative concentration bound for the sum with parameter $-\alpha/2$. Taking $c_0$ sufficiently small gives (1).

