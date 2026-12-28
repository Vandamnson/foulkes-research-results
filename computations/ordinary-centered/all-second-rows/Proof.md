# Successive Foulkes differences at every legal second row

Research draft, 28 December 2026. Work over the complex numbers, with the usual characteristic-zero consequence by scalar extension. Byline left blank for review. Independent mathematical review and formal verification are pending.

## 1. Statement

Let $b>a\ge2$ and put
$$
       \lambda_n=(an-B-p,B,\nu),\qquad p=|\nu|,\qquad
       D_n=[s_{\lambda_n}]\,(h_n[h_a]-h_a[h_n]),\qquad I_b=D_b-D_{b-1}.
$$
Assume $\lambda_{b-1}$ is a partition. In passing from order $b-1$ to $b$ we add $a$ boxes to the first row, keeping everything else fixed.

**Theorem.** There are absolute constants $\epsilon>0$ and $a_0$ such that
$$
                     \boxed{\qquad a\ge a_0,\quad p\le\epsilon a
                                     \quad\Longrightarrow\quad I_b\ge0 .\qquad} \tag{1}
$$
There is no further upper bound on $B$ or $b$. If $\nu$ is empty or a column, $I_b=0$. Otherwise put
$$
 \begin{aligned}
 H_2(X)&=\sum_{i\ge2}h_i(X),\qquad
 M_{\rho,m}=[s_\nu]\, h_m[H_2(X)]\prod_{i\ge1} s_{\rho_i}[h_i(X)],\\
 E_\rho&=|\rho_1|+\sum_i\sum_{j\ge1}(j-1)(\rho_i)_j,\qquad
 B_* = b+\min_{M_{\rho,m}>0}(E_\rho-m),
 \end{aligned}
$$
using finite lists of nonempty shapes indexed by sizes $i$ (other entries empty) and $m\ge1$. We also have
$$
                  I_b>0\quad\Longleftrightarrow\quad
                  B\ge B_*\quad\text{and}\quad(\nu,B)\ne((2),b).              \tag{2}
$$
At the first value $B=B_*$ the increment is the sum of the multiplicities attaining the minimum. [Section 7](#7-the-first-legal-label-and-ordinary-strictness) supplies the comparison at the first legal label and deduces an exact strictness rule for $D_b$ itself.

For example, let $\nu=(2^k)$ with $1\le k=o(a)$ and let $B$ tend to infinity with $a$. On the interval of legal orders $n\ge a$, the difference $D_n$ is eventually strictly increasing up to order $B+k$, except for the step $n=B$ if $k=1$. Above $B+k$ it is constant. Only steps with legal preceding labels are meant. Indeed $h_k[h_2]$ has type $(2^k)$ once, so $B_*=b-k$. It can happen that the interval of strict increase is empty.

This strengthens the [successive-order comparison](../successive-orders/Proof.md), called **S**, for small enough transverse area by including arbitrary second rows. That draft retains the explicit fraction $1/64$ for $(B-b)_+=o(a^2)$, as well as finite tests. In particular (1) includes the sublinear-area question of [Liu, Section 9](https://hexagonmath.org/pdf/2612.06971v1#page=26). No numerical values for $\epsilon,a_0$ are claimed here. The unrestricted ordinary conjecture remains open in this work.

### 1.1. Reduction and the issue with a large order

If the theorem fails for every choice of the constants, select a sequence $a\to\infty$, $p=o(a)$ violating at least one assertion. Columns and empty shapes are settled by [S, Section 4](../successive-orders/Proof.md#4-exact-interpolation-of-the-increment). By its Theorem 1 we may pass to a subsequence with
$$
                 \nu_1\ge2,\qquad K=B-b\ge c a^2                             \tag{3}
$$
for some $c>0$. Removing a horizontal two-strip and using the remaining shape at size one gives $B_*\le b+p+\binom p2$. Thus it suffices to prove $I_b>0$ in (3).

We use [C, the logarithmic comparison](../binary-asymptotics/Connected.md) and [G, the binary estimates](../binary-asymptotics/Growing-tails.md). Their comparison of the two orientations detects small differences even for consecutive inner and outer orders. Here we must take a further difference. On a circle of radius $r$ the extra factor can be as small as
$$
                    r^b\,\frac{1-r^a}{1-r^{a+b}} .
$$
At $r=1$ read the quotient as $a/(a+b)$. This can be smaller than every inverse power of $a$. To retain it, we vary $q^b$ as a complex parameter on the main arc, and use exact differences of finite Gaussian polynomials and geometric sums off that arc. Near the center we keep the displacement of the center itself in the integral.

## 2. Binary characters and the small arc

Set $E(X)=\prod_{x\in X}(1-x)$, and define
$$
 \begin{aligned}
 U_n(q)&=[s_\nu(X)]\, E(X)E(X/q)\,h_n[h_a]\,(1,q,X),\\
 V_n(q)&=[s_\nu(X)]\, E(X)E(X/q)\,h_a[h_n]\,(1,q,X),\qquad
 A_n=U_n-V_n.
 \end{aligned}
$$
The Weyl determinant gives $D_n=[q^B]\,(1-q) A_n(q)$. These Laurent polynomials have real coefficients and are symmetric about $(an-p)/2$, by interchanging the two binary letters before specializing. In particular we can integrate the centered versions as real even functions on the unit circle.

Use $q=e^{-w}$, $w=t-i\theta$, $r=e^{-t}$ and
$$
 \begin{gathered}
 N=a+b,\quad M=\min(N,1/t),\qquad
 0\le t\le C_*/\sqrt K,\qquad |w-t|\le c_0/M,\\
 u=q^a,\quad v=q^b,\quad
 \alpha=1-u,\quad\beta=1-v,\quad\gamma=1-uv,\quad
 T=\frac{\alpha\beta}{(1-q)\gamma},\qquad
 \delta=\frac{(1-q)(u-v)}{\alpha\beta},\\
 G_{a,b}(q)=\prod_{j=1}^a\frac{1-q^{b+j}}{1-q^j},\qquad
 f=\dim[\nu],\quad
 J=\binom p2\left(1+\frac{\chi^\nu((12))}{f}\right).
 \end{gathered}
$$
Values at zero are read by continuity, and $1/0=\infty$. We choose $C_*$ sufficiently large and fixed. All constants can depend on $c,C_*$. We decrease $c_0>0$ by fixed factors when necessary. In (3), $t=O(1/a)$, so $\min(a,1/t)\asymp a$ and $M\gtrsim a$. The standard geometric sums satisfy
$$
       |(1-q^k)/(1-q)|\asymp \min(k,1/t)\quad(1\le k\le N).
$$
Indeed for $kt\le1$ the scaled argument $kw$ is in a fixed thin neighborhood of $[0,1]$ and for $kt>1$ the modulus of $q^k$ is bounded below one. Thus $|T|\asymp a$ and $|\alpha/\gamma|\asymp a/M$. Also $J\gtrsim1$ since the positive eigenspaces of all transpositions span $[\nu]$ for a noncolumn.

The local estimates [C, (2) and Sections 2–3](../binary-asymptotics/Connected.md#1-what-to-estimate) in this notation are
$$
 \begin{aligned}
 U_b&=\frac{f}{p!}G_{a,b}T^p e^{P_b},&
 V_b&=U_b e^{-\Delta_b},\\
        |P_b|&\lesssim p^2/a,&
                \Delta_b&=J\delta(1+O(p/a)).
 \end{aligned}                                                               \tag{4}
$$
They hold analytically on the stated disk, with real logs at its center. For $b-1$ use the same formulas with that order, and $\Delta_a=0$. The restriction $b\le a^2$ in C was used to discard a global prefactor in a circle estimate. The local proof uses the bounds just given. We detail the extension needed to compare the two neighboring values in Section 3. Section 4 replaces the global estimate.

Set $F_b=1-e^{-\Delta_b}$. At the real point,
$$
          \delta(r)\asymp\frac1a\,\frac{1-r^{b-a}}{1-r^b},
          \qquad F_b(r)\asymp\min(1,J\delta(r))\gtrsim a^{-2}.                \tag{5}
$$
Indeed $r^a$ is bounded below, and the second quotient is at least $(b-a)/b\ge1/(a+1)$. On the small disk $\delta(q)/\delta(r)$ is within $1/8$ of one upon reducing $c_0$. This follows by the geometric sum estimates and the logarithmic derivative bound $O(M)$, or by Cauchy's estimate on a slightly wider disk using the same comparisons with the values at $r$. Thus $\Re\Delta_b(q)\ge\Delta_b(r)/2$ for large $a$, and $F_b(q)/F_b(r)$ is bounded above and away from zero in modulus there. The latter follows from $1-e^{-\Re\Delta_b(q)}$ and $|1-e^{-\Delta_b(q)}|\le\min(2,|\Delta_b(q)|)$.

## 3. Varying one order

**Lemma 1.** On a sufficiently small disk as in Section 2 the analytic function
$$
                      H_b(q)=q^{-b}\left(1-\frac{A_{b-1}(q)}{A_b(q)}\right)
$$
satisfies
$$
                |H_b(q)|\lesssim a/M,\qquad H_b(r)\gtrsim a/M .                 \tag{6}
$$
If $b\ge2a$ one has there
$$
                            H_b(q)=\alpha/\gamma+o(a/M).                     \tag{7}
$$
The lower bound in (6) is a real inequality.

### 3.1. Parameter bounds on the normalized logarithms

For fixed $w\ne0$ in the disk consider an independent parameter $z$ with
$$
                               |z-v|\le c_1 |\beta|.
$$
Use $c_1$ sufficiently small. In the normalized expressions replace $v$ by $z$, hence $\beta$ by $1-z$ and $\gamma$ by $1-uz$. These last quantities are comparable in modulus to $|\beta|$ and $|\gamma|$, since $|\beta|\lesssim|\gamma|$. The geometric factor $T(z)$ remains comparable to $a$ in modulus. We claim that the normalized log $P_b$ and the log difference $\Delta_b$ at the two endpoints $v,v/q$ can be evaluated by analytic functions $P(z),D(z)$ on this disk with
$$
                  |P(z)|\lesssim p^2/a,\qquad |D(z)|\lesssim J/a .             \tag{8}
$$
For the second function it suffices to extend the log difference **after subtracting its scalar on the sign representation**.

Here are the details verifying the use of C. In its labeled expansion, the ordinary blocks of size $n=kh$ have weights given by [C, (3)](../binary-asymptotics/Connected.md#21-block-weights), using either orientation. The factors
$$
 \frac{1-q}{1-q^k}\frac{1-y^k q^{-k(h-1)}}{1-y},
                       \qquad y=u\ \text{or}\ z,
$$
are bounded by $C^n$ for $n\le p$. Indeed $|y|$ is bounded, $|(1-q)/(1-q^k)|\lesssim 1/k$ by $p=o(a)$, and $|1-q^{-k(h-1)}|\lesssim k h |1-q|$. The last bound is divided by at least a constant times $a|1-q|$ in the displayed factors. Thus each ordinary block on a given support has norm at most $n! C^n a^{1-n}$, summing over factorizations and markings. Ordinary singletons are one. The two cross factors have block weights bounded by $n! C^n a^{-n}$. For the scalar interaction estimates of [C, Section 2.2](../binary-asymptotics/Connected.md#22-scalar-interactions-among-marks), on $|\xi|\le c_2 a$ we have
$$
       |q^{-\xi}-1|\lesssim c_2 a |1-q|.
$$
The fractions multiplying this difference have denominators $1-u,1-z,1-uz$. Taking $c_2$ small gives the same convergent logarithms and the same bound $n!(C/a)^{n-1}$ on interactions by Cauchy estimates for their finite differences.

For precision, these are exactly the individual bounds needed in [C, Section 3](../binary-asymptotics/Connected.md#3-controlling-the-logarithm). Mark ordinary blocks and interactions of size $n$ by an auxiliary power $s^{n-1}$ and cross blocks by $s^n$. The connected-set bound there on each support of size $n\ge2$ is $n! C^n(|s|/a)^{n-1}$, and is $C|s|/a$ at size one. Indeed on $n$ labels at radius $c_3 a/n$ the sum of the absolute weights over all block and interaction choices is at most $\exp(O(n))$ by the product bound, and a connected choice needs total power at least $n-1$. Scaling down gives the stated estimate. Taking $|s|\le c_4 a/p$ with $c_4$ small, the sum over supports containing one given label, weighted by $2^{n-1}$, is below $1/2$. The successive deletion argument of C, (8), now gives analytic logarithms of norm $O(p)$ on this disk. It is uniform in $z$, since each deletion uses only the geometric inverse series on this ball.

Their degree-$l$ coefficients have norm at most $Cp(Cp/a)^l$ and support on permutations expressible by at most $l$ transpositions. This follows by Cauchy and by the support of each block product in the formal logarithm. The constant coefficients vanish. Summing at $s=1$ proves the first bound of (8). Applying normalized trace minus sign to the difference of these logarithms costs at most $lJ/\binom p2$ times the norm at degree $l$, by the unitary telescoping estimate [G, (6)](../binary-asymptotics/Growing-tails.md#3-binary-extraction-for-the-remaining-range). Summing gives the second bound of (8). At both endpoints the sign difference vanishes by column cancellation, first on the real radius where the logs are real, then by analyticity. Thus these functions have precisely the required endpoint values. The sharper relative estimate for $\Delta_b$ in (4) at an integer order uses the additional orientation subtraction of C, (9)–(10), and its explicit first-order term. That argument uses $p=o(a)$ and the local geometric estimates above, without a restriction on $N$.

### 3.2. The size and sign of the step

We have $|v/q-v|\lesssim |v||\beta|/M$. Cauchy's estimate applied to (8) and to the geometric factor gives
$$
 \begin{aligned}
 P_{b-1}-P_b&=O\left(\frac{p^2 |v|}{aM}\right),\qquad
 \Delta_{b-1}-\Delta_b=O\left(\frac{J|v|}{aM}\right),\\
                    T(v/q)/T(v)&=1+O(|v|/M).
 \end{aligned}
$$
These also hold at $w=0$ by continuity. Consequently
$$
          \frac{U_{b-1}}{U_b}=
                   \frac{\beta}{\gamma}\big(1+o(a|v|/M)\big),                 \tag{9}
$$
using the Gaussian ratio and $p=o(a)$.

If $b\ge2a$, $\Delta_b(r)\asymp J/a$, so on the disk $F_{b-1}/F_b=1+O(|v|/M)$. Indeed the change in the exponential is bounded by $C\Delta_b(r)e^{-c_5\Delta_b(r)}|v|/M$ by integrating along the segment between the two logarithms. Equation (9) and $1-\beta/\gamma=v\alpha/\gamma$ prove (7). This also gives (6).

If $a<b<2a$, $M\asymp a$ and $|v|$ is bounded below. At $r$ the function $\delta$ is increasing in the order since $(u-v)/(1-v)$ increases as $v$ decreases, with the continuous interpretation at $r=1$. Hence (4) gives $\Delta_{b-1}(r)\le(1+o(1))\Delta_b(r)$. Concavity of $1-e^{-x}$ for $x\ge0$ yields $F_{b-1}(r)/F_b(r)\le1+o(1)$, including the zero value at $b-1=a$. The ratio stays bounded in modulus on the disk by Section 2. At $r$ the Gaussian ratio is bounded below one by a fixed margin since $v\alpha/\gamma\gtrsim1$. Equations (4), (9) prove (6), finishing the lemma. $\square$

## 4. Keeping the small step on the rest of the circle

All estimates here hold for $\eta_0/M\le|\theta|\le\pi$, for any fixed $\eta_0>0$. We first give a Gaussian polynomial estimate with decay on the **scaled** circle. This lets us integrate with no restriction on the size of $M$ relative to $a$.

**Lemma 2.** If $a-p-1\le l\le a$ and $b-p-1\le n\le b$, then
$$
          |G_{l,n}(q)|/G_{l,n}(r)
                 \lesssim e^{-c_6 a}(1+M|\theta|)^{-8}.                     \tag{10}
$$

**Proof.** Throughout, $\min(n,1/t)\asymp M$, $l\asymp a$. We use the elementary estimate from [G, Section 5](../binary-asymptotics/Growing-tails.md#5-bounds-for-the-gaussian-polynomial). For a consecutive block of $h\asymp M$ integers,
$$
       \min_\psi\sum_j\sin^2((\psi+j\theta)/2)
               =\frac{h-|\sum_j e^{ij\theta}|}{2}\gtrsim M .
$$
Indeed for $h|\theta|$ bounded this follows from the strict bound below one for $|\sin(x/2)/(x/2)|$ on compact subintervals of $x>0$, and for $h|\theta|$ large from the geometric sum.

Suppose first $M\le a^4$. Take independent Bernoulli variables for $0\le j<l+n$ with odds
$$
                       r^j \xi,\qquad
            \xi=r^{1-l}\frac{1-r^l}{1-r^{n+1}} .
$$
Their sum has a mode at $l$ by the consecutive coefficient ratio in G, Section 5. The mean is at most $\xi\sum_j r^j\lesssim a$, since $\xi\asymp a/M$. Markov's inequality puts at least half the mass on $O(a)$ integers, so the probability at $l$ is at least $c_7/a$, even for unbounded $n$. Extracting the coefficient of degree $l$ in $\prod_j(1+yq^j)$ on $|y|=\xi$ gives
$$
 \frac{|G_{l,n}(q)|}{G_{l,n}(r)}
 \lesssim a\max_\psi
   \exp\left(-2\sum_j d_j(1-d_j)\sin^2((\psi+j\theta)/2)\right)
$$
with success probabilities $d_j$. On a block of length $\lfloor M/5\rfloor$ starting at $l-1$ we have $d_j(1-d_j)\asymp a/M$. The last display is $O(a)e^{-c_8 a}$, which proves (10) on this range of $M$ by decreasing the exponential constant.

Now take $M>a^4$. Write $S_n(q)=\sum_{j=0}^n q^j$. We have $S_n(r)\asymp M$ and
$$
             \omega=\frac{|S_n(q)|}{S_n(r)}
                \le\min\left(1-c_9,\frac{C}{M|\theta|}\right).
$$
For the first bound apply the sine estimate to the first $\lfloor M/5\rfloor$ terms, where $r^j\gtrsim1$, after rotating the sum to the positive real axis. For the second use $|1-q|\gtrsim|\theta|$.

Expand $G_{l,n}=h_l[1+q+\cdots+q^n]$ as a cycle average over $S_l$. The identity permutation gives $G_{l,n}(r)\ge S_n(r)^l/l!$. At $q$ each cycle of length $k\ge2$ contributes at most $S_n(r)$ in modulus. A permutation moving $s$ letters has at most $s/2$ such cycles and there are at most $l^s$ choices. Hence
$$
        |G_{l,n}(q)|/G_{l,n}(r)
              \le \sum_{s=0}^l (Cl/\sqrt M)^s \omega^{l-s}.
$$
For $s\le l/2$ keep eight powers of $\omega$ for the scaled decay and use the strict bound on the remaining powers. For $s>l/2$ use $Cl/\sqrt M\le M^{-1/5}$ for large $a$. The sum then has the asserted bound even at $|\theta|=\pi$. $\square$

**Lemma 3.** With $U=U_b(r)$, one has
$$
 \begin{aligned}
   |A_b(q)|+|A_{b-1}(q)|&\lesssim U e^{-c_{10}a}(1+M|\theta|)^{-8},\\
   |q^{-b}(A_b(q)-A_{b-1}(q))|
             &\lesssim \frac aM U e^{-c_{10}a}(1+M|\theta|)^{-8}.             \tag{11}
 \end{aligned}
$$

**Proof.** In [G, Section 4.1](../binary-asymptotics/Growing-tails.md#41-cycle-expansion) keep the Gaussian factors as polynomials. An ordered list of $s$ pairs of positive integers $(k_i,h_i)$ has
$$
                  j=\sum_i k_i,\qquad e+\sum_i k_i h_i=p,\qquad e\ge0 .
$$
Its common scalar in both orientations and at both orders is
$$
          \frac{[s_\nu]\,E_e\prod_i h_{h_i}(X^{k_i})}{s!\prod_i k_i},
$$
where $E_e$ is the homogeneous part of $E(X)E(X/q)$ of degree $e$. Its modulus is at most $f(e+1)\exp(te)/s!$ by the power sum expansion and $|\chi^\nu|\le f$. In $U_b,V_b$ respectively the remaining factors are
$$
               G_{a,b-j}(q)\prod_i S_{a-h_i}(q^{k_i}),\qquad
               G_{a-j,b}(q)\prod_i S_{b-h_i}(q^{k_i}).                       \tag{12}
$$
The geometric sums are bounded by $a$ and $CM$, respectively. At $r$ the target Gaussian is at most $G_{a,b}(r)$, and the source ratio satisfies
$$
 \frac{G_{a-j,b}(r)}{G_{a,b}(r)}=
       \prod_{i=0}^{j-1}\frac{1-r^{a-i}}{1-r^{N-i}}
                       \le(Ca/M)^j .
$$
Thus (10), $j\ge s$ and $a/M\lesssim1$ give a bound of
$$
          C^p a^s G_{a,b}(r)e^{-c_6a}(1+M|\theta|)^{-8}                      \tag{13}
$$
for each of (12) and for their versions at $b-1$.

For the second line of (11), subtract the two orders **within each orientation**. In the target the Gaussian difference divided by $q^b$ is $q^{-j}G_{a-1,b-j}$ by the Gaussian recurrence. Here $r^{-j}\lesssim1$ and we gain a factor $Ca/M$ in (13) by decreasing the first index. In the source the Gaussian difference divided by $q^b$ is $G_{a-j-1,b}$, giving the same gain when multiplied by the full product at $b$. The remaining term has Gaussian $G_{a-j,b-1}$ times a product difference. Telescoping, each summand replaces one geometric sum by
$$
                        q^{k_i(b-h_i)-b},
$$
after dividing by $q^b$. Its modulus is at most $\exp(t p)$. We gain a factor $1/M$ in the original product bound, with at most $p$ summands. This gives (13) times $O(a/M)$ in each orientation, without a factor $r^{-b}$ in the bound.

Finally for $d=p-s$ there are at most $\binom p d 2^d$ lists, since $e+\sum_i(k_i h_i-1)=d$, with at most $2^w$ factorizations of $w+1$. We have $p!/s!\le p^d$ and $T(r)\asymp a$. Relative to $(f/p!)G_{a,b}(r) T(r)^p$, the count and the scalar weights therefore cost at most
$$
          C^p\sum_{d=0}^p\binom p d (2p/a)^d=\exp(O(p)).
$$
By (4), replacing this normalization by $U_b(r)$ costs $\exp(O(p^2/a))$. Both losses are $\exp(o(a))$, proving (11). $\square$

## 5. Extracting the increment off center

Define
$$
     \mu(t)=-\partial_t\log U_b(e^{-t}),\qquad
     \sigma(t)^2=\partial_t^2\log U_b(e^{-t}),\qquad S=\sigma(0).
$$
The values of $U_b$ on this real interval are positive by (4). As in [C, Section 4](../binary-asymptotics/Connected.md#4-the-modified-saddle),
$$
 \begin{aligned}
      \mu(0)&=(ab-p)/2,\qquad \sigma^2\asymp a M^2,\\
      U_b(q)/U_b(r)&=\exp(i\mu\theta-\sigma^2\theta^2/2+O(aM^3|\theta|^3)),
                  \qquad |\theta|\le\eta_0/M.                               \tag{14}
 \end{aligned}
$$
Indeed the first identity follows from symmetry. For the Gaussian polynomial the estimates are [G, (14)](../binary-asymptotics/Growing-tails.md#5-bounds-for-the-gaussian-polynomial), with $\min(a,1/t)\asymp a$. The remaining terms of the logarithm in (4) contribute $O(pM^j)$ in derivative order $1\le j\le3$ by Cauchy on smaller disks, using $|P_b|\lesssim p^2/a$ and $|T|\asymp a$. This gives (14), including the positive variance bound even though individual coefficients of $U_b$ need not be positive.

Fix $\eta_0$ small enough that the modulus in (14) is bounded by $\exp(-c_{11}\sigma^2\theta^2)$. Throughout the arc
$$
                  q^{-b}(A_b-A_{b-1})=U_b F_b H_b .
$$
Both $F_b(q)/F_b(r)$ and $H_b(q)/H_b(r)$ are bounded on the disk of Section 3, by (5)–(6) and the complex bounds there. Hence each is $1+O(M|\theta|)$ on this arc by Cauchy, in particular $1+o(1)$ for bounded $z=\sigma\theta$.

Put $x=(ab-p)/2-B$. Legality gives $x\ge a/2$. First assume $x>S/2$. Choose $t>0$ with $\mu(t)=K=B-b$. At zero the excess over $K$ is $x+b$. At $t=C_*/\sqrt K$ the Gaussian mean is at most
$$
         \sum_{j\ge1}\frac{j}{e^{jt}-1}\le C/t^2
$$
by the integral test, and the difference of the means is $O(pM)=o(K)$ by (3). Choosing $C_*$ large gives $\mu(t)<K$ at that endpoint for large $a$. Strict decrease and continuity give the required saddle. At this point $t\sigma(t)\gtrsim1$. Indeed, if $tN\le1$, integrate $\sigma^2\asymp aN^2$ from zero to $t$ and use $x+b>S/2$ with $S\asymp\sqrt a\,N$. Otherwise $tM=1$.

We extract degree $K$ from $(1-q)q^{-b}(A_b-A_{b-1})$ on this circle. On bounded $z$ we have
$$
       \frac{1-q}{1-r}=1-\frac{i r z}{(1-r)\sigma}+o(1),
$$
with bounded linear coefficient. The integrand after removing the real amplitude and the Cauchy factor $r^{-K}$ is dominated on the small arc by $C(1+|z|)e^{-c_{11}z^2}$. Its phase from the mean cancels the extraction phase, and the displayed odd term integrates to zero against the limiting Gaussian.

On the remaining arc, $|1-q|\le C(1+M|\theta|)/M$. Equation (11) bounds the absolute integral, without $r^{-K}$, by
$$
             C U_b(r)(a/M)e^{-c_{10}a} M^{-2}.
$$
This is negligible since $(1-r)/\sigma\gtrsim1/(a M^2)$, $F_b(r)\gtrsim a^{-2}$ and $H_b(r)\gtrsim a/M$. Thus
$$
         I_b=\frac{r^{-K}(1-r)U_b(r)F_b(r)H_b(r)}
                        {\sqrt{2\pi}\,\sigma}\,(1+o(1))>0 .                 \tag{15}
$$

## 6. At the moving center

It remains to take $a/2\le x\le S/2$. Use $t=0$, so $M=N$, and write
$$
 \mathcal B_n(\theta)=e^{-i(an-p)\theta/2} A_n(e^{i\theta}),\qquad
        z=S\theta,\qquad w_0=x-a/2+1/2,\qquad y=w_0/S .
$$
Here $w_0\ge1/2$ even at equality of the two old rows, and $0<y\le1/2$. Each $\mathcal B_n$ is real and even. Taking real parts in coefficient extraction, with $q=e^{i\theta}$, gives
$$
 \begin{aligned}
 I_b=\int_{-\pi}^{\pi}\frac{d\theta}{2\pi}\,2\sin(\theta/2)
 \Big(&\sin(yz)(\mathcal B_b-\mathcal B_{b-1})\\
      &+\big(\sin(yz+a\theta/2)-\sin(yz)\big)\mathcal B_b\Big).
 \end{aligned}                                                               \tag{16}
$$
The first line records the change in the centered character. The second line records the movement of the center. We control both terms separately at their own scales.

On bounded $z$,
$$
 \frac{\mathcal B_b}{A_b(1)}=e^{-z^2/2}+o(1),\qquad
 \frac{\mathcal B_b-\mathcal B_{b-1}}{A_b(1)H_b(1)}
                             = e^{-z^2/2}+o(1).                              \tag{17}
$$
The first follows from (14) and the local estimate for $F_b$. For the second, undo the centering of the first term. The resulting difference equals
$$
 e^{i(ab-p)\theta/2}(\mathcal B_b-\mathcal B_{b-1})
            = q^b U_b F_b H_b+(1-e^{ia\theta/2}) A_{b-1}.
$$
Here $b|\theta|\lesssim |z|/\sqrt a$ and $a|\theta|/H_b(1)\lesssim |z|/\sqrt a$ by (6). On the small arc $A_{b-1}=A_b(1-q^b H_b)$, so both normalized expressions in (17) are bounded there by $C(1+|z|)e^{-c_{11} z^2}$.

On the rest of the circle (11) gives bounds of
$$
   C U_b(1)e^{-c_{10}a}(1+N|\theta|)^{-8},\qquad
   C U_b(1)e^{-c_{10}a}(a/N)(1+N|\theta|)^{-7}
$$
for $\mathcal B_b$ and the centered difference, respectively, using $|1-e^{ia\theta/2}|\le a|\theta|/2$. The sine products of (16), including the factor two, are at most $w_0\theta^2$ and $(a/2)\theta^2$ in modulus. Integrating the bounds gains $N^{-3}$. By (5)–(6) and $S\asymp\sqrt a\,N$, the two errors are therefore negligible even relative to $A_b(1)H_b(1)w_0/S^3$ and $A_b(1)a/S^3$, respectively.

On bounded $z$, divide the first sine product by $w_0/S^2$ and the second by $a/(2S^2)$. The results are $z\sin(yz)/y+o(1)$ and $z^2\cos(yz)+o(1)$, uniformly down to $y=0$ by the continuous extension and $a/S=o(1)$. Both products after division are bounded by $z^2$. Using (17) and differentiating the Gaussian Fourier integral gives
$$
 I_b=\frac{A_b(1)e^{-y^2/2}}{\sqrt{2\pi}\,S^3}
          \left\{H_b(1) w_0(1+o(1))+
                          \frac a2(1-y^2+o(1))\right\}>0 .                    \tag{18}
$$
In particular the second contribution stays positive right up to the old center. Equations (15) and (18) cover (3), finishing the proof of (1)–(2) and the first-value assertion. $\square$

## 7. The first legal label and ordinary strictness

**Corollary.** With the constants in the theorem decreased in $\epsilon$ and increased in $a_0$ if necessary, suppose only $\lambda_b$ is a partition. Define $D_n=0$ when its first part would be too small. Then (1)–(2) and the first-value rule still hold. For $b>a$ the ordinary difference $D_b$ is nonnegative, vanishes on columns and the empty transverse shape, and otherwise satisfies
$$
 \begin{gathered}
   B_0=a+1+\min_{M_{\rho,m}>0}(E_\rho-m),\\
   D_b>0\quad\Longleftrightarrow\quad B\ge B_0
                 \quad\text{and}\quad(\nu,b,B)\ne((2),a+1,a+1).
 \end{gathered}
$$
At $B=B_0$ the ordinary difference is the sum of the multiplicities attaining this minimum. This extends the strictness rule of [Linear area, Theorem 1](../linear-area/Area.md#1-results) to all $b>a$.

**Proof.** Again it suffices to preclude failure along $p=o(a)$, $a\to\infty$. If $\lambda_{b-1}$ is illegal but $\lambda_b$ legal then $0\le x<a/2$. Hence $K\ge c a^2$ for large $a$, since $B>(a(b-1)-p)/2$ and $b>a$. For noncolumns, $B>B_*$ by the bound after (3). Retain only the term at $b$ in the real-part calculation (16), replacing the expression in parentheses by
$$
                        \sin((x+1/2)\theta)\mathcal B_b .
$$
The first bound of (11) and the first limit of (17), with the sine product bounded by $(x+1/2)\theta^2$, give
$$
      I_b=D_b=\frac{A_b(1)(x+1/2)}{\sqrt{2\pi}S^3}(1+o(1))>0
$$
because $(x+1/2)/S=o(1)$. Column and empty cases follow by cancellation.

Now sum the extended steps from $a+1$ to $b$. Steps before the first legal label are zero. At order $n$ the threshold is $B_0+n-a-1$. If the label at $a+1$ is illegal, then $B>(a(a+1)-p)/2>B_0$ for large $a$, and strictness holds at the first legal label for noncolumns. Otherwise the first step decides strictness except when $\nu=(2)$ and $B=a+1$. In this exception the next step is positive if present, since its threshold is $a+1$. At $B=B_0$ only the first step can contribute. $\square$

The argument leaves open the general behavior when the transverse area is a large multiple of $a$ or of order $a^2$.
