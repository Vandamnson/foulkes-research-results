# Cycle expansion at the upper tilt

Local research draft. Fix $r\ge3$. Use $n\to\infty$, $d\asymp n$, $N=n-r$, $\ell(\beta)\le N$, $m=|\beta|\le C_0 n^{3/2}$. Set $J=s_\beta(1^N)$, and use $X$ of length $r$. Two versions are indexed by $\tau=\pm1$. Let $\epsilon=\pm1$ and let $F_n^\epsilon$ denote $h_n$ for the positive sign, $e_n$ for the negative sign. Define
\[
 \begin{split}
   R(X)&=[s_\beta(Y)]\,\prod_{i,j}(1-X_i^\tau Y_j)
                 F_n^\epsilon\!\left[\sum_{k\ge0}
                                    h_{d+\tau k}(X)h_k(Y)\right],\\
   D&=\binom{d+r-1}{r-1},\qquad H=h_d(X),\qquad
   t=h_{d+\tau}(X)/H,\quad \sigma^2=h_{d+2\tau}(X)/(H t^2)-1 .
 \end{split}                                                       \tag{1}
\]
Here $h_j=0$ for $j<0$. The extracted expression is a symmetric Laurent polynomial of degree $nd+\tau m$. We take $Y$ of length at least $\ell(\beta)$.

For $X=e^{w/d}$ on a small fixed complex neighborhood of any fixed closed real ball, write $g(w)=\mathbb E e^{\langle w,U\rangle}$ for uniform simplex $U$ on $r$ parts. Then $H/D=g(w)+O(d^{-1})$ by the composition Riemann sum, with derivatives on smaller neighborhoods, and $g$ is bounded away from zero there. As in [Translation](Translation.md) let $\kappa_\beta$ be the transposition ratio in degree $m$. Let $A_\beta$ be the average of the matrices of all permutation transpositions of $N$ coordinate letters acting on $\mathbf S_\beta(\mathbb C^N)$. It is self-adjoint for a unitary form and has norm at most one. Define
\[
 \Omega=\frac{\epsilon n^2 h_d(X^2)}{2 H^2},\qquad
             G_\beta(\Omega)=J^{-1}\operatorname{Tr} e^{\Omega A_\beta}.
\]
The powers of an alphabet here raise each letter to the given power.

**Proposition.** Uniformly over these parameters,
\[
   R(X)=\frac{H^n t^m J}{n!}
       \left\{
       \exp\left(\frac{m^2\sigma^2}{2N}(1+\kappa_\beta)\right)
                   G_\beta(\Omega)+o(1)\right\}.                   \tag{2}
\]
The bracket is holomorphic and bounded, and for real $w$ it is bounded below by a positive constant. In particular there is no dependence of the lower bound on the height of $\beta$.

## 1. Turning cycles into letters

For $\pi\in S_n$ give each cycle of length $l$ its own variable $z$ and take the alphabet of its $l$ roots of $z$, denoted by $C_l(z)$. These contribute $\prod_j(1-zY_j^l)^{-1}$ to the ordinary Cauchy kernel. Put $Z_\pi$ equal to the union of all these alphabets and $T=X^\tau$. For each cycle apply the functional
\[
             z^k\longmapsto h_{d+\tau k}(X^l)
\]
independently. Then $n!R$ is the sum over $\pi$ of the resulting values on $s_\beta(Z_\pi-T)$ with sign $\epsilon^{n-\#\text{cycles}}$. This follows by the cycle expansion of the symmetric or exterior power and Cauchy including the negative alphabet. Each variable occurs to integer powers since the polynomial is invariant under permuting its roots cyclically.

For a fixed point extend the sequence $h_{d+\tau k}$ by the divided difference
\[
         \widehat H(k)=\frac{1}{2\pi i}
              \oint\frac{u^{d+r-1}(u^\tau)^k}{\prod_i(u-X_i)}\,du, \tag{3}
\]
where the circle $|u-1|=C/d$ encloses the letters with distance $\gg1/d$ and excludes zero. This equals the ordinary coefficient for $\tau=+1$ or $k\le d$ by expansion at infinity, and by continuity includes repeated letters. In either case the centered functional $\widehat L(z^k)=\widehat H(k)/H$ satisfies
\[
  \widehat L(1)=1,\qquad \widehat L(z/t-1)=0,\quad
   |\widehat L((z/t-1)^j)|\le(C'/d)^j,\quad
    \widehat L((z/t-1)^2)=\sigma^2.                               \tag{4}
\]
Indeed $|u^\tau-1|\le C'/d$ on the circle, giving $t=1+O(1/d)$ first. The contour bound before division is $O(d^{r-1})$ times the maximum of the inserted factor. The signed error functional for a fixed point, after dividing by $H$, is bounded on $z^k$ by $C e^{C k/d}\mathbf1_{k>d}$. It is identically zero for $\tau=+1$. A moved cycle has
\[
    |h_{d+\tau k}(X^l)|/D\le C^l e^{C l k/d}                        \tag{5}
\]
by the dimension bound and the largest radius. For fixed $l$, it differs after division by $D$ from $h_d(X^l)/D$ by at most $C_l(k/d)e^{C_l k/d}$. This follows from (3) with $X^l$ in the denominator and a sufficiently large fixed circle constant, by telescoping powers, and from (5) for $k>d$.

## 2. Uniform bounds on a cycle term

Let $f$ be the number of moved points, $p$ the number of moved cycles, and choose a subset of $s$ fixed points to carry the error functional in the expansion of all fixed points. Set $F=n-f-s$, $M=F-r$. Normalize the term by $H^{n-f}D^p t^m J$.

First suppose $F\ge n/2$. Separate the $F$ extended letters and $T$ from the other $f+s$ letters $B$ by
\[
 s_\beta(Z_\pi-T)=
              \sum_{\rho\subseteq\beta}s_\rho(Z_{\rm ext}-T)
                                                 s_{\beta/\rho}(B).
\]
Translate the first alphabet around $t$ as in [Translation](Translation.md), with positive deviations $z/t-1$ and subtracted deviations $X_i^\tau/t-1$. High degrees above $M$ are bounded by (8) there. Indeed first work with independent ordinary letters in $B$. Group the monomials into the roots of cycles, whose root-of-unity factors have modulus one. Noninteger powers cancel by cyclic invariance and can be discarded. The remaining evaluation costs at most $C^{f+s}e^{C m/d}$ by (5) and the error bounds, so the normalized high-degree cost is at most $e^{-c n\log n}$. This estimate is for the whole upper-degree sum, including all $\rho$.

In low degrees the fixed letters cost at most $C|t|^{|\rho|}J_M(\rho)$ by (3) of Translation, also zero when the length exceeds $M$. With $K$ the random tableau content of shape $\beta$ in rank $N$, the weights $J_M(\rho)$ times the monomials of $s_{\beta/\rho}(B)$, divided by $J$, are exactly the probabilities obtained by splitting the tableau at its first $M$ letters. Write $K_B$ for the total on the remaining letters and $K_s$ for the total on the $s$ error letters. The root substitutions and bounds above therefore give the normalized absolute bound
\[
    C^{1+f+s}\mathbb E\left[e^{C K_B/d}\mathbf1_{K_s>sd}\right]
                            +e^{-c n\log n},                      \tag{6}
\]
with the indicator replaced by one if $s=0$. This uses $|t|^{|\rho|-m}\le e^{C K_B/d}$. Apply (2) of Translation with $v=c_1/\sqrt n+C/d$, taking $c_1>0$ small depending on $C_0$ so the right side is at most $2^{f+s}$. Markov's bound on $K_s$ (or simply $K_B\ge K_s$) reduces (6) to
\[
                       C_2^{1+f+s} e^{-c_2 s\sqrt n}
                                +e^{-c n\log n}.                  \tag{7}
\]
Summing over choices of error letters with $s>0$ is negligible up to the factor $C_2^{1+f}$.

If $F<n/2$, use the unsigned bound (7) of Translation and (3), (5) directly, for a normalized cost at most $e^{C n}$ per choice. A nonzero term must have $s\le m/d=O(\sqrt n)$ since each error variable requires more than $d$ units. Thus $f\ge n/3$ eventually. The same bound with a larger constant pays the subset count.

For clarity, the cycle count divided by the remaining powers of $H$ is controlled as follows. With $c_l$ cycles of length $l\ge2$, $f=\sum l c_l$, $p=\sum c_l$, the number of permutations is $n^{\underline f}/\prod l^{c_l} c_l!$. Normalizing instead by $H^n t^m J$ thus gives majorants
\[
              \prod_{l\ge2}\frac{1}{c_l!}
                      \left(\frac{C^l n^l}{l D^{l-1}}\right)^{c_l} \tag{8}
\]
including any fixed exponential in $f$. This also absorbs $e^{Cn}$ for $f\ge n/3$. Since $D\gg n^2$, summing gives a bounded total. The sum with any $l\ge3$ is $O(n^{-1})$. The part with $f\ge n/3$ is $e^{-c n\log n}$, as seen by inserting $n^{f/8}$ in the series, whose sum is then at most $\exp(O(n^{1/4}))$. The high-degree errors in (7) remain negligible after the $2^n$ possible subset choices. Consequently only bounded numbers of disjoint transpositions need be evaluated, with a uniformly summable tail.


## 3. Evaluating the bounded transposition terms

For $p$ fixed transpositions, $f=2p$, $s=0$, we may replace each moved functional by evaluation at $z=1$ times $h_d(X^2)$. Indeed the difference after the normalization of Section 2 costs $O_p(\mathbb E[(K_B/d)e^{C_p K_B/d}])=o(1)$ by (2) of Translation, since $xe^{C_p x/d}\le C\sqrt n\, e^{c_1 x/\sqrt n}$ for $x\ge0$. The same argument absorbs $t^{|\rho|-m}-1$. Retain the centered exponential from Translation (3). Uniformly under the tableau average it can be replaced by
\[
                      \exp\left(\frac{m^2\sigma^2}{2N}
                                                (1+\kappa_\beta)\right).
\]
To see this, $m-|\rho|=K_B$, $N-M=f$. For $u=|\rho|\ge2$ a copy of the symmetric group representation of $\rho$ occurs on restriction from $\beta$ to $S_u$. The mean of all transpositions in $S_m$ differs from the mean on the first $u$ points by norm at most $2(1-\binom u2/\binom m2)$. Restrict the two operators to this copy to obtain $|\kappa_\rho-\kappa_\beta|\le C(m-u)/m$. For $u<2$ the difference of the products with squared sizes is directly bounded, giving
\[
    |u^2(1+\kappa_\rho)-m^2(1+\kappa_\beta)|\le C m(m-u)
\]
also in that case. The exponents are bounded and their mean absolute difference tends to zero by $|\sigma^2|=O(d^{-2})$ and $\mathbb E K_B=fm/N$. The replacement is made in the signed sum by dominating it with the ordinary positive tableau average.

The remaining skew sum, divided by $J$, is
\[
             J^{-1}s_\beta(1^M,C_2(1),\ldots,C_2(1))
                   = J^{-1}\operatorname{Tr}(\pi|_{\mathbf S_\beta(\mathbb C^N)})
\]
for a permutation of $N$ letters with $p$ disjoint transpositions. It differs from $J^{-1}\operatorname{Tr} A_\beta^p$ by $O_p(1/N)$, by sampling independent transpositions and bounding the probability of intersecting supports. This use of transpositions on $N$ letters is separate from the transposition ratio on $m$ boxes in Translation (6).

The count $n^{\underline {2p}}/(2^p p!)$ times the sign and the moved character factors divided by $H^{2p}$ gives $\Omega^p/p!+o(1)$ for fixed $p$. The summable estimates of Section 2 give (2). On the real ball $\Omega$ is real, $|\Omega|\le C$ and $G_\beta(\Omega)\ge e^{-C}$ by self-adjointness. The other exponential is also bounded away from zero there. On the complex neighborhood every leading term is bounded and analytic by (4), and the actual bracket is analytic from (1). This proves the proposition.

