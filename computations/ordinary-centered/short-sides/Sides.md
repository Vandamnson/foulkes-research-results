# Short rows and columns below row two in ordinary Foulkes multiplicities

Research draft of 23 December 2026 in characteristic zero. Independent mathematical review is pending for this argument and the earlier project results used here.

## 1. A comparison without an area hypothesis

Let $b>a$, $\lambda=(A,B,\gamma)\vdash ab$, with zero padding, and write
$$
       S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
       h=\max(\gamma_1,\ell(\gamma)),\qquad D=|\gamma|.
$$
Use $h=0$ for the empty diagram and natural logarithms. We write $\lesssim$ for an inequality up to a constant and $\asymp$ for this relation in both directions.

**Theorem 1.** For each fixed $\delta>0$ and all sufficiently large $a$, uniformly over $b>a$,
$$
                 \boxed{\qquad
                      h\le\frac{a}{(\log a)^{8+\delta}}
                                     \quad\Longrightarrow\quad S\le T.\qquad} \tag{1}
$$
In particular any power $a^{1-\epsilon}$ with $\epsilon>0$ fixed suffices for the largest row and column of the tail. There is no further condition on $D$ or on either leading row.

**Theorem 2.** For each fixed $\eta>0$, there are $\epsilon>0$ and $a_0$ such that for $a\ge a_0$, $b>a$ and $B>0$,
$$
          \boxed{\qquad
                 h\le\frac{\epsilon a}{(1+a^2/B)^{4+\eta}}
                                    \quad\Longrightarrow\quad S\le T.\qquad}  \tag{2}
$$

The [fixed-site estimate](../fixed-sites/Sites.md#1-two-bounds-in-terms-of-the-largest-row-and-column) gives a larger allowance for $h$ when $D=O(a)$. Its proof leaves a transition when $D$ reaches the order of $a\log(a^2/B)$ with $a^2/B\to\infty$. We treat the transition and the range above it. An earlier [bound on variation among the lower rows](../thin-classes/Thin.md#1-the-comparison) then yields (1)–(2). The thresholds here are implicit and the full conjecture remains open.

For example take $b=a+1$, $B=\lfloor a^2/(\log a)^2\rfloor$, $w=\lfloor\sqrt{a\log a}\rfloor$ and $\gamma=(w^w)$. Adjust $A$ to give the required total. Here $D\sim a\log a$ and $\log(a^2/B)\sim 2\log\log a$. The area allowance in the fixed-site estimate is exceeded even with an arbitrarily large fixed multiplier. One can replace the square by any diagram inside it in (1). For this square the proposition below gives $T>S>0$ eventually and $T/S\sim a/(\log a)^2$, since $D/a=\log a+o(1)$.

### 1.1. The comparison at large area

We prove the following statement independently of the variation bound. It describes the range in which the fixed points can use almost all available factors. Write $R_0=a^2/B$.

**Proposition 3.** Suppose along a sequence with $a\to\infty$ that
$$
 \begin{gathered}
   b>a,\qquad b/a\to1,\qquad R_0\le C(\log a)^2,\qquad R_0\to\infty,\\
   c_1\log R_0\le D/a\le C R_0^K,\qquad
                  h(1+D/a)^2=o(a) .                                         \tag{3}
 \end{gathered}
$$
Here $B>0$ and $c_1,C,K$ are fixed positive constants. Then $T>S>0$ eventually and
$$
            \log(T/S)=
              \sum_{N=a+1}^b\left(\frac D N-\log\frac{N^2}B\right)_+
                        +o(b-a),\qquad t_+=\max(t,0).
$$
For a fixed positive gap $g=b-a$, this gives
$$
              \boxed{\quad \frac{T}{S}\ \sim\
                   \max\left(1,\frac B{a^2}\exp(D/a)\right)^g .\quad}
$$
In particular at $D/a=\log(a^2/B)+\tau+o(1)$ and fixed gap, the ratio tends to $\exp(g\max(\tau,0))$. The strict inequality when this limit equals one needs a separate estimate for the change of cap.

Two issues arise when $D/a$ grows. First, bounding the marked terms in absolute value before canceling their complete series can cost $\exp(O(D/a))$, which may exceed the saving at the cap. The exact sum of a finite geometric progression permits the cancellation before the estimate. Second, the reciprocal curvature at the real fixed-site maximum is now of order $a^2/D$. We compare the variance from the longer cycles with this smaller quantity. The count radius can be exponentially small in $D/a$ or arbitrarily close to one.

## 2. Deductions from Proposition 3

On any sequence of failures with $a\to\infty$ the [relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [second row](../quadratic-second/Second.md#1-result-and-outline) estimates give $b/a\to1$, $B=o(a^2)$. By [redistribution](../redistribution/Comparison.md#1-the-proposed-bound),
$$
                 B+D\ge a^2/(10^7\log a)^2 .
$$
For (2) take failures with fixed $\eta$ and $\epsilon\to0$. Then $h=o(a/R_0^{4+\eta})$ and $D\le h^2=o(B)$. Hence $R_0\to\infty$ and $R_0=O((\log a)^2)$.

Apply [Theorem 2 on equal coordinates](../thin-classes/Thin.md#1-the-comparison) with upper block size two. Indeed $B\ge a^{3/2}$ eventually, and the product $P$ there is $1/R_0$. Put $j=b-2\sim a$, pad $\gamma$ through $j$ and use the parameter of that result,
$$
        Z^2=1+\frac{\sum_i(\gamma_i-D/j)^2+
                           \sum_{i<l}(\gamma_i-\gamma_l)}{j^2-1}.
$$
At least $j-h$ entries are zero. Pairing them with the others in the last sum gives $Z^2\gtrsim D/a$. For each fixed $0<p<1$ the cited result gives $Z^p=O_p(R_0)$. Choose $p$ close enough to one that $4/p<4+\eta$. Then
$$
             D/a=O_p(R_0^{2/p}),\qquad h(1+D/a)^2=o(a).                      \tag{4}
$$
If $D/(a\log R_0)\to0$ on a subsequence, the [first fixed-site theorem](../fixed-sites/Sites.md#1-two-bounds-in-terms-of-the-largest-row-and-column) applies there. Its $V$ is comparable with $a/\sqrt{R_0}$, $\log(a/V)=\tfrac12\log R_0+O(1)$ and $h=o(V)$. Otherwise pass to a subsequence with $D/a\gtrsim\log R_0$ and apply Proposition 3. Both alternatives contradict failure. This proves Theorem 2.

For (1) a sequence of failures would have $D\le h^2=o(a^2/(\log a)^2)$, hence $B>0$ and $R_0=O((\log a)^2)$ again. With $0<2\eta<\delta$ the condition of Theorem 2 follows eventually. This proves Theorem 1. The square in Section 1 satisfies (3) directly.

## 3. The step and its parameters

For Proposition 3 move from $(a,b)$ to $(b,a)$ by steps
$$
                    (N-1,d+1)\longrightarrow (N,d).
$$
The first part is adjusted to the total, keeping $B,\gamma$ fixed. Throughout, $N,d\sim a$, $N-d=o(a)$ and the first part is asymptotic to $a^2$, since $B=o(a^2)$ and $D=a(\log a)^{O(1)}$ or less. These are legal diagrams and $h=o(a)$. Let $P(n,f)$ be the ordinary multiplicity at the adjusted diagram in $h_n[h_f]$. At an arbitrary selected step set
$$
 \begin{gathered}
     G=P(N,d)-P(N-1,d),\qquad L=P(N-1,d+1)-P(N-1,d),\\
    X=B/N,\qquad R=N/X,\qquad m=D/N,\qquad u=1+m,\qquad b_*= \sqrt{N/m}.
 \end{gathered}
$$
The symbol $b_*$ here is a fluctuation scale. We have
$$
   R\sim R_0\to\infty,\quad X\gtrsim N/(\log N)^2,\quad
   c_2\log R\le m\le C'R^K,\quad h=o(N/u^2).                                  \tag{5}
$$
We show $G>0$ and $|L|=o(G)$ on subsequences of any such steps. This suffices by selecting a nonincreasing step if the strict claim fails infinitely often.

We use [the fixed-site expansion (9)](../fixed-sites/Sites.md#3-the-fixed-site-expansion) with one spatial variable, base zero, positive alphabet $P$ and no negative alphabet. For $G$ put $(n,f,\iota)=(N,d,1)$. For the individual terms of $L$ use $(N-1,f,0)$ with $f=d,d+1$. Let $\xi$ be the spatial variable and $\zeta$ the count variable, of radii
$$
                    x=e^{-s/X},\qquad z=e^w<1,\qquad Z=\zeta/\xi^\iota .
$$
Take $s$ in a positive compact interval and allow all $0<z<1$. Put $H_f(\xi)=\sum_{j=0}^f\xi^j$, with zero for negative $f$, and
$$
 \begin{aligned}
     T_f&=\sum_{i\ge0} H_{f-i}(\xi)h_i[P],\qquad
     \mathcal C=\prod_{p\in P}(1-p)(1-p/\xi),\\
     U_f&=\exp\!\left(-\iota Z+\sum_{j\ge2}\frac{Z^j}{j}
                                                (H_f(\xi^j)-\iota)\right),\\
     B_f&=\log\mathcal C+\sum_{j\ge2}\frac{Z^j}{j}
                                (T_f^{(j)}-H_f(\xi^j)),\qquad
     B_{f,l}=[s_\gamma(P)]T_f^l\exp(B_f).
 \end{aligned}
$$
The superscript powers all letters including $\xi$. The desired coefficient at the indicated endpoint is
$$
        [\xi^{B-\iota n}\zeta^n]\,
                  (1-\xi)U_f\sum_{l\ge0}\frac{Z^l}{l!}B_{f,l}.                \tag{6}
$$
In particular the scalar part of the shifted logarithm starts at powers $\xi^0$ after the removal of the unit. The series of marked cycles in $B_f$ terminates after extraction at degree $D$.

## 4. Canceling the geometric sum

Write $F_\gamma=f^\gamma/D!$ and $K_0(P)=\sum_i h_i[P]$. Fix constants $c_3>0$ small and $C_3>1$ large. In $c_3 N\le l\le C_3 N$ and on a fixed small complex neighborhood in $s$ of the real interval, write
$$
           B_{f,l}=F_\gamma l^D H_f(\xi)^l
                                 \exp(E_f(l)+J_f(l)).                        \tag{7}
$$
Here $E_f$ uses $H_f K_0$ for the first cycles, $J_f$ corrects the cap, and all logs are real at real radii. We claim
$$
 \begin{gathered}
       E_f=o(N),\qquad J_f=o(1),\\
       E_f-E_f^{[1]}=o(z^2X),\qquad E_f-E_f^{[2]}=o(z^3X),                     \tag{8}
 \end{gathered}
$$
where $[j]$ omits cycles of lengths greater than $j$ in $B_f$. The bounds hold also for analytic derivatives of each fixed order on slightly smaller neighborhoods in $l/N,s,w$, allowing arbitrary phases of $\zeta$. In particular $E_f^{[1]}$ is independent of $\zeta$ and $E_f^{[2]}$ depends on it only through $\zeta^2$.

Indeed [the moving-position estimate](../fixed-sites/Marks.md#2-an-analytic-estimate-with-two-sets-of-labels) applies by (5), with its parameter a fixed multiple of $u$, at most a power of $\log N$. As in [the separated first power sum](../fixed-sites/Sites.md#41-separating-the-first-power-sum), scale the alphabet by $1/l$ and keep $e^{p_1}$ as base. The extra log is
$$
           \sum_{j\ge2}\frac{l^{1-j}}j p_j+B_f[P/l].
$$
At total degree $t$ the array from cycles of lengths $\ge j$, for $j=2,3$, has absolute power-sum norm after multiplication by $N^{t-1}$ bounded by $C_4^t z^j X/N$. The powered geometric sum is $O(X)$, even with arbitrary spatial phases. The $\log\mathcal C$ terms have bound $C_4^t/N$. Interpolation in these arrays as in [the analytic consequence of the estimate](../fixed-sites/Marks.md#24-consequences-used-in-the-comparison) gives (8) for $E_f$, uniformly in the stated regions. At fixed spatial radius and all phases the change of cap by one in $E_f$ costs $o(z^2 x^d)$, since a changed powered sum uses at most one new term of modulus at most $C_4^t x^d$. Changing from $\zeta$ to $\zeta/\xi$ at the positive radii costs $o(z^2)$.

### 4.1. The cap correction near the real point

Use the absolute power-sum norm of the insertion estimate of [Marks](../fixed-sites/Marks.md#24-consequences-used-in-the-comparison) on the unscaled alphabet. Its weights are $C_5u$ on $p_1$ and $\theta^j$ on $p_j$, $j\ge2$, for sufficiently large fixed $C_5$ and sufficiently small fixed $\theta$. Then $\sum_i 4^i\|h_i[P]\|+\|K_0^{-1}\|\le \exp(O(u))$. The exact identity
$$
 \begin{aligned}
    (1-\xi) T_f
       &=K_0(P)-\xi^{f+1}K_0(P/\xi)+W_f,\\
    W_f&=\sum_{i>f+1}(\xi^{f+1-i}-1)h_i[P]                                  \tag{9}
 \end{aligned}
$$
follows coefficientwise, including the zero coefficient at $i=f+1$. Thus $\|W_f\|+\|W_f/K_0\|\le e^{-c_6 N}$, since $u$ is at most polylogarithmic. On the neighborhood of the real $s$ interval, $|\xi-1|=O(1/X)$, so
$$
    \left\|\log\frac{K_0(P/\xi)}{K_0(P)}\right\|
      =\left\|\sum_{j\ge1}\frac{\xi^{-j}-1}{j}p_j\right\|
      \lesssim u/X .
$$
In fact $|\xi^{-j}-1|\le C(j/X)\exp(Cj/X)$. Subtracting the scalar geometric sum in (9) now gives
$$
          \left\|\frac{T_f}{K_0 H_f}-1\right\|
                        \lesssim (u/X)|\xi|^d +e^{-c_6 N}.                   \tag{10}
$$
The scalar denominator $1-\xi^{f+1}$ is bounded away from zero. Raise the ratio to $l$ by the binomial series and use the insertion estimate after subtracting one. This proves $J_f=O(uR\exp(-c_7R))=o(1)$ and the analytic bounds, including for complex $l/N$ near the real interval. At exact spatial radius retain the sharper bound $O(uR x^d)$. This is where estimating the two complete series separately would have cost too much.

For the difference $L$ use the smaller cap as reference. On this small spatial neighborhood at **exact** radius, with arbitrary count phase, the two individual products $U_f B_{f,l}$ have ratio $1+O(\Delta_d)$ where
$$
                          \Delta_d=uR x^d=o(1).                               \tag{11}
$$
The factors $H_f^l$ cost $O(R x^d)$ in log difference, $E_f$ and $J_f$ were just treated, and the change of $\log U_f$ costs $O(z^2 x^d)$ by the series for the added scalar letter. The quotient minus one divided by $\Delta_d$ is bounded on a fixed complex neighborhood in $l/N$ for these phases. The same bound holds for one derivative in the count phase, by analyticity on a fixed count-phase neighborhood for the difference, since the added scalar letter is small. This argument does not require a complex spatial neighborhood preserving the exact exponential $x^d$.

### 4.2. Arbitrary phases and small numbers of fixed sites

Write $p=X\arg\xi$, $\psi=\arg\zeta$ on principal intervals. For all phases and $0\le l\le 2N$ integral, put $L_0=\max(l,c_3 N)$. We claim
$$
        |B_{f,l}|\le F_\gamma L_0^D\exp(o(N))
                 \left(\frac{1+x^{f+1}+e^{-c_8N}}{|1-\xi|}\right)^l .          \tag{12}
$$
Expand (9) to power $l$. In a term with $j$ factors of the first two types, of which $t$ are of the second type, use scale $1/L_0$. Apart from the scalar factors, the first power sum in the complete series has coefficient
$$
                   \tau=(j-t+t/\xi)/L_0,\qquad |\tau|\le 1/x .
$$
Use $e^{p_1}$ initially. The other log terms give arrays as in (8), with $j-t+t/\xi^v$ in the numerator over $v L_0^v$ for $p_v$, $v\ge2$. The insertion is $W_f^{l-j}$. Mark the homogeneous degree of everything except $e^{p_1}$ by a variable of modulus two. The same array and insertion estimates hold, since doubling the weights leaves $\|W_f\|$ exponentially small by the complete series bound, decreasing $\theta$ if necessary. Hence the normalized extraction is bounded by $\exp(o(N))\exp(-c_8N(l-j))$. Restore $e^{\tau p_1}$ in degree $D$ by multiplying the degree-$i$ marked contribution by $\tau^{D-i}$. Cauchy's bound costs at most $2 x^{-D}=\exp(o(N))$, since $D/X=mR$ is polylogarithmic. Summing the binomial or multinomial coefficients proves (12).

For $|p|$ outside any fixed neighborhood of zero the ratio of the parenthesis in (12) to $H_f(x)$ is bounded strictly below one, since
$|1-\xi|^2=(1-x)^2+2x(1-\cos(p/X))$. Everywhere it is at most $1+o(1)$. In particular the absolute error in using (12) instead of the real factors away from the central region will be absorbed by exponential decay in $N$, also for (11) since $|\log\Delta_d|=O(R+\log u)$.

## 5. A joint stationary point near the count boundary

For $G$ define the log of the real term including its inverse monomial but omitting $1-x$,
$$
 \begin{aligned}
      \Phi(l,s,w)={}&(B-N)s/X-Nw+\log U_d
                     +l\log(z H_d(x)/x)-\log\Gamma(l+1)\\
                    &+\log F_\gamma + D\log l+E_d(l)+J_d(l).
 \end{aligned}                                                               \tag{13}
$$
Use $v=l/N$. On $c_3\le v\le2$, $s$ in a positive compact interval and $-2m\le w<0$ we have uniformly
$$
 \begin{aligned}
   \Phi_s/N&=1-v/s+o(1),&
   \Phi_{ss}/N&=v/s^2+o(1),\\
   \Phi_l&= w-\log R-\log(vs)+m/v+o(1),&
   -\Phi_{ll}&=(m/v^2+1/v+o(1))/N .                                        \tag{14}
 \end{aligned}
$$
In fact $H_d(x)\sim X/s$ with all fixed scaled derivatives, since the far endpoint has scaled distance tending to infinity. In $\log U_d$ the count unit has zero spatial derivative, and spatial derivatives of each fixed positive order through three are $O(X)$ by geometric summation. For instance at length $j$ absorb the derivative powers $(ji/X)^t$ for scalar indices $i\ge1$ in half the geometric exponent and sum $O(X/j^2)$ over $j$. Use (8) and the factorial estimates for the rest.

Choose $c_3$ sufficiently small in terms of $c_2$ in (5). For fixed $v,w$ minimize first over $c_3/2\le s\le4$. By (14) there is a unique interior minimum with $s=v+o(1)$. The minimized function is strictly concave in $l$ since its second derivative is $\Phi_{ll}-\Phi_{ls}^2/\Phi_{ss}$. Maximize it over $c_3\le v\le2$. The derivative at $c_3$ is positive by $m\ge c_2\log R$ and $w\ge-2m$. At $w=-2m$ the maximum has $v<3/4$. The maximizer and its associated $s$ are continuous in $w$, even if the upper endpoint is used.

At this pair consider $\Phi_w$. For $G$ use scalar weights $\omega_i=zx^i$ for $0\le i\le d-1$. Then
$$
            \Phi_w=l-N+\sum_{i=0}^{d-1}\frac{\omega_i^2}{1-\omega_i}
                        -z/x+o(z^2X)+o(1).                                  \tag{15}
$$
This is negative at $w=-2m$ and positive as $w\uparrow0$ by the count unit. At a zero $l\le N+o(N)$, so the maximum is interior. This gives the stationary point $(l_*,s,w)$ in all three variables. In particular $(1-z)^{-1}=O(N)$, $l_*/N=v_*$ is bounded away from zero, and
$$
                       \log z=\log R-m/v_*+O(1).                             \tag{16}
$$
In what follows use these same radii everywhere. Both derivatives in $l$ in (14) now hold at fixed $s,w$, also for the real source expression $\Phi_S$ at the smaller cap with $\iota=0,n=N-1$. In both cases the maximum at fixed radii is interior, separated from both ends by a fixed multiple of $N$. Indeed the $l$ derivatives differ by $o(1)$ and the target maximum lies a fixed distance in $v$ from both endpoints by (14)–(15). The width of either maximum is comparable to $b_*$. More explicitly, integrating the curvature in (14) from its maximum $\bar l$ bounds each real exponential relative to its maximum between $\exp(-C(l-\bar l)^2/b_*^2)$ and $\exp(-c(l-\bar l)^2/b_*^2)$ throughout the interval.

For $l<c_3 N$ apply (12). Relative to the real target expression at $v=1$ the log bound divided by $N$ is at most
$$
        (v-1)(w-\log R-\log s)+m\log c_3+O(1)+o(1).                          \tag{17}
$$
Here $v\log v$ is bounded down to zero. The first term is at most $2m+\log R+O(1)$, so take $c_3$ small enough that (17) is at most $-m$ eventually. The bound is unchanged up to $o(1)$ at the other endpoints. The count inverse differs by $O(m)$ in log, the spatial inverse by $O(R)$, the cap change costs $O(Rx^d)$ in the $H$ powers, and the scalar product changes by $O(1)$ in log after matching the count units. On the circles the modulus of $U_f$ is at most a bounded multiple of the real value by its log series. The global estimate (12) also discards every fixed spatial complement $|p|\ge c_9$ with $l\ge c_3N$ at cost exponentially small in $N$ relative to the corresponding real maximum. We may stop at $2N$ as all $l>n$ have zero count integral. These arguments preserve any polynomial saving and the factor (11).

## 6. Inversion at the smaller fluctuation scale

Let
$$
     V=\sum_{i=0}^{d-1}\sum_{j\ge2}j\omega_i^j,\qquad
     A_*=\frac{(1-x)\exp(\max_l\Phi_*)}{X\sqrt N},\qquad
     C_*=\min(1,b_*/\sqrt V),
$$
where $\Phi_T=\Phi$ and $\Phi_S$ refers to the smaller unshifted cap. The maxima are in $[c_3N,2N]$. The unshifted variance sum has one additional term in the index $i$, of order $O(z^2x^{2d})$, and $V\gtrsim z^2X$ by the terms with $X\le i\le 2X$. The same $C_*$ works for both. We prove, on subsequences,
$$
                      G\gtrsim C_* A_T,\qquad
                |L|\lesssim\Delta_d C_* A_S .                               \tag{18}
$$

We give the details that change from [inversion for fixed sites](../fixed-sites/Sites.md#6-inverting-the-count-and-spatial-variables). For fixed $l$ on the central interval, normalize the integrand without $1-\xi$ by its positive real value and suppress the inverse monomial phase. For small $|p|$ its modulus is at most
$$
       C_{10}\exp\{-c_{10}N p^2-c_{10} z^2 X\|\psi\|_\pi^2
                                       -c_{10} z^3 X\psi^2\},                 \tag{19}
$$
with $\|\psi\|_\pi$ distance to $\pi\mathbb Z$. For a cap difference there is the additional factor (11), with the real term at the smaller cap as normalization. For (19), $H_f^l$ gives the spatial loss by the variance of the scaled geometric progression and bounded third moments. In $\log U_f$ use lengths two and three on indices between $X$ and $2X$. The two phase losses at $p=0$ dominate the two indicated count terms in sum, since $z^3\le z^2$ and the only common zero on the circle is at zero. Perturbing the phases by $p$ costs $O(Xp^2)$ after keeping half the losses. The term $-Z$ costs only a constant. For (8) use the real-part second-derivative bound at zero first in $E_f^{[1]}$, then modulo $\pi$ in $E_f^{[2]}-E_f^{[1]}$, then modulo $2\pi$ in $E_f-E_f^{[2]}$. The first derivatives in phases are imaginary there. Thus all increases are absorbed, with $J_f=o(1)$. This applies also to real $l$ in the central interval by the analytic continuation of (7). The factor $(1-\xi)/(1-x)$ is $1+O(|p|)$ on this neighborhood.

### 6.1. Longer cycles with fluctuation comparable to or larger than the fixed sites

First suppose $V\gtrsim b_*^2$. Then $z\to1$. In fact for $z\le1-\delta'$ with fixed $\delta'>0$,
$$
               V=O_{\delta'}(z^2X),\qquad
                    z^2X/b_*^2=mz^2/R\longrightarrow0 .
$$
For the limit use $m=O(\log R)$ or pass to $m/\log R\to\infty$ and use (16). When $z\to1$, (16) gives $m=O(\log R)$ and $X=o(b_*^2)$. Put $\beta=1-z$.

If $X\beta\to\infty$, $V\asymp X/\beta$ by geometric summation. At fixed $l$ the normalized count integral together with the spatial one has absolute value $O(1/(\sqrt N\sqrt V))$ in $dp\,d\psi$, with the multiplier $\Delta_d$ for $L$. On the target it has a positive lower bound of the same order for $|l-l_*|\le C_{11} b_*$, for any fixed $C_{11}$, after including the inverse monomial phase and normalized $1-\xi$. Here is the argument with the two scales.

* As in [the scalar angular bound](../fixed-sites/Sites.md#62-count-radius-bounded-below-with-x1-ztoinfty), reserve a fixed small fraction of the log terms through $j\le c\min(X,1/\beta,1/|\psi|)$. For small angles the additional exponent loss is at least $c' X\psi^2/(\beta+|\psi|)$ up to a spatial cost $O(Xp^2)$, using the length-two and length-three bound for short intervals. This controls $\min(V\psi^2,\sqrt V|\psi|)$ as $X\beta\to\infty$. For count angles outside a small interval use (19), with $z\to1$. Thus the scaled tails are uniformly integrable. The cycle error in (8) has angular growth $o(X)(p^2+\psi^2)$ and is absorbed.
* The spatial and count quadratic orders are $N,V$. The scaled eigenvalues are bounded away from zero and infinity. The spatial part of the longer-cycle sum has order $O(X)$, so its mixed quadratic term after scaling is $O(\sqrt{X/N})$ by Cauchy–Schwarz. The scaled third-order errors vanish by $O(N)$ for the spatial third moment sum and $O(X/\beta^2)$ for the count, dividing by $N^{3/2}$ and $V^{3/2}$ respectively. Use the cube of the sum bound for mixed errors, and (8) for the marked terms. The correction $-Z$ in the log is bounded with its derivatives.
* At the target the phase gradients after the inverse monomial vanish at $l_*$. Changing $l$ by $O(b_*)$ changes the gradients by $O(b_*)$ using (7)–(8). Thus the scaled shifts are bounded by $b_*/\sqrt N=O(1)$ and $b_*/\sqrt V=O(1)$. The Fourier transform of the limiting Gaussian on any convergent subsequence is strictly positive at that displacement, uniformly for bounded shifts. This proves the lower estimate. In particular it only uses $V\gtrsim b_*^2$, even if $V=o(N)$.

If $X\beta$ stays bounded, use [the scalar geometric conditioning argument](../fixed-sites/Sites.md#63-count-radius-bounded-below-with-x1-z-bounded). We specify why it still works. The multiset product in $U_f$ on the weights $zx^i$ has count $K_1$ with standard deviation $\sigma\asymp 1/\beta\asymp\sqrt V$, and $U_f$ also contains the subtraction $\exp(-ZH_f)$. We have $\sigma\gtrsim X\gg\sqrt N$, $1/\beta=O(N)$ and $X=o(N)$. Restrict to $|p|\le N^{-2/5}$ by (19). Retaining arbitrarily many fixed positive scalar indices in the product discards $|\psi|>N^{-2/3}$ to any required polynomial order, since each gives $O(1/(X|\psi|))$ and the remaining factors still have (19) up to constants. On the smaller arc, after separating that whole multiset product, the remaining log can be frozen at $\psi=0$ up to an integral linear phase and error
$$
                    O(|\psi|+N(|p||\psi|+\psi^2)) .
$$
Indeed the real count derivative is rounded to the nearest integer and (8) bounds the mixed and second derivatives. The absolute count integral of the normalized product costs $O(\log N/\sigma)$ by the unit, so this error gives $o(1/\sigma)$ after count integration. The spatial bound remains Gaussian because subtracting the scalar linear sum costs $O(Xp^2)$. For $L$ freeze the multiplier in (11) as well. Its count derivative is bounded after division by $\Delta_d$ by the same analytic bounds used for (11), since the added letter has modulus at most $x^{d+1}$.

Restoring the full count integral of the frozen term extracts the multiset count at $n$ less the rounded derivative. The geometric count mass is $O(1/\sigma)$ everywhere and $\gtrsim 1/\sigma$ within $o(\sigma)$ of its mean, by the log-concavity and moment argument in the cited section. In the central target range its requested displacement after freezing is $O(1+b_*)=o(\sigma)$. At that count the conditional second moment about the unconditional mean for the scaled spatial sum is $O(X)$, because the unit has zero spatial weight and maximum mass $O(1/\sigma)$. This is $o(N)$, so restoring the unconditional spatial phase gives the same Gaussian spatial calculation at bounded $\sqrt N p$. This proves the same fixed-$l$ upper and central lower estimates.

For both cases sum over $l$. The real curvature in (14) makes the total upper bound $O(b_*)$ times the maximal term. The target central interval of radius $b_*$ has a positive lower bound of that order. For any fixed larger multiple the additional central terms are eventually positive and the absolute tail beyond it is arbitrarily small in this normalization. The spatial Jacobian is $1/X$. This proves (18) when $V\gtrsim b_*^2$.

### 6.2. Smaller variance from the longer cycles

Suppose now $V=o(b_*^2)$. We sum over $l$ first, keeping the entire interval $[c_3 N,2N]$. Even when $l_*$ is within $o(b_*)$ of $N$, the terms with $l>n$ can be retained since their count integrals vanish by (6). This avoids introducing a boundary in a region of large terms.

Let $\bar l$ be the real maximum at the corresponding endpoint, using the smaller cap for $L$. Include the inverse monomial and divide the phased sum, with $1-\xi$ omitted, by $b_*\exp(\Phi_*(\bar l))$ and for $L$ also by $\Delta_d$. For $|p|$ small its modulus is at most
$$
                     C_{12}\frac{\exp(-c_{12} N p^2)}{1+b_*^2\psi^2}.         \tag{20}
$$
The bound without the denominator follows by (14) and (19). To see the extra decay, remove $\exp(\mathrm i l\psi)$ and differentiate the remaining summand in $l$. For the individual product, its log derivative has modulus at most a constant times
$$
        |l-\bar l|/b_*^2 + |p|+
              (z^2X/N)\|\psi\|_\pi+(z^3X/N)|\psi|+1/N .                     \tag{21}
$$
This follows from (14), the bounded spatial derivatives of $\log H_f$ in $p$ and (8), separating the part periodic modulo $\pi$. The second log derivative is $O(1/b_*^2)$. For the bounded difference multiplier in (11), use derivatives $O(1/N)$ and $O(1/N^2)$ without taking its logarithm.

The square of (21) times the Gaussian envelope from (14), (19) costs $O(1/b_*^2)$ after reducing the decay constants. In particular for $j=2,3$ and the corresponding angle $t$ we use
$$
              (z^j X/N)^2 t^2 e^{-c z^j X t^2}
                             \lesssim z^j X/N^2\le 1/N.
$$
Thus the integral of the absolute second derivative in $l$, divided by the stated normalization, is $O(b_*^{-2}\exp(-c_{12} Np^2))$. The same holds for the sum of absolute second differences by integrating over unit intervals, with exponentially small endpoint terms. Multiplying the Fourier series by $(1-e^{\mathrm i\psi})^2$ takes exactly those differences. This gives (20).

For the central target use the coordinates
$$
         y=(l-l_*)/b_*,\qquad t=\sqrt N p,\qquad q=b_*\psi .
$$
For bounded $y,t,q$ the full complex log with the inverse monomial, minus $\Phi(l_*)$, equals
$$
        -\tfrac12 C_l y^2-\tfrac12 C_s t^2+\mathrm i yq+o(1),
     \qquad C_l=-b_*^2\Phi_{ll},\qquad C_s=\Phi_{ss}/N.                      \tag{22}
$$
Both real coefficients are bounded above and below by positive constants by (14). The linear terms vanish by stationarity. The spatial change in the $l$ derivative costs $O(b_*/\sqrt N)=o(1)$ on the scaled box, and the mixed count term comes from $Z^l$, with correction $O(z^2X/N)+o(1)=o(1)$ by (8). For the count part of $\log U_f$, subtract its linear phase and use $|e^{\mathrm i t}-1-\mathrm i t|\le t^2/2$ in the positive series. Its total error on this box is $O(X/N+V/b_*^2)=o(1)$ by bounding the square of a sum by twice the sum of squares. This argument remains valid close to the unit pole. The subtraction $-Z$ is smooth. The marked count correction is $o(z^2X/b_*^2)+o(1)=o(1)$ after centering, with negligible mixed spatial term by (8). The remaining third derivatives in $l/N$ and $p$ are $O(N(1+m))$ and hence sufficient, because $m$ is polylogarithmic. This proves (22).

Use (14), (19) to sum over $l$ by a Riemann sum in $y$. At bounded $t,q$ the normalized result at the target is
$$
               \sqrt{2\pi/C_l}\exp(-C_s t^2/2-q^2/(2C_l))+o(1).
$$
Its integral is bounded below by a positive constant. The bound (20) permits integration on the full scaled domain with negligible tails. The ratio $(1-\xi)/(1-x)$ tends to one on bounded scaled spatial boxes. The sum contributes $b_*$ which cancels the Jacobian $1/b_*$ of the count phase. This proves (18) in the remaining case.

## 7. Comparing the two changes

In the scalar multiset for $G$ the unit removal and shift give weights $zx^i$ through $i=d-1$, compared with $i=d$ for the smaller unshifted cap. The log cost of the last factor is $O(zx^d)$. The explicit exponential for the removed first cycles changes by $O(1)$ in the log since $(x^{-1}-1)H_d(x)=O(1)$. The two marked logs in (7) change by $o(1)$ by (8)–(10) and the estimate for the shift. The ratio of the inverse monomials from source to target is $zx^{-N}$ and the first cycles supply $x^l$. Consequently, uniformly for $c_3 N\le l\le 2N$,
$$
      \Delta_d\exp(\Phi_S(l)-\Phi_T(l))
            \lesssim u R z\, x^{d+l-N}
            \le u R\exp(-c_{13} R)\longrightarrow0 .                         \tag{23}
$$
Indeed $d-N=o(N)$ and $u=O(R^K)$ by (5). This bound passes to the two maxima. Now (18) gives $G>0$ and $|L|=o(G)$, so the step is eventually strictly increasing along the selected subsequence. This proves the strict increase used in Section 2. We next evaluate its size.

## 8. The limiting multiplicity ratio

Write $P_0=P(N-1,d)$ for the unshifted multiplicity at the smaller cap. We show with the stationary parameters in (13)–(16) that
$$
          P_0\sim r_*G,\qquad r_*=z\exp\big(s(N-l_*)/X+z\big).               \tag{24}
$$
This includes parameters with $r_*\to0$ or $r_*\to\infty$. In particular $P_0>0$ eventually. It is important to get a relative error after comparing the two **signed** integrals.

For a fixed central $l$ on a small spatial ball, the exact ratio of the unshifted integrand to the gain integrand, including both inverse monomials, is
$$
 \begin{aligned}
     r_l(\xi,\zeta)={}&\frac{\zeta\,\xi^{l-N}}{1-\zeta\xi^d}
            \exp\big(\zeta(\xi^{-1}-1)H_d(\xi)\big)\\
        &{}\times \exp(E_{\rm un}-E_{\rm gain}+J_{\rm un}-J_{\rm gain}) .    \tag{25}
 \end{aligned}
$$
The inverse monomial ratio is $\zeta\xi^{-N}$ and the fixed powers supply $\xi^l$. The scalar products for the unshifted and gain integrands are respectively
$$
    \exp(-\zeta H_d)\prod_{i=0}^d(1-\zeta\xi^i)^{-1},
       \qquad
    \exp(-\zeta H_d/\xi)\prod_{i=0}^{d-1}(1-\zeta\xi^i)^{-1}.
$$
In particular the sign of the scalar exponential in (25) is positive.

At real radii $(x^{-1}-1)H_d(x)=x^{-1}(1-x^{d+1})=1+o(1)$. By (8)–(10) the last exponential in (25) is $1+o(1)$ uniformly. Thus
$$
      r_l(x,z)=r_*\exp\big(-s(l-l_*)/X+o(1)\big),\qquad
               \max\Phi_S=\max\Phi_T+\log r_*+o(1).                          \tag{26}
$$
The second equality follows by the curvature bound and $b_*/X=o(1)$, completing the square. Outside $|l-l_*|\le C_{14} b_*$ the shifted Gaussian upper bound has arbitrarily small relative mass for large $C_{14}$. On central $l$ intervals and bounded angular boxes in $(\sqrt N p,\sqrt V\psi)$ in the Gaussian case of Section 6.1, or $(\sqrt N p,b_*\psi)$ in Section 6.2, (25) is $r_*(1+o(1))$. Indeed the spatial phase in the first factor costs $O(R|p|)$ and the $E$ difference is $o(z^2 X/X)=o(1)$ by the derivative in the count coordinate, since $\xi$ is within $O(1/X)$ of one.

Here are details for passing to the integrals.

* In the Gaussian case of Section 6.1 apply the absolute scaled tail estimates at both endpoints, now without the multiplier for $L$. The central ratio and the lower bound for $G$ give (24) by first taking bounded boxes and then increasing their size. In Section 6.2 first use (20) at both endpoints to restrict the *summed* integrals. On bounded angular boxes, truncate the $l$ sum using (14), (19), (26), and use the central ratio there. Taking these limits in this order avoids needing absolute integrability of each fixed-$l$ summand on the smaller count scale.
* When $X(1-z)$ is bounded in Section 6.1, restrict to $|p|\le N^{-2/5}$, $|\psi|\le N^{-2/3}$. For each central $l$, the ratio (25) divided by its **own** real value differs from one by $O(R|p|+|\psi|)$. For the last exponential use analytic derivatives on a small spatial and count-phase neighborhood. The shift costs $o(1)$ there by (8), and (10) stays exponentially small in $R$ up to a polynomial in $R$. For the extra multiset factor use $|\xi^d|\le e^{-cR}$. The displayed error absorbs the logarithm in the bound for the absolute count integral in Section 6.1. We can therefore replace that ratio by its real value at each $l$ before invoking (26). The integrated upper bound without a logarithmic loss and the central target lower bound give (24) in this case as well.

In particular (18) and (26) give $L=o(P_0)$, while (23) gives $L=o(G)$. Thus the actual source $P(N-1,d+1)=P_0+L$ is positive eventually and
$$
             \frac{P(N,d)}{P(N-1,d+1)}
                  =\big(1+r_*^{-1}\big)(1+o(1)).                             \tag{27}
$$
To eliminate the stationary parameters use
$$
          \log z=\log R+\log(v_*s)-m/v_*+o(1),\qquad s=v_*+o(1)                \tag{28}
$$
from (14). If $z$ stays bounded away from one, (15) and summation of the geometric series give
$$
          \frac{s(N-l_*)}{X}=
                  \sum_{j\ge2}\frac{z^j}{j}+o(1)
                            =-\log(1-z)-z+o(1).                              \tag{29}
$$
Indeed $(s/X)\sum_{i<d}x^{ji}\to1/j$ at each fixed $j$ with a uniform bound, and (8) gives $o(1)$ after dividing by $X$. Also $|1-v_*|=O(z^2/R+1/N)$, so $m|1-v_*|=o(1)$ by the estimate at the start of Section 6.1. Therefore $z\sim R e^{-m}$ and $r_*\sim z/(1-z)$. Equation (27) is asymptotic to $e^m/R$.

If $z\to1$, retaining any fixed number of lengths in the sum in (29) gives a lower bound up to $o(1)$ on its left side. This proves $s(N-l_*)/X\to\infty$ and $r_*\to\infty$. Hence the ratio in (27) tends to one. For this case (15) gives $v_*\le1+O(1/N)$, using the positive length-two sum of order $z^2X$ to absorb the $o(z^2X)$ term. Thus (28) gives $m-\log R\le o(1)$, as $m/N\to0$. This proves in both cases
$$
              \frac{P(N,d)}{P(N-1,d+1)}
                             \sim\max(1,e^m/R).
$$
The error in the logarithm tends uniformly to zero over the steps of any sequence in (3), since a violating step could itself have been selected. Sum over the steps to get Proposition 3. For fixed gap $D/N=D/a+o(1)$ and $\log R=\log R_0+o(1)$ at every step, proving the stated equivalent. $\square$

## 9. What the restriction measures

In the range (3), the argument uses the product of the longest side $h$ with $(1+D/a)^2$. The power $8+\delta$ in (1) results from applying (4) to both powers and then $R_0=O((\log a)^2)$. At smaller $D$ the direct bound of [the fixed-site draft](../fixed-sites/Sites.md#1-two-bounds-in-terms-of-the-largest-row-and-column) can be much stronger.

For a family on the transition itself take $a\to\infty$, $b=a+1$, $B=\lfloor a^2/(\log a)^2\rfloor$, and use the square of side $\lfloor\sqrt{c a\log(a^2/B)}\rfloor$ for any fixed $c>0$. Then $m/\log R\to c$. At the stationary point of Section 5 one has
$$
                        v_*\longrightarrow\min(c,1).
$$
Indeed (16) and $z<1$ bound $\limsup v_*$ by $c$, and (15) bounds it by one. On any subsequence with $v_*$ bounded away from one, (15) forces $z\to1$ since $X=o(N)$. Equation (16) then gives $v_*\to c$. In particular for $c>1$ one has $\log z/\log R\to 1-c$. For $0<c<1$ the count supplied by longer cycles has limiting fraction $1-c$. This describes the real maximizer, without asserting a probability law for the signed summands of (6).

The estimates do not give the unrestricted comparison for a tail with one side proportional to $a$. They also give no numerical threshold for (1) or (2).
