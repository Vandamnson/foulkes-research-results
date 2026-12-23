# The exterior boundary for three leading rows in ordinary Foulkes multiplicities

Research draft of 23 December 2026. All arguments here and the earlier project estimates used below await independent mathematical review. Work in characteristic zero with natural logarithms.

## 1. Comparison and plan

Let $3\le a<b$, $\lambda=(A,B,q,\ldots)\vdash ab$ and $\ell(\lambda)\le a$. Write
$$
          S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Lengths above $a$ have zero source by Pieri. Pad with zeros to row $b$. For a positive integer $r$ let
$$
            g=b-a,\qquad m=\sum_{j=4}^a|\lambda_j-r|,\qquad
            D=\sum_{j=4}^b|\lambda_j-r|=m+rg.
$$

**Theorem 1.** There are absolute constants $\epsilon>0$ and $a_0$ such that for every $b>a\ge a_0$, the ordinary comparison $T\ge S$ holds if some positive integer $r$ satisfies
$$
       \boxed{\qquad
               D\le\frac{\epsilon a}{(\log a)^5}.
                         \qquad}                                             \tag{1}
$$
The same constants can be chosen to allow the larger bound
$$
            D\le\frac{\epsilon a}
                    {\log a\ \min\{(1+q/a)^2,(\log a)^4\}}.                   \tag{2}
$$
In (1) the first three rows are unrestricted. This permits both a growing gap and growing numbers of longer and shorter rows below the third. There is no numerical onset or value of $\epsilon$.

The [even-row result](../ternary-deviations/Deviation.md#1-a-ratio-with-growing-partitions-on-both-sides-of-a-rectangle) already gives more for even $r$. The [odd-block argument](../ternary-exterior/Exterior.md#1-a-necessary-product-for-a-failure), called O, reached all limiting products except $Bq/a^3\to2/9$ for odd $r$ and $D=o(a)$. Some diagrams at this boundary have both multiplicities one. Our task is to compare the others. We do not cover all $D=o(a)$ or the unrestricted conjecture.

**Plan.** We argue by contradiction. The exterior product counts distinct lattice points. At the critical product the relevant points approach a filled triangle, and the real parameter for the number of sites can diverge. We first strengthen the discrete estimate by accounting for the cost of the exceptional letters. For a hypothetical failure the estimate keeps the real minimum in a range where many points still fluctuate near the sloping side. We integrate in coordinates adapted to that side. When the number parameter is large, a single row of lattice points gives the exceptional Schur factors. At base one we extract a positive difference before taking an asymptotic estimate.

### Reduction

Suppose (2) fails for every choice of constants. Taking successively smaller constants and larger lower cutoffs gives a sequence of failures with $a\to\infty$ and
$$
           D=o\left(\frac{a}{\log a\ \min\{(1+q/a)^2,(\log a)^4\}}\right).
$$
Since $D=o(a/\log a)$ we may pass to odd $r$ by the even-row result. From [O, Section 5](../ternary-exterior/Exterior.md#5-proof-of-theorem-1-and-the-shape-at-equality) we can use
$$
    Bq/a^3\to 2/9,\qquad q/a\to\infty,\qquad q/a=O((\log a)^2),\qquad
                      a^2-(ab-A)\ge B.
$$
In particular $r,g\le D=o(a)$ and $q>r$. Put
$$
 M=B-r,\qquad Q=q-r,\qquad X=M/a,\qquad Y=Q/a,\qquad L=\log a .
$$
We obtain
$$
        XY\sim 2a/9,\quad 1\ll Y=O(L^2),\quad Y\to\infty,\quad
        X\asymp a/Y,\qquad D=o\big(a/(Y^2L)\big).                             \tag{3}
$$
Here $f\lesssim h$ denotes an upper bound by a fixed multiple of $h$ and $f\asymp h$ denotes the two bounds. We use $c,C$ for positive constants which may change.

## 2. Exact coefficients

From here through Section 10 take $r$ odd. For the exact identities assume $q\ge r$ and $a\ge r$. Use [O, formulas (3) and (4)](../ternary-exterior/Exterior.md#2-the-discrete-minimum), which follow from the [mixed character identity](../mixed-center/Mixed.md). Let $\gamma$ consist of the positive differences $\lambda_j-r$ among rows $4,\ldots,a$ and let $\beta$ consist of the positive differences $r-\lambda_j$ in reverse order. Put $\beta^+=(r^g,\beta)$ and $l=rg$. Take
$$
   (n,d,\eta)=(a,b-r,\beta)\ \text{or}\ (b,a-r,\beta^+),
       \qquad k=|\gamma|+|\eta|,\qquad N_n=n-k.
$$
Thus $k=m,D$ respectively, and $N_a=a-m$, $N_b=N_a-(r-1)g$. For alphabets $P,R$ and letters $x,u,z$ put
$$
 \begin{aligned}
  H_j&=\sum_{v,i\ge0,\ v+i\le j}x^v u^i,\qquad
  \Delta=(1-x)(1-u)(1-u/x),\\
  C_*&=\prod_{p\in P,\ t\in\{1,x,u\}}(1-p/t)
             \prod_{y\in R,\ t\in\{1,x,u\}}(1-ty)
             \prod_{p\in P,\ y\in R}(1-py),\\
  V_d&=\prod_{v,i\ge0,\ v+i\le d}(1+zx^v u^i),\\
  J_{d,\eta}&=[s_\gamma(P)s_\eta(R)]\
         C_*\prod_{p,h\ge0,\ p+h>0}
         \left(\sum_{j\ge0}z^j e_j[H_{d+h-p}h_p(P)h_h(R)]\right).
 \end{aligned}                                                              \tag{4}
$$
Use $H_j=0$ for negative $j$. Inside a plethysm each monomial of $H_j$ is a separate letter. The coefficient in either orientation is
$$
                  [z^n x^M u^Q]\ \Delta V_d J_{d,\eta}.                       \tag{5}
$$
We write $J_T,V_T$ and $J_S,V_S$ for the two choices. A site is one choice of a monomial in the alphabet of an exterior power. A site contributing exceptional degrees $p,h$ uses $p+h$ exceptional letters. Its exponents $(v,i)$ in $x,u$ satisfy $v+i+p-h\le d$. A site in $V_d$ is called unmarked.

For a partition $\pi$ define
$$
       e(\pi)=\sum_i\binom{\pi_i}{2},\qquad
       P_\pi(x)=s_{\pi'}(1,x,x^2,\ldots)=
                   x^{e(\pi)}\prod_{\square\in\pi}(1-x^{h(\square)})^{-1},     \tag{6}
$$
where $h(\square)$ is the hook length. This specialization follows by evaluating the Weyl alternant on a geometric progression and taking the limit in the number of variables. The power $e(\pi)$ is also the least cost in a semistandard tableau of shape $\pi'$ on the nonnegative integers, since column $i$ needs $\pi_i$ distinct entries.

## 3. The cost of the exceptional letters

For a slope $\xi\ge1$ let $c_j=c_j(\xi)$ be the $j$th least value of $v+\xi i$ over distinct pairs of nonnegative integers, counting ties. Put $F_j=\sum_{h=1}^j c_h$, $F_0=0$. In a pair of exceptional partitions define the cost
$$
  E_\eta(\xi)=\sum_j F_{\gamma_j}(\xi)+\sum_j F_{\eta_j}(\xi),
  \qquad E_\eta=e(\gamma)+e(\eta).
$$
For $\xi\ge\max(\gamma_1,\eta_1)$ these costs agree. An empty partition has largest part zero.

**Finite test.** Take odd $r\le\min(a,q)$, $N=a-m\ge1$, $s_*=\max(\gamma_1,\beta_1)$ and $C=c_{s_*}(\xi)$ with $c_0=0$. Assume
$$
                       c_N\ge\max(2C+1,C+\xi).
$$
If $S>0$ then $M+\xi Q\ge F_N+E_\beta(\xi)$. If $a^2-(ab-A)\ge B$ then
$$
 \boxed{\,M+\xi Q<F_{N-1}+a-r+1+E_\beta(\xi)
                        \quad\Longrightarrow\quad T\ge S.\,}                 \tag{7}
$$
The extra cost $E_\beta(\xi)$ can be positive. The condition on $c_N$ is stronger than the one in O, Theorem 3, so both tests can be useful.

**Proof.** At outer degree $a$ compare inner degrees $a$ and $b$ with fixed tail $(B,q,\lambda_4,\ldots)$, assuming the diagonal partition is legal when making this comparison. If the coefficients agree, multiplication by the $g$th power of a pure highest vector of degree $a$ in $\operatorname{Sym}(\operatorname{Sym}^a)$ gives $T\ge S$ as in [O, Theorem 3](../ternary-exterior/Exterior.md#3-a-finite-comparison-just-above-the-discrete-minimum). A change of coefficient requires a term of (5) for the source using at least one site with
$$
                            v+i+p-h\ge a-r+1 .                              \tag{8}
$$
In forming the difference, split each alphabet into its old part and the additional monomials, using the exterior power of a direct sum. This keeps the symmetric function structure on $P,R$.

Let $m-\delta$ be the number of sites using exceptional letters, and let $j$ be the number of exceptional letters from $C_*$. Then $0\le j\le\delta$ and the total excess of exceptional degrees over one at the marked sites is $\delta-j$. Of the $m$ exceptional letters, at most $2\delta-j$ lie outside sites using exactly one such letter. Indeed $h'\le2(h'-1)$ for $h'\ge2$. The cross factors have $x,u$ cost at least $-\xi j$ and $\Delta$ has nonnegative cost.

Set aside one site of (8). Write $\sigma=1$ if it is marked, $\sigma=0$ otherwise. Its cost is at least $a-r+1-p$ where $p\le\delta-j+\sigma$. Exactly $N-1+\delta+\sigma$ unmarked sites remain. The other sites using one exceptional letter each give cost at least
$$
                         E_\beta(\xi)-(2\delta-j+\sigma)C .
$$
To see this, if the site set aside belongs to a single-letter group, separate one letter from its exterior power using the inclusion into the first tensor factor times the smaller exterior power. Use the new alphabet for this letter. In each color the remaining single-letter sites contribute exterior powers of an alphabet of pairs tensored with that color. If there are two disjoint alphabets of pairs for the same color, the product of their exterior powers is a summand of the exterior power for their union. Exterior Cauchy gives $s_\theta$ on the color and $s_{\theta'}$ on the pairs. All other factors, including the signed cross factors, are sums of polynomial characters in the colors with possibly signed coefficients. By the Littlewood–Richardson rule the two single-letter partitions must be contained in $\gamma,\beta$ and lose at most $2\delta-j+\sigma$ boxes altogether. Column strictness in a tableau of shape $\theta'$ requires $\theta_i$ distinct pairs in column $i$, costing at least $F_{\theta_i}$. Deleting one box decreases the required cost by at most $C$.

Subtract $F_{N-1}+a-r+1+E_\beta(\xi)$ from the resulting lower bound for $M+\xi Q$. The remainder is at least
$$
         (\delta-j)(c_N-2C-1)+j(c_N-C-\xi)+\sigma(c_N-C-1)\ge0.
$$
This proves (7). For support, use the same counting argument in (5) without any change of cap or site set aside. There are $N+\delta$ unmarked sites. After subtracting $F_N+E_\beta(\xi)$ the remainder is at least $(\delta-j)(c_N-2C)+j(c_N-C-\xi)\ge0$. This proves the first assertion without requiring a legal diagonal. $\square$

**Example.** At $(a,b)=(8,9)$ take $\lambda=(49,13,3,3,1,1,1,1)$, $r=1$. Then $N=6$, $\gamma=(2)$ and $\beta$ is empty. At $\xi=3/2$ the first six costs are $0,1,3/2,2,5/2,3$. Thus $M+\xi Q=15$, exactly the old cutoff, and the new cutoff is $16$. No other admissible slope in O, Theorem 3 works. The five pairs $(0,0),(1,0),(0,1),(2,0),(1,1)$ give $F_5(\xi)\le4+2\xi$, as needed. The [ordinary trace check](finite.txt) gives $S=9$, $T=20$.

**Lemma 2.** On the sequence of failures, uniformly for $X/(4Y)\le \xi\le4X/Y$ and both orientations,
$$
 M+\xi Q\ \ge\ F_{N_n}(\xi)+E_\eta+c a+
               c (N_a-N_n)X .                                                \tag{9}
$$

**Proof.** In this range $\xi\to\infty$, $\xi=o(X)$, $D=o(\xi)$, and $c_j\asymp X$ for $a/2\le j\le a$. The last bounds follow by counting lattice points. A rectangle of side counts $\lceil\sqrt{j\xi}\rceil,\lceil\sqrt{j/\xi}\rceil$ gives the upper bound, and $(1+h)(1+h/\xi)$ bounds the number up to cost $h$ from above. Thus $C\le D$, the finite test applies and $E_\beta(\xi)=E_\beta$. By (7) we have (9) for $n=a$ since $c_{N_a}=o(a)$. For $n=b$ we save at least $c(N_a-N_b)X$ in the discrete minimum. The increase in $E$ is $g\binom r2=(N_a-N_b)r/2$, and $r=o(X)$. This proves the lemma. $\square$

## 4. Parameters and the exceptional factors

Use the positive radii
$$
    1\le w\le a^{4/5},\qquad 1/5\le s,t\le1/2,\qquad
    z=e^w,\quad x=e^{-\alpha},\quad u=e^{-\beta_0},\qquad
    \alpha=sw/X,\quad \beta_0=tw/Y .
$$
Write
$$
   \xi=\beta_0/\alpha,\qquad U=1/\alpha,\qquad K=UY,\qquad
   H=\frac{1}{(1-x)(1-u)}\asymp U(1+Y/w).
$$
In particular $K\asymp a/w\gtrsim a^{1/5}$, $U\to\infty$, $a\alpha\asymp Yw$ and $\xi$ is in the range of Lemma 2. Fix the dividing value
$$
                             w_0=10^6 YL .
$$
For the coefficient integral we use the following local changes in the three log radii, with real phases obtained by taking the $p_j$ purely imaginary.
$$
       \log z\mapsto w+p_1-wp_3,\quad
       \log u\mapsto-\beta_0+p_2/Y+\beta_0p_3,\quad
       \log x\mapsto-\alpha+\alpha p_3 .                                     \tag{10}
$$
Variation in $w$ with $s,t$ fixed corresponds to $p_3=-\delta w/w$.

### 4.1. Moderate values of the count parameter

Suppose $w\le w_0$. Then $D=o(U)$ by (3), so $D=o(H)$ and $D=o(K)$. Put $f_\pi=\dim[\pi]/|\pi|!$, with $f_\varnothing=1$. Uniformly in this range,
$$
 J_{d,\eta}=f_\gamma f_\eta z^k H_{d-1}^{|\gamma|}H_{d+1}^{|\eta|}
           \exp E,\qquad |E|\lesssim D(D+1)/H.                               \tag{11}
$$
The exponent is real at the real point and analytic with this bound in a fixed polydisk in (10), where the $H$ in the error estimate is the unperturbed positive value. In particular $J_{d,\eta}>0$. The derivatives of orders one through three of $\log(J_{d,\eta}/z^k)$ in these coordinates are $O(D)$ on a smaller polydisk. On the full phase torus
$$
        |J_{d,\eta}(z',x',u')|\le J_{d,\eta}(z,x,u)\exp(O(D(D+1)/H)).          \tag{12}
$$
At real radii the two orientations satisfy
$$
    \frac{J_T}{J_S}
       =\frac{f_{\beta^+}}{f_\beta}
                 (zH_{a-r+1})^l e^{o(l)}
       \ \ge\ (c z H/D)^l e^{o(l)} .                                        \tag{13}
$$

We give the uniformity details for the [labelled expansion, Lemma 3](../ternary-deviations/Deviation.md#3-a-logarithm-for-the-exceptional-rows). In (10) on a sufficiently small fixed polydisk the moduli of the three variables obey
$$
          \log|z'|\ge w/2,\quad -\log|x'|\asymp\alpha,\quad
                 -\log|u'|\asymp\beta_0 .
$$
The complex logarithms of $x',u'$ themselves are $O(\alpha),O(\beta_0)$ in the chosen branches. Thus $H_{d\pm1}(x',u')$ have moduli comparable with $H$ by the geometric series, since the omitted triangles cost $O(H e^{-c a\alpha})$. In a block of $j$ labelled exceptional letters, an ordinary cycle term has a factor $(z')^h$ with $1\le h\le j$. Division by $(z')^j$ removes any growth, and the sign $(-1)^{h-1}$ does not change the norm. The geometric sum at the $h$th powers is $O(H)$. Cross terms with inverse powers of $u'$ or $x'$ are bounded after the same division since $\alpha,\beta_0=o(w)$. As in the cited proof, the normalized block norms for $j\ge2$ are at most $j!C^j H^{1-j}$, and a singleton differs from one by $O(1/H)$. This proves (11), (12) and the bound $O((D+1)/H)$ on the change in $E$ per added box by exactly the induction there. The log derivative bounds follow by Cauchy's estimate and the explicit geometric sums. For the logarithms of the geometric sums, the ratios to their central values stay bounded above and away from zero, and their derivatives divided by those values are uniformly bounded on a smaller polydisk.

At real parameters each deleted diagonal in the cap interpolation has mass at most
$C(1+Y/w)e^{-c a\alpha}$ even at the powered variables, by summing in $u/x$. Thus the relative scale in the last paragraph of the cited lemma is now $g\alpha e^{-c a\alpha}=o(1)$. The change in $\log J$ for fixed labels is $O(Dg\alpha e^{-c a\alpha})=o(g)$. Add the $l$ boxes one at a time, and use containment of $\beta$ in $\beta^+$ in the branching rule. This proves (13).

### 4.2. Large values of the count parameter

If $w\ge w_0$, define
$$
                   J^0_{d,\eta}=z^k P_\gamma(x)P_\eta(x).
$$
Its expression is independent of $d$. On the whole phase torus we have
$$
       |J_{d,\eta}(z',x',u')-J^0_{d,\eta}(z',x',u')|
           \le e^{-w/(100Y)} J^0_{d,\eta}(z,x,u).                             \tag{14}
$$
At the real point the relative error and its first derivatives in (10) are $O(e^{-w/(200Y)})$. In particular $J$ remains positive. We prove this directly since $D$ can now exceed $U$.

Normalize the exceptional series by dividing the variables in $P,R$ by $z'$ before extraction. This divides the answer by $(z')^k$. Take as reference just the two groups with one exceptional letter, using $i=0$ and every $v\ge0$ with no cap. By exterior Cauchy the coefficient for any two partitions $\theta,\kappa$ in this product is $P_\theta(x')P_\kappa(x')$. In power sums of the two exceptional alphabets let the norm in homogeneous degree $j$ be the sum of the moduli of the coefficients. This norm is submultiplicative on homogeneous products.

The logarithm of the quotient of the full normalized series by this reference series has degree $j\ge1$ norm at most
$$
                          (a^5 e^{-w/(10Y)})^j .                              \tag{15}
$$
It is enough to work through $j=D$. Indeed the ordinary cycle terms of length $h$ with site degrees $p,b'$ in the colors have $j=h(p+b')$. For $p+b'\ge2$ the normalization gives $|z'|^{h-j}\le e^{-wj/2}$ and the remaining geometric sum is bounded by $C H\le C a^2$. The factors $h_p(P^h),h_{b'}(R^h)$ have power-sum norm one, by the expansion of the complete symmetric functions. There are at most $(j+1)^2$ choices of these indices. For $p+b'=1$ only the terms with $i\ge1$ or the removed part of $i=0$ remain. Their sums are at most $C H(e^{-j\beta_0}+e^{-j\alpha(a-r-1)})$. Finally the logarithm of $C_*$ uses normalized powers of $1,x',u'$ or their inverses costing at most $C e^{-wj/2}$, since $\alpha,\beta_0=o(w)$. These estimates imply (15), including the factors $1/h$ from the logarithm. Exponentiation bounds the degree $j$ norm of the quotient by $(2 a^5 e^{-w/(10Y)})^j$ by summing over compositions.

For diagrams $\theta\subseteq\pi$ losing $b'$ boxes, (6) gives
$$
        P_\theta(x)/P_\pi(x)
                     \le \big((1-x)^{-2}e^{\alpha D}\big)^{b'}
                           \qquad (|\pi|\le D).                              \tag{16}
$$
For a corner deletion the affected hooks in the same row have distinct lengths, as do those in the same column. The ratio of products in each list is at most $(1-x)^{-1}$ by telescoping. The removed hook contributes a factor at most one, and the monomial cost is at most $e^{\alpha D}$. Also $|P_\theta(x')|\le P_\theta(x)$ on the circle. When multiplying by power sums of total degree $j$, a coefficient at the requested partitions needs contained starting diagrams. For fixed starting diagrams its magnitude is at most $j!$, by the skew character formula or successive rim hook removals. For the latter bound, refine each removal into a sequence of corner deletions in a fixed order. Distinct sequences of removals of the prescribed sizes give distinct refinements. There are at most $(2D)^j$ pairs of starting diagrams for $j\ge1$, by recording successive color and corner choices.

Now $\alpha D=o(w/Y)$ by (3), $(1-x)^{-1}\le C a$, and $w/Y\ge10^6 L$. Thus (15)–(16) give (14) by a geometric sum. The same bounds, with exponent $-w/(50Y)$ in place of $-w/(100Y)$ in (14), hold for perturbations of the three logarithms of size at most $a^{-10}$ about the real point. Indeed (15) allows a decrease of the constant $1/10$ to $1/12$, and the real majorants at the perturbed moduli change by a factor $1+o(1)$. For this last assertion (6) gives logarithmic derivative in $x$ bounded in magnitude by $D^2+D/\alpha$ at the positive moduli, and the same bound up to a constant holds on this small complex disk by the product formula. The normalization $z^k$ has log derivative $k$. Dividing by the nonzero reference and applying Cauchy's estimate gives the first derivative assertion, including the polynomial factors in (10).

## 5. A positive factor at base one

In the real minimization include the factor
$$
       B_*(x)=
       \begin{cases}
       1-\displaystyle\prod_{j=h+1}^{h+g}(1-x^j),&
                           r=1,\quad h=|\beta|,\\
       1,& r\ge3 .
       \end{cases}                                                          \tag{17}
$$
At base one we have $\beta=(1^h)$, $\beta^+=(1^{h+g})$ and $N_b=N_a$. Consequently
$$
        P_{\beta^+}(x)B_*(x)=P_{\beta^+}(x)-P_\beta(x)
                    =\sum_{j=h+1}^{h+g}\frac{x^j}{\prod_{i=1}^j(1-x^i)} .    \tag{18}
$$
In particular this has nonnegative coefficients. For $0<x<1$, $x^{h+1}\le B_*\le1$ at base one. For $w\le w_0$, $B_*=1+o(1)$, because $\alpha D=o(1)$.

We record bounds on variation in the coordinate $p_3$ of (10). At the real point the first log derivative is $O(L+\alpha D)$. On a disk $|p_3|\le c/L$ the second log derivative is $O(L^2)$. For $w\le w_0$ the first derivative at zero is $o(1)$. Only $r=1$ needs proof.

First suppose $\alpha(h+1)\le10L$. Write $Z=-\sum_{j=h+1}^{h+g}\log(1-x^j)$, with $x$ varying as in (10). The value at zero, $Z_0$, is at least $a^{-10}$. On $|p_3|\le c_1/L$ with small fixed $c_1$ the terms with $\alpha j>30L$ have total modulus $O(a^{-20})$. For the rest the derivative of each summand has modulus at most $C L$ times its value at zero. Indeed for $y=\alpha j$ the bound follows from $y/(e^{(1-|p_3|)y}-1)$ by separating $y\le1$ and $1<y\le30L$. Thus $|Z-Z_0|\le Z_0/4$ after decreasing $c_1$. The function $1-e^{-Z}$ has modulus comparable with $\min(1,Z_0)$ there. Cauchy's estimates for the function divided by its value at the center give the asserted log derivatives on a smaller disk. When $w\le w_0$, an even simpler bound applies. On a fixed small disk all factors $1-x^j$ have modulus at most $C\alpha D=o(1)$, so $B_*-1=o(1)$ there.

If $\alpha(h+1)>10L$, then on the same disk $B_*$ is the first sum $\sum_{j=h+1}^{h+g} x^j$ up to relative error $O(a^{-6})$. To see the relative bound, the sum of the moduli is at most $g e^{-(1-|p_3|)\alpha(h+1)}=O(a^{-8})$. The geometric sum after factoring out $x^{h+1}$ has modulus comparable with $\min(g,1/\alpha)$, by its numerator and denominator, so cancellation costs at most a constant. The terms of order two and higher in the product are bounded by a constant times the square of the sum of moduli. Thus after removing $x^{h+1}$ the same Cauchy argument applies. The removed factor contributes just a linear term to the logarithm. This proves the bounds.

## 6. An interior real minimum

Choose a minimum in the closed box of Section 4 of the real function
$$
        \Phi=\alpha M+\beta_0Q-bw+\log V_T+\log J_T+\log B_*(x).              \tag{19}
$$
By (11), (14) and (17) the logarithms are well defined for all large indices. We show that the minimum is interior and
$$
                       w\to\infty,\qquad s,t\to 1/3 .                         \tag{20}
$$

Write $d=a-r$ here and abbreviate $f_{vi}=w-\alpha v-\beta_0 i$. The unmarked sum splits into
$$
   \log V_T=\sum_{v+i\le d}(f_{vi})_+
                  +\sum_{v+i\le d}\log(1+e^{-|f_{vi}|}).                      \tag{21}
$$
The first sum divided by $aw$ is $(27st)^{-1}+o(1)$ uniformly. In fact its support has $v=O(X), i=O(Y)$ and lies inside the cap. The Riemann sum with mesh $1/X,1/Y$ uses the integral of $(1-sv'-ti')_+$ on the quadrant, which is $1/(6st)$, and $XY/a\to2/9$. The second sum is $O(K)$. More generally for each fixed nonnegative integer $j$ and fixed $c>0$,
$$
    \sum_{v,i\ge0} e^{-c|f_{vi}|}
                    (1+|f_{vi}|+i/Y)^j\lesssim_{c,j} K.                      \tag{22}
$$
For $|f_{vi}|\le h$ one has $i/Y\le C(1+h)$ and at each $i$ at most $1+2hU$ possible $v$. Summing on unit intervals proves (22).

For both ranges of $w$ we have $\log J_T=Dw+o(aw)$ and $\log B_*=o(aw)$ uniformly. In (11) the dimension and geometric factors cost $O(DL)$. In (14) the hook factors after their monomials cost $O(DL)$ by (6), and the monomials cost $O(\alpha D^2)=o(aw)$ by (3). Use (17) for the last assertion. It follows that
$$
   \frac{\Phi}{aw}=s+t-1+\frac{1}{27st}
             +\frac1{aw}\sum_{v+i\le d}\log(1+e^{-|f_{vi}|})+o(1).
$$
The expression $s+t-1+1/(27st)$ is nonnegative with equality exactly at $s=t=1/3$ by the arithmetic-geometric mean inequality. For bounded $w$ the additional sum divided by $aw$ is bounded below by a positive constant, using $0\le v\le X,\ 0\le i\le Y$. At $s=t=1/3$ one can take $w$ tending to infinity sufficiently slowly that $\Phi/a\to0$, since the sum divided by $a$ is $O(1/w)$ and the uniform $o(1)$ can be multiplied by a slowly growing sequence. These facts imply (20) and exclude every boundary except possibly $w=a^{4/5}$.

**The upper face.** We differentiate in $w$ with $s,t$ fixed. At the upper face we can use (14). The log derivative of the nonmonomial factors of $P_\pi$ costs
$$
        \frac1w\sum_{\square\in\pi}
             \frac{\alpha h(\square)}{e^{\alpha h(\square)}-1}
                     \lesssim \frac{\sqrt{D}\,U}{w}=o(1)
                         \qquad(|\pi|\le D).                                \tag{23}
$$
Indeed equal hooks occur in distinct rows and columns and must be incomparable in the coordinate order. If there are $j$ occurrences, the diagram contains a staircase of size $j(j+1)/2$. Sum the decreasing function of the hook length by its integral. The last estimate uses $X\lesssim a$, $D\le a$ and $w=a^{4/5}$. The additional log derivative from (17) is $O((L+\alpha D)/w)=o(1)$ by (3).

The derivative of the second sum of (21) costs $O(K/w)=o(1)$ by (22), since $\partial_w f_{vi}=f_{vi}/w$ and a zero remains zero on this ray. In the first sum, bound the sum of the positive parts below by the sum over the $N_b$ cheapest pairs at slope $\xi$. All these pairs satisfy the cap since $c_{N_b}\lesssim X=o(a)$. This same lower bound divided by $w$ applies to its derivative by homogeneity. Including the monomials in (14), we obtain
$$
            \partial_w\Phi
           \ \ge\ \frac{s}{X}\big(M+\xi Q-F_{N_b}-E_{\beta^+}\big)-o(1)>0
$$
by (9). Thus the upper face is excluded and all three derivatives of (19) vanish at the chosen minimum.

## 7. Integration along the sloping side

Use the minimizing radii in (19). Let $\psi,\phi,\theta$ be phases of $z,u,x$ respectively. In (10) use $p_j=i y_j$ with real $y_j$, so
$$
        y_3=U\theta,\qquad y_2=Y(\phi-\xi\theta),\qquad y_1=\psi+w y_3 .
$$
For each $\theta$ take the other two angles modulo $2\pi$ so that
$$
       |y_1|\le\pi,\qquad |y_2|\le\pi Y,\qquad |y_3|\le\pi U.
$$
These independent shifts of full periods at fixed $\theta$ are legal for the **whole** coefficient integral since the exponents are integers. The angle Jacobian is $1/(UY)=1/K$. In these coordinates the phase of a site $(v,i')$ is, modulo $2\pi$,
$$
                          y_1+(i'/Y)y_2-f_{vi'} y_3.                         \tag{24}
$$
Here $i'$ is an integer index, and $i$ in $p_j=i y_j$ is the imaginary unit.

**Lemma 3.** For either orientation, primes denoting the phased point,
$$
       |V_d(z',x',u')|/V_d(z,x,u)
                       \le e^{-c K\min(1,|y|^2)}.                            \tag{25}
$$
The negative Hessian of its log modulus at zero has eigenvalues between $cK$ and $CK$. The logarithm of the complex ratio along real phases has third derivatives $O(K)$ in a fixed small ball. At the real parameters
$$
          1\le V_S/V_T\le
          \exp\big(C g (1+Y/w)e^{-c Y w}\big).                               \tag{26}
$$

**Proof.** At $0\le i'\le Y/2$ take every $v$ with $|f_{vi'}|\le1$. These points are nonnegative and satisfy $v+i'\le a-r$ eventually by (20) and $X=o(a)$. There are $2U+O(1)$ such integers $v$ in each row. The loss of log modulus of $1+e^f$ at phase $\vartheta$ dominates a constant times $1-\cos\vartheta$ for $|f|\le1$, by taking the squared modulus.

The average of $1-\cos$ of (24) over these points dominates $c\min(1,|y|^2)$. For $|y_3|$ large the geometric sum in $v$ has normalized modulus at most $C/|y_3|$, since $|\theta|\le\pi$. With $y_3$ bounded, the average of $\exp(-i f_{vi'}y_3)$ in each row differs uniformly by $O((1+|y_3|)/U)$ from $\frac12\int_{-1}^1 e^{-i t' y_3}\,dt'$, independently of the fractional row endpoint. The remaining normalized geometric sum in $i'$ is bounded in modulus by $C/|y_2|$ when $|y_2|$ is large. On compact sets the full average converges uniformly to the average on $[0,1/2]\times[-1,1]$ in the coordinates $(i'/Y,f)$. This is positive except when the affine phase is identically a multiple of $2\pi$, which requires $y=0$ in this box. Near zero use the quadratic bound for $1-\cos$ and the positive definite Gram matrix of the functions $1,i'/Y,f$ in the limit. This proves (25) and the Hessian lower bound.

For $|f|\ge1$ the derivatives of orders two and three of $\log(1+e^{f+i\vartheta})$ in $\vartheta$ are $O(e^{-|f|})$, by factoring out the exponential for $f>0$. For $|f|<1$ they are bounded near zero phases since $i'/Y$ is bounded. This proves the remaining derivative bounds by (22). Finally a new diagonal $v+i'=d'$ with $d'\sim a$ has mass at most
$$
                      z x^{d'}\sum_{i'\ge0}(u/x)^{i'}
                             \le C (1+Y/w)e^{-c Y w},
$$
as $a\alpha\asymp Yw$, $Y\to\infty$ and $\beta_0/\alpha\to\infty$. This proves (26). $\square$

**Alternant.** We have
$$
        \Delta(x,u)\asymp \alpha\min(1,\beta_0)^2>0 .
$$
The phase ratio $|\Delta(x',u')/\Delta(x,u)|$ costs at most a fixed power of $a$ everywhere. On a fixed small ball it is bounded, and the complex ratio tends to one for $y=o(1)$ uniformly along the sequence. Indeed $\theta=\alpha y_3$ and the two other phases are $\beta_0 y_3+y_2/Y$ and $(\beta_0-\alpha)y_3+y_2/Y$. For bounded $\beta_0$ divide the phase variations by the corresponding real factors. For large $\beta_0$ one can use $|\beta_0 e^{-\beta_0/2}|=O(1)$.

## 8. Comparison for moderate count parameter

Take any subsequence on which the minimizer has $w\le w_0$. Put
$$
                       \mathcal D=\Delta(x,u) x^{-M}u^{-Q}.
$$
We claim
$$
        T\asymp\frac{\mathcal D}{K^{5/2}} z^{-b} V_T J_T,\qquad
        S\lesssim\frac{\mathcal D}{K^{5/2}} z^{-a} V_S J_S .                 \tag{27}
$$
All factors on the right are real evaluations. To prove the upper bounds use (25). On a small ball the log modulus change in $J$ is $O(D|y|^2)$ by (11) and the reality of the log derivatives at zero. Here $D=o(K)$, and the first power $z^k$ is of constant modulus. Outside the ball (12) costs $\exp(o(K))$, absorbed by (25). The domain and alternant cost at most polynomial factors, so the integral costs $O(K^{-3/2})$ in the $y$ coordinates, in addition to the Jacobian $K^{-1}$.

For the target lower bound, the gradient of the phase in the normalized integrand, apart from the alternant, is $o(1)$ in the $y$ coordinates. In fact (19) is stationary and the omitted term $\log B_*$ has this derivative by Section 5. The changes (10) are nonsingular, so stationarity holds in all three coordinates. The negative real log Hessian is comparable with $K$ times the identity by Lemma 3 and (11), and third derivatives are $O(K)$. On the scale $\sqrt K\, y$ this yields a centered Gaussian integral along any subsequence where the normalized Hessian converges. Its limit is strictly positive by the eigenvalue bounds, and the modulus bounds above control the tails. This proves (27) by compactness.

By (13) and (26),
$$
               T/S\ \gtrsim\ z^{(r-1)g}(c H/D)^l e^{o(l)}
                                  \ \longrightarrow\infty                      \tag{28}
$$
on a sequence of failures, since $H\ge cU$ and $D=o(U)$. This contradiction excludes the moderate range.

## 9. Comparison for large count parameter

Now take $w>w_0$. Define
$$
 \begin{aligned}
  P_*(x)&=P_\gamma(x)P_{\beta^+}(x)B_*(x),\\
  \mathcal A&=\mathcal D z^{-N_b} V_T P_*(x).
 \end{aligned}                                                             \tag{29}
$$
The coefficients of $P_*$ are nonnegative by (6) and (18). Our goal is a positive estimate for $T-S$ directly, even when $B_*(x)$ tends to zero.

### 9.1. Replacing the difference before integration

On the phase torus we have the uniform absolute estimate
$$
 \begin{split}
  &\big|(z')^{-b}V_T'J_T'-(z')^{-a}V_S'J_S'
                 -(z')^{-N_b} V_T' P_*(x')\big|\\
  &\hspace{35mm}\le a^{-100}\,z^{-N_b} V_T P_*(x) .                           \tag{30}
 \end{split}
$$
For $r=1$, (14) supplies the two approximations and (18) combines their leading terms with $N_a=N_b$. The factor $B_*$ in the real bound costs at most $\exp(\alpha D)=\exp(o(w/Y))$ upon division. The extra unmarked diagonals have total real mass at most $C g(1+Y/w)e^{-cYw}$ by (26). Their phased product differs from one by at most the exponential of this mass minus one by expansion. Since $w/Y\ge10^6 L$ and $Y\to\infty$, all the errors obey (30).

For $r\ge3$, $B_*=1$ and the entire source can be dropped at the indicated accuracy. Indeed by (16),
$$
  z^{-(N_a-N_b)}
           \frac{P_\beta(x)}{P_{\beta^+}(x)}
   \ \le\ \exp\big(-(r-1)g w+ l(2\log(1/(1-x))+\alpha D)\big)
                \ \le\ e^{-lw/2}
$$
eventually, using $\alpha D=o(w/Y)$ and $l=rg$. The remaining estimates are as above.

### 9.2. The hook fluctuations and the integral

Let $\mathcal H$ be the multiset of hook lengths from $\gamma,\beta^+$, and put
$$
        V_*=\sum_{h\in\mathcal H}
                    \frac{(\alpha h)^2 e^{-\alpha h}}{(1-e^{-\alpha h})^2},
                        \qquad W_*=K+V_* .
$$
Each summand is at most one, so $K\le W_*\le K+D$. After removing the alternant from the principal term of (30), the three log phases are stationary up to $o(1)$ by (19) and the first derivative assertion of (14). Indeed the real objective for that term is (19) with $J_T$ replaced by $z^D P_\gamma P_{\beta^+}$. The only change in the marked part after the monomials have been removed depends on $y_3$.

For $|y|\le K^{-2/5}$ the modulus of the normalized hook product is bounded by
$$
                  C\exp(-c V_* y_3^2).                                       \tag{31}
$$
To see this, discard the factors with $\alpha h>30L$ from the modulus estimate. Their total contribution to $V_*$ is $o(1)$ by exponential decay. With $v=\alpha h\le30L$ the negative log modulus of each normalized factor is
$$
       \tfrac12\log\left(1+
                    \frac{2e^{-v}(1-\cos(vy_3))}{(1-e^{-v})^2}\right).
$$
It dominates a constant times $y_3^2$ times its contribution to $V_*$ since $L K^{-2/5}\to0$. The change of log modulus of $B_*$ in this ball is $O(L^2 y_3^2)$ by Section 5. Thus (25) and (31) give an integrable Gaussian bound on the scales
$$
                      \sqrt K\,y_1,\qquad\sqrt K\,y_2,\qquad\sqrt{W_*}\,y_3 .   \tag{32}
$$
Outside the ball use positivity of the coefficients of $P_*$ for the bound $|P_*(x')|\le P_*(x)$, then (25) gives a factor at most $\exp(-cK^{1/5})$. This absorbs all polynomial losses.

The Hessian after the scaling (32) has eigenvalues bounded above and away from zero. Indeed the unmarked part before scaling is between $cK$ and $CK$ times the identity, the hooks add $V_*$ on the third coordinate, and $\log B_*$ costs at most $O(L^2)=o(K)$ there. The higher order error on compact sets of (32) tends to zero. For the unmarked part this follows from Lemma 3. For a hook with $v=\alpha h$ the third derivative of the logarithm in $y_3$ is bounded by
$$
                   \frac{v^3 e^{-v}(1+e^{-v})}{(1-e^{-v})^3}.
$$
Their sum is $O((1+L)V_*+1)$, again splitting at $30L$. This gives $o(1)$ after division by $W_*^{3/2}$. For $\log B_*$ the second derivative bound already controls the remainder after its linear term, which was included in the stationarity calculation.

Taylor expansion and the same compactness argument as for (27) now give a positive integral comparable with $\mathcal A/(K^2\sqrt{W_*})$, including the Jacobian. The error of (30), integrated on the original three circles with the alternant, is negligible compared with this quantity. For instance $K,W_*=O(a)$, and $\Delta(x,u)^{-1}\le a^4$ eventually by Section 7. Consequently
$$
                 T-S\asymp\frac{\mathcal A}{K^2\sqrt{W_*}}>0 .                \tag{33}
$$
This contradicts failure in the last range and proves Theorem 1. $\square$

## 10. Equality and strict inequality at the same limit

The proof also yields a strict comparison under explicit asymptotic assumptions. Suppose $r$ is odd, $q>r$, (3) holds, and the cost lower bound (9) holds for some fixed $c>0$ throughout its stated slope range. Then $T>S$ eventually. Indeed Sections 4–9 use only those assumptions, with $T>0$ in (27) and $S/T\to0$ there by the upper bound for $S$. In particular one does not need to assume failure to apply this part of the argument.

Here is an example where both the number of missing rows and the gap tend to infinity. Start with the triangles of [O, Section 6](../ternary-exterior/Exterior.md#6-exact-equalities-with-the-limiting-product). Put $t=2^k$, $k\ge2$, and
$$
 \begin{aligned}
 E&=\{(v,i)\in\mathbb Z_{\ge0}^2:v+ti\le tk\},\\
 n_0&=|E|=k+1+tk(k+1)/2,\qquad M_0=\sum_E v,\qquad Q_0=\sum_E i .
 \end{aligned}
$$
Let $g=\lfloor n_0/k^6\rfloor$ and choose $h=g$ or $g+1$ to make $a=n_0+h$ even. Put $b=a+g$. For $j=0,2$ define
$$
          \lambda^{(j)}=(A_j,M_0+1+j a,Q_0+1,1^{n_0-3}),
                   \qquad |\lambda^{(j)}|=ab.
$$
Both shapes are legal for all sufficiently large $k$ since $M_0\sim t^2k^3/6$, $Q_0\sim tk^3/6$, $n_0\sim tk^2/2$. For $r=1$ both have $D=h+g\asymp a/k^6$, $q/a\sim k/3$, $Bq/a^3\to2/9$ and $N_a=N_b=n_0$. We claim
$$
              S_0=T_0=1,\qquad 1\le S_2<T_2
                          \quad\text{for all sufficiently large }k.         \tag{34}
$$

At $j=0$ use slope $t$. The unmarked sites must realize the unique minimum $F_{n_0}(t)=M_0+tQ_0$. There is no positive exceptional alphabet, so the contractions have nonnegative cost. Since $c_{n_0+1}>0$, every deficit letter must have its own site. The only allowed unmarked set is $E$ and every deficit site must have $v=i=0$. These choices obey the caps. The column coefficients of the exterior powers on $h$ and $h+g$ deficit letters are each one. Only the constant term of $\Delta$ has zero cost. This proves the equality, extending the example with $h=0$ in O.

At $j=2$ the same set $E$ gives
$$
               M+\xi Q-F_{n_0}(\xi)\ge 2a
                       \quad\text{for every }\xi\ge1.
$$
In particular neither (7) nor O, Theorem 3 certifies this shape since $E_\beta(\xi)=0$. Condition (9) holds for both orientations, and (3) holds as $L\sim k\log 2$. This gives $T_2>S_2$.

To see $S_2\ge1$, first use the equality construction with $a$ unchanged and inner degree $b-4>a$, valid eventually. In the model of symmetric polynomials in $a$ vector slots, let
$$
       F=\sum_{\mathcal P}\prod_{\{i,j\}\in\mathcal P}
                  (x_i y_j-x_j y_i)^2 ,
$$
where $\mathcal P$ runs over all perfect matchings and $x_i,y_i$ are the first two coordinates of slot $i$. This symmetric highest vector has degree two in each slot and weight $(a,a)$. It is nonzero by evaluation on distinct real slopes. Multiplication by $F^2$ preserves nonvanishing and symmetry, adds four to each slot degree and adds $2a$ to each of the first two rows. This gives exactly the required shape at inner degree $b$, proving (34).

These examples distinguish the strict conclusion from the weak comparison in Theorem 1. No assertion of strictness is made for every diagram in (1).
