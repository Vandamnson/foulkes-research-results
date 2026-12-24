# An explicit exponent and an exchange between width and error

This supplement to [the power-width draft](Interval.md) tracks the losses in the estimates. The starting value of $a$ is still unknown. The exponents are deliberately conservative. Independent mathematical review is pending, including for the earlier results used in the reductions.

## 1. A quantitative version

Use the notation of [Theorem 1](Interval.md#1-result). For a fixed integer $k\ge3$ set
$$
     C_k=10^{12}(k+1),\qquad \Lambda=\log a,\qquad
     D(r,d)=\sum_{i=k+1}^a\big((r-\lambda_i)_++(\lambda_i-r-d)_+\big).
$$

**Theorem 2.** For all sufficiently large $a$ depending only on $k$, all $b\ge a$ and all $\lambda\vdash ab$, the following conditions suffice for $S\le T$.

1. For $\Lambda^{-1/4}\le\sigma\le 1/10$, use any nonnegative integers $r,d$ satisfying
   $$
       d\le a^{\sigma/C_k},\qquad D(r,d)\le a^{1-\sigma},
                  \qquad \text{either }r=0\text{ or }b-a\le a^{1-\sigma}.          \tag{1}
   $$
2. For $\Lambda^{-1/5}\le\sigma\le 1/10$, allow every $r$ and every gap under
   $$
               d\le a^{\sigma/(3 C_k^2)},\qquad D(r,d)\le a^{1-\sigma}.           \tag{2}
   $$

In particular one may use $\eta_k=1/(10 C_k)$ in the bound on $\lambda_{k+1}$. For example $\eta_3=1/(4\cdot10^{13})$. The numerical exponent is small. Even an interval two units wide needs $\log a\ge 4\cdot10^{13}\log 2$ for this last test. The result is asymptotic. At the other end of the trade in (1), a width $\lfloor\exp((\log a)^{3/4}/C_k)\rfloor$ permits $a\exp(-(\log a)^{3/4})$ exceptional boxes. That allowance eventually exceeds $a^{1-c}$ for every fixed $c>0$.

We prove (1) by excluding a sequence of failures, letting $\sigma$ vary. We refer to the main paper as P and the [two-alphabet argument](Small.md) as Sml. References to their estimates specify which proof is being adapted. An assertion there with an unspecified subpower loss does not itself imply any numerical exponent.

First, (2) follows from (1). Write $\zeta=\sigma/C_k$. If $r\le a^{\zeta/2}$, use the interval $[0,r+d]$ and the original $\sigma$ in (1). Otherwise, on a sequence of failures, [P (2),(3)](Interval.md#21-allowing-every-gap) imply
$$
                b-a\lesssim a(1+\Lambda^8)/r\le a^{1-\zeta/3}
$$
eventually, absorbing the implied constant. Those two estimates use only $d=o(a)$ and $D(r,d)=o(a)$ in the area bounds there. They hold also without minimizing over $r$. Use (1) with $\sigma'=\zeta/3$, which is at least $\Lambda^{-1/4}$ eventually for fixed $k$ and $\sigma\ge\Lambda^{-1/5}$. Its width exponent is precisely $\sigma/(3 C_k^2)$. This proves the reduction.

## 2. Scales and real estimates for (1)

Write
$$
 \zeta=\sigma/C_k,\qquad N=a^\zeta,\qquad
 \delta_0=\sigma/10^4,\qquad
 \epsilon=\delta_0/(100(k+1))=10^6\zeta,\qquad
 \theta=\epsilon/1000=1000\zeta .
$$
In every estimate $\Lambda^C=N^{o(1)}$ for every fixed $C$. Also
$$
      \frac{(\log N)^3}{\Lambda^2(1+\log\Lambda)}\longrightarrow\infty.
                                                                            \tag{3}
$$
On a failure sequence (1) gives P (2),(4),(5) directly. The fixed margin at odd widths in P (6) comes from [the fixed-rank theorem](../leading-interval/Interval.md#5-a-separate-criterion-at-an-odd-width). The minimum of its margins over $3\le t\le k$ is positive. No size estimate for this minimum is needed.

Choose $\delta\in[\delta_0,2\delta_0]$ avoiding intervals of radius $4\epsilon$ about $1-\log\lambda_i/\Lambda$ for the positive entries $3\le i\le k$. Their total length is less than $\delta_0$. Thus P (7) holds, since $q\gtrsim a/(1+\log R)$ ensures $t\ge3$. Put
$$
    H=\delta\Lambda,\qquad U_*=a^{1-\delta}.
$$
We will use $\delta\le2\cdot10^{-5}$ and $a^\delta\ge N^{4\cdot10^8}$. The same selection of $h_*$ as in P gives
$$
   m\le d\le N,\qquad \tau\ge N^{-2},\qquad D\le U_*N^2,\qquad
   \ell(\gamma),\ell(\xi)\le(1-\tau)h_*,\quad
   \gamma_1,\xi_1\le U_* a^{-3\epsilon}.                                    \tag{4}
$$
Indeed at most $d$ columns cost up to $2U_*$ each. The original area allowance, the extra distance at the step and the cost of all dropped leading rows are $o(U_*)$. For the row bounds use the gap in P (7), $r\lesssim a^{4/5}\Lambda^5$ and $\sigma\ge10^4\delta/2$. In particular $D=o(a/R)$.

The real estimates in [P Lemma 2](Interval.md#32-the-real-minimum) hold with
$$
      W\le3\log N,\qquad
      e^{\beta_i}\lesssim N^3 a^{\delta-4\epsilon}\ (i\ge3),\qquad
      e^{|v_j|}\le a^\delta N^4                                             \tag{5}
$$
in place of the subpower estimates on these quantities. In proving the first bound, suppose $W\ge3\log N$ along a subsequence. The fugacity sum at distance at least two with distance multiplier is $O(m^2 e^{-W})=o(1)$ by the binomial formula. In the replacement of the budgets the factor $1+\Lambda/W$ is at most $O(1+\Lambda)$, so the cost remains $o(a/R)$. The strip estimate, the margin, and the conditional moments in P now give $W^3\lesssim R(1+\log R)$ exactly as there, impossible by (3). The second bound follows from the one-axis conditional estimate with budget $M'_i\gtrsim U_*a^{4\epsilon}$, including when $\beta_i\le W+1$. For the third use $b_j\ge U_*$, the opposite-side fugacity identity and $A\lesssim e^W(1+W)R$.

In particular $s=a\alpha$ and $a/X$ are bounded by powers of $\Lambda$, and
$$
  \beta_3\le W+\log(CM),\qquad A\ge R^{-C}e^W/C,\qquad
     a/N\le L_\pm\le a N^4,\qquad \prod_{i=3}^t Y_i\lesssim R^C .              \tag{6}
$$
The bounds for $L_\pm$ follow from the same geometric sums as in Sml, with $F-m-1\sim a$ and $\alpha a\to\infty$. The two lower bounds for $N_T$ in P (12) are unchanged. Their proofs use $U\lesssim\sqrt B$, the third-axis budget and conditional means, with no power of $m$ in the constants. Throughout the rest of the proof those two bounds and the bound $A\lesssim e^W(1+W)R$ are kept in their original form when estimating the effect of increasing the cap.

## 3. The two diagrams with numerical losses

In [Sml Section 1](Small.md#1-separation-after-transposition) the toggle argument uses $e^W a^{-\delta/2}\le N^3 a^{-\delta/2}=o(\tau)$. In the other case $L_\pm a^{-\delta/2}\gg h_*$. Thus each center satisfies the same separation as in Sml (2). The separation persists with a fixed fraction of $\tau$ on complex balls of radius $N^{-20}$ in either set of log coordinates. Indeed a subset weight changes relatively by $O((m+1)N^{-20})$. The absolute derivative in $s$ of each scalar monomial costs at most a bounded factor. Derivatives in the later coordinates in the sum are bounded relatively by $O(R^C)$ on this ball by the geometric moments and $\beta_i\gtrsim R^{-C}$. This last estimate also follows by extending first to real parts on the whole ball and comparing the finite sums to the infinite geometric sums there. The coordinate change through $w_0$ costs at most $m+1$.

### 3.1. One list of centers

We give the details of the two estimates in Sml which use earlier results with asymptotic parameters. Put $U=U_*$ in this subsection only. For either transposed shape use $p$ for its size, $s'$ for its length and $d'$ for the number of centers. Including any subshape, we have
$$
 p\le UN^2,\quad s'\le U N^{-3\cdot10^6},\quad d'\le N,\quad
 |C_j|\ge U,\quad 1-\nu_1/|C_j|\ge N^{-3}.
$$
In the applications we have $|C_j|\ge(1+\tau/4)h_*$ and $\nu_1\le(1-\tau)h_*$. These stronger bounds at the initial centers allow a fixed fraction of the gap to be lost in complex perturbations. The centers have modulus at most $a^3$. The estimates to be used are
$$
 \begin{aligned}
     \mathcal P_\nu(R_C)/r_\nu(C)&=1+O(N^{-10^5}),\\
     \left\|\sum_{L\subseteq H'}(-1)^{|L|}
                    \mathcal R_{A_0\setminus L}\right\|
           &\le|\mathcal P_\nu(R_C)|\, (hN^{12000}/U)^h,
                   \quad 1\le h=|H'|\le N^{1000}.                           \tag{7}
 \end{aligned}
$$
Here $A_0$ is the single set of $p$ labels, with $\mathcal R$ as in [Content](../mixed-deletions/Content.md). Both estimates are true without any separation between distinct centers.

For the first follow [Dual Section 3](../short-suffix/Dual.md#3-uniform-relative-estimate). Use $H=U N^{-250000}$ there, so the smaller local radii $u=H/(4(d'+1))$ are at least $U N^{-250002}$. The inverse multipliers are bounded by $N^4$, and the log derivative of the accumulated product is at most $N^{10}/u$ by the separated Vandermonde and $p/U\le N^2$. Hence the terms with $l\ge1$ derivative insertions cost in sum at most
$$
              \sum_{l\ge1}(N^{20}d's'/u)^l=o(N^{-10^5}).
$$
Continuation past collisions is unchanged. In particular the absolute log of the modulus of $r_\nu(C)$ is at most $N^7$ and its change on removing one box is $O(N^5/U)$, by summing the elementary factors. The same estimates hold with the centers replaced by their negative moduli and under relative perturbations $o(N^{-3})$ that keep $|C_j|\ge U$.

For the second estimate, first check the error in the [rational transform](../mixed-deletions/Transform.md#2-one-variable). Use
$$
  J=\lceil N^{10000}\rceil,\quad K=\lceil N^{3000}\rceil,\quad
  \rho=N^{-1000},\quad |t_j-C_j|\le N^{-4000}|C_j|
$$
in that proof. Its recurrences and coefficient identities are exact. Here $U\ge N^{10^7}$, $K>d'$, $s'/U\le N^{-3\cdot10^6}$ and $J^2/U\le N^{-10^6}$. In particular the tail in the falling powers from $J$ on is bounded by a constant times $\rho^{-1}\exp(-J\rho/2)$ relative to the circle norm. The terms with index above $K$ in the elementary symmetric expansion have bound $O(J(J^2/((1-\rho)U))^K)$. For $n>J-K$, $2K\log(n+K)=o(n\rho)$ uniformly, so extending the Laurent tail gives a bound $O((K+1)\rho^{-1}\exp(-(J-K)\rho/2))$. Thus the error per variable is at most $\exp(-N^{2500})$ times the global norm. The individual global operator norms cost at most a fixed power of $a$ by the same integral estimates and $(1-\rho)^{-d'}=1+o(1)$. Telescoping over $d'\le N$ costs $\exp(O(N\log a))$. In the local calculation for $1\le l\le K$, the factor
$$
             U^{-l}(Cl)^{4l}(2l)!(2N^{4000})^{2l}
                              \le N^{-10^6 l}
$$
makes the sum of nonconstant terms $o(1)$ even after multiplying over the coordinates. This gives the transform bound with twice the local norm plus $\exp(-N^{2000})$ times the global norm.

Now use [the operator interpolation](../mixed-deletions/Content.md#2-a-local-matrix-estimate) with $R_0=U N^{-10000}/h$. On the local discs every unperturbed resolvent has norm at most $N^4/U$ by the content bound. A single deletion and its inverse have relative perturbation at most $N^6/U$. Thus conjugating a transposition as there costs at most two. The changes of the $h$ weights have sum at most $U N^{-10000}$. A resolvent after conjugation and perturbation has norm at most $2N^4/U$ by a geometric series. In the telescoping bound for the relative product, the $i$-th increment is at most
$$
       N^{12}\left(|w_i-1|/U+\sum_{j<i}|w_j-1|/U^2\right)
$$
by the resolvent identity and $d'\le N$. Its sum over $i$ is $o(1)$ since $p/U\le N^2$. This proves the local mixed bound there with factor $2(R_0-1)^{-h}$.

For centers separated as in [Content Section 3](../mixed-deletions/Content.md#3-returning-from-the-transform) with $a^{-2\theta}=N^{-2000}$, each local Vandermonde difference changes relatively by at most $O((d'+1)N^{-2000})$. The changes of the row factors have total log bound $O(N^7(N^{-4000}+s'/U))$. On the global circles the Vandermonde ratio is at most $\exp(O(N^2\log a))$, and each row product and $1/|r_\nu(C)|$ cost at most $\exp(N^8)$ by the same sums of row lengths. Hence the transform error costs at most
$$
             2^h\exp(N^{10}-N^{2000})=o(R_0^{-h})
$$
uniformly, since $h\log U\le N^{1000}\log a$. Use the same unions of discs with relative radii $j N^{-2000}/(d'+1)$ as in Content to remove separation on the quotient by $r_\nu(C)$. These perturbations leave all estimates valid by the initial gap from $h_*$ and $U$. Together with the first estimate in (7) this proves the second.

### 3.2. Two lists and the cap increment

Use [Sml Lemma 1](Small.md#2-the-two-alphabet-estimate) with $K=N^{12}$, $T=N^{250000}$. The estimates for the input series follow from (5),(6) and the bound $A X\prod Y_i\le aN^4$. In degree $l$ and cycle length $s'\le l$, the absolute scalar sum before normalization is bounded by $C^l aN^4 N^{3(s'-1)}$. The multiplier from rescaling is at most $(2N/a)^l$. The choices of the bidegree and cycle length contribute at most a fixed constant to the $l$-th power. This gives the stated $K$, including on the local balls.

The insertion ratio error there is $O((1+T)^2 K^2D/a)=o(1)$. The sum for $h\le N^{1000}$ after (7) is bounded relatively by
$$
           \sum_{h\ge1}(2\exp(1) N^{12000}D/(T U_*))^h=o(N^{-10^5}).
$$
For larger $h$ the normalized trace estimate in Sml costs at most $\exp(N^{10})(2/\sqrt T)^{N^{1000}}$ relatively. Indeed scaling the negative moduli by $1/(1+1/\sqrt T)$ respects the gap used in (7). The scalar roots cost $O(N^8 a^{-4\epsilon})$ in log norm at $4D$ using (4)–(6). The contraction costs $O(N^6a^{-2\delta})$. This proves the same relative formula with error $O(N^{-10^5})$, including the perturbations, since the corner ratios used for those perturbations follow directly from (7) and the site insertion estimate.

It follows that $|E|$ in Sml (6) and the log of the global modulus ratio in Sml (8) are both bounded above by $a^{1-2\delta}N^{40}$, using $D^2 K^2/a$ and (7). Here a bound for the log of the global modulus ratio is one-sided. The corner bound gives
$$
                    |B_F^-/B_F|\le(a^{-\delta}N^5)^c .
$$
The log derivatives of orders one through three on the concentric balls of radius $N^{-22}$ cost at most $a^{1-\delta}N^{150}$, or $a^{1-5\delta/4}N^{150}$ with any differentiation in $E_1$. Indeed the first derivative of a singleton sum in such a direction uses either the extra scalar unit or the opposite subset, gaining $a^{-\delta/4}$ up to a factor $N^{10}$ by (6). Cauchy estimates for the remaining derivatives cost at most $N^{21}$ per order on nested balls. Passing from entries to norms for the indicated orders costs at most $N^4$.

For [the cap interpolation](Small.md#32-changing-the-cap) use the complex parameter radius
$$
              \frac{a}{e N^{30}}\,\exp(\alpha'(F-D-m)).
$$
Here $e$ is the integer drop. The bound for a single added diagonal of degree $l$ before normalization is $C^l N^{4+3(s'-1)}\exp(-\alpha'(F-D-m))$ by the sum over the other axes. Over the disk the relative singleton change is at most $N^{-20}$, and $K=N^{12}$ still suffices in the higher degrees. The radius tends to infinity by P (5). Cauchy's estimate with $O(D)+O(a^{1-2\delta}N^{40})$ gives
$$
       |\log B_{F+e}-\log B_F|
               \le e\, a^{-\delta}N^{40} \exp(-\alpha'(F-D-m)) .               \tag{8}
$$
In particular the factor $N^{40}$ is absorbed by $a^{-\delta}$ before using the cap estimate in P (16).

## 4. Selecting and moving the factors

We record numerical bounds for [P Sections 4 and 5](Interval.md#4-selecting-the-factors-to-expand). Form the groups and select their orbits exactly as there. The gaps used to split the groups are at least $N^{-4}$ eventually. The within-orbit log variation is $O(m^2\omega_0)=o(1)$, and
$$
               \sum_{J\in\mathcal J} k_J\lesssim 1+(1+W)R=N^{o(1)}.
$$
The last estimate uses the axis-two mean, hence a power of $\Lambda$ suffices. This controls the principal-specialization ranks even though $m$ can reach $N$.

### 4.1. Directional estimates

On the complex balls of radius $N^{-20}$ at $p_0$, the log of $T_F$ has a branch of size at most $aN^{10}$, continued from real prices. For symmetric factors the real gap is at least $R^{-C}$ up to a constant, by the choice of factors and (6). For exterior weights of modulus at least $1/2$, the arguments stay small because the later exponents sum to $O((1+W)R^C)$ and $u_2/a=O(1)$. The absolute sum of monomial weights is at most $a N^5$ by the geometric sums. This proves the log bound by separating weights of modulus below $1/2$. Derivatives of orders one through three cost at most $aN^{100}$ on the balls of radius $N^{-22}$, in either coordinate system. Both caps are allowed.

In P (15) one may replace each lower-bound factor $a^{-o(1)}$ by $N^{-100}$ on real balls of radius $N^{-30}$. Here are the losses. A first progression at a given subset has each weight at least $z_I/N^5$ by (6), each weight is at most $2N^3$, and the loss of log modulus is at least the weight times $N^{-8}(1-\cos\phi)$ at phase $\phi$. For the exterior case this follows from the squared modulus formula, and the symmetric case uses $-\log$ of the modulus ratio with weight less than one. Each progression has length at least $a/N$ eventually. The axis-two geometric sum costs at most an additional $O(N^2)$ in the lower bound, measured with $\omega_s$. For a later scalar test the additional factor is $e^{-\beta_i}$. For a column test the sum of lesser bit weights before the first progression factor is $A/(1+e^{|v_j|})$. These two tests therefore introduce at worst a factor $2N^4 a^\delta$, improved to $2a^{\delta/4}$ for small prices. Also $A\ge N^{-1}$ eventually.

The subsets matching all the large bits have at least half the total fugacity by $m e^{-H/4}=o(1)$. To recover the changed count angle, use the first progression on those subsets with its normalized fugacity weights, and remove the already tested phases as in P. A squared sum of at most $m+4$ terms costs at most $m+4$ times the sum of squares. Combining all single-angle tests, the changed count test, and recovery of the original count angle costs at most $O((m+4)^6)$ altogether. This gives both the directional and the global bounds with $N^{-60}$ for $T_F$, using the principal angles in the latter. Including $B_F$ uses the second derivative estimates of Section 3 on angles of norm $\le N^{-30}$, where the changed count does not wrap. The mixed block is negligible even against the weaker of the two curvatures. For all larger angles use $a^{1-2\delta}N^{40}=o(a^{1-\delta}N^{-120})$ in the global log estimate. The same estimates apply to the old endpoint.

The bound on changing the cap in P (16) holds unchanged by (8) and the original diagonal sum for $T_F$. In particular P (17) retains its $o(1)$ even if $R$ diverges very slowly. Indeed after multiplying by $\exp(\alpha' r_0)$ at $c=0$ the bound is at most
$$
       C R^{C}(1+W)^C\exp(C(1+W)-c_1(1+W)R^{1/10})
$$
for some fixed $c_1>0$, using $\alpha'(D+m)=o(1)$ and $e\lesssim R^2$. For $c>0$ divide by $c+1$ and use $e\lesssim(c+1)R^2$. No factor $N^C$ has been charged to this last bound.

### 4.2. Moving the radii

The new minimum is within $a^{-\delta/8}$ of $p_0$. In the proof of [P Section 5.1](Interval.md#51-the-common-point), the absorbed gradient costs at most $a^{1-3\delta/2}N^{410}$, and the remaining quadratic term on the boundary is at least $a^{1-5\delta/4}N^{-110}$. The change of coordinates and its inverse have norm at most $m+1$. Thus the minimum is interior. The loss in the count derivative in P (18) is at most $a^{1-\delta/8}N^{160}=o(a/R)$. For ordering by transpositions use a real initial segment of length $N^{-40}$, or go to the midpoint if nearer. The long-segment derivative bounds are at least $a^{1-\delta/4}N^{-150}$ or $a^{1-\delta}N^{-150}$ as appropriate. These dominate the corresponding small-coefficient derivatives.

For the polynomial replacement $|u|\le a^{2\delta}N^8\le a^{3\delta}$, so use the same $L_0,J$ as in P. The global log bound is at most $O((m+1)t(1+J))\le a^{14\delta}$ from the geometric polynomial. The local relative error remains at most $\exp(-a^{7\delta})$ after multiplying all the factors. The cost of both alternants, shifts and original reciprocals on the displaced circles is at most $\exp(N^5)$ by the crossing distances and $m^2\log a\le N^3$. On the complement of the ball of radius $a^{-4\delta}$ the log loss is at least $a^{1-9\delta}N^{-100}$. For the old endpoint at $c>0$ the bound on its ratio to the new integrand before the root factors is at most
$$
                   2N^3(a^{-\delta}N^5)^c\exp(o(c+1))=o(1).
$$
At $c=0$ use the empty symmetric constraint at the common point. Thus the replacement error remains at most $H_*\exp(-a^{6\delta})$.

The block characters in [P Section 5.2](Interval.md#52-extraction-by-groups) use at most $2m+\sum k_J$ indexing entries per list. Each entry is polynomially bounded in $a$. In the Weyl dimension formula a difference of two entries plus its staircase difference is also at most polynomial. The product of dimensions at group ranks with total $m$, and at ranks $k_J$, has log bounded by $O((m^2+\sum k_J^2)\Lambda)$. The list count times the maximum multiplicity is therefore at most $\exp(N^5)$. The loss in P (21) is at most $\exp(N^5)$ as well. The separation of groups stays at least $N^{-4}/2$ locally, so the intergroup factors and their reciprocals have log cost at most $N^5$ near the real point. On the full torus only the upper bound is needed.

The principal products satisfy the same cap-change bound P (23), using $\sum k_J=N^{o(1)}$ and $\alpha'\max k_J=o(1)$. The bound on the first three log derivatives is $aN^{10}$ by the number of factors and the bounded derivatives of the individual log differences in $s$. Consequently on the ball of radius $a^{-2/5}$ the Hessian of the log of (20) in P, in the original coordinates, lies between
$$
             a^{1-\delta}N^{-110}\mathrm{Id}
                   \quad\text{and}\quad aN^{160}\mathrm{Id}.                 \tag{9}
$$
The upper bound also applies in norm to the third derivatives there and on complex balls of radius $N^{-40}$ at $p_*$. For a nonclose list the cost of the quadratic remainder in its movement is at most $a^{8/100}N^{160}=o(a^{9/100})$. Its total error after the weights, global polynomial cost and summation remains bounded by P (24). A close point moves at most $a^{-9/20+\delta}N^{120}$. Consecutive gaps within a group or the later scalar list are at least $a^{-1}N^{-170}$ by transposition and (9). The count estimate (18) of P holds there and gives the same margin $F-r_0\ge N_T/2$ at $c=0$. Thus P (25) holds uniformly on complex balls of radius $N^{-40}$ at these points. In particular the lower bound on the real multiplier is at least $\exp(-N^2)$ since $\alpha r_0=O((1+W)R)$.

## 5. The sign and the lower bound

The proof of [P (26)](Interval.md#6-the-local-integral-and-its-sign) now uses the following bounds.

* The far region has log loss at least $a^{1/5-\delta}N^{-100}$ before the global polynomial cost. The positive factors outside $H_{\mathcal L}(p)$ in P (26) have product at least $\exp(-N^6)$ by (9), the gap bounds and the at most $O((m+t)^2)$ real differences. The logarithm of each individual gap costs $O(\log a)$.
* On the complex ball of radius $2a^{-4\delta}$ the relative Hessian difference is bounded by $a^{-3\delta}N^{280}$ by (9). Its product with $b_0=t+m$ tends to zero, giving the required absolute normalized Gaussian bound. The determinant square root extends from the real point by this relative estimate. The cubic remainder in the cube is at most $a^{-1/5}N^{170}$. The first relative derivatives of $A_0$ cost at most $N^{60}$ by P (25) on the preceding ball of radius $N^{-40}$, by the approximation of the reciprocal factors, and by the intergroup gaps. For the multiplier at $c=0$ use the relative error after dividing out $x^{r_0}$, whose log derivative has modulus $r_0/a=O(1)$.
* The nested rectangles have total displacement in Euclidean norm $O((b_0+1)^{3/2}a^{-6\delta})=o(a^{-4\delta})$. Their boundary gap in log coordinates is at least $a^{-6\delta}/(10(b_0+1))$. The relative variation of the Vandermonde there is $O(a^{-2/5+6\delta}N^4)$ by summing over pairs. All Taylor errors above are $O(a^{-1/8})$ in the normalized integral. The omitted Gaussian tail with loss at least a constant times $a^{1/5-\delta}N^{-110}$ in the exponent also beats $2^{b_0/2}$. The maximum principle for the alternating quotient therefore applies without changing the conclusion.

Finally in [P Section 7](Interval.md#7-one-list-and-the-conclusion) the sum of the rounding errors at the selected subsets is $\le\sum k_J=N^{o(1)}$. Each selected ground count has probability at least $a^{-C}$ at the rounded value by [the one-variable calculation](../growing-interval/Interval.md#71-ground-counts). Its derivative error is at most $O((1+\Lambda)/s)$. The principal ratio has logarithmic loss and derivative error at most $N^{o(1)}$ by $\alpha n=O((1+W)R)$ and the selected rank bound. The remaining staircase and sorting cost $O((m+1)(m+1+\sum k_J)\Lambda)$ in the log value. Thus the chosen list has gradient norm at most $N^4$ and value at least $H_*\exp(-N^5)$. The movement to its minimum costs $o(1)$ in the logarithm by (9). Its contribution is at least
$$
                                H_*\exp(-N^7).
$$
It dominates the polynomial replacement and nonclose errors since $N^7=o(a^{6\delta})$. All close differences have positive sign, contradicting the chosen decreasing step. This proves (1) and hence Theorem 2. $\square$

The numerical losses above can be reduced at many points. This calculation makes no claim about a best exponent or a usable onset for a finite search.
