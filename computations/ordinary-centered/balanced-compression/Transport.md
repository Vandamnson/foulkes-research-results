# Tracking the mass carried by a group of rows

Let $n,d\le b$, $H=\log b$, and take a balanced chain as in [Polynomial](Polynomial.md). Fix a scale $m\ge1$. At every rank $j$ use
\[
       y_i=\frac{m\lambda_i^{(j)}}{jd},\quad
       U_j(m)=\sum_i\log(1+y_i),\quad
       T_j(m)=2U_j(m)-U_j(2m)=\sum_i\log\frac{(1+y_i)^2}{1+2y_i}.
\]
In particular $\sum y_i=m$. The last sum suppresses both very small and very large individual rows compared with their mass. We give a concentration bound under **balanced** branching. All constants in this note can be chosen independently of the highest weight.

**Proposition.** For every fixed $\delta>0$ there are positive $C_\delta,c_\delta$ such that if
\[
                     d\ge C_\delta m H,\qquad
                      n\ge R\ge C_\delta m ,
\]
then
\[
   \Pr_{\rm bal}\left\{\max_{R\le j\le n}
                  |T_j(m)-T_n(m)|>\delta m\right\}
                                      \le 4 e^{-c_\delta R}.       \tag{1}
\]
In applications dependence of the stopping rank $R$ on the support of a permutation is useful.

## 1. One step

We prove the estimate for $U_j(m)$ first. Put $F=d/m$, and at a current rank $j$ with label $\nu$ write
\[
    A_\nu(s)=\sum_{i=1}^j\log\left(1+\frac{\nu_i}{s+j-i}\right),
           \quad
    B_\nu(s)=\sum_{i=1}^j\frac{\nu_i}{s+j-i+\nu_i},
           \quad s=j F.
\]
The difference between $U_j(m)$ and $A_\nu(s)$ is at most $m/F$, by the bound $j\sum_i\nu_i/s^2=m/F$. We keep the staircase in $A$ throughout the recursion. At every step, for a child $\mu$, we have
\[
 \begin{split}
       |\Delta|&\le C m/j,\qquad
          \Delta=A_\mu(s-F)-A_\nu(s),\\
       |\mathbb E_{\rm bal}(\Delta\mid\nu)|
                     &\le C(m^2/j^2+m/(jF)).                       \tag{2}
 \end{split}
\]
We assume $F\ge4$ and $j\ge4m$, by increasing the constants. The first bound follows from the removal of exactly $d$ boxes including the last entry, and the change of denominators by $F+1$. Explicitly the removal costs at most $d/s=m/j$ at the old denominators, and changing denominators costs at most $C(F+1) j d/s^2\le C' m/j$. The same bound holds with $s$ in place of $s-F$ at the child.

For the conditional mean, first keep $s$ fixed. Write $a_i=\nu_i+j-i$. Equation (1) of Polynomial gives exactly
\[
 \mathbb E e^{A_\mu(s)-A_\nu(s)}
   =\frac{s+j-1}{j}\left(1-\prod_i(1-1/(s+a_i))\right)
   =1-\frac{s-1}{j}(e^q-1),                                      \tag{3}
\]
where the conditional expectation is at $\nu$ and
\[
            q=\sum_i\left(\log(1-1/(s+a_i))
                          -\log(1-1/(s+j-i))\right).
\]
Indeed the product for the zero label telescopes to $(s-1)/(s+j-1)$. For each term of $q$, integrating $1/(u(u-1))$ from $u=s+j-i$ to $u=s+a_i$ gives the same result as integrating $1/u^2$ up to a relative $O(1/s)$. Hence
\[
                 q=\frac{B_\nu(s)}s(1+O(1/F)),\qquad B_\nu(s)\le m .
\]
Substitute in (3), using $q=O(m/s)$, and expand the exponential on the left with the deterministic bound. This gives
\[
        \mathbb E(A_\mu(s)-A_\nu(s))
                      =-B_\nu(s)/j+O(m^2/j^2+m/(jF)).              \tag{4}
\]

Next change the scale. For $s-F\le t\le s$,
\[
        -A_\mu'(t)=\sum_{i<j}\frac{\mu_i}{(t+j-1-i)(t+j-1-i+\mu_i)}
                            = B_\nu(s)/s+
                                O\left(\frac m s(1/F+1/j)\right).
\]
In fact each first denominator can be replaced by $s$ at relative cost $O(1/F+1/j)$. The remaining sum differs from $B_\nu(s)$ by at most $C m/j$ by the same removal argument as for $\Delta$, using derivatives of $a/(v+a)$ in $a$ and $v$. The integral adds $B_\nu(s)/j$ with error $O(m/(jF)+m/j^2)$, cancelling the leading term of (4). This proves (2).

## 2. Iteration

The sum of the absolute conditional drifts down to rank $R$ is bounded by
$C(m^2/R+m H/F)$. The sum of squared increment bounds is at most $C m^2/R$. The centered sum has maximum absolute value at most $\delta' m$ except with probability $2 e^{-c(\delta')^2 R}$. Indeed exponentiate each centered increment, whose conditional log moment is at most $C t^2m^2/j^2$ by the bounded-variable estimate, and stop on first crossing. Use $|t|=c\delta' R/m$ with both signs. The same argument works at scale $2m$ with $F/2$. Choose $\delta'$ a sufficiently small multiple of $\delta$, and then choose $C_\delta$ large enough for the drift bounds at both scales and the two endpoint errors $O(m/F)$. This proves (1).

## 3. Converting the statistic to a row count

Put $\psi(y)=\log((1+y)^2/(1+2y))$. Then $0\le\psi(y)\le y$ and $\psi(y)/y$ tends to zero at zero and infinity. For any $\delta>0$, if $T_j(m)\ge\delta m$ then there are constants $0<\alpha<1<\beta$, $\gamma>0$ depending only on $\delta$ so that at least $\gamma m$ rows satisfy
\[
                \alpha j d/m\le\lambda_i^{(j)}\le\beta j d/m .       \tag{5}
\]
Choose the interval so that $\psi(y)\le\delta y/2$ outside. At least $\delta m/2$ of the sum must come from inside, and each summand there is at most $\beta$. Also at most $2m/\alpha$ rows exceed $\alpha j d/(2m)$ by the total size.

Conversely if at least $\gamma m$ rows at the initial rank have size at least $\alpha n d/m$ for fixed positive $\gamma,\alpha$, then $T_n(m)\ge\gamma\psi(\alpha)m$ by monotonicity. No upper bound on the earlier parts is necessary. Thus (1) and (5) let us carry such a row count down to any rank above a sufficiently large multiple of $m$.

