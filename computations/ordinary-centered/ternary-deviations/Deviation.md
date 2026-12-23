# Ordinary Foulkes multiplicities near a block of even rows

Research draft of 23 December 2026. Work in characteristic zero. The proof and the earlier project estimates used in the corollary await independent review.

## 1. A ratio with growing partitions on both sides of a rectangle

Let $a<b$, $g=b-a$, $\lambda=(A,B,q,\ldots)\vdash ab$, $\ell(\lambda)\le a$. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Pad $\lambda$ with zeros to length $b$. Fix a positive even integer $r$ for each diagram, allowing it to vary. For the ratio assume $q>r$. Among rows $4,\ldots,a$ let $\gamma$ consist of the positive differences $\lambda_i-r$ and let $\beta$ consist of the positive differences $r-\lambda_i$ in reverse order. Put
$$
 \begin{gathered}
  \beta^+=(r^g,\beta),\qquad l=rg,\qquad
  D=\sum_{i=4}^b|\lambda_i-r|=|\gamma|+|\beta^+|,\\
  M=B-r,\quad Q=q-r,\quad W=(MQ)^{1/3},
  \quad X=M/W,\quad Y=Q/W,\qquad XY=W.
 \end{gathered}
$$
Write $F_\rho=f^\rho/|\rho|!$ for the dimension of the symmetric group representation divided by the factorial of its size. Set $F_\varnothing=1$ and $\tau=\zeta(3)^{1/3}$.

**Theorem 1.** On any sequence with $a\to\infty$ and
$$
               Y\to\infty,\qquad X/Y\to\infty,\qquad
               W=o(a),\qquad D=o(W),                                      \tag{1}
$$
both multiplicities are eventually positive and
$$
 \boxed{\qquad
       \left(\frac TS\frac{F_\beta}{F_{\beta^+}}\right)^{1/l}
                     \sim \frac{W}{\tau^2} .
       \qquad}                                                            \tag{2}
$$
In particular $T/S\to\infty$. Indeed $\beta^+$ contains $\beta$ and the branching rule gives $f^{\beta^+}\ge f^\beta$. Thus $(F_{\beta^+}/F_\beta)^{1/l}\ge1/|\beta^+|\ge1/D$. Formula (2) locates the logarithm of the ratio up to $o(l)$. Only for bounded $l$ does this give a relative equivalent of the ratio itself.

**Corollary 2.** There are absolute constants $\epsilon>0$ and $a_0$ such that for $b>a\ge a_0$, the ordinary inequality $T\ge S$ holds if some even $r\ge2$ satisfies
$$
         \boxed{\quad
          D=\sum_{i=4}^b|\lambda_i-r|
           \le\epsilon\min\left\{a,\max\left((Bq)^{1/3},
                               \frac{a}{(\log a)^{2/3}}\right)\right\}.
               \quad}                                                       \tag{3}
$$
Here the first three rows are unrestricted, including $q\le r$. In particular $D\le\epsilon a/(\log a)^{2/3}$ suffices. The constants are not evaluated. Sections 2–7 prove Theorem 1. Sections 9–12 treat the transition where $W$ reaches or exceeds order $a$, and deduce (3).

**Relation to earlier work.** The [fixed-exception theorem](../critical-count/Comparison.md) allows arbitrary exceptional lengths at fixed gap and fixed number of exceptions. The [earlier scale bound](../arbitrary-leading-rows/Scale.md) measures the entire area after a fixed number of rows. Here the reference length is positive and even. The total deviation in (1) can exceed $\sqrt W$ by an unbounded factor. We keep the logarithm of the character of the exceptional letters, adapting the [labelled expansion](../binary-asymptotics/Connected.md#2-a-labeled-expansion-in-a-group-algebra) to two alphabets. We sum the sites using only the first two letters exactly. This allows for large fluctuations in their number without requiring a normal approximation for it.

## 2. Exact generating series

Use $(n,d,\eta)=(a,b-r,\beta)$ for the source and $(b,a-r,\beta^+)$ for the target. In both cases $n\sim d\sim a$ because $g,r\le D=o(a)$. Use letters $1,x,u$ for the first three rows, and alphabets $P,R$ for $\gamma,\eta$. Their lengths may be taken to be the respective partition lengths, with the empty alphabet allowed. Write
$$
 \begin{aligned}
 H_j(x,u)&=\sum_{v,i\ge0,\ v+i\le j}x^v u^i,\\
 \Delta(x,u)&=(1-x)(1-u)(1-u/x),\\
 C&=\prod_{p\in P,\ t\in\{1,x,u\}}(1-p/t)
    \prod_{y\in R,\ t\in\{1,x,u\}}(1-ty)
    \prod_{p\in P,\ y\in R}(1-py).
 \end{aligned}
$$
Use $H_j=0$ for $j<0$. Define
$$
 \begin{aligned}
 J_{d,\eta}(z,x,u)&=[s_\gamma(P)s_\eta(R)]\, C\exp\left(
 \sum_{k\ge1}\frac{z^k}{k}
 \sum_{\substack{i,j\ge0\\i+j>0}}
 H_{d+j-i}(x^k,u^k)h_i(P^k)h_j(R^k)\right),\\
 V_d(z,x,u)&=\prod_{\substack{i\ge1,\ v\ge0\\i+v\le d}}
                         (1-zx^v u^i)^{-1},\qquad U=V_d J_{d,\eta},\\
 G_d(N;x)&=\prod_{j=1}^d\frac{1-x^{N+j}}{1-x^j}.
 \end{aligned}                                                            \tag{4}
$$
At nonnegative integral $N$, the last expression is the Gaussian binomial. At real $N\ge0$ we only use it at real $0<x<1$. The desired multiplicity equals
$$
  [x^M u^Q]\,\Delta(x,u)
                   \sum_{k=0}^n G_d(n-k;x)\,[z^k]U(z,x,u).                    \tag{5}
$$

Indeed apply the [mixed character identity](../mixed-center/Mixed.md) at base $r$. Its site sign is positive because $r$ is even. The positive partition is $(A-r,M,Q,\gamma)$, the negative partition is $\eta$. Weyl extraction between the first three letters gives $\Delta$, and the remaining cross factors give $C$. Homogeneity fixes the first exponent, so its variable can be set to one. A site with $i$ positive and $j$ negative exceptional letters has remaining degree $d+j-i$ in the first three variables. The dimensions of the auxiliary alphabets sum to at most $n$ because an index contributes to at most one of $\gamma$ and $\eta$ and the first three indices contribute only to the upper partition. The cycle expansion on these sites gives the exponential in (4). With no exceptional letters, sites using the third letter give $V_d$. The other sites have generating function $\prod_{v=0}^d(1-zx^v)^{-1}$ whose coefficient of $z^N$ is $G_d(N;x)$. This proves (5). In particular $J$ is polynomial in $z$ of degree at most $m=|\gamma|+|\eta|$.

## 3. A logarithm for the exceptional rows

Put $x=\exp(-s/X)$, $u=\exp(-t/Y)$, $z=\exp(w)$ for real $s,t\in[\tau/2,2\tau]$, $-1\le w\le0$. Throughout, uniform complex neighborhoods refer to the variables $(s,t,w)$ with an absolute sufficiently small radius. Write $H_\pm=H_{d\pm1}(x,u)$.

**Lemma 3.** For $m\le D=o(W)$,
$$
 J_{d,\eta}=F_\gamma F_\eta(zH_-)^{|\gamma|}(zH_+)^{|\eta|}
                        \exp E_{d,\eta},\qquad
       |E_{d,\eta}|\le C_0 m(m+1)/W .                                       \tag{6}
$$
The exponent is analytic on a uniform complex neighborhood and real at the real parameters. There
$$
                       H_\pm=(1+o(1))W/(st).
$$
For two nested negative partitions $\eta\subseteq\eta'$ differing by one box, at the same real parameters and same $d$,
$$
              |E_{d,\eta'}-E_{d,\eta}|\le C_0(m+1)/W .                        \tag{7}
$$
Also for real parameters, decreasing $d$ by $g$ with both endpoints as above and keeping the partitions fixed changes $\log J$ by at most $C_0 mg e^{-c_0 a/X}/X$. On the full phase torus, with $x',u',z'$ of the same moduli as $x,u,z$,
$$
                |J(z',x',u')|\le J(z,x,u)\exp(C_0 m(m+1)/W).                  \tag{8}
$$
Here and below positive constants such as $c_0,C_0$ may change.

**Proof.** We have $a/X=(a/W)Y\to\infty$ and $X/Y\to\infty$. The full geometric sum for $H$ gives the asserted equivalent. The omitted terms are $O(W e^{-c_0 a/X})$ by halving the real exponents. For each $k\ge1$, $|H_j(x^k,u^k)|\le C_0 W$ in the neighborhood.

Use two colors of labels of counts $|\gamma|,|\eta|$. In the group algebra of their color-preserving permutations use the sum of the absolute coefficients as norm. For a block of $p$ labels of the first color and $h$ of the second, take the part of bidegree $(p,h)$ of the logarithm inside the Schur extraction in (4), including $\log C$. Replace each product of power sums by the uniform distribution on the two specified conjugacy classes. Multiply by $p!h! (zH_-)^{-p}(zH_+)^{-h}$. Denote the resulting block element by $B_I$. For a set of labels $A_0$ let $Z_{A_0}$ be the sum of products of block elements over all set partitions of $A_0$. The empty product is one. The elements on disjoint labels commute. We can use the symmetric functions before specializing to finite alphabets. Vanishing of longer Schur functions under specialization leaves every coefficient of supported length unchanged.

Each $Z_{A_0}$ is central for its color groups. On the full set its scalar on $[\gamma]\otimes[\eta]$ is $J$ divided by the prefactor in (6). To see this, expand the exponential of the logarithm. Assigning labels to blocks produces the two multinomial factors, and the exponential divides out the ordering of blocks. Taking the normalized trace replaces a product of power sums by its Schur coefficient divided by $f^\gamma f^\eta$, by the symmetric group character formula. These facts give the stated normalization even for empty sets.

For $j=|I|$ the blocks satisfy
$$
  \|B_I-1\|\le C_0/W\quad(j=1),\qquad
  \|B_I\|\le j! C_0^j W^{1-j}\quad(j\ge2).                                  \tag{9}
$$
Indeed $h_i(P^k)$ represents the probability distribution of cycle types of a uniform permutation of $i$ letters with lengths multiplied by $k$. There are at most $j$ possible $k$ in an ordinary block and $k\le j$. The cross factors in $\log C$ have coefficients bounded by $C_0^j$. The ordinary singleton has normalized weight one.

For any $v\in A_0$ we claim invertibility and
$$
                 \|Z_{A_0} Z_{A_0\setminus v}^{-1}-1\|
                         \le C_1 |A_0|/W .                                   \tag{10}
$$
Use induction and expand on the block containing $v$. Each ratio of a smaller set to one with a single additional label has norm at most two by induction and the geometric series. Thus the sum of norms for the nonsingleton blocks in (10) is at most
$$
                \sum_{j=2}^{|A_0|}\binom{|A_0|-1}{j-1}
                       j! C_0^j W^{1-j}2^{j-1}=O(|A_0|/W).
$$
Choose $C_1$ fixed and $D/W$ small enough that the bound in (10) is below $1/2$. This proves the induction.

On restriction by one label the two central elements act by scalars on each branch, so their ratio on each branch is within the bound (10) of one. The norm used here bounds the operator norm in every unitary representation, by the triangle inequality. Take the analytic logarithm near one along any chain of branches from the empty pair. This gives (6) and positivity on real arguments. Taking the last branch to be the chosen added box gives (7). To prove (8) keep the real normalizations. Singletons now have norm at most $1+C_0/W$ by coefficient positivity of $H$. The nonsingleton bounds persist. Expanding on one label and bounding the sum of norms by induction gives at most $\prod_{j=1}^m (1+C_1 j/W)$, since the same series without $2^{j-1}$ bounds the nonsingleton cost. Divide by the lower bound from (6).

Finally for real parameters interpolate every $H_{d+j-i}(x^k,u^k)$ in the block logarithm linearly to the value at $d-g$, with interpolation variable $\xi$ from zero to one. Only $i+j\le D$ matter. Each deleted diagonal of index $v+i'=L\sim a$ has mass at most
$$
      x^{kL}\sum_{i'\ge0}(u/x)^{ki'}\le C_0 Y e^{-c_0 a/X}.
$$
Put $\delta=g e^{-c_0 a/X}/X=o(1)$, since $g/X\le DY/W=o(Y)$. On $|\xi|\le c_1/\delta$ for sufficiently small fixed $c_1$, all interpolated $H$ are bounded by $C_0 W$ and both singleton values have modulus at least $c_2 W$. Normalize by the interpolated singleton values. The argument of (9)–(10) still applies. The change in the logarithm of each singleton is $O(\delta)$, and that in $E$ is $O(\delta m(m+1)/W)$ by Cauchy's estimate. This proves the degree assertion. $\square$

## 4. Choice of the three real parameters

Let $P_0=\log V_d$. Uniformly for the real parameters above we have
$$
 \frac{P_0}W=\frac{\operatorname{Li}_3(e^w)}{st}+o(1),\qquad
                c_0 W\le\partial_w P_0\le C_0 W,                            \tag{11}
$$
where $\operatorname{Li}_3(z)=\sum_{k\ge1} z^k/k^3$. The first equivalent holds with derivatives in $s,t$ through order three, in the sense of additive $o(1)$ after division by $W$.

Here are bounds also valid with arbitrary imaginary phases in $s,t,w$. A derivative of $P_0$ of total order at most three, using $j$ derivatives in $w$, has absolute value at most
$$
          C_0 W
          \begin{cases}
          1 & j=0,1,\\
          \log(2Y) & j=2,\\
          Y & j=3 .
          \end{cases}                                                       \tag{12}
$$
Indeed the $k$th term of the logarithm uses
$$
    \frac{e^{kw}}k
       \sum_{v\ge0,\ i\ge1,\ v+i\le d}
                \exp(-k(sv/X+ti/Y)).
$$
Absorb fixed powers of $kv/X,ki/Y$ into half the exponential. The remaining sum is bounded by
$C_0(1+X/k)(Y/k)e^{-c_0 k/Y}\le C_1 W k^{-2}e^{-c_1 k/Y}$, since $Y\le X$. Sum over $k$. For each fixed $k$, the sum divided by $W$ converges to the integral on the positive quadrant with value $1/(k^2st)$ and the corresponding differentiated limits. This proves (11), with its lower bound also seen from $X\le v\le2X$, $Y\le i\le2Y$. Lemma 3 and Cauchy's estimate give $O(m)$ for all derivatives of orders one through three of $\log J$ on a smaller complex neighborhood.

Write $G(N)=G_d(N;e^{-s/X})$ and $L(N)=\log G(N)$. It is increasing and concave on $N\ge0$. For $N\in[a/2,2a]$,
$$
 \begin{aligned}
  0<L'(N)&\le C_0 e^{-c_0 a/X},&
          |L''(N)|&\le C_0 X^{-1}e^{-c_0 a/X},\\
  |\partial_N\partial_s L(N)|&\le C_0(1+a/X)e^{-c_0 a/X},&
       |\partial_s^j L(N)|&\le C_0 X\qquad(0\le j\le 2).                   \tag{13}
 \end{aligned}
$$
These follow by differentiating the product. For example
$L'(N)=(s/X)\sum_{j=1}^d(\exp(s(N+j)/X)-1)^{-1}$. For the last bound sum the logarithmic series for the numerator and denominator separately, absorbing derivative powers into half the exponent and using $\sum_{j\ge1} e^{-c_0 kj/X}\le C_0 X/k$.

Choose a fixed $K_0$ so large that $0<\partial_w\log U<K_0 W/2$ on the real box for both orientations. This is possible by (11) and $m=o(W)$. Define
$$
 \begin{split}
 \mathcal A_{n,d,\eta}(s,t,w)
   &= W(s+t)+\log U(e^w,e^{-s/X},e^{-t/Y})\\
   &\quad+\max_{0\le k\le K_0 W}\{L(n-k)-kw\},\\
 \mathcal M_{n,d,\eta}&=\min_{s,t,w}\mathcal A_{n,d,\eta}(s,t,w).              \tag{14}
 \end{split}
$$
Here $k$ in the maximum is real, and the minimum is over the common real box above. For each $(s,t)$, a minimum in $w$ is interior. At $w=-1$ the maximizing $k$ is $K_0 W$ and at zero it is zero by (13). These choices give opposite strict signs for the $w$ derivative. The maximizing $k$ is unique by strict concavity. Differentiating the maximum in the exterior parameters holds by bounding each change using the old and new maximizers, which vary continuously.

At any such minimum in $w$, let $K$ denote the maximizing $k$, $N_0=n-K$. Then
$$
            K=\partial_w\log U,\qquad w=-L'(N_0)=o(1).                        \tag{15}
$$
The upper limit on $k$ is inactive. At these values, after subtraction of the constant $\log(F_\gamma F_\eta W^m)$, expression (14) divided by $W$ is uniformly
$$
                            s+t+\frac{\zeta(3)}{st}+o(1)
$$
by (6), (11), (13), and $X=o(W)$. The unique minimum of the limiting function occurs at $s=t=\tau$ by the arithmetic-geometric mean inequality. Thus any global minimizer has $s,t\to\tau$ and is interior for large indices. At such a point
$$
             -\partial_s\log U-\partial_s L(N_0)=W,\qquad
             -\partial_t\log U=W .                                           \tag{16}
$$
On the left the partial derivatives hold $w,K$ fixed. In addition the Hessian of $\log U$ in $s,t$, divided by $W$, tends to
$$
                           \Sigma=\tau^{-1}
                      \begin{pmatrix}2&1\\1&2\end{pmatrix}.                  \tag{17}
$$

## 5. Fourier bounds with the site count retained

Use a minimizer in (14). For $\theta,\phi\in[-\pi,\pi]$ set
$$
  x'=xe^{i\theta},\quad u'=ue^{i\phi},\quad
  h=X\theta,\quad j=Y\phi,\quad
  R_0=W\min(1,h^2+j^2),\qquad
  c_k=\frac{z^k[z_0^k]U(z_0,x',u')}{U(z,x,u)} .
$$
The coefficients $c_k$ may have signs or phases. We need a bound for their absolute moments, uniform even for slowly growing $Y$.

**Lemma 4.** With $K$ from (15),
$$
         \sum_{k\ge0}|c_k|\left(1+\frac{(k-K)^2}{W}\right)
                 \le C_0 \log^3(2Y)\,e^{-c_0 R_0}.                            \tag{18}
$$

**Proof.** Write $D(\psi)=U(ze^{i\psi},x',u')/U(z,x,u)$, $\psi\in[-\pi,\pi]$. First
$$
             |V_d(ze^{i\psi},x',u')|/V_d(z,x,u)
               \le \exp(-c_0 W\min(1,h^2+j^2+\psi^2)).                       \tag{19}
$$
Use only the first term of the logarithmic series for the real loss on the rectangle $X\le v\le2X$, $Y\le i\le2Y$. The loss dominates a constant times the sum of $1-\cos(\psi+v\theta+i\phi)$ there. If $|h|$ or $|j|$ is large, the corresponding normalized geometric sum is bounded by $C_0/|h|$ or $C_0/|j|$, respectively. On compact sets away from the origin, the normalized sum converges uniformly to the integral on $[1,2]^2$, strictly positive there. Near zero the quadratic bound follows from the positive definite Gram matrix of $1,v/X,i/Y$ on the rectangle, normalized by its size.

When $|h|+|j|+|\psi|$ is small, the log modulus change of $J$ is bounded above by $C_0 m(h^2+j^2+\psi^2)$ because the first derivative in any real phase is purely imaginary. Elsewhere use (8). Thus (19) holds for $D$ with a smaller constant. For $0\le p\le3$ we have
$$
   |(\partial_\psi-iK)^p D(\psi)|
      \le C_0 W^{p/2}\log^p(2Y)
                        \exp(-c_0 R_0-c_0 W\psi^2).                          \tag{20}
$$
In the small neighborhood the first centered log derivative vanishes at zero phases by (15), and is bounded by $C_0 W\log(2Y)(|h|+|j|+|\psi|)$ by (12) and Lemma 3. The next two log derivatives are $O(W\log(2Y))$ and $O(WY)$ with $Y\le\sqrt W$. The Gaussian bound absorbs the scaled phase powers. Outside the neighborhood, derivatives of $V_d$ cost at most polynomial factors relative to its modulus by (12). For $J$ as a polynomial in $z$, its coefficients on the chosen circle are bounded by the supremum there, so the same derivatives cost at most $(m+1)^4$ times the bound (8). These losses are absorbed by the exponential in (19).

Parseval applied to (20) gives
$$
   \sum_{k\ge0}|c_k|^2(1+(k-K)^2/W)^3
                         \le C_0 W^{-1/2}\log^6(2Y)e^{-2c_0 R_0}.
$$
Use Cauchy-Schwarz with $\sum_{k\ge0}(1+(k-K)^2/W)^{-1}=O(\sqrt W)$ to obtain (18). $\square$

## 6. Returning to the coefficient

For each orientation take any minimizing $s,t,w$ in (14). We will prove the relative formula
$$
       \boxed{\quad
        [s_\lambda]h_n[h_{d+r}]
                 =(1+o(1))\,
        \frac{\exp(\mathcal M_{n,d,\eta})\Delta(x,u)}
                         {2\pi W^2\sqrt{\det\Sigma}} .
             \quad}                                                         \tag{21}
$$

Divide the integrand in the two-angle Cauchy formula for (5) by
$\exp(\mathcal M_{n,d,\eta})\Delta(x,u)$. It becomes
$$
 \frac{\Delta(x',u')}{\Delta(x,u)} e^{-iW(h+j)}
                   \sum_{k\ge0} c_k A_k D_k ,
$$
where for $0\le k\le n$ we use
$$
 A_k=\exp\{L(n-k)-L(N_0)-(k-K)w\},\qquad
 D_k=G_d(n-k;x')/G_d(n-k;x)
$$
and take $A_kD_k=0$ for $k>n$. By concavity and (15), $0<A_k\le1$, even for integers outside the interval in (14). The nonnegative coefficients of the Gaussian binomial give $|D_k|\le1$.

For $|k-K|\le a/4$ we have by (13)
$$
 \begin{aligned}
   1-A_k&\le C_0 e^{-c_0 a/X}(k-K)^2/X,\\
   |D_k-\exp(-ih\partial_s L(N_0))|
       &\le C_0 X h^2+C_0|h||k-K|(1+a/X)e^{-c_0 a/X}.
 \end{aligned}                                                              \tag{22}
$$
For the second line use the distribution of the exponent of $x$ in the Gaussian binomial weighted by $x$ to that exponent. After division of the random exponent by $X$, its mean and variance are $-\partial_s L(n-k)$ and $\partial_s^2 L(n-k)$. Center the phase and use $|e^{iv}-1-iv|\le v^2/2$ for real $v$. Then change the mean using (13).

It follows that on $h^2+j^2\le1$ we can replace the sum by
$$
          e^{-ih\partial_s L(N_0)} U(z,x',u')/U(z,x,u)
$$
with absolute error at most
$$
 C_0\log^3(2Y)e^{-c_0 R_0}
 \left( W/a^2+Y e^{-c_0 a/X}+\frac{R_0}{Y}
        +\sqrt{R_0}(1+a/X)e^{-c_0 a/X} \right).                              \tag{23}
$$
Indeed the first term pays for $|k-K|>a/4$ via (18), and the other three follow from (22). Since $a/X\ge Y$ eventually and $Y\to\infty$, (23) tends to zero even after integration in the scaled variables $\sqrt W(h,j)$. The alternant ratio is bounded on this region because $X/Y\to\infty$ and $s,t\to\tau$. Outside it, (18) gives exponential decay in $W$ and the alternant ratio is at most $O(XY^2)$, a polynomial in $W$.

For fixed $(v_1,v_2)=\sqrt W(h,j)$ the alternant ratio tends to one. The linear phases of the replacement and $e^{-iW(h+j)}$ cancel by (16). Taylor expansion using (12), Lemma 3 and (17) gives limiting integrand
$\exp(-v^{\mathsf T}\Sigma v/2)$, with a Gaussian majorant by (19) and its extension to $U$. The angle Jacobian is $1/(XYW)=W^{-2}$ and the Cauchy normalization is $(2\pi)^{-2}$. This proves (21).

## 7. Comparing the minima

Use the same parameters $(s,t,w)$ for the two objectives in (14). Decreasing $d$ by $g$ changes $\log V_d$ by at most $C_0gY e^{-c_0 a/X}=o(g)$. Indeed on each deleted diagonal the quantities $zx^v u^i$ tend uniformly to zero, so one can sum the diagonal masses as in Lemma 3. The change in $\log J$ for fixed exceptional partitions costs $O(Dg e^{-c_0 a/X}/X)=o(g)$. The maximum in (14) changes by $o(g)$ as well. For every $k$ in its interval, changing $n$ costs $O(g e^{-c_0 a/X})$ by (13). Changing $d$ deletes $g$ factors in the Gaussian product, each with logarithm $O(e^{-c_0 a/X})$.

It remains to add the $l$ boxes from $\beta$ to $\beta^+$ at the target $d=a-r$. By (6) and (7) the change is
$$
       \log(F_{\beta^+}/F_\beta)+l\log(zH_{a-r+1})+O(lD/W).
$$
Evaluate these changes at a minimizer for the source to bound $\mathcal M_T-\mathcal M_S$ from above, and at a minimizer for the target to bound it from below. At either point $z\to1$, $s,t\to\tau$. Hence
$$
         \mathcal M_T-\mathcal M_S
             =\log(F_{\beta^+}/F_\beta)+l\log(W/\tau^2)+o(l).
$$
In (21) both alternants are asymptotic to $\tau^3/(XY^2)$. This proves (2). $\square$

## 8. A family at the two-column boundary

Take $g=\lfloor a^{1/3}\rfloor$, $b=a+g$, $q=a$, $B=\lfloor a^2/\log a\rfloor$, $h=\lfloor a^{3/4}\rfloor$ and
$$
           \lambda=(A,B,q,3^h,2^{a-3-2h},1^h),\qquad |\lambda|=ab
$$
for large $a$. Here $r=2$, $D=2h+2g=o(W)$, $W\sim a/(\log a)^{1/3}$. Theorem 1 gives
$$
   \left(\frac TS\right)^{1/(2g)}
       \sim \frac W{\tau^2}
          \left(\frac{(h+1)!}{(h+g+1)!\,g!}\right)^{1/(2g)}.
$$
Indeed $\beta=(1^h)$, $\beta^+=(2^g,1^h)$, so the dimension factors follow by the hook formula. The quantity $t_2$ from the [column allowance](../tail-prefix/Prefix.md#1-a-column-allowance-with-an-explicit-coefficient) equals $a-2+h$. Thus the example approaches $t_2/a=1$ from above.

On a hypothetical sequence of failures with $t_2/a\to1$, that note forces $q/a,\ell(\lambda)/a\to1$ and total deviation from two in the present rows below the third to be $o(a)$. The [relative-gap estimate](../relative-gap/Ratio.md) gives $b/a\to1$, so padding still gives $D=o(a)$ at $r=2$. Corollary 2 now requires $D\ge\epsilon a/(\log a)^{2/3}$ eventually. There remains a range between this lower bound and $o(a)$. The proof does not settle that range or the full conjecture.

## 9. When the number of sites constrains the main product

We give a second comparison to remove the upper bound on the third row that would arise from using Theorem 1 alone. Retain the exact notation of (4)–(5), **changing the scales** as specified below.

**Proposition 5.** Suppose $q>r$, $D=o(a)$, and along a sequence with $a\to\infty$ we have
$$
           \frac{a^2}{(\log a)^3}\le M=o(a^2),\qquad
           Q=o(M),\qquad MQ\gtrsim a^3 .                                    \tag{24}
$$
Then $T>0$ eventually and $S/T\to0$. The lower bound on $M$ is convenient for local estimates and will follow from earlier results in the application.

**Scales.** In Sections 9–11 use
$$
      X=M/a,\qquad Y=Q/a,\qquad \rho=a/(XY),\qquad
      z=\rho e^v=e^w\le1,\qquad x=e^{-s/X},\quad u=e^{-t/Y}.
$$
Now $X\ge a/(\log a)^3$, $X=o(a)$, $Y\to\infty$, $Y=o(X)$ and $\rho=O(1)$. Pass to a subsequence with $\rho\to\rho_0\ge0$. Use $s,t$ in compact subintervals of $(0,\infty)$ and $v$ in a bounded interval, to be chosen below. The constants in this argument may depend on these intervals. Even when $z\to0$ we have
$$
                zXY\asymp a,\qquad zX\asymp a/Y\to\infty .                    \tag{25}
$$

The conclusions (6)–(8) of Lemma 3 hold with $W$ replaced by $a$ in the error terms. Now $H_\pm\sim XY/(st)$ and $zH_\pm\asymp a$ on the real box. Indeed at complex perturbations the ordinary block numerator uses $z^k H_{d+j-i}(x^k,u^k)$, of modulus $\le C_0^k zXY$ with $z$ on the right the unperturbed real value. The normalizing singletons have modulus at least $c_0 a$. This gives (9) with $a$ in place of $W$. The degree interpolation still costs $O(mg e^{-c_0 a/X}/X)$ in $\log J$, since the change in each ordinary numerator is bounded by $C_0^k g zY e^{-c_0 a/X}$. Here $g e^{-c_0 a/X}/X=o(1)$ by $g\le D=o(a)$. In particular derivatives of $\log J$ of orders one through three cost $O(m)$ as before.

Use the **target** $n=b,\ d=a-r,\ \eta=\beta^+$ for the choice of parameters, and write $L(N)=\log G_d(N;x)$. Minimize
$$
 \mathcal A_T=a(s+t)+\log U+
                     \max_{0\le k\le b}\{L(b-k)-kw\}.                          \tag{26}
$$
The same site parameter will be used to bound the source. We show that at a suitable minimum
$$
 \begin{gathered}
 0<z<1,\quad 0<K<b,\quad K=\partial_w\log U,\quad
                     N=b-K,\qquad -w=L'(N),\\
           -\partial_s\log U-\partial_s L(N)=a,\qquad
           -\partial_t\log U=a .                                              \tag{27}
 \end{gathered}
$$

For $\log V_d$ the proof of (11) now gives
$$
   \frac{\log V_d}{a}=
             \frac{\operatorname{Li}_3(\rho e^v)}{\rho st}+o(1).
$$
Use $e^v/(st)$ at $\rho=0$. The $k$th normalized term with up to three spatial derivatives is bounded by $C_0 z^{k-1}/k^3$, and the integral approximation for fixed $k$ holds along the sequence. The maximum in (26) differs from $-bw$ by between zero and $C_0X$, using $k=b$ for the lower bound and $L\le C_0X$ for the upper bound. Subtract $\log(F_\gamma F_{\beta^+}a^D)-b\log\rho$ from (26) and divide by $a$. On the indicated boxes the resulting functions approach
$$
                s+t+\frac{\operatorname{Li}_3(\rho_0 e^v)}{\rho_0 st}-v,
                           \qquad \rho_0 e^v\le1 .                            \tag{28}
$$
Precisely, function values converge along each convergent sequence of feasible parameters. At $\rho_0=0$ use the same limiting convention.

In $\log s,\log t,v$ this is strictly convex, as seen from the exponential series including $s,t$ and its first summand $e^v/(st)$. It has compact sublevel sets. Indeed $s+t+e^v/(st)-v\ge3 e^{v/3}-v$ controls $v$ and the same expression then bounds $s,t$ above and away from zero. Choose a compact box containing the unique minimizer in its interior apart from the constraint on $\rho_0 e^v$. Minimize (26) on this box with $\rho e^v\le1$. Any limit of such minimizers minimizes (28) since each feasible point of the limiting box near the minimum can be approximated by feasible points. Thus no artificial face of the box is active eventually.

At $w=0$ the maximizing $k$ is zero whereas $\partial_w\log U\gtrsim a$ by the rectangle used in (11) and (25). Therefore a small decrease of $w$ improves the objective. At all feasible parameters $L'(0)\ge\log X-O(1)>-w$ eventually. For the first inequality integrate the decreasing summand of $L'$ from 1 to $d+1$, and for the second use $zX\to\infty$. Thus $k=b$ cannot maximize. By uniqueness and differentiation of the maximum as in Section 4, we obtain (27), with $K\asymp a$.

## 10. Bounds and local limit with the count included

For $\theta,\phi,\psi\in[-\pi,\pi]$ use $h=X\theta,\ j=Y\phi$ as in Section 5 and put
$$
  H=1+\log\min\{Y,(1-z)^{-1}\},\qquad
  \sigma=\sqrt{aH},\qquad R_1=a\min(1,h^2+j^2).
$$
Use either orientation at the common positive parameters of (27). Let $U_*$ denote its $U$, and define
$$
         D_*(\psi)=U_*(ze^{i\psi},xe^{i\theta},ue^{i\phi})/U_*(z,x,u),
                     \qquad K_*=\partial_w\log U_*.
$$
In particular $K_T=K$. Let $c_{*,k}$ be the $k$th Fourier coefficient of $D_*$ in $\psi$. We claim
$$
 \begin{aligned}
             |D_*|&\le C_0 e^{-c_0 R_1-c_0\sigma^2\psi^2},\\
    |(\partial_\psi-iK_*)D_*|&\le C_0\sigma e^{-c_0 R_1-c_0\sigma^2\psi^2}
 \end{aligned}                                                              \tag{29}
$$
when $|h|+|j|+|\psi|\le c_1/Y$ and $z\ge1/2$. For the whole torus we will use the following consequences:
$$
 \begin{aligned}
   \sup_k |c_{*,k}|&\le C_0\sigma^{-1}e^{-c_0 R_1},\\
   \sum_k |c_{*,k}|&\le C_0 e^{-c_0 R_1},\\
   \sum_{|k-K_*|>A_0\sigma}|c_{*,k}|
              &\le C_0 A_0^{-1/2}e^{-c_0 R_1}\qquad (A_0\ge1).                \tag{30}
 \end{aligned}
$$

Here are details. The rectangle proof of (19) gives the bound with exponent $-c_0 a\min(1,h^2+j^2+\psi^2)$ for both orientations. In the logarithmic series of $V$ each derivative in $w$ costs a factor $k$, so the second logarithmic derivatives are $O(a)$ with at most one count derivative and $O(aH)$ with two. In the latter case sum $z^{k-1}e^{-c_0 k/Y}/k$ as in (12), splitting at $\min\{Y,(1-z)^{-1}\}$. Third derivatives are $O(a)$ for $z<1/2$, and $O(aY)$ for $z\ge1/2$. In that last range $Y=O((\log a)^3)$ by (25).

For $z<1/2$, $H$ stays bounded, and the proof of (20) with $p=0,1$ gives (29) on the entire torus with $\sigma\asymp\sqrt a$. For $z\ge1/2$ it remains to gain a factor $H$ for the quadratic loss in $\psi$. In the indicated neighborhood take sites with
$$
                    0\le v'/X\le 1,\qquad 1\le i\le Y .
$$
Here $v'$ is the exponent of $x$. With $p_0=zx^{v'}u^i$, the negative log modulus of the normalized factor is
$$
        \tfrac12\log\left(1+
           \frac{2p_0(1-\cos(\psi+v'\theta+i\phi))}{(1-p_0)^2}\right).
$$
It dominates a constant times $p_0(\psi+v'\theta+i\phi)^2/(1-p_0)^2$, since $1-p_0\gtrsim1/Y$ there and the phase is $O(1/Y)$. The sum of $p_0/(1-p_0)^2$ over these sites is $\gtrsim aH$. For example use disjoint dyadic squares with $v'/X,i/Y\in[r_0,2r_0)$, for scales between $\max(2/Y,1-z)$ and $1/2$. Each contributes at least $c_0XY$ by counting its lattice points. A fixed subrectangle supplies the constant when only boundedly many scales occur. The spatial square cost is $O(a(h^2+j^2))$ by the second derivative bound. Use $(\psi+b')^2\ge\psi^2/2-(b')^2$ and combine a small multiple of this estimate with the rectangle bound. This gives the first line of (29), since $\log J$ costs $O(D(h^2+j^2+\psi^2))$ near zero. The centered first log derivative is bounded by
$C_0 a(|h|+|j|+H|\psi|)$, giving the second line by absorbing scaled powers.

For $z\ge1/2$ outside this neighborhood, half the rectangle loss absorbs every polynomial in $a$, since $a/Y^2\gtrsim a/(\log a)^6$. To differentiate, inside a fixed small neighborhood use the log derivative bounds just given. Outside the fixed neighborhood, where the loss is of order $a$, use (8) and polynomial differentiation as for (20). Thus both integrals in $\psi$ needed for (30) have negligible tails even after factoring out $e^{-c_0 R_1}$ with a smaller constant. The first bound in (30) follows by integration, and the other two by Parseval and Cauchy-Schwarz using the weight $1+(k-K_*)^2/\sigma^2$.

For the target, on the scales
$$
                     (\sqrt a\,h,\sqrt a\,j,\sigma\psi)
$$
the function $D_T$ after removal of its linear phase has, along a further subsequence, the characteristic function of a centered Gaussian as its limit, with positive definite covariance matrix. Indeed the scaled log Hessians are bounded by the derivative estimates. The lower bound on the quadratic loss in (29) bounds the eigenvalues away from zero, also in the $z<1/2$ case. Take a convergent subsequence and use the third derivative bounds, which cost $o(a^{3/2})$. This argument uses the analytic logarithm only near zero. The tails in the three scaled variables are integrable uniformly in the limit by (29) and the bounds outside its neighborhood.

## 11. The count left for the scalar factor

We analyze the sum in (5) at the target minimizer. Define
$$
       \Lambda=(-L''(N))^{-1/2},\qquad R_2=\min\{\sigma,\Lambda\}.
$$
We claim that
$$
 \begin{gathered}
         R_2\to\infty,\qquad R_2=o(\min\{N,X\}),\\
       -L''(P)\asymp\Lambda^{-2},\qquad
       R_2|\partial_s L'(P)|\lesssim\sqrt X
              \quad\text{for } |P-N|\le A_0 R_2                              \tag{31}
 \end{gathered}
$$
for every fixed $A_0$. In these scalar estimates $P$ is a real number.

To see that $N\to\infty$, compare $L'(N)$ with the integrals of its decreasing summand on $[0,d]$ and $[1,d+1]$. Using (27) gives
$$
       z=\frac{1-e^{-sN'/X}}{1-e^{-s(N'+d)/X}}\quad
                          \text{for some }N'\in[N,N+1].
$$
Thus $N'\gtrsim zX\to\infty$. For any $P\to\infty$, integration of the positive decreasing summands of $-L''(P)$ gives
$$
                -L''(P)\asymp\frac1{X(e^{sP/X}-1)} .
$$
Indeed the integral from zero to $d$ is $s/X$ times the difference of $(e^{sP/X}-1)^{-1}$ and $(e^{s(P+d)/X}-1)^{-1}$. The second is smaller by a factor at most $e^{-sd/X}$, and shifting the endpoints by one affects the first by a factor tending to one. Consequently if $N\le X$ then $\Lambda\asymp\sqrt N$, and for $N>X$ use $\sigma=O(\sqrt{a\log a})=o(X)$. This proves the first line of (31) and the curvature bound. For the last statement differentiate $L'$ in $s$. The function
$$
                    (e^y-1)^{-1}-y e^y(e^y-1)^{-2}
$$
is bounded at zero and $O((1+y)e^{-y})$ for $y\ge1$. Summing with the factor $1/X$ gives $|\partial_s L'(P)|\le C_0(1+P/X)e^{-sP/X}$, which proves (31) by $R_2\le\Lambda$. Also $|\partial_s^2 L(P)|\le C_0 X$ for all $P\ge0$ by the series proof of (13).

Use
$$
            A_k=\exp\{L(b-k)-L(N)-(k-K)w\},\qquad 0\le k\le b .
$$
By (31) this is bounded below by a positive constant for $|k-K|\le R_2$ and is always at most one. If $\Lambda\le\sigma$, concavity and the curvature estimate on $[K-\Lambda,K+\Lambda]$ give
$$
                   A_k\le C_0 e^{-c_0|k-K|/\Lambda} .                        \tag{32}
$$
Indeed the outward slopes of the logarithm at the two endpoints are at most $-c_0/\Lambda$.

Divide the target coefficient by $\exp(\mathcal A_T)\Delta(x,u)$, taking (26) at the minimum. Formula (5) gives $\sum_{k=0}^b A_k I_k$, where
$$
 I_k=\int_{[-\pi,\pi]^2}
    \frac{\Delta(x',u')}{\Delta(x,u)}e^{-ia(h+j)}
             c_{T,k}\frac{G_d(b-k;x')}{G_d(b-k;x)}
                                \frac{d\theta\,d\phi}{(2\pi)^2}.             \tag{33}
$$
These integrals are real by conjugate symmetry. On each range $|k-K|\le A_0 R_2$ for fixed $A_0$ they satisfy
$$
                  I_k\asymp_{A_0} (XYa\sigma)^{-1}                          \tag{34}
$$
with a positive lower bound along the chosen subsequence.

For clarity insert the $\psi$ integral defining $c_{T,k}$ in (33). The Gaussian polynomial ratio contributes a phase
$\exp(-ih\partial_s L(N))$ up to $o(1)$ on bounded scaled variables. The error is $O(Xh^2+\sqrt X |h|)$ by (31) and the variance argument in (22), and $X=o(a)$. Now (27) cancels the spatial linear phases. The remaining count phase is $\exp(-i(k-K)\psi)$. After multiplication by $XYa\sigma$, the three-angle integral thus tends along any subsequence with $(k-K)/\sigma\to v_0$ to the Gaussian density of Section 10 at $(0,0,v_0)$. In particular the limit is strictly positive. To justify integration, the scalar polynomial ratio has modulus at most one. The ratio of alternants tends to one at bounded scaled phases, is bounded for $h^2+j^2\le1$, and is at most polynomial in $a$ elsewhere. The bounds after (29) give uniformly negligible tails. Compactness of $|v_0|\le A_0$ proves (34).

The sum over $|k-K|\le R_2$ therefore contributes at least $c_0 R_2/(XYa\sigma)$. For each larger fixed $A_0$ all terms through $A_0 R_2$ are eventually positive. If $\Lambda\le\sigma$, use (32) and the first line of (30) to bound the absolute tail beyond $A_0 R_2$ by $C_0 e^{-c_0 A_0}R_2/(XYa\sigma)$. If $\Lambda>\sigma$, use the third line of (30) for the bound $C_0 A_0^{-1/2}/(XYa)$. Both estimates integrate $e^{-c_0 R_1}$ with the alternant ratio at cost $O(1/(XYa))$. Choose $A_0$ large and then take the sequence sufficiently far. This proves
$$
                  T\gtrsim e^{\mathcal A_T}\Delta(x,u)
                                  \frac{R_2}{XYa\sigma} .                     \tag{35}
$$

For the source, retain the **target** scalar normalization and the same parameters. For $0\le k\le a$ the source scalar polynomial satisfies
$$
    |G_{d+g}(a-k;x')|\le G_{d+g}(a-k;x)
              \le G_d(b-k;x)\exp(C_0g e^{-c_0 a/X}).
$$
Increase the first argument from $a-k$ to $b-k$ and use the last $g$ factors of the product for the bound. Thus its normalized weight is bounded by $A_k e^{o(g)}$. If $\Lambda\le\sigma$ use (32) and the first line of (30) for the source. Otherwise use the second line of (30). No centering of the source at the target mean is required. This gives
$$
           S\lesssim e^{\mathcal A_T}\Delta(x,u)
                         \frac{R_2}{XYa\sigma}\frac{U_S}{U_T}e^{o(g)} .         \tag{36}
$$
The real product $V$ changes in logarithm by $O(g zY e^{-c_0 a/X})=o(g)$ since $zY\asymp a/X$. The changes in $J$ use Section 9 and the one-box comparison (7). Therefore
$$
           \frac{U_T}{U_S}
              =\frac{F_{\beta^+}}{F_\beta}(zH_{d+1})^l e^{o(l)}
              \ge (c_0 a/D)^l e^{o(l)} .
$$
Since $D=o(a)$, (35)–(36) prove Proposition 5. Every original subsequence had a further subsequence with the required limits. $\square$

## 12. Removing the first three row restrictions

Suppose Corollary 2 is false. There would be a sequence of failures with $a\to\infty$ and
$$
          D=o\left(\min\left\{a,\max\left((Bq)^{1/3},
                          a/(\log a)^{2/3}\right)\right\}\right).
$$
In particular $r,g\le D=o(a)$, and $\ell(\lambda)=a-o(a)$ because each missing row below the third costs $r$. The [second-row theorem](../quadratic-second/Second.md#1-result-and-outline) gives $B=o(a^2)$. The [height estimate, Lemma 3](../tail-prefix/Prefix.md#2-two-previous-estimates-and-a-short-initial-sum) gives $\ell(\lambda)\le(1+o(1))\max\{q,\lceil\sqrt{2B}\rceil\}$, so $q\ge(1-o(1))a$. Thus eventually $q>r$.

Since $p=\sum_{i\ge3}\lambda_i\le q+ar+D=o(a^2)$, the first row satisfies $A\sim a^2$. The [first-row estimate](../binary-minors/Minors.md#1-the-first-row) now gives $p<a^{9/5}(\log a)^5$. By [redistribution](../redistribution/Comparison.md#1-the-proposed-bound), $B+p>a^2/(10^7\log a)^2$. Consequently
$$
       B\gtrsim a^2/(\log a)^2,\qquad q\le p=o(B),\qquad
       M\sim B,\qquad Q\sim q,\qquad
       W=(MQ)^{1/3}\gtrsim a/(\log a)^{2/3}.
$$
Thus $D=o(\min(a,W))$. If $W/a\to0$ on a subsequence, $Q/W\to\infty$ and $M/Q\to\infty$, so Theorem 1 excludes that subsequence. Otherwise $W\gtrsim a$ and Proposition 5 applies, since eventually $M\ge a^2/(\log a)^3$. This contradiction proves (3). $\square$

The two analytic results use the exact mixed character formula and do not depend on any asymptotic Foulkes comparison. Corollary 2 uses the indicated earlier drafts. In particular the height estimate used here depends on the results preceding this note, and does not require Corollary 2.
