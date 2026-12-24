# Exterior coefficients with a growing number of coordinates

This is the estimate used in [the comparison](Proof.md), pending independent review. Its fixed-dimensional predecessor is [the exterior estimate](../leading-interval/Exterior.md). We give details for growing dimension, including the size of the margin needed to use a stationary point.

## 1. Data and conclusion

Assume (3)–(7) of [the comparison](Proof.md#2-reduction-to-one-odd-width), in particular
$$
 \begin{gathered}
 \Lambda=\log a,\quad R=a^2/B\to\infty,\quad R\lesssim\Lambda^2,\quad
 a/\Lambda\lesssim N\le a,\quad N/\sqrt B\to\infty,\quad
 3\le k\lesssim\Lambda^{1/10}\log(2R),\\
 L_2=B,\quad a/\Lambda^{1/10}\le L_k\le\cdots\le L_3\lesssim aR^2,\qquad
 \epsilon=\Lambda^{-1/100}\min(\Lambda^{-1/10}\sqrt R,\Lambda^{-1/20}),\\
 w_0=\Lambda^{3/20}\max(k^{-1/2},R^{-1/4}),\qquad \rho=30\cdot10^{13}\Lambda^{-3/10}.
 \end{gathered}
$$
In particular $w_0\epsilon/\log\Lambda\to\infty$. For $v=(v_2,\ldots,v_k)\ge0$ integral, $|v|=\sum v_i$, and $F\sim a$ integral, put
$$
 V=\prod_{|v|\le F}(1+z x^v),\qquad
 \Delta=\prod_{1\le i<l\le k}(1-x_l/x_i),\qquad x_1=1.
$$
For a decreasing integral vector $P=(P_2,\ldots,P_k)$, allowing equality, set
$$
 A(h,P)=[z^h x^P]\Delta V,\qquad
 d(P)=\prod_{3\le i<l\le k}\frac{P_i-P_l+l-i}{l-i}.
$$
Thus $d(P)$ is the dimension for the last $k-2$ coordinates. Use $\mathcal L,\mathcal C$ from the comparison. Define the set of prices
$$
 \mathcal P=\{t:\ (10\sqrt B)^{-1}\le t_2\le10N/B,\quad
                 (1000 R)^{-1}\le t_i\le1-\epsilon\ (3\le i\le k)\}.           \tag{1}
$$

**Lemma 1.** For $P_i\sim L_i$ uniformly and $\mathcal C(P)\sim N$, all minimizing prices belong to $\mathcal P$ eventually. If $p$ is one such price, then
$$
               p_i P_i\gtrsim \frac{N}{k}\min(1,P_i/N).                       \tag{2}
$$

**Lemma 2.** Suppose $P_i,P'_i\sim L_i$ uniformly, $h,h'\sim N$, $\mathcal C(P)-h\le O(\rho N)$ and $A(h',P')>0$. Suppose some $D\ge\epsilon$, a fixed $C_1$ and a fixed $c>0$ satisfy
$$
 \begin{aligned}
  h'-h+t\cdot(P-P')&\ge cD &&(t\in\mathcal P),\\
  |h'-h|+|P_2-P'_2|/a+\sum_{i=3}^k|P_i-P'_i|&\le \Lambda^{C_1}(1+D).
 \end{aligned}                                                                \tag{3}
$$
Then $A(h,P)>0$ and for some fixed $c'>0$ eventually
$$
            \frac{A(h',P')}{d(P')}\le
                       e^{-c'w_0D}\frac{A(h,P)}{d(P)} .                       \tag{4}
$$
Uniformity means that one can take a common $c'$ when the hypotheses, including their constants and limits, hold uniformly. When applying the lemma we use the same $F$ for both coefficients.

## 2. The two price estimates

### 2.1. The discrete minimum

Take weights $b_v\in[0,1]$ at a minimizing price $p$. They are one below price one, zero above, and chosen at the ties so that
$$
              \sum b_v=\mathcal C(P),\qquad \sum b_v v_i=P_i .
$$
Indeed the minimum is attained in the open orthant for positive budgets, by the linear term at infinity and the axis sums at zero. Locally the sum for $\mathcal L$ is finite, so the subgradient condition gives these weights. Write $s_v=(1-p\cdot v)_+$. Then
$$
             p_i P_i\le\mathcal L(p)\le p_i(P_i+\mathcal C(P)).               \tag{5}
$$
For the first inequality sum $v_i(s_{v-e_i}-s_v)$ over $v_i>0$. This telescopes to $\mathcal L(p)$, with each occupied site contributing at least $p_i v_i b_v$. For the second, above each $v$ of positive slack there are at least $s_v/p_i-1$ positive integral shifts in direction $i$ still strictly below price one. Their total count is $\sum_{p\cdot v<1}v_i\le P_i$. This proves (5). As $\mathcal C(P)=\mathcal L(p)+p\cdot P\le k\mathcal L(p)$, use $p_i\ge\mathcal L(p)/(P_i+\mathcal C(P))$ to obtain (2).

We have $p_2\le (1+o(1))N/B$. The full occupied axis below price one gives $p_2^{-1}\le(2+o(1))\sqrt B$ by summing its second coordinates. For $i\ge3$ count the sites with $v_2\le1/(4p_2)$, $v_i\le1/(4p_i)$, all other entries zero. Thus $1/(16p_i p_2)\le\mathcal C(P)$ and $p_i\ge1/(1000R)$. In particular every site of price at most one has degree $o(a)$. The upper bound on the later prices follows from Section 2.3 below, proving Lemma 1.

### 2.2. A stationary point

Assume the data $h,P$ have
$$
                 c\epsilon\le\mathcal C(P)-h\le O(\rho N),\qquad
                  h\sim N,\quad P_i\sim L_i .                                \tag{6}
$$
Minimize for $w\in\mathbb R$ and $\beta_i\ge0$
$$
        \Phi(h,P)=-hw+\beta\cdot P+\sum_{|v|\le F}\log(1+e^{w-\beta\cdot v}).
$$
We use $\Phi$ also as a function of the evaluation point. The Hessian is positive definite by the sites $0,e_i$. The function is coercive. Indeed the homogeneous lower bound obtained by replacing each logarithm by the positive part of its exponent is positive off the origin. This follows directly for $w\le0$, and for $w>0$ by testing with $b_v$ from Section 2.1, which fit under the cap, giving at least $w(\mathcal C(P)-h)$. Use compactness on the unit sphere.

Put $f_v=w-\beta\cdot v$ and $a_v=(1+e^{-f_v})^{-1}$. At the minimum the total occupancy is $h$ and every coordinate moment is at most $P_i$, with equality for $\beta_i>0$. If $\beta_i=0$, then at fixed other coordinates $v_{\ne i}$ the mean on this line is $(F-|v_{\ne i}|)/2$. Hence $Fh\le2\sum P_i$, impossible since $B=o(aN)$ and $\sum_{i\ge3}P_i=o(aN)$. Thus all moments agree and the prices $\beta_i$ are nondecreasing by symmetry and uniqueness.

At a discrete minimizer $p$ for $P$, equality of moments gives, extending $a_v$ by zero,
$$
        \mathcal C(P)-h
         =\sum_{p\cdot v<1}(1-p\cdot v)(1-a_v)
             +\sum_{p\cdot v>1}(p\cdot v-1)a_v .                              \tag{7}
$$
We prove $w\gtrsim w_0$. There are at most $\exp(O(k\log\Lambda))=a^{o(1)}$ tuples $u=(v_3,\ldots,v_k)$ of later price at most one by the lower price bound. Write $t=(1-\sum_{i\ge3}p_i u_i)/p_2$ on each such line. Then
$$
      \sum t^2\asymp B
$$
by summing $v_2$ on the occupied lines for $b_v$. The error from the endpoints is at most $O(\sum(t+1))=O(N+a^{o(1)})$. Lines with $t\le a^{1/2}$ contribute $o(B)$ to the square sum.

It suffices to consider $w\le\Lambda$. Put $u_0=1+\max(w,0)$, $\alpha=\beta_2$. On a remaining line consider the intervals at distances from $t/(16u_0)$ to $t/(8u_0)$ on each side of $t$. All their integer points fit since $1/p_2=O(\sqrt B)=o(a)$. If $\alpha t>4u_0$, the left interval has vacancy at least $1/2$. Otherwise the log odds $f_v$ vary by at most one across the intervals, so either vacancy on the left or occupancy on the right is bounded below by an absolute constant. The contribution to (7) is at least a constant times $p_2 t^2/u_0^2$. By (5) and the axis bound, $p_2 B\gtrsim\max(N/k,\sqrt B)$. Consequently
$$
       \rho N\gtrsim p_2 B/u_0^2,\qquad w\gtrsim w_0 ,
$$
using $\sqrt B/N\ge1/\sqrt R$.

Put $\pi=\beta/w$ and $Y=1/\pi_2=w/\alpha$. The pure axis has occupancies at least $1/2$ up to $\min(F,Y)$, so $Y\le(2+o(1))\sqrt B$. The conditional mean of $v_2$ on each line is at most $Y+1+2/\alpha$. Indeed above $\lceil Y\rceil$ the tail starting $l$ further steps out has mass at most $2e^{-\alpha l}$ times the mass starting at $\lceil Y\rceil$, by translating back. Thus $P_2/h\le Y+1+2/\alpha$ and $Y\ge B/(2N)$ eventually. As $\pi_i\ge\pi_2$, the same two-axis boxes used for $p$ fit below the cap for $\pi$ and have occupancy at least $1/2$. We obtain the lower bounds of (1).

### 2.3. A gap below price one

Here $t$ denotes $p$ or $\pi$ and the weights are respectively $b_v$ or $a_v$. The total mass is at most $2N$. On sites of price at most $1/2$ the weights are at least $1/2$, and all sites of price at most two fit. Suppose $t_i\ge1-\epsilon$ for some $i\ge3$. The moment on sites with $v_i>0$ and $t\cdot v>1+\epsilon$ is zero for $p$ and $O(Ne^{-w\epsilon})$ for $\pi$. For the latter, fix the other coordinates and let $l_0\ge1$ be the first positive index above the threshold. We have $l_0\le2$ when the tail is nonempty. The weight there is at most $2e^{-w\epsilon}$ times the weight at index zero, by the logistic formula and $t_i\ge1-\epsilon$. Each further step gives geometric decay, proving the bound.

Every remaining site contributing to the moment has $v_i=1$ and other price at most $2\epsilon$. There are $O(\epsilon\sqrt B)$ possibilities on axis two. For the other coordinates excluding $i$ let $J$ be the number of tuples of price at most $2\epsilon$. If $J>1$ some such axis has price at most $2\epsilon$. Translating those $J$ tuples in this direction by multiples of $\lfloor 2\epsilon/t_l\rfloor+1$ on that axis $l$ gives $\gtrsim1/\epsilon$ disjoint copies within price $1/4$. Combining with $v_2\le1/(4t_2)$ gives $J\lesssim \epsilon N t_2$. Thus the moment is at most
$$
          O(\epsilon\sqrt B+\epsilon^2N)+o(a/\Lambda^{1/10})
                                =o(a/\Lambda^{1/10}).
$$
Here the first summand covers $J=1$, and the tail estimate uses $w_0\epsilon\gg\log\Lambda$. This contradicts $P_i\sim L_i$. Hence $p,\pi\in\mathcal P$, as required.

### 2.4. Number of sites near the transition

Write $K=1/\alpha=Y/w$. For any fixed $b\ge0$ we have
$$
  \sum_{|v|\le F}e^{-|f_v|/2}(1+|f_v|+\textstyle\sum_{i\ge3}v_i)^b
                       \le (1+K)\exp(O_b(k\log\Lambda)).                     \tag{8}
$$
On $|f_v|\le l+1$ the later entries are at most $1000 R(2+l)$ by (1), and each line has at most $1+2K(l+1)$ possibilities. Sum with weight $e^{-l/2}$ using $\sum_{l\ge0}(2+l)^{k+b+1}e^{-l/2}\le\exp(O_b(k\log(2k)))$.

In (7) replace $p$ by $\pi$, so the right side can only increase. All sites of price at most one fit under the cap. Multiplying by $w$ gives
$$
                c\epsilon w\le\sum_{|v|\le F}
                     \frac{|f_v|}{1+e^{|f_v|}}\lesssim(1+K)a^{o(1)} .
$$
Since $Y\lesssim a$, this gives $w\le a^{1/2+o(1)}$. In particular
$$
                   a^{2/5}\le K\le a,\qquad w\le a^{3/5}                     \tag{9}
$$
eventually. We have used (6) for the lower bound in this step.

## 3. Alternation at the stationary point

We detail the relative estimate needed in (4). Let
$$
                   U=\exp(k\log\Lambda).
$$
Any $U^{O(k^2)}$ is $a^{o(1)}$ by the bound on $k$. In this section all derivative orders used are fixed. We use the same argument for stationary points within $U^{O(1)}/K$ of the point just obtained in the coordinates below. For those points the bounds on $w,Y,\pi_i$ hold with relaxed constant factors, and $\pi_i\le1-\epsilon/2$ on later axes. In particular the distances $w-\beta_i$ go to infinity uniformly. No margin (6) is needed a second time.

### 3.1. Real and angular coordinates

In the arguments $\psi,\theta_i$ of $z,x_i$ respectively use
$$
       \theta_2=\alpha y_2,\quad \theta_i=\beta_i y_2+y_i\ (i\ge3),
       \qquad \psi=y_0-w y_2 .
$$
Take $|\alpha y_2|\le\pi$ and $|y_i|\le\pi$ for $i=0,3,\ldots,k$, a fundamental region by successive translations. The Jacobian is $\alpha$, and the phase at $v$ is
$$
                      y_0+\sum_{i\ge3}v_i y_i-f_v y_2 .                      \tag{10}
$$
We also use this linear map for real increments of $(\log z,\log x_i)$ with coefficients frozen at the center. Denote by $J$ the Hessian of $\log V$ in the resulting real coordinates.

For some absolute constant $C_2$,
$$
 \begin{aligned}
       K U^{-C_2} I&\preceq J\preceq K U^{C_2} I,\\
   |V(\text{angles})|/V&\le\exp(-K U^{-C_2}\min(1,\|y\|_\infty^2)).
 \end{aligned}                                                               \tag{11}
$$
The upper Hessian bound and the corresponding bounds $K U^{O(1)}$ on second through fourth log derivatives on a complex ball of radius $U^{-C_2}$ follow from (8), enlarging $C_2$. Indeed the norm of the phase coefficients is at most $O(\Lambda^2(1+|f_v|))$. For bounded $|f_v|$ the local factors stay away from zero. For large $|f_v|$ remove the large exponential when $f_v>0$, leaving derivatives bounded by a fixed polynomial times $e^{-|f_v|/2}$. The same estimates include changes of the phase coefficients when varying the center in the later $\beta_i$, since only $f_v$ changes in (10), by a linear form with coefficients $v_i$.

For the other bounds take the lines with later tuple zero or a single unit vector. On each take the consecutive integers with $|f_v|\le1$. Their number is $2K+O(1)$ by the gap just proved and $Y=o(a)$. The log loss per site is at least a constant times one minus the cosine of (10), by the two-term factor with bounded log odds. Put $d=y_0$ or $y_0+y_i$ on the respective lines. For $|y_2|\ge4$ the average exponential on one such line has modulus at most $\pi K/((2K+O(1))|y_2|)$ by the geometric sum. For $|y_2|\le4$ the average cosine tends uniformly to $\cos(d)\sin(y_2)/y_2$. Away from $(d\bmod 2\pi,y_2)=(0,0)$ this gives a strict loss, and near it the exact average of $1-\cos(d-f_v y_2)$ bounds a constant times $\operatorname{dist}(d,2\pi\mathbb Z)^2+y_2^2$ from below by the discrete second moments. Use first the zero line and then each single-unit line, with the triangle inequality on the circle. This proves the angular bound. The corresponding quadratic bound gives the lower Hessian bound by $\|y\|_\infty^2\ge\|y\|^2/k$.

### 3.2. Separating the small differences

At the stationary point for $h,P$ group consecutive indices $3,\ldots,k$ at successive gaps $\beta_{i+1}-\beta_i\le\Lambda^{-5}$. Put $\delta_i=(s+1)/2-l$ for position $l$ in a group of size $s$, and $\delta_2=0$. Use the same groups for a nearby stationary point below, even if a gap crosses this cutoff. Within each group the diameter is at most $2k\Lambda^{-5}$, and between groups gaps are at least $\Lambda^{-5}/2$.

Temporarily center the integral at the stationary point for $h,P+\delta$. This exists within $U^{O(1)}/K$ in the real coordinates above. Indeed $\|\delta\|\le k^2$ and $|\sum\beta_i\delta_i|\le 2k^3\Lambda^{-5}$, so the new linear term has norm $U^{O(1)}$. By (11) and the third derivatives the minimum on a ball of radius $U^{C_3}/K$ is interior for sufficiently large fixed $C_3$. The unshifted objective changes by $O(U^{O(1)}/K)$. Under such displacements $w,\alpha$ change relatively by $O(U^{O(1)}/K)$, and differences in $\beta$ change absolutely by at most
$$
                    (1+|\beta_l-\beta_i|)U^{O(1)}/K .                         \tag{12}
$$
This follows directly from the real version of (10). At the shifted point the prices are strictly ordered within each group by the shifted moments, and between groups by (12).

For a same-group pair $i<l$ let $b=\beta_l-\beta_i$ at this shifted point and write
$$
   P_i-P_l+l-i=b\,D_{il},\quad
   D_{il}=\frac12\int_0^1
          \partial^2_{e_i-e_l}\log V\big(\beta+t b(e_i-e_l)\big)\,dt .         \tag{13}
$$
Keep $w,\alpha$ fixed and differentiate in the indicated $\beta$ directions. The formula follows by interchanging the two prices and integrating the difference of the two moments. On the segment the bounds $KU^{-O(1)}\le D_{il}\le KU^{O(1)}$ hold also for the integrand up to constant factors. Indeed all later prices stay between the same extrema and the bounds (8), (10), (11) apply without the ordering and without stationarity. This proves $b\ge K^{-1}U^{-O(1)}$ even for tied rows. For pairs in different groups the unshifted difference $P_i-P_l$ is at least $K U^{-O(1)}$ by the same argument on the unshifted segment and their gap lower bound.

Write $\Delta_{\rm out}$ for factors whose indices do not belong to the same group, including all pairs involving 1 or 2. For within-group factors use the local log identity
$$
       \Delta=\Delta_{\rm out}\, x^{-\delta}\,D_{\rm alt}(\beta),
       \qquad
       D_{\rm alt}(\beta)=
          \prod_{i<l\ {\rm in\ one\ group}}2\sinh((\beta_l-\beta_i)/2).
$$
The half-integral powers here will only be used on the central cube.

### 3.3. Relative integral estimate

At the shifted point we claim
$$
 A(h,P)=(1+o(1))\,
      \exp\big(\Phi(h,P)+\beta\cdot\delta\big)
       \frac{\alpha\,\Delta_{\rm out}\,D_{\rm alt}(\beta)}
                       {(2\pi)^{k/2}\sqrt{\det J}} .                           \tag{14}
$$
On the complement of $\|y\|_\infty\le K^{-2/5}$ use the original integer extraction and (11) with $|\Delta|\le2^{k(k-1)/2}$. The loss in the exponent is at least $K^{1/5}U^{-O(1)}$. By (9), (11), (13), the lower bounds on the other gaps and $\alpha=1/K$, the logarithmic cost of all the displayed prefactors is at most $O(k^2\Lambda)$. The complement is negligible.

On the cube use the shifted linear term. To prove a relative error, let the later $\beta_i$ vary in complex discs of radius $U^{-C_4}$ for sufficiently large fixed $C_4$. Use the angular map at the varying center on the same real cube. In the exponent take $\log V$ at the angles minus its constant and linear terms at that center. At the real shifted point this is the required centered expression by stationarity. Throughout the discs its quadratic term is $-y^{\mathsf T}J y/2$ with $\operatorname{Re} J\succeq K U^{-O(1)} I$, by the derivative bounds in Section 3.1. Take the analytic square root of $\det J$ positive at the real center.

Multiply by the angular $\Delta_{\rm out}$ divided by its value at the varying center, and by the angular $D_{\rm alt}$. The former ratio differs from one by $O(U^{O(1)}\|y\|_\infty)$. In fact the $1,2$ gap acquires the factor $1-\mathrm i y_2$, while every other outer gap $b$ becomes $b(1-\mathrm i y_2)$ plus at most $2\|y\|_\infty$ in modulus of additive perturbation. Small such gaps have size at least a fixed inverse power of $\Lambda$, and for large real gaps use boundedness of $u e^{-u/2}$ on $u\ge0$. This argument also works on the complex discs. Each within-group factor and its first angular derivatives are bounded there, the factor itself by one for large $a$ since the diameter tends to zero. The change of the product is $O(U^{O(1)}\|y\|_\infty)$.

Integrate in $dy$ and normalize by $\sqrt{\det J}/(2\pi)^{k/2}$. The result equals $D_{\rm alt}(\beta)$ plus an analytic error bounded by
$$
                 K^{-1/5} U^{O(k)} .                                         \tag{15}
$$
Indeed the cubic remainder is $O(K U^{O(1)}\|y\|_\infty^3)$ on the cube. The absolute Gaussian integral with the normalization costs at most $U^{O(k)}$ by the eigenvalue bounds, and the omitted Gaussian tail is exponentially smaller. The full complex Gaussian formula follows by continuation from real positive matrices.

The error alternates within each group. The cube and the choice of phase coordinates are permutation equivariant. For clarity the square root has invariant choice also under these permutations. On the whole real box spanned by permutations within groups the Hessian is positive by Section 3.1, with the same bounds, so the branch extends to a small complex neighborhood of that box. Thus the error is divisible by the product of all within-group linear differences wherever the corresponding equalities occur.

For an explicit bound, subdivide each group at real gaps larger than $\tau=U^{-C_4-3}$ at the shifted point. In each subgroup divide by its linear differences, which gives a holomorphic function by alternation. Use circles about its first coordinate of radii $(2k+l)\tau$ in successive positions $l$, all inside the allowed discs. On the distinguished boundary every divided difference has modulus at least $\tau$. The maximum modulus principle bounds the quotient at the real point. All remaining differences within the original groups have real size at least $\tau$. Thus the total division costs at most $U^{O(k^2)}$. Since $2\sinh(b/2)\ge b$ for $b\ge0$, the error relative to the positive alternating product is at most $K^{-1/5}U^{O(k^2)}=o(1)$. This proves (14), including the Jacobian $\alpha$ and the real factor from $x^{-\delta}$.

## 4. Comparing two targets

Assume the hypotheses of Lemma 2. We have $\mathcal C(L)\sim N$ by (4) of the comparison. Hence $\mathcal C(P)\sim N$, by monotonicity and $\mathcal C(tL)\le t\mathcal C(L)$ for $t\ge1$ (use the same price). A positive $A(h',P')$ implies the presence of the indicated weight in the exterior power. Indeed $h'F-\sum P'_i>P'_2$ eventually by $B=o(aN)$, so the full label is dominant and Weyl extraction gives its multiplicity. Thus $p\cdot P'+\mathcal L(p)\ge h'$ for every price. Use a minimizer for $P$ in (3) by Lemma 1 to obtain $\mathcal C(P)-h\ge cD$, proving (6). By (14) $A(h,P)>0$.

At the original unshifted stationary point for $h,P$, the primed objective satisfies
$$
                 \Phi(h',P')\le \Phi(h,P)-cwD
$$
by (3) at $\pi$. If $wD>\Lambda^4$, bound $A(h',P')$ absolutely on these radii by $2^{k(k-1)/2}\exp(\Phi(h',P'))$. The logarithms of the reciprocal prefactor in (14), the dimension $d(P)$ and the cost of changing centers sum to $O(k^2\Lambda)$, with $d(P')\ge1$. This gives (4).

If $wD\le\Lambda^4$, then $w,D$ are bounded by fixed powers of $\Lambda$, since $D\ge\epsilon$. The change in objective is a linear perturbation of norm $U^{O(1)}$ in the real coordinates of Section 3.1. In particular $\alpha|P_2-P'_2|\le (w/Y)a\Lambda^{C_1}(1+D)$, with $Y\ge B/(2N)$. The same ball argument as in Section 3.2 gives a primed stationary point within $U^{O(1)}/K$ and the primed objective there is no larger. Use (14) with the same groups and staircase for both targets.

We verify that the prefactors in (14) **after dimension division** have ratio $1+o(1)$. All log parameters now change absolutely by $U^{O(1)}/K$ by (12) and the bound on $w$, with relative change of this order for $\alpha$. The change in $\beta\cdot\delta$ is $o(1)$. The Hessians in the corresponding coordinates change in operator norm by $U^{O(1)}$ by (8) and Section 3.1, including the variation of (10). Thus the log determinants differ by at most $kU^{O(1)}/K$. The outer factors have relative changes $U^{O(1)}/K$ by their gap bounds and the relative estimate for $\alpha$. For different groups the dimension factors have the same relative estimate by Section 3.2 and (3). Within a group replace the quotient for a pair by
$$
            (l-i)\,\frac{2\sinh(b/2)}{b}\,\frac{1}{D_{il}}
$$
using (13). The first ratio in $b$ extends smoothly and positively at zero. The two integrals $D_{il}$ change relatively by at most $U^{O(1)}/K$. Indeed at corresponding points of the two transposition segments the later parameters differ by $U^{O(1)}/K$, with the same relative bound for $\alpha$. In (10) the change of $f_v$ is bounded by $(1+|f_v|)U^{O(1)}/K$, using $\alpha v_2\le w+|f_v|$. The derivative estimates of (8) bound the resulting change of the directional Hessian by $U^{O(1)}$, compared with $K U^{-O(1)}$ from below. This justifies the claim after multiplying over all $O(k^2)$ pairs.

It follows that the ratio in (4) is at most $(1+o(1))e^{-cwD}$. Since $w\gtrsim w_0$ and $w_0\epsilon\to\infty$ this proves Lemma 2. $\square$
