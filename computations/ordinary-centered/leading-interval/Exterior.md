# The exterior coefficient at a tight bound for distinct sites

Supporting argument for [the interval theorem](Interval.md), pending independent review. We work in its tight case. The number $t\ge3$ is fixed. Use $X_i,Y_i,X,N,\mathcal L,\mathcal C$ as in [Sections 2–3](Interval.md#2-reductions). Here
$$
 N<a,\quad \mathcal C\asymp N,\quad
     X\prod_{i=3}^t Y_i\asymp N,\quad
     X=o(N),\quad X\gtrsim N/(\log N)^2,\quad X_3\to\infty .
$$
Indeed $X_3\to\infty$ since $N/X\to\infty$ and $\rho=1$. Write $\lambda^\circ=(B,\lambda_3,\ldots,\lambda_t)$. We use $v=(v_2,\ldots,v_t)\in\mathbb Z_{\ge0}^{t-1}$ and $|v|=\sum v_i$. On passing to subsequences, assume each $X_i/Y_i$ has a positive limit and each $Y_i$ has a limit in $(0,\infty]$.

## 1. The minimizing prices

Write $p_i=s_i/Y_i$ for $i\ge2$. On positive compact boxes in $s$ the function
$$
         N^{-1}(p\cdot\lambda^\circ+\mathcal L(p))
             \longrightarrow \Phi(s)=\sum_{i=2}^t c_i s_i+
                                      \int(1-s\cdot u)_+\,d\omega(u),
            \qquad c_i=\lim X_i/Y_i                                           \tag{1}
$$
uniformly. The measure is the positive constant $\lim(\prod Y_i)/N$ times a product of Lebesgue measures on unbounded-scale axes and the measures $Y^{-1}\sum_{j\ge0}\delta_{j/Y}$ for finite limits $Y$. This follows by Riemann sums on bounded boxes, passing to a further subsequence for the positive constant. We may take the $Y_i$ equal to the largest $X_i$ in each comparable block as in the main paper. The support of every positive part in (1) lies in a common compact box in $u$.

The limit has a unique minimum $s^*$ in the positive orthant. The bounds in [the main paper (6)](Interval.md#21-a-bound-for-distinct-sites) give compactness. Differentiation of (1) gives
$$
                     c_i=\int_{s^*\cdot u<1}u_i\,d\omega(u).                    \tag{2}
$$
There is no mass on the bounding hyperplane because the first axis is continuous. Thus on each discrete axis the point with that coordinate $1/Y$ and other coordinates zero has cost strictly less than one. To see uniqueness, equality in convexity between two minima requires their sublevel sets at cost one to agree almost everywhere. They then agree on the continuous orthant at discrete coordinates zero, determining all continuous prices. Taking one unit on each discrete axis in turn determines its price as well.

In particular $\Phi(s^*)=\lim \mathcal C/N$. Fix a small closed box $\mathcal D$ about $s^*$ in the positive orthant. There is $\eta>0$ such that, for every $s\in\mathcal D$ and large $N$,
$$
          p_i\le1-4\eta,\quad p_2\asymp1/X,\quad
                 p_i\asymp1/Y_i,\quad p_i/p_2\to\infty\quad(i\ge3),           \tag{3}
$$
where the first bound includes $i=2$. All occurrences of $p$ below refer to these coordinates, including their dependence on $N$.

## 2. A local coefficient

Fix a cap $F\sim a$ and put
$$
 V=\prod_{|v|\le F}(1+z x^v),\qquad
 A(n,P)=[z^n x^P]\Delta V,\qquad
       \Delta=\prod_{1\le i<j\le t}(1-x_j/x_i),\quad x_1=1 .
$$
Assume
$$
              n=\mathcal C+o(N),\qquad P_i\sim\lambda_i\quad(2\le i\le t),    \tag{4}
$$
and $P$ dominant within each comparable block of indices $3,\ldots,t$. Across different blocks the entries are separated by diverging ratios. The first coordinate $nF-\sum P_i$ exceeds $P_2$ eventually, since $X=o(a)$. Thus $A(n,P)\ge0$ by Weyl extraction for $\bigwedge^n(\operatorname{Sym}^{F}\mathbb C^t)$. Put
$$
          d(P)=\prod_G\prod_{i<j\in G}\frac{P_i-P_j+j-i}{j-i},                \tag{5}
$$
the product of the dimensions for these blocks, with the one-dimensional scalar coordinate contributing one.

**Lemma 1.** Impose for some fixed $\kappa>0$ the additional margin
$$
                    p\cdot P+\mathcal L(p)-n\ge\kappa
                                        \qquad(s\in\mathcal D).               \tag{6}
$$
At real radii $z=e^w$, $x_i=e^{-\beta_i}$, $\beta_i=w p_i$, there is a stationary point of
$$
               H(n,P)=e^{-nw+\beta\cdot P}V
$$
in log coordinates with $s\to s^*$, $w\to\infty$, $w\le N^{2/3}$. Put $\alpha=\beta_2$, $K=N/w$, and let $b_i$ be the number of indices before $i$ outside its block, including 1 and 2. At that point
$$
 \frac{A(n,P)}{d(P)}\asymp
   H(n,P)\,K^{-1-t/2}\,\alpha
      \prod_{i=3}^t\min(1,\beta_i)^{b_i}
      \prod_G\prod_{i<j\in G}\frac1{K Y_i^2+P_i-P_j} .                        \tag{7}
$$
In particular the coefficient is positive. Constants are uniform along any sequence satisfying the hypotheses. The same local estimate holds if such stationary points are already given, with $w\le 2N^{2/3}$, without requiring (6).

### 2.1. Existence

Minimize $\log H$ for $s\in\mathcal D$ and $1\le w\le N^{2/3}$. With $f_v=w-\beta\cdot v$, division by $N$ gives
$$
       \frac{w}{N}(p\cdot P+\mathcal L(p)-n)
             +N^{-1}\sum_{|v|\le F}\log(1+e^{-|f_v|}).                         \tag{8}
$$
All positive parts are under the cap since $X=o(a)$. For fixed $b\ge0$ and $1\le w\le 2N^{2/3}$ we use the bound
$$
           \sum_{|v|\le F} e^{-|f_v|/2}
                (1+|f_v|+\textstyle\sum_{i\ge3}v_i/Y_i)^b\lesssim_b K.          \tag{9}
$$
Indeed the strip $|f_v|\le j$ has $O((1+j)X/w)$ choices on axis 2 at each tuple of the other coordinates, and $O((1+j)^{t-2}\prod_{i\ge3}Y_i)$ such tuples, using $X/w\to\infty$. Sum the exponential bound over integer strips.

The minimum of (8) tends to zero by taking $s=s^*$ and $w$ growing sufficiently slowly, by (1), (4), (6) and (9). The second sum divided by $N$ has positive lower bound for bounded $w$, by using a box at the origin. Thus $w\to\infty$ and $s\to s^*$ by uniqueness in (1). At the upper face, differentiating $\log H$ in $w$ at fixed $s$ gives a value at least $\kappa-O(N/w^2)>0$ by (9). This proves the assertion on the stationary point. Its log Hessian is positive definite by the spanning exponent vectors.

### 2.2. Angles along the boundary

For the arguments $\psi,\theta_i$ of $z,x_i$ respectively, use coordinates
$$
        y_2=\theta_2/\alpha,\qquad
        y_i=Y_i(\theta_i-\beta_i y_2)\ (i\ge3),\qquad y_0=\psi+w y_2 .
$$
Take $|\alpha y_2|\le\pi$, $|y_i|\le\pi Y_i$ for $i\ge3$, $|y_0|\le\pi$ as a period by successive translations of the angular intervals. The original angles need not all be small on a small $y$ cube. We keep the phase (10) without reducing its summands modulo $2\pi$. The Jacobian is $\alpha/\prod_{i\ge3}Y_i\asymp K^{-1}$. The phase at a site is
$$
               y_0+\sum_{i\ge3} (v_i/Y_i)y_i - f_v y_2.                        \tag{10}
$$
Let $H_2$ be the Hessian of $\log V$ in the corresponding real log directions, using this linear transformation fixed at the point. There are uniform bounds
$$
 cK\,\mathrm{Id}\preceq H_2\preceq C K\,\mathrm{Id},\qquad
      |V(\text{angles})|/V\le\exp(-cK\min(1,\|y\|^2)).                          \tag{11}
$$
Positive-order log derivatives of order at least two in these coordinates are $O(K)$ for each fixed order on a small complex ball. Indeed for large $|f_v|$ factor off the large exponential if positive. The remaining derivatives are bounded by a polynomial times $e^{-|f_v|/2}$ since the coefficients in (10) are $O(1+|f_v|)$, and for bounded $|f_v|$ the factors stay away from zero. Apply (9).

For the lower bounds take tuples of $v_i$, $i\ge3$, with $0\le v_i\le c'Y_i$ on the continuous axes for small fixed $c'>0$. On discrete axes take either all zero or any one axis at one, leaving the others zero. By (3) the total price of the tuple is at most $1-2\eta$. For each tuple use the consecutive $v_2$ with $|f_v|\le1$. There are $2/\alpha+O(1)$ such integers, all admissible. The Gram matrix of (10) on these sites, divided by $K$, has positive lower bound by the product intervals and the discrete unit choices. The log loss in modulus on each is at least a constant times one minus the cosine of (10). For $|y_2|$ large the normalized geometric sum over $v_2$ is $O(1/|y_2|)$. For bounded $y_2$ its factor involving $f_v$ tends uniformly to the integral average over $[-1,1]$. Thus an unbounded $|y_i|$ on a continuous axis gives decay by the geometric sum on that axis. On compact sets use the product averages above. The only zero of the limiting loss on the period is the origin, because the discrete unit choices enforce the corresponding angles modulo $2\pi$. Near zero use the Gram bound. This proves (11).

### 2.3. Resolving the ties

At a real stationary point the $\beta_i$ within each block are nondecreasing, by symmetry and strict convexity. We claim
$$
                P_i-P_j\asymp K Y_i^2(\beta_j-\beta_i)
                              \qquad(i<j\text{ in one block}),                \tag{12}
$$
including simultaneous zeros. Integrate the directional Hessian along the segment interchanging the two prices, at fixed $w,\alpha$. All scaled prices remain in a compact positive range satisfying (3), since scales within a block are equal. The proof of (11) applies along the segment and gives (12).

Within each block group successive coordinates with gaps in $\beta$ at most one. Each group has bounded diameter. For a group of size $h$ define $\delta_l=(h+1)/2-l$ for $1\le l\le h$ in group order. Put $\delta_2=0$. Change the target temporarily to $P+\delta$. In (10) the shift has bounded norm in the dual coordinates since $\sum\delta_i=0$ on each group and $\sum\beta_i\delta_i=O(1)$. By (11) and the local third derivative bound a stationary point for the shifted target exists within $O(1/K)$ in the real log coordinates corresponding to (10). Indeed minimize on a ball of that radius with a sufficiently large constant and use the Hessian lower bound on its boundary. The value of $H$ for the unshifted target changes by a factor $1+O(1/K)$. The parameters $w,\alpha,\beta_i$ change by relative $O(1/K)$, and differences in the same block change by
$$
                 O\big((|\beta_i-\beta_j|+1/Y_i)/K\big)
$$
in absolute value. Thus gaps between distinct groups in a block stay at least $1/2$. Within a group (12) holds at the new point with $P_i-P_j$ replaced by $P_i-P_j+j-i$. Recompute the phase coordinates there.

Write $\Delta_{\rm out}$ for all factors of $\Delta$ except those within a group. They have product comparable to $\alpha\prod_{i\ge3}\min(1,\beta_i)^{b_i}$ at the new point. The factors within each group have product
$$
       x_G^{-\delta_G}\prod_{i<j\ {\rm in\ group}}
                 2\sinh((\beta_j-\beta_i)/2),
$$
where here $x_G$ refers to the letters of this group. This is a local identity in logarithms. The first factor gives precisely the shift just made. Centering the exponential at the shifted point therefore leaves a bounded alternating factor. In the integral outside $\|y\|_\infty\le K^{-2/5}$ use the original integer extraction, (11), and $|\Delta|\le 2^{\binom t2}$ on the ordered radii. The resulting exponential error absorbs every polynomial. The alternating factors at the real point are at worst inverse polynomial by (12).

We give details of the relative estimate on the cube. Use the complex continuation of the real center, varying only $\beta_i$ for $i\ge3$ within $(\log N)^{-C}$ of the new values, with $C$ sufficiently large. For this analytic estimate define the angular transformation above at the varying point. Keep the real $y$ cube fixed. In the integrand use $\log V$ minus its constant and linear terms in these angular coordinates at the varying center. Its quadratic part is $-y^{\mathsf T}H_2y/2$ with uniformly positive real part of $H_2$ in the sense of (11). This follows from the derivative estimates by varying $Y_i\beta_i$ by $o(1)$ and observing that the coefficient $-f_v$ in (10) changes by $o(1)(1+|f_v|)$. All within-group differences at the complex angles are
$$
             (\beta_j-\beta_i)(1-\mathrm i y_2)
                                  -\mathrm i(y_j-y_i)/Y_i.
$$
The alternating product and its first angular derivatives are bounded. The outer factors divided by their values at the center have variation $O((\log N)^C\|y\|)$ on the cube. For gaps above one this uses the boundedness of $u e^{-u/2}$ for $u\ge0$, and for small outer gaps it uses separation of scales. In particular $\beta_i\gg\alpha$ for $i\ge3$. The factor $1-x$ has bounded relative derivative in $y_2$.

Normalize the integral in $dy$ of this centered expression, including the outer ratio and the alternating product, by $\sqrt{\det H_2}/(2\pi)^{t/2}$, with the positive branch on real points. It equals the real-center alternating product continued to the varying point plus an analytic error $O(K^{-1/8})$. Indeed the cubic error is $O(K\|y\|^3)$ and the integrated absolute Gaussian after normalization is bounded by (11). Both expression and error alternate under permutations within a group, since the transformation (10) varies with the point and the cube is invariant. As in [I Section 6.2](../ternary-interval/Interval.md#62-alternation-at-the-stationary-point), divide by the small gaps on nested circles. Explicitly, form subgroups within each group at gaps below $\tau=(\log N)^{-C-2}$. Divide by their within-subgroup linear differences, which are analytic divisors by alternation. Use circles about the subgroup's first coordinate with radii $(2t+l)\tau$ for successive indices $l$. On the distinguished boundary all those gaps are at least $\tau$ in modulus. The maximum modulus bound and division by the other real gaps cost only powers of $\log N$. On bounded differences the hyperbolic sine divided by its argument is bounded away from zero on the real axis. This proves a relative $1+o(1)$ estimate.

Returning to the original integral, the real shift factor $e^{\beta\cdot\delta}$ is bounded above and below. The Gaussian and Jacobian supply $K^{-t/2-1}$ up to constants. For pairs in a group divide their real factors by the corresponding dimension factors (5) and use (12) with the shift, obtaining order $1/(KY_i^2)$. For different groups in one block the real factors are bounded above and below and $P_i-P_j\gtrsim K Y_i^2$ by (12) at the original point. These are exactly the orders in (7). This proves Lemma 1. $\square$

## 3. Comparing two coefficients at the same cap

**Lemma 2.** Use the same $V$ for two coefficients with data $(n,P)$ and $(n',P')$ as in (4), dominant in the blocks. Assume $A(n',P')>0$. Suppose for some real $T_0\ge1$ and fixed constants $c,C>0$ that
$$
 \begin{aligned}
     n'-n+p\cdot(P-P')&\ge cT_0 &&(s\in\mathcal D),\\
       |n'-n|+\sum |P_i-P_i'|/Y_i&\le C T_0^2 .
 \end{aligned}                                                               \tag{13}
$$
Then $A(n,P)>0$ and, with $w$ from Lemma 1 for $(n,P)$,
$$
         \frac{A(n',P')}{d(P')}\ \le\
                      e^{-c w T_0/2}\,\frac{A(n,P)}{d(P)}                    \tag{14}
$$
eventually, decreasing the constant $c$ in (13) if necessary.

**Proof.** The positive coefficient has the prescribed weight in the exterior product, so $p\cdot P'+\mathcal L(p)\ge n'$ for every $p$. Hence the first target has margin (6), and (7) applies there. At its real stationary point
$$
            e^{-n'w+\beta\cdot P'}V
                              \le e^{-c w T_0}H(n,P).
$$
For $w T_0>(\log N)^2$ the direct absolute bound on the coefficient, using bounded $\Delta$ there, suffices since all losses in (7) are polynomial in $N$.

Otherwise the shift of target, paired with the directions in (10), has norm $O((1+w)T_0^2)=O((\log N)^4)$ by (13). Minimize for the primed target in a ball of radius $C'(\log N)^4/K$ in those real coordinates about the unprimed stationary point. By (11) and the derivative bounds, for sufficiently large fixed $C'$ a stationary point exists in the interior. The primed objective is no larger there and all prices and $w$ change by relative $o(1)$. Use the last assertion of Lemma 1. In the product of denominators in (7), changing the gaps by $O(Y_i(\log N)^4)$ costs a bounded factor since $K$ is at least a constant times $N^{1/3}$. All remaining prefactors have bounded ratios too. Absorb this constant since $w\to\infty$. $\square$

In particular $w$ in (14) tends to infinity uniformly over a family of admissible comparisons satisfying the limits uniformly. Otherwise selecting a violating comparison along a subsequence would contradict Lemma 1. No stationary point hypothesis on the primed input is needed at the outset.
