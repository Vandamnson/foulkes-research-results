# Flag estimates that scale with the variance

Local research draft, 14 December 2026. Use the notation and flow of [Flow.md](Flow.md), taking $W=1+(\lambda_1-\lambda_n)/n$ by determinant shift. With $v=(L+R)/(n^2-1)$ these are uniform estimates with absolute constants.

Let $g$ be unitary, $\Theta$ traceless Hermitian, $B=i\Theta$, $\delta=\|\Theta\|$ and $s=\operatorname{tr}\Theta^2$. Here $B$ denotes the matrix in the flow. We will use
\[
   |\phi(g)|\le \exp(-c v E(g)/W^2),\qquad
                   E(g)=n-|\operatorname{tr}g|^2/n,                \tag{1}
\]
and, for $W\delta$ sufficiently small,
\[
  |\phi(e^B)-e^{-vs/2}|\le C W\delta(vs+\sqrt{vs}).                  \tag{2}
\]
Suppose $T$ is unitary, equal to the identity outside a subspace of dimension $k$ on which it has trace zero, and $\Theta$ vanishes on that subspace. When $W^2\delta$ is sufficiently small,
\[
           |\phi(e^B T)|
             \le \exp\big(-(1-CW\delta)vs/2-c v k/W^2\big).         \tag{3}
\]
The purpose of (3) is to retain the Gaussian coefficient on the other coordinates even if $v$ is much smaller than $n$.

## 1. Relative concentration

If $Z\ge0$ on the unitary group is scalar-invariant with
$\|\nabla Z\|_2^2\le n A Z$, then
\[
  \operatorname{Var}(Z)\le C A\mathbb E Z,\qquad
  \log\mathbb E e^{t Z}\le t\mathbb E Z+C A t^2\mathbb E Z
                      \quad (|t|A\le c).                           \tag{4}
\]
Indeed for $f(t)=\log\mathbb E e^{tZ}$ the logarithmic Sobolev inequality used in [Flow.md](Flow.md) gives $t f'(t)-f(t)\le C A t^2 f'(t)$. Integrate $(f(t)/t)'\le CA f'(t)$ between zero and $t$, reversing the inequality for negative integration direction. For either sign $(1-CAt)f(t)\le t\mathbb E Z$. This gives the estimates by expansion at zero.

Use $F_T,Q$ from (5) and (10) of Flow. The following table gives parameters in (4) and their exact means. In its last row let $E$ denote the orthogonal projector on the $k$-space, and $P'_h$ be $P_h$ when $h\le n/2$ and $I-P_h$ otherwise. Define
$G=\sum_h m_h\operatorname{tr}(P'_h E)$.

| Quantity | $A$ | Mean |
|---|---|---|
| $F_T$ | $C W$ | $R E(T)/(2(n^2-1))$ |
| $Q$ | $C W^2\delta^2$ | $v s/2$ |
| $G$ | $C W$ | $k\sum_h m_h\min(h,n-h)/n$ |

To verify the gradient estimates, for a sum of squared norms use Cauchy–Schwarz on the differentiated sum. For the first row each matrix $(I-P_h)TP_h$ has directional derivative of Hilbert–Schmidt norm at most four in any unit tangent direction. The total number counted with multiplicities is at most $nW$ after the determinant shift. For $Q$ use $4\delta$ on the first family of matrices and $4W\delta$ on the commutator, with the prefactors in (10) of Flow. For $G$ use $\operatorname{tr} P'_h E=\|P'_h E\|_2^2$ and the derivative bound two. The first two means were computed in Flow and the last one is by invariance.

For (1), take $T=g$ with no restriction on its trace. By (4) and nonnegativity,
\[
      \mathbb E e^{-F_g}\le \mathbb E e^{-c_0 F_g/W}
                    \le \exp(-c R E(g)/(n^2 W)).
\]
Use $L\le (W-1)R$ and the compressed determinant bound in Flow. This proves (1).

## 2. Relative error in the deformation

For $W\delta$ sufficiently small we have the stronger form of (9) in Flow,
\[
            \phi(e^B)=\mathbb E\exp(-Q+\mathcal E),
                      \qquad |\mathcal E|\le C W\delta Q.           \tag{5}
\]
Here $Q$ is the same nonnegative quadratic form. We give details because an additive error of order $n\delta s$ would lose too much near a rectangle.

Put $D=\|[B,H_0]\|_2$. Differentiating $[B,H_t]$ in (7) of Flow and using $\|H_t\|\le2W$ gives
\[
  \|[B,H_t]-[B,H_0]\|_2\le C W\delta D,\qquad
         \|V_t-I\|_2\le C D,\quad \|B'-B\|_2\le C\delta D
\]
by Gronwall and $B'=V_1^{-1} B V_1$. Thus the error in the combined Jacobian and linear terms is at most $C W\delta n D^2$.

For a projection $P$ and any sufficiently small matrix $M$,
\[
  \log\det((P e^M P)|_{\operatorname{im}P})
      =\operatorname{tr}(PM)+\tfrac12\operatorname{tr}(P M(I-P)M P)
           +O\big(\|M\|\,\|[P,M]\|_2^2\big).                       \tag{6}
\]
To check the uniform remainder, expand the logarithm of the compressed exponential and insert $P+(I-P)$ between successive factors of $M$. The words internal to $\operatorname{im} P$ sum to the linear term, as seen by setting the off-diagonal blocks to zero. Every other cyclic word has at least two off-diagonal factors. Bound two of these by Hilbert–Schmidt norms and all others by $\|M\|$. The sum of absolute scalar coefficients at degree $l$ after insertion is bounded by $4^l$ by counting ordered compositions and the inserted projections. Summing from degree three proves (6).

For $M=B'$ the sum of the squared commutator norms with multiplicities is bounded by
\[
        C\sum_h m_h\|[P_h,B]\|_2^2+C nW\delta^2D^2\le C Q .
\]
In replacing the quadratic traces by their values at $B$, the cost is at most
$C\sqrt Q \sqrt{nW}\delta D+C nW\delta^2D^2\le C W\delta Q$ by the same estimates. This proves (5). Since the real part of $-Q+u\mathcal E$ is nonpositive for $0\le u\le1$, changing from that exponent to $-Q$ costs at most $\mathbb E|\mathcal E|$. Inequality (2) follows by (4) and (5).

## 3. The moved coordinates

We need a bound in terms of the typical overlap with $E$, instead of the uniform rank bound in Flow. In computing commutators in the flow we may replace $H_0$ by
\[
                   H^\flat=\frac1n\sum_h \varepsilon_h m_h P'_h,
 \qquad \varepsilon_h=
 \begin{cases}1& h\le n/2,\\-1& h>n/2.\end{cases}
\]
It differs by a scalar matrix. Put $J=\|H^\flat E\|_2$. Then $J^2\le W G/n$ by Cauchy–Schwarz, and the equations for the motion give
\[
        \|(V_1-I)E\|_2+\|(V_1^{-*}-I)E\|_2
          +\|(V_1^{-1}-I)E\|_2+\|(V_1^*-I)E\|_2\le C\delta J.      \tag{7}
\]
Here $V^{-*}=(V^{-1})^*$. For the first term differentiate $V_t E$ using
\[
 V_t'E=\tfrac12\big(B V_t H^\flat E
          -V_t H^\flat V_t^{-1}B(V_t-I)E\big)
\]
since $BE=0$. Gronwall gives the bound. For $V_t^{-*}$ the same computation uses the negative of the generator with $V_t$ replaced by $V_t^{-*}$, since $B^*=-B$ and $H^\flat$ is Hermitian. The remaining two terms follow by multiplication by bounded inverses.

When $h>n/2$ replace the leading compressed determinant of $V_1^{-1}e^B T V_1$ by the complementary compression of its inverse times the full determinant. This is Jacobi's complementary minor identity. The full determinant has modulus one. Do the same for $V_1^{-1}e^B V_1$. Thus it is enough to compare two compressions to $P=P'_h$, using $B,T$ or $-B,T^{-1}$. These two matrices commute since $BE=EB=0$ and $T-I=E(T-I)E$. In either case write $M_0$ for the deformed compression without $T$, $M$ for that with $T$, and $M_*=PTP$ on the subspace (using the inverse when required). Then
\[
 \left\|M_0^{-1}M-M_*\right\|_1
       \le C\{ \delta\operatorname{tr}(P E)+
                       \delta J\sqrt{\operatorname{tr}(P E)}
                             +\delta^2 J^2\},                      \tag{8}
\]
where $\|\cdot\|_1$ denotes trace norm. Indeed the difference $M-M_0$ is
$P V_1^{-1} E(T-I) E V_1 P$ on the compression space. By (7), replacing its two outside factors by $P E$ and $E P$ costs the last two terms in (8), using the trace norm bound for a product of two Hilbert–Schmidt matrices. Also $M_0^{-1}=I+O(\delta)$ in operator norm. This proves (8).

The trace of the squared singular values changes by at most a constant times (8), since both operator norms are bounded. For the undeformed compression the defect from the dimension equals $\|(I-P)TP\|_2^2$, unchanged by taking the complementary projection or inverting the unitary. Summing (8) with multiplicities costs at most
\[
                 C(\delta G+\delta J\sqrt{nWG}+\delta^2 nWJ^2)
                             \le C W\delta G.
\]
The determinant bound by squared singular values now yields
\[
            |\phi(e^B T)|\le
                  \mathbb E\exp\{-(1-CW\delta)Q-F_T+C W\delta G\}.
\]
Apply Hölder with three equal exponents. By (4) the cost in the $Q$ factor after taking its cube root is at most $\exp(-(1-C'W\delta)vs/2)$. The $F_T$ factor is at most $\exp(-c k R/(Wn^2))$, since $E(T)\ge k$. For $G$, its mean is at most $2k R/n^2$, so the contribution is at most $\exp(CW\delta k R/n^2)$ by (4) if $W^2\delta$ is sufficiently small. Taking that constant small enough absorbs the last loss. Since $v\le C W R/n^2$, this proves (3).

