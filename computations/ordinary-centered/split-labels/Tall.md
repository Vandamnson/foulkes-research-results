# A transition for two full columns

Use [the main notation](Proof.md), and take
$$
       n=a+1,\quad B=n+K,\quad \nu=(2^{a-2}),\quad
       N=a-1,\quad E=a-3,\quad \rho=h\exp(-E/h).
$$
In this note $\rho$ is a positive real parameter. Put $J=T_{a+1}-S_a$, $I=I_N(K,\nu)$ and $h=\sqrt{6K}/\pi$, $L=\log h$ as before.

**Proposed result.** As $K\to\infty$ with $E=O(hL)$ and $\rho L=o(\sqrt h)$,
$$
                         \frac{J}{I}\ \sim\
                      \frac{h^3}{2\rho}\exp(-\rho).                 \tag{1}
$$
Both shapes are legal eventually since $a/h\to\infty$. In particular, for fixed real $s$,
$$
       \rho=3L-\log L-\log 6+s+o(1)
           \quad\Longrightarrow\quad
                         J/I\longrightarrow e^{-s}.               \tag{2}
$$
These parameters can be attained by rounding $h\log(h/\rho)$ to the nearest integer for $E$, at a cost $O(L/h)=o(1)$ in $\rho$. The limit also gives $J/I\to0$ for $E=\lfloor HhL\rfloor$ with any fixed $1/2<H<1$.

This gives the sharp leading constant one in the **stronger** comparison under the growing-area hypothesis $p/h\to\infty$ of the main note. Here $p=2a-4$. The ordinary comparison on these examples holds by [the two-column theorem](../four-slot-transfer/Four.md#1-statements), also stated as [Theorem C of Liu](https://hexagonmath.org/pdf/2612.05491v2#page=2). The calculation below gives the actual source increment too.

For example, at $K=400$ [exact integer calculations](tall_check.py) give the following two comparisons.

| $a$ | $S_{a+1}-S_a$ | $J$ | $I$ |
| ---: | ---: | ---: | ---: |
| 33 | 63997484815249 | 18610309367910401 | 23925214554983447 |
| 34 | 159096419153023 | 54131773958821424 | 29492625846046682 |

The ordinary comparison is strict in both rows. Only the second row has $J\ge I$.

## 1. Exact characters

Write
$$
 P_m(x)=\prod_{j=1}^m(1-x^j)^{-1},\qquad
 G_{m,r}(x)=P_m(x)\prod_{j=1}^m(1-x^{r+j}),\qquad
 Z_r(x)=1+x+\cdots+x^r.
$$
The centered permutation representation $V_N$ has dimension $a-2$, so $S_\nu V_N^*=\det(V_N^*)^2$ is trivial. The symmetric polynomials on the sum-zero hyperplane give
$$
                   I=[x^K](1-x)P_N .
$$
At rank $a$, remove two full columns by the determinant-square twist on the slot side. This reduces the two source multiplicities at $a+1$ and $a$ to binary multiplicities with second part $B-2$, with inner powers $a-1$ and $a-2$ respectively. Indeed the twist subtracts two at each slot and has trivial permutation character. For this argument assume $a\ge4$ and $a^2\ge2B+p$. By binary weight subtraction and the Gaussian recursion,
$$
 \begin{aligned}
 S_{a+1}-S_a
    &=[x^{B-2}](1-x)(G_{a,a-1}-G_{a,a-2})\\
    &=[x^K](1-x)G_{a-1,a-1}.                                     \tag{3}
 \end{aligned}
$$

To find $T_{a+1}-S_{a+1}$ use [the adjacent character identity](../super-characters/Adjacent.md#2-positive-character). As there let $U_r$ be the binary special linear representation of highest weight $r$, and use a transverse plane $D$ with determinant $l$. The transverse type after involution is $l^{a-2}$. Removing the initial factor $l$, extract $l^{a-3}$ at degree $a-2$ from
$$
  (1-lu^2)
  \operatorname{ch}_u\left(
       \operatorname{Sym}(U_{a+1}\oplus U_{a+1}\otimes l)
                       \otimes\bigwedge(U_{a-2}\otimes D)\right).
$$
If $k$ generators come from the first summand and $m$ from the exterior algebra, the transverse degree requires $2k+m=2$ for the positive term. For $(k,m)=(1,0)$ we get $U_{a+1}\otimes\operatorname{Sym}^{a-3}U_{a+1}$. For $(0,2)$, the determinant part of the exterior square is $\operatorname{Sym}^2 U_{a-2}$. The subtraction uses only the second symmetric summand. Hence the binary character for the difference is
$$
 U_{a+1}\otimes\operatorname{Sym}^{a-3}U_{a+1}
       +(\operatorname{Sym}^2 U_{a-2}-1)
                          \otimes\operatorname{Sym}^{a-4} U_{a+1}.
$$
Normalize a weight string by counting steps of two below its nominal top. The two displayed terms have nominal tops $a^2-a-2$ and $a^2-a-8$, respectively, while the first part $A$ satisfies $A+B=a^2-a+4$ for the adjacent label. Thus the weight of interest is $B-3$ and $B-6$ steps below the two tops. The trivial representation subtracted in the second term lies $a-2$ steps below the top of the symmetric square. We obtain
$$
 \begin{aligned}
 J={}&[x^K](1-x)G_{a-1,a-1}\\
     &+[x^{K+a-2}](1-x)Z_{a+1}G_{a+1,a-3}\\
     &+[x^{K+a-5}](1-x)(G_{2,a-2}-x^{a-2})G_{a+1,a-4}.
 \end{aligned}                                                     \tag{4}
$$
In particular the last two lines together count precisely the ordinary difference.

## 2. A coefficient comparison

Put $z=\exp(-1/h)$. For each line of (4) denote the exponent by $K+w$, the large Gaussian factor by $G_{m,r}$ and the remaining factor after $1-x$ by $F$. We claim
$$
 \frac{[x^{K+w}](1-x)F G_{m,r}}{[x^K](1-x)P_N}
         \sim z^{-w}F(z)e^{-\rho}.                                \tag{5}
$$
Here $m,r=a+O(1)$ and $w=O(hL)$. In all three cases $F$ is a nonzero polynomial with nonnegative coefficients of degree $O(hL)$, since the rectangle in $G_{2,a-2}$ contains a partition of weight $a-2$.

First consider $H=(1-x)P_m$. Under the Gibbs distribution on parts $2,\dots,m$ at radius $z$, the expected weight differs from $K$ by
$$
 O(h)+O\big(h^2(1+m/h)e^{-m/h}\big)=o(h^{3/2}).
$$
Indeed the unrestricted mean is $\sigma^2h^2+O(h)$ by integral comparison. The variance divided by $h^3$ tends to $\int_0^\infty t^2 e^{-t}(1-e^{-t})^{-2}dt=2\sigma^2$, by Riemann summation and $m/h\to\infty$. The third angular derivative of the logarithm is $O(h^4)$ uniformly on the circle by the bound $\sum_{j\ge1}j^3 z^j(1+z^j)/(1-z^j)^3=O(h^4)$.

On the central scale $\theta=u h^{-3/2}$ the normalized coefficient integrand $e^{-i(K+w)\theta}H(ze^{i\theta})/H(z)$ therefore tends pointwise to $\exp(-\sigma^2 u^2)$. Its modulus is bounded by
$$
               \exp\left(-c\sum_{h\le j\le2h}
                                         (1-\cos(j\theta))\right).
$$
This follows factor by factor since the radii $z^j$ in this block lie in a compact subinterval of $(0,1)$. For $|\theta|\le1/h$ the sum is $\gg h^3\theta^2$. For $1/h\le|\theta|\le10/h$, division by $h$ gives a Riemann sum approximating a strictly positive integral uniformly. For $10/h\le|\theta|\le\pi$ the sum is $\gg h$ by the geometric series bound $|\sum e^{ij\theta}|\le\pi/|\theta|$.

The factor $F(ze^{i\theta})/F(z)$ is bounded in modulus by one and tends to one at each fixed $u$ by its degree bound. The extra numerator $Q(x)=\prod_{j=1}^m(1-x^{r+j})$ satisfies
$$
 Q(z)=\exp(-\rho+o(1)),\qquad
 \log |Q(ze^{i\theta})/Q(z)|
           \le O\left(\rho\min(1,h^2L^2\theta^2)\right).
$$
Indeed $\sum_{j=1}^m z^{r+j}=\rho+O((\rho+\rho^2)/h)$, the sum of squares is $O(\rho^2/h)$, and the modulus bound follows by expanding the squared modulus of each factor. At fixed $u$ the complex logarithm of the ratio tends to zero by the derivative bound $O(\rho hL)$ times $|\theta|$. Since $\rho L^2/h=o(1)$ and $\rho=o(h)$, the Gaussian bound and the exponential decay on the other arcs persist with smaller constants.

Consequently the normalized coefficient integrals have the same positive asymptotic constant times $h^{-3/2}$ both with these extra factors and without them. The denominator uses $m=N,w=0$ and $P_m(z)/P_N(z)\to1$. This proves (5).

## 3. The transition

We have $Z_{a+1}(z)\sim h$, $G_{2,a-2}(z)-z^{a-2}\sim h^2/2$, and $z^{-a}\sim h/\rho$. Thus the three contributions to $J/I$ are asymptotic respectively to
$$
         e^{-\rho},\qquad \frac{h^2}{\rho}e^{-\rho},\qquad
                         \frac{h^3}{2\rho}e^{-\rho}.
$$
The third dominates. This proves (1) and (2). At the transition in (2) the actual source increment divided by $I$ tends to zero by (3) and (5). $\square$
