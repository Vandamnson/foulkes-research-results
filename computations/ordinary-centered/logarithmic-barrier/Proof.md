# The size of the unrestricted increment at fixed lower rows

Fix a partition $\nu$ of size $d$ and width $q$, possibly empty. Work in characteristic zero. Put $B=a+1+K$ and, for $j=a,a+1$, let
$$
 \begin{gathered}
      \lambda_j=(aj-B-d,B,\nu),\qquad
      S_j=[s_{\lambda_j}]h_a[h_j],\qquad T_j=[s_{\lambda_j}]h_j[h_a],\\
      J_K=T_{a+1}-S_a,\qquad
      I_K=\dim\left(\operatorname{Sym}^K V_{a-1}^*
                         \otimes S_\nu V_{a-1}^*\right)^{\mathfrak S_{a-1}},
 \end{gathered}
$$
where $V_m$ is the sum-zero space on $m$ labels. Assume $a\ge4$, $K\ge0$, $B\ge q$, $2B+d\le a^2$, and $\ell(\nu)\le a-2$. Diagonal equality gives $J_K=T_{a+1}-T_a$. The [marked-site theorem](../marked-restriction/Proof.md#1-the-restriction-theorem) gives
$$
                S_{a+1}-S_a\le I_K .
$$
The stronger adjacent estimate in [the first-row argument](../missing-site/Proof.md#2-the-stronger-adjacent-estimate) asks for $J_K\ge I_K$. We locate a change of sign of this comparison for every fixed $\nu$ with $q\ge2$.

**Example.** For $\nu=(2)$, $(a,b)=(6,7)$ and $\lambda_{a+1}=(25,15,2)$ the diagonal multiplicity is $10$, the source multiplicity $29$ and the target multiplicity $31$. Here $K=8$ and
$$
                S_7-S_6=19,\qquad J_8=21,\qquad I_8=24 .
$$
See the [exact counts](example.txt).

Thus the ordinary comparison can hold strictly while the stronger estimate fails. For $\nu=(2)$ the ordinary inequality at all gaps also follows from [Liu, Maps and rank defects in the Foulkes problem, Theorem D](https://hexagonmath.org/pdf/2612.05491v2#page=3).

## 1. A ratio and a smaller difference

Write $p(K)$ for the partition number and $f^\eta$ for the number of standard tableaux of a straight or skew shape $\eta$. Put
$$
  A_\nu=\begin{cases}
     f^{\nu/(2)}/(d-2)!,&q\ge2,\\
     0,&q\le1 ,
  \end{cases}\qquad C_\nu=f^\nu/d! .
$$
Use natural logarithms. As $K\to\infty$ set
$$
      h=\frac{\sqrt{6K}}{\pi},\qquad y=\exp(-a/h),\qquad
                 \rho=hy,\qquad \xi=h^3y.
$$

**Proposed theorem.** If $\rho\log h=o(\sqrt h)$, then
$$
       I_K\sim C_\nu h^{d-1}p(K)\exp(-\rho),\qquad
       J_K\sim C_\nu h^{d-1}p(K)\exp(-2\rho).                        \tag{1}
$$
If $\rho\to0$, then more precisely
$$
        \boxed{\quad
         \frac{J_K-I_K}{h^{d-3}p(K)}
                        = A_\nu-C_\nu\xi+o(1+\xi).\quad}            \tag{2}
$$
Under either asymptotic hypothesis the constraints on the shape hold automatically for large $K$.

The factors in (1) arise from the two different bounds on a partition. The marked space has a finite number of sites. In the target each site also has a degree cap. In (2) that additional cost competes with the gain from a site occupied by two transverse letters.

* Taking $a=h(\log h-\log\log h)+O(1)$ gives $J_K/I_K\to0$.
* At $a=h(3\log h+c+o(1))$ for fixed $c$, the limit in (2) is $A_\nu-C_\nu\exp(-c)$. For $q\ge2$ it is negative below $c=\log(C_\nu/A_\nu)$ and positive above. The leading term alone does not decide the sign at equality.
* In the second example $E=a-1-q$ satisfies
$$
               \frac{E}{\sqrt K\log K}\longrightarrow
                                 \frac{3\sqrt6}{2\pi}.
$$
Thus no condition $E\ge c_0\sqrt K\log K$ with $c_0<3\sqrt6/(2\pi)$ implies $J_K\ge I_K$ at all large parameters. Already $\nu=(2)$ suffices, with $A_\nu=1$, $C_\nu=1/2$.

A [separate uniform argument](Stable.md) proves the stronger inequality above the leading constant by a fixed margin when $|\nu|=o(\sqrt K\log K)$, allowing the lower partition to grow. See also [a different obstruction](Support.md) to charging the scalar costs separately on each support when $\nu$ grows.

## 2. Exact series

Use the transverse variables $Z=(Z_1,\ldots,Z_l)$ with $l\ge\max(1,\ell(\nu))$. Write $[s_\nu]$ for Schur extraction in these variables, and
$$
 \begin{aligned}
    P_m(z)&=\prod_{i=1}^m(1-z^i)^{-1},&
    P(z)&=P_\infty(z),\\
    G_{u,v}(z)&=P_u(z)\prod_{i=1}^u(1-z^{v+i}),&
    L(Z)&=\prod_i(1-Z_i).
 \end{aligned}
$$
The polynomial $G_{u,v}$ counts partitions in a $u$ by $v$ rectangle by size, by splitting on whether a part is $v$. Define mixed-site series by
$$
 \begin{aligned}
 M_r(z,Z)&=[t^r]\prod_{\alpha\ne0}\prod_{j\ge0}
                              (1-tz^j Z^\alpha)^{-1},\\
 H_{r,a}(z,Z)&=[t^r]\prod_{\alpha\ne0}\prod_{-1\le j\le a-1-|\alpha|}
                              (1-tz^j Z^\alpha)^{-1}.
 \end{aligned}
$$
Here $\alpha$ runs over nonzero nonnegative integral multiindices. A mixed site means one carrying at least one transverse letter. Throughout we may discard transverse degrees above $d$. Thus the only required $r$ satisfy $0\le r\le d$. We take $a>d+2$ below.

Suppressing arguments on scalar series, we claim
$$
 \begin{aligned}
 I_K&=[z^K]\mathcal I(z),&
 \mathcal I(z)&=(1-z)[s_\nu]L(Z)
                   \sum_{r=0}^d P_{a-1-r}\,M_r(z,Z),\\
 J_K&=[z^K]\mathcal J(z),&
 \mathcal J(z)&=(1-z)[s_\nu]L(Z)L(Z/z)
                   \sum_{r=0}^d G_{a+1-r,a-1}\,H_{r,a}(z,Z).
 \end{aligned}                                                    \tag{3}
$$
Extraction operates on the entire expression to its right. Laurent powers of $z$ are allowed.

For the first formula start with symmetric polynomials on $a-1$ sites. The monomial orbits are multisets. The $r$ mixed sites give $M_r$, and the others a scalar partition of length at most $a-1-r$. The scalar and transverse means are free polynomial factors by the splitting into a fixed line and the sum-zero space. Removing their characters gives $(1-z)L(Z)$. The Cauchy identity on the remaining transverse variables gives exactly $S_\nu V_{a-1}^*$ at the specified type.

For the second formula, specialize the first letter to one, the second to $z$, and take $Z$ as the other letters. For the adjacent target count multisets of $a+1$ monomials of degree at most $a$ after specialization. The diagonal count uses $a$ such monomials. The monomials on $a+1$ sites with at least one constant site cancel against the diagonal by deleting one such site. Weyl extraction for the tail multiplies the difference by
$$
                         (1-z)L(Z)L(Z/z)
$$
before extracting the transverse Schur coefficient and the power $z^B$. Indeed these are the positive-root factors involving at least one of the first two letters. The remaining factors give Schur extraction in $Z$. In each multiset degree the first exponent is determined by the total, and the padded first rows are legal.

Divide by $z^{a+1}$, one factor per site, to extract at $K$. On the $a+1-r$ purely scalar sites this leaves exponents from zero through $a-1$, giving $G_{a+1-r,a-1}$. A mixed site may have had scalar degree zero. Its new range is precisely the one in $H_{r,a}$. This proves (3).

## 3. Removing both bounds

Write $H_{r,\infty}$ for the series with the upper bound on $j$ removed. Let
$$
 \begin{aligned}
   U(z)&=(1-z)[s_\nu]L(Z)\sum_r M_r(z,Z),\\
   W(z)&=(1-z)[s_\nu]L(Z)L(Z/z)\sum_r H_{r,\infty}(z,Z).
 \end{aligned}
$$
These give the unrestricted versions of the two series in (3) after division by $P$. Only the terms of scalar exponent $-1$ differ between the two mixed alphabets. The terms there with one transverse letter cancel $L(Z/z)$ exactly. Thus
$$
 W-U=(1-z)[s_\nu]L(Z)
     \left(\sum_r M_r(z,Z)\right)
       \left(\prod_{|\alpha|\ge2}(1-z^{-1}Z^\alpha)^{-1}-1\right).  \tag{4}
$$
In particular $W=U$ for $q\le1$. Indeed every positive-degree term of the last factor contains a one-row factor of length at least two before symmetrization, in the sense that its representation embeds in a tensor product with such a factor. Pieri forbids a column even after multiplication by the other polynomial characters and taking differences.

Set $R=\exp(-1/h)$ and use $z=R\exp(i\theta)$ throughout the rest of the proof. Constants may depend on $\nu$ and the fixed alphabet. All the following local limits hold at $\theta=u/h^{3/2}$ for each fixed real $u$.

**Mixed factors.** In transverse degree at most $d$, each coefficient of $M_r$ or $H_{r,\infty}$ is $O(h^r)$ uniformly on the circle. Counting ordered sites bounds the absolute values by a constant times $r$ geometric sums. Likewise $H_{r,\infty}-H_{r,a}$ has coefficients $O(h^r y)$, by requiring a specified site to have exponent at least $a-d$ and summing over its possible positions.

In transverse degree $j$ the leading term of $\sum_r M_r$ comes from $j$ distinct scalar exponents at $j$ sites each with one transverse letter. It is
$$
              \frac{h_1(Z)^j}{j!(1-z)^j}+O(h^{j-1})
$$
coefficientwise and uniformly, with zero error at $j=0$. Indeed for distinct exponents we may order the sites and divide by $j!$. Coinciding exponents contribute $O(h^{j-1})$ by the geometric sums, and fewer than $j$ sites give that same bound. The degree-two term of the last parenthesis in (4) is $z^{-1}h_2(Z)$. Pieri gives $[s_\nu]h_1^d=f^\nu$ and, for $d\ge2$, $[s_\nu]h_2h_1^{d-2}=f^{\nu/(2)}$ with zero for an impossible skew shape. Since $h(1-z)\to1$ locally, we obtain
$$
         \frac{U}{h^{d-1}},\ \frac{W}{h^{d-1}}\longrightarrow C_\nu,
               \qquad \frac{W-U}{h^{d-3}}\longrightarrow A_\nu.     \tag{5}
$$
The three normalized functions in (5) are bounded by a constant times $1+h|\theta|$ on the entire circle. Use $|1-z|\le 1/h+|\theta|$ and the minimum degree two in (4).

## 4. Finite products near the positive radius

Use the notation
$$
 D_{1,r}(z)=\frac{P_{a-1-r}}P
              =\prod_{j\ge a-r}(1-z^j),\qquad
 D_{2,r}(z)=\frac{G_{a+1-r,a-1}}P
              =\prod_{j\ge a+2-r}(1-z^j)\prod_{j=a}^{2a-r}(1-z^j).
$$
Let $m=1,2$ index these products. Assume $\rho\log h=o(\sqrt h)$. Taking the logarithm from the power series at zero gives, uniformly in $\theta$ and $0\le r\le d$,
$$
       \log D_{m,r}(z)
            =-m\,\frac{z^a}{1-z}+O(y+h y^2).                      \tag{6}
$$
The shift of each starting index from $a$ costs $O(y)$, and the missing tail above $2a-r$ costs $O(h y^2)$. The quadratic and higher terms of the logarithms cost at most a constant times $\sum_{j\ge a-d}R^{2j}=O(h y^2)$.

At $z=R$ the main term in (6) is $-m\rho+O(y)$. For all $|\theta|\le\pi$,
$$
 \left|\frac{z^a}{1-z}-\frac{R^a}{1-R}\right|
       \le |\theta|\sum_{j\ge a}jR^j=O(|\theta|\rho(a+h)).
$$
Here $\rho(a+h)/h^{3/2}=o(1)$, using $a/h=\log(h/\rho)$ and boundedness of $\rho|\log\rho|$ when $0<\rho\le1$. Also $y+h y^2=o(1)$. Thus at each fixed $u=\theta h^{3/2}$ we have $\exp(m\rho)D_{m,r}\to1$. The modulus of this normalized product is bounded by $\exp(\epsilon_h(1+|u|))$ for some $\epsilon_h\to0$.

Write $F_1=\mathcal I/P$, $F_2=\mathcal J/P$. By (3), the mixed-factor bounds and (5), it follows that
$$
       h^{1-d}\exp(m\rho) F_m\longrightarrow C_\nu
                         \quad\text{at each fixed }u.               \tag{7}
$$
The normalized functions here are bounded by a constant times $(1+h|\theta|)\exp(\epsilon_h(1+|u|))$. We will also use the cruder uniform bound $O((1+h|\theta|)\exp(O(\rho+1)))$ from (6).

When $\rho\to0$, put $Z_0=z^a/(1-z)$, so $|Z_0|=O(\rho)$. Equations (3) and (6) give uniformly
$$
       F_2-F_1=W-U-Z_0(2W-U)
                 +O\left(h^{d-1}(1+h|\theta|)(y+\rho^2)\right).   \tag{8}
$$
This includes the error in the mixed exponents. We have $Z_0=\rho+o(\rho+h^{-2})$ locally. In fact if $\rho\ge h^{-3}$, then $a/h\le4\log h$ so $a\theta=o(1)$, giving $Z_0/\rho\to1$ along these indices. Otherwise $Z_0=O(h^{-3})$ suffices. Since $h^2(y+\rho^2)=o(1+\xi)$, (5) and (8) yield
$$
       \frac{h^{3-d}(F_2-F_1)-A_\nu+C_\nu\xi}{1+\xi}
                              \longrightarrow 0                    \tag{9}
$$
locally. The left side is $O(1+h|\theta|)$ uniformly by (5), (8) and $h^2\rho=\xi$.

## 5. Passing to the coefficient

For completeness we give the short circle estimate used for (7) and (9). Define
$$
       \Phi(\theta)=\frac{P(R\exp(i\theta))}{P(R)}
                                    \exp(-iK\theta).
$$
The log series for the product gives
$$
  \log\Phi(\theta)=i(\mu-K)\theta-\tfrac12\sigma^2\theta^2
                                    +O(h^4|\theta|^3),
$$
where
$$
 \mu=\sum_{j\ge1}\frac{j}{\exp(j/h)-1}=K+O(h),\qquad
 \sigma^2=\sum_{j\ge1}\frac{j^2R^j}{(1-R^j)^2}\sim \frac{\pi^2}3 h^3.
$$
For the mean use upper and lower Riemann sums for the decreasing function $v/(\exp v-1)$, of integral $\pi^2/6$ by the geometric series and the Basel sum. For the variance use the integral of $v^2\exp(-v)/(1-\exp(-v))^2$, twice the previous integral by parts. The latter integrand is bounded at zero with exponentially decreasing tail. For the cubic error use
$$
      \sum_{m,j\ge1}m^2j^3 R^{mj}
                     \le C h^4\sum_{m\ge1}m^{-2}
$$
from $\sum_{j\ge1}j^3\exp(-tj)=O(t^{-4})$ for $t>0$, by differentiating the geometric series. Thus at fixed $u$ the function $\Phi$ tends to $\exp(-\pi^2u^2/6)$.

For a uniform bound retain just the first power in the real part of each log series. For $|\theta|\le\pi$,
$$
 \begin{aligned}
   -\log|\Phi(\theta)|
     &\ge\sum_{j\ge1}R^j(1-\cos(j\theta))\\
     &=\frac{R(1+R)(1-\cos\theta)}
        {(1-R)((1-R)^2+2R(1-\cos\theta))}
       \ \ge\ c_1\min(h,u^2)
 \end{aligned}
$$
for an absolute $c_1>0$.

Let $H$ be a normalized function on the left of (7) or (9). By coefficient integration,
$$
   \frac{[z^K]P(z)H(z)}{p(K)}=
        \frac{\int_{-\pi}^{\pi}\Phi(\theta)H(R\exp(i\theta))\,d\theta}
             {\int_{-\pi}^{\pi}\Phi(\theta)\,d\theta}.
$$
Scale both integrals by $h^{3/2}$. On $|u|\le\sqrt h$ the scaled integrands are dominated by a constant times
$(1+|u|)\exp(-c_1u^2+|u|)$ by the local bounds with $\epsilon_h\to0$. On the remaining arc the cruder bounds are polynomial in $h$ times $\exp(O(1+\rho))$, which is absorbed by $\exp(-c_1 h)$. The denominator tends after scaling to a positive Gaussian integral. Dominated convergence now gives the limit from (7) or (9), respectively. This proves (1) and (2). $\square$

## 6. Locating the change to within bounded error

Assume $q\ge2$. Let $v=a/h$, $c_*=\log(C_\nu/A_\nu)$, $v_*=3\log h+c_*$ and $b_0=\pi^2/3$. On any fixed window $|v-v_*|\le M$, $M>0$, we have
$$
 \frac{J_K-I_K}{h^{d-3}p(K)}
   =A_\nu-C_\nu\xi\left(1-
          \frac{v^2+2(d-2)v}{2b_0 h}\right)+O_{\nu,M}(h^{-1}).
                                                                    \tag{10}
$$
In this window, as the integer $a$ increases at fixed $K$, the difference is strictly increasing for all sufficiently large $K$. The first integer with $J_K\ge I_K$ in the window is therefore
$$
             h v_*-\frac{v_*^2+2(d-2)v_*}{2b_0}+O_{\nu,M}(1).
                                                                    \tag{11}
$$
In particular the nearest integer to $h v_*$ gives a positive difference eventually. We make no assertion of monotonicity outside the stated window. The [constant-term calculation](Constant.md) refines (11) to a ceiling with an error tending to zero inside it.

### The expansion

In the integrals of Section 5 we may restrict to $|u|\le\log h$ with an error smaller than any power of $h^{-1}$ after the normalizations. This follows from the same Gaussian bound since $\xi$ is bounded. Put $R_0=h(1-z)$. On this arc $R_0=1-iu/\sqrt h+O((1+u^2)/h)$ and $|R_0|$ is bounded away from zero. The leading terms of Section 3 give
$$
 \begin{aligned}
 U,\ W&= C_\nu(1-z)^{1-d}+O(h^{d-2}),\\
 W-U&=A_\nu z^{-1}(1-z)^{3-d}+O(h^{d-4}).
 \end{aligned}
$$
Substitute in (8), using $y=O(h^{-3})$. This gives
$$
 h^{3-d}(F_2-F_1)
   = A_\nu R_0^{3-d}
       - C_\nu\xi\exp(iuv/\sqrt h) R_0^{-d}+O(h^{-1}).             \tag{12}
$$

We give the extra term of the circle estimate. On this same arc
$$
 \Phi=\exp(-b_0u^2/2)\left(
     1-\frac{i}{\sqrt h}\left(\frac u2+\frac{\pi^2u^3}{6}\right)
        +O((1+|u|^8)/h)\right).
$$
Indeed the mean in Section 5 is $K-h/2+O(1)$ by the trapezoidal rule for $t/(\exp t-1)$ with its value one at zero. The second derivative is absolutely integrable, so the mesh $1/h$ gives an integral error $O(h^{-2})$ by summing the local linear-interpolation errors. The variance is $b_0h^3+O(h^2)$. The third cumulant is
$$
    \sum_{m,j\ge1}m^2j^3 R^{mj}=\pi^2 h^4+O(h^3)
$$
by a Riemann sum for $t^3\sum_{m\ge1}m^2\exp(-mt)$, of integral $6\sum m^{-2}=\pi^2$. Both latter Riemann sums have integral error $O(h^{-1})$ since the integrands have integrable first derivatives, as seen from the geometric series. The fourth-order remainder in the log expansion is $O(h^5|\theta|^4)$ by the same summation as in Section 5. Exponentiating gives the stated expansion.

Only the terms growing with $v$ are needed at order $1/h$. In (12) use
$$
 \exp(iuv/\sqrt h)R_0^{-d}
    =1+\frac{i(v+d)u}{\sqrt h}
           -\frac{(v^2/2+dv)u^2}{h}
           +O((1+|u|^4)/h).
$$
Here $v=O(\log h)$ so $v^3/\sqrt h$ stays bounded. Odd terms integrate to zero. The centered Gaussian of precision $b_0$ has second and fourth moments $1/b_0$ and $3/b_0^2$. The cross term with the odd part of $\Phi$ therefore contributes
$$
      \frac{v}{h}\left(\frac{1}{2b_0}
                     +\frac{3\pi^2}{6b_0^2}\right)
          =\frac{2v}{b_0 h}
$$
up to $O(h^{-1})$. The first term in (12) has no $v$ and its normalized integral differs from $A_\nu$ by $O(h^{-1})$. These estimates, with the same denominator as in Section 5, prove (10).

### A single step in the parameter

For monotonicity we compare the products directly, since the error in (10) could conceal a single step. Let $\Delta$ denote passage from $a$ to $a+1$ minus the original value with $K,z,r$ fixed. The product ratios are
$$
 \frac{D_{1,r}(a+1)}{D_{1,r}(a)}
         =\frac1{1-z^{a-r}},\qquad
 \frac{D_{2,r}(a+1)}{D_{2,r}(a)}
         =\frac{(1-z^{2a+1-r})(1-z^{2a+2-r})}
                      {(1-z^{a+2-r})(1-z^a)} .
$$
On $|u|\le\log h$ these imply $\Delta D_{m,r}=(m+o(1))y$ uniformly, since $a|\theta|=o(1)$ and $D_{m,r}=1+o(1)$. For $r\ge1$ each transverse coefficient in $\Delta H_{r,a}$ is $O(y h^{r-1})$. One of the sites must be at its single newly permitted exponent, leaving only $r-1$ geometric sums. Thus from (3) and the mixed estimates,
$$
                h^{3-d}\Delta(F_2-F_1)
                         =(C_\nu+o(1))\xi/h
$$
uniformly on this arc. The other arcs remain negligible after multiplication by $h$. Integration as in Section 5 gives a strictly positive step for large $K$, since $\xi$ stays bounded away from zero.

At the two window endpoints (2) gives opposite signs. To obtain (11), put $v=v_*+s/h$ for $s=O((\log h)^2)$. The right side of (10) becomes
$$
          \frac{A_\nu}{h}
               \left(s+\frac{v_*^2+2(d-2)v_*}{2b_0}+O(1)\right).
$$
This brackets the unique change from negative to nonnegative within a bounded number of integers of (11). $\square$

## 7. Two boxes for the exact checks

At $\nu=(2)$ the two series of Section 2 can be written
$$
 \begin{aligned}
  \mathcal I(z)&=P_{a-3}/(1-z^2),\\
  \mathcal J(z)&=\frac{1-z^{a+1}}{z^2}
          \left(\frac{1-z^a}{1-z^2}G_{a-1,a-1}-G_{a,a-1}\right)
                             +(z^{-1}-1)G_{a+1,a-1}.
 \end{aligned}                                                    \tag{13}
$$
For the first identity, $\operatorname{Sym}^2 V_{a-1}$ is the permutation module on unordered pairs. Indeed the symmetric square of the permutation module is the sum of the diagonal and unordered-pair modules, and splitting off its fixed line gives the same diagonal summand. The stabilizer of a pair has pure scalar series $P_{a-3}P_2$ before centering. Multiplying by $1-z$ gives the first formula.

For the second, take one transverse variable and write $[m]_z=(1-z^m)/(1-z)$. At transverse degrees zero, one and two the raw positive series after shifting are
$$
   G_{a+1,a-1},\qquad
   z^{-1}[a]_z G_{a,a-1},\qquad
   z^{-1}[a-1]_z G_{a,a-1}+z^{-2}G_{2,a-1}G_{a-1,a-1}.
$$
The last expression allows the two transverse letters on one site or on two sites. The Weyl factors in (3) give multipliers $z^{-1}-1$, $z-z^{-1}$ and $1-z$ respectively. Simplifying proves (13).

The [crossing check](crossing.py) uses (13), changing $a$ at fixed $K$. The endpoints are the nearest integers to $h(v_*\pm 1)$. In each of the following finite windows the difference increased at every integer step. The two approximations from (11) are followed by the [constant correction](Constant.md) and by the zero of the line through the two bracketing integer values of $J_K-I_K$.

| $K$ | Window | First $a$ with $J_K\ge I_K$ | Leading | From (11) | With constant | Interpolation |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 256 | 73–98 | 81 | 85.805 | 78.615 | 80.527 | 80.794 |
| 512 | 122–157 | 133 | 139.690 | 130.162 | 132.074 | 132.248 |
| 1024 | 199–248 | 214 | 223.493 | 211.298 | 213.210 | 213.321 |
| 2048 | 317–388 | 340 | 352.753 | 337.563 | 339.475 | 339.543 |
| 4096 | 501–601 | 535 | 550.750 | 532.237 | 534.149 | 534.188 |

The comparisons determining the third column use exact integers. No explicit bound on the error in the approximations is asserted. For example, in the [checks with several lower partitions](tails.txt) at $K=4096$ and $\nu=(2,2)$, the center including the constant is about $477.9640$, while $J_K-I_K$ is negative at $478$ and positive at $479$.
