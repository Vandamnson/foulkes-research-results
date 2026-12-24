# A third-row bound for the ordinary Foulkes conjecture

Research draft of 23 December 2026, in characteristic zero. This argument, the [cycle estimate](Cycles.md) and the earlier project results used here await independent mathematical review.

## 1. Results

Take $b>a$, $\lambda=(A,B,\gamma)\vdash ab$ with zero padding. Use the notation
$$
 \begin{gathered}
     S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\\
          q=\lambda_3,\qquad L=\ell(\lambda),\qquad
          D=\sum_{i\ge3}\lambda_i,\qquad h=\max(q,\ell(\gamma)).
 \end{gathered}
$$
All logarithms are natural. We write $\lesssim$ for an inequality up to a constant and $\asymp$ for the relation in both directions.

**Theorem 1.** There exist $\epsilon>0$ and $a_0$ such that for all $b>a\ge a_0$,
$$
              \boxed{\qquad \lambda_3\le\frac{\epsilon a}{1+\log\log a}
                                    \quad\Longrightarrow\quad S\le T .\qquad}  \tag{1}
$$
There is no separate height, area, gap or second-row condition.

**Theorem 2.** For $B>0$ put $R_0=a^2/B$ and $\Lambda=1+\max(0,\log R_0)$. There are absolute $\epsilon>0$ and $a_0$ such that for all $b>a\ge a_0$,
$$
                \boxed{\qquad
        q\le\epsilon\min\{a,\max(a,D)/\Lambda\}
                                 \quad\Longrightarrow\quad S\le T .\qquad}    \tag{2}
$$
In particular the third-row allowance becomes linear when the tail has area at least $a\Lambda$. The constants and onset are unevaluated. The unrestricted comparison remains open.

The [earlier short-side comparison](../short-sides/Sides.md#1-a-comparison-without-an-area-hypothesis) used $h\le a/(\log a)^{8+\delta}$, for fixed $\delta>0$. Its large-area argument required $h(1+D/a)^2=o(a)$. Our [supporting estimate](Cycles.md) replaces this side condition by one at the scale of the number of permutation fixed points. We keep the free Schur specialization exactly. To handle a potentially large change of the longer cycles under that specialization, we shift the summation variable for the number of fixed points in the complex plane before integrating the count angle.

### 1.1. A direct comparison at a subquadratic second row

We use the following direct comparison.

**Proposition 3.** On a sequence with $a\to\infty$, suppose
$$
 \begin{gathered}
    b>a,\quad b/a\to1,\quad B>0,\quad R_0\to\infty,\quad
             R_0\le C(\log a)^2,\qquad 1\le D/a\le C R_0^K,\\
    N=\min(a,D/\log R_0),\qquad h=o(N).
 \end{gathered}                                                               \tag{3}
$$
Here $C,K>0$ are fixed. Then eventually $T>S$. The proof of strictness does not use the ratio in Theorem 4.

A tail occupying $o(N)$ rows of length $o(N)$ may still use many more than $N$ boxes. In the proof $N$ is the scale of the fixed-site count. The argument gives a positive outer increment and a negligible change at the cap in each selected step. If strict comparison failed infinitely often we could choose a nonincreasing step in every such path. We therefore work along subsequences of arbitrary selected steps.

**Theorem 4.** Under (3) both multiplicities are eventually positive. Put $g=b-a$, $y_+=\max(y,0)$ and let $c(\square)$ be the content in $\gamma$ itself, column minus row. Then
$$
     \log(T/S)=
        \sum_{n=a+1}^b\left(
            \sum_{\square\in\gamma}\frac{1}{n+c(\square)}
                      -\log\frac{n^2}{B}\right)_+ +o(g).
$$
For fixed positive gap this gives the equivalent
$$
             \boxed{\qquad
              \frac{T}{S}\sim
               \max\left\{1,\frac{B}{a^2}
                           \prod_{i=1}^{\ell(\gamma)}
                                     \left(1+\frac{\gamma_i}{a-i}\right)
                           \right\}^g .\qquad}
$$
The [earlier area-only ratio](../short-sides/Sides.md#8-the-limiting-multiplicity-ratio) applies with stronger side restrictions. The [transpose example](Third.md#9-two-tails-of-equal-area) below shows why the shape enters this extension.

## 2. Deductions

By a failure we mean $S>T$. Consider any sequence of failures with $a\to\infty$ and $q=o(a)$. We first derive the restrictions used in both deductions.

* We have $L\le a$ by Pieri. The [relative-gap comparison](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [quadratic second-row comparison](../quadratic-second/Second.md#1-result-and-outline) give $b/a\to1$ and $B=o(a^2)$. The [two-box comparison](../slot-complex/Slots.md#1-main-result) lets us take $D\ge a$ eventually, so $B>0$.
* Since $D\le aq=o(a^2)$ we have $A\sim a^2$. The [first-row estimate](../binary-minors/Minors.md#1-the-first-row) gives $D<a^{9/5}(\log a)^5=o(a^2/(\log a)^2)$. Thus [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) gives $B\gtrsim a^2/(\log a)^2$ and $R_0=O((\log a)^2)$.
* [The product bound, Corollary 2](../binary-distance/Distance.md#1-two-distances-from-the-third-row) gives
$$
          L\le\max(\sqrt{2B},q+B/(a-q))+o(B/a)
                      =O(q+a/\sqrt{R_0})=o(a).                               \tag{4}
$$
The [variation argument in the short-side comparison](../short-sides/Sides.md#2-deductions-from-proposition-3) now gives $D/a=O(R_0^3)$. Explicitly, at upper block size two in [the equal-coordinate theorem](../thin-classes/Thin.md#1-the-comparison) the product is $1/R_0$, the second row exceeds $a^{3/2}$ eventually and the padded lower list has $b-o(a)$ zeros. Pairing these zeros with all nonzero entries gives $Z^2\gtrsim D/a$ for the parameter there. Take $p=2/3$ in its $Z^p=O(R_0)$ bound.

If (2) fails for every choice of constants, take failures with $\epsilon\to0$ and $a\to\infty$. Then $q=o(a)$, so these restrictions hold, and $q=o(N)$ by the hypothesis in (2). Since $N\ge a/\log R_0$ and $R_0\to\infty$, (4) gives $h=o(N)$. This contradicts Proposition 3. If (1) fails in the same manner, $q=o(a/(1+\log\log a))$ also gives $q=o(N)$ because $R_0=O((\log a)^2)$. This proves both deductions. No condition on the height of the supplied diagram is needed in (1) or (2).

## 3. Changing the degrees

For the rest of the proof assume (3). Set
$$
       m=D/N,\qquad u=1+m,\qquad X=B/N,\qquad R=N/X,\qquad b_0=\sqrt{N/m}.
$$
Distinguishing $N=a$ from $N<a$ gives
$$
 \begin{gathered}
    m=\max(\log R_0,D/a)\to\infty,\qquad
    1\le a/N\le\log R_0,\qquad R_0/(\log R_0)^2\le R\le R_0,\\
    \log R\sim\log R_0,\qquad u=O(R^{K_1}),\qquad
    X\gtrsim N/(\log N)^2,\quad X=o(N),\quad
    a/X=(a/N)R .
 \end{gathered}                                                               \tag{5}
$$
Here and below fixed constants may depend on (3). In particular $N,X$ exceed $a$ divided by fixed powers of $\log a$, and $h=o(N)$.

Keep $B,\gamma$ fixed, adjusting the first part to the required total. Write $P(n,d)$ for the multiplicity in $h_n[h_d]$ at that label. Put $g=b-a$, and take $\min(g,\lfloor c_0N\rfloor)$ steps from $(a,b)$ of the form
$$
                      (n-1,d+e)\longrightarrow(n,d).
$$
Divide the total inner drop $g$ as evenly as possible, ending at inner degree $a$. Thus $e\ge1$, $e=O(1+a/N)$, $n,d\sim a$, $d\ge a$ and $n-d\le c_0N$. We will choose the small fixed $c_0$ after locating the central interval of fixed points. All intervening diagrams are legal by $B+D=o(a^2)$ and (3). The remaining outer increases to $b$ are weakly increasing in multiplicity by multiplication by pure highest vectors in the symmetric algebra.

At a selected step use
$$
            G=P(n,d)-P(n-1,d),\qquad
            L_0=P(n-1,d+e)-P(n-1,d).
$$
The goal is $G>0$, $|L_0|=o(G)$. Use the [binary fixed-site expansion](../short-sides/Sides.md#3-the-step-and-its-parameters), which is an exact identity. For $G$ set $(n_*,f,\iota)=(n,d,1)$. For the individual terms of $L_0$ use $(n-1,f,0)$ with the respective caps $f=d+e,d$. Take spatial and count variables $\xi,\zeta$, and put
$$
 \begin{gathered}
    Z=\zeta/\xi^\iota,\quad H_f=H_f(\xi)=1+\xi+\cdots+\xi^f,\quad H_f=0
                          \ \ (f<0),\\
    T_f=\sum_{i\ge0}H_{f-i} h_i[P],\qquad
    \mathcal C=\prod_{v\in P}(1-v)(1-v/\xi),\\
    U_f=\exp\left(-\iota Z+\sum_{j\ge2}\frac{Z^j}j
                                     (H_f(\xi^j)-\iota)\right),\\
    B_f=\log\mathcal C+\sum_{j\ge2}\frac{Z^j}j
                                     (T_f^{(j)}-H_f(\xi^j)),\qquad
    B_{f,l}=[s_\gamma(P)]T_f^l \exp(B_f) .
 \end{gathered}
$$
Here $P$ in symmetric functions is a small alphabet, and the superscript replaces every letter including $\xi$ by its $j$th power. The required number is
$$
             [\xi^{B-\iota n_*}\zeta^{n_*}]\,
                       (1-\xi)U_f\sum_{l\ge0}\frac{Z^l}{l!} B_{f,l}.          \tag{6}
$$
The index $l$ counts fixed points of the outer permutation. For $G$ the factor $1-Z$ removing the scalar unit is included in $U_f$. Thus its individual $l$ terms need not have a sign. All terms with $l>n_*$ have zero count integral.

## 4. Analytic estimates for the small alphabet

Use radii
$$
 x=e^{-s/X},\qquad z=e^w,\qquad -2m\le w<0,\qquad
               w\le -m/4\quad\text{if }m>8\log R_0.                           \tag{7}
$$
The real $s$ is in a fixed positive compact interval. Let $p=X\arg\xi$, $\psi=\arg\zeta$ on principal intervals. We use fixed small complex neighborhoods in $s$ and $w$ for the marked coefficient, including all count phases. When $p$ is small this means replacing $s$ by $s-\mathrm i p$ and $w$ by $w+\mathrm i\psi$. In geometric bounds with arbitrary spatial phases the spatial radius is unchanged. Letters in the marked part have positive small degree, so its expansion can always be truncated. The scalar product $U_f$ is considered separately on the actual circles.

Write
$$
              H_\gamma(l)=F_\gamma\prod_{\square\in\gamma}
                                      (l+\operatorname{cont}(\square)).
$$
By the hook-content formula this is $s_\gamma(1^l)$ for integers $l\ge h$ and has an analytic log near every compact positive interval in $l/N$. Here $F_\gamma$ is as in [Cycles](Cycles.md#1-two-estimates-for-symmetric-group-characters). For $l/N$ in any such interval and small spatial phases we claim
$$
              B_{f,l}= H_\gamma(l) H_f^l \exp(E_f(l)+J_f(l)),
           \qquad E_f=o(N/m),\qquad J_f=o(1).                                \tag{8}
$$
The logarithms are real on real parameters. The estimates include all fixed orders of derivatives in $s,w,l/N$ on smaller neighborhoods. In $E_f$ we replace $T_f$ in the fixed cycles by $H_f K_0$, where $K_0=\sum_i h_i[P]$. The correction for the cap in these cycles is $J_f$.

### 4.1. Longer cycles and the free specialization

Scale $P$ by $1/l$. The free specialization $K_0^l$ has base $e^{p_1}$ with additional log $\sum_{j\ge2} l^{1-j}p_j/j$. Its normalized coefficient is exactly $H_\gamma(l)/(F_\gamma l^D)$, also by polynomial continuation. We apply [Lemma 3 of Cycles](Cycles.md#2-the-estimate-with-an-analytic-array) with scale $N$ and $u=1+m$. The free array consists of single cycles of exponentially bounded coefficients after extracting the power $N^{1-j}$. Its $W$ in that lemma can be made arbitrarily small.

For $B_f[P/l]$, $\log\mathcal C$ has $W=O(1/N)$ including its singleton. A length-$j$ term at small degree $ij$ has, before the complete power-sum coefficients, magnitude at most
$$
                         (X/N)\,z^j C_1^{ij}
$$
in the array. Indeed $|H_{f-i}(\xi^j)|\le C X$ and the phases, fixed neighborhoods and the factor $N^{ij-1}/l^{ij}$ give this estimate. Thus by [equation (11) of Cycles](Cycles.md#3-consequences-for-complete-series) its contribution summed over all cycles has
$$
      W\lesssim (X/N)\, z^2\exp(\epsilon_1 u)                                 \tag{9}
$$
for any fixed small $\epsilon_1>0$. This remains true if one first multiplies each degree by a fixed exponential factor. In particular we may use $\epsilon_1$ so small that
$$
              u^j z^2\exp(\epsilon_1 u)=o(R)
                         \quad\text{for every fixed }j\ge0 .                 \tag{10}
$$
For $m\le 8\log R_0$ this follows from (5), and otherwise from (7). The bound (9) tends to zero. Taking the log difference from the free specialization using (5) of Cycles proves the estimate for $E_f$ since $u^2 z^2\exp(\epsilon_1u)=o(R)$. These estimates are analytic, including for arbitrary count phases and neighborhoods there. They also hold for $E_f$ alone at arbitrary spatial phases.

At exact spatial radius a cap change from $d$ to $d+e$ changes each powered sum by at most $e x^d C_2^{ij}$. Indeed the newly allowed indices are at least $d+1-i$ when that number is positive, and $x^{-ij}$ is at most exponential in $ij$. The change of $E_f$ is therefore
$$
                  O(e u z^2 \exp(\epsilon_1u)x^d)=o(eR x^d).                 \tag{11}
$$
Changing $Z$ from $z$ to $z/x$ at real radii costs $o(N/(m X))=o(R)$ in $E_f$ by the derivative estimate.

### 4.2. Fixed-cycle cap and the difference multiplier

In the norm of [Cycles, (10)](Cycles.md#3-consequences-for-complete-series) before scaling, use the exact identity of [the geometric sum](../short-sides/Sides.md#4-canceling-the-geometric-sum),
$$
 \begin{aligned}
       (1-\xi)T_f&=K_0(P)-\xi^{f+1}K_0(P/\xi)+W_f,\\
       W_f&=\sum_{i>f+1}(\xi^{f+1-i}-1)h_i[P].
 \end{aligned}                                                               \tag{12}
$$
The norm of $W_f$ and that of $W_f/K_0$ are at most $e^{-c_3 a}$, since $f\sim a$, $u$ is polylogarithmic and the complete functions have a norm sum at any fixed geometric enlargement bounded by $\exp(O(u))$ for small enough $\theta$. This holds at all phases. For $|\xi-1|=O(1/X)$ the log of $K_0(P/\xi)/K_0(P)$ has norm $O(u/X)$ since $|\xi^{-j}-1|\le C(j/X)e^{Cj/X}$. Thus
$$
              \left\|T_f/(H_f K_0)-1\right\|
                        \lesssim (u/X)|\xi|^d+e^{-c_3 a}.
$$
Raise this ratio to $l$ and subtract one. Use the binomial series and the insertion bound in (4) of Cycles to obtain $J_f=O(u R\exp(-c_4 a/X))=o(1)$ for the log correction, including the stated analytic neighborhoods. At exact spatial radius use $O(u R x^d)$ instead. The complex powers are formed by the analytic log of the scalar factor near the real interval and the finite series in the positive degrees. This proves (8).

On a small spatial ball at exact radius the integrand difference for $L_0$ is the unshifted integrand at $d$ times $\delta_d$ times a bounded multiplier, with
$$
                           \delta_d=e u R x^d=o(1).                          \tag{13}
$$
Here the factor $e$ denotes the integer drop. For instance, $e uR$ means the product of these three numbers. Indeed $H_f^l$ changes by $O(eR x^d)$ in the log since $|H_d|\gtrsim X$, and the cap bounds on $E_f,J_f$ apply. The log of $U_f$ changes by $O(e z^2 x^d)$ by the series for the new scalar letters. The multiplier remains bounded on a fixed complex neighborhood in $l/N$, for all real count phases. Its derivative in the count phase is bounded as well since the added scalar letters are small and the marked estimates apply in complex count neighborhoods. These estimates on the multiplier require no extension in the spatial radius. The quantity $|\log\delta_d|$ is at most polylogarithmic in $a$.

### 4.3. A bound on the whole spatial circle

For arbitrary phases, $l$ integral and $c_5N\le l\le2N$ with $c_5>0$ fixed, we need the bound
$$
          |B_{f,l}|\le H_\gamma(l)\exp(o(N))
                    \left(\frac{1+x^{f+1}+\exp(-c_6a)}{|1-\xi|}\right)^l .     \tag{14}
$$
In particular we keep $H_\gamma(l)$, since replacing it by $F_\gamma l^D$ may introduce a log error larger than $N$.

In (12) raised to power $l$ take a term with $l-j$ tail factors $W_f$, $j-t$ factors $K_0(P)$ and $t$ factors $K_0(P/\xi)$. Temporarily ignore the scalar coefficient and the tails. Set
$$
  a_1=(j-t)/l,\quad a_2=t/l,\quad \omega=\xi^{-1},\qquad
  \tau=a_1+a_2\omega,\qquad
  V_0=1-a_1-a_2+a_1 a_2|1-\omega|^2.
$$
We have
$$
  |\tau|^2\le 1+C/X-V_0,\qquad
  |a_1+a_2\omega^k-\tau^k|\le C_7^k V_0\quad (k\ge2).                         \tag{15}
$$
For this, view $\tau$ as the mean of a variable taking $1,\omega,0$ with the indicated weights. The variance is $a_1 a_2|1-\omega|^2+(1-a_1-a_2)(a_1+a_2|\omega|^2)$. The first bound follows also by direct squaring. For the second, expand about the mean and bound the remainder by $C_7^k$ times the variance.

If $|\tau|\ge1/2$, scale by $1/(l\tau)$. The first power sum now has coefficient one. The remaining single-cycle array from the complete series differs from the free array at $l$ by at most $C_8^k V_0$ in degree $k$ by (15). Thus the log cost relative to the free extraction is $o(D)V_0$ by the single-cycle consequence of (5) of Cycles, since $uN\asymp D$. The extra terms of $B_f$ cost $o(N/m)$ by (9)–(10), increasing the fixed exponential factors in the coefficient bounds. The tail insertion costs at most $\exp(-c_6 a(l-j))$ in absolute ratio to that extraction. Upon undoing the scaling there is also $|\tau|^D$. By (15) its log is at most $O(D/X)-D V_0/2$. This absorbs the single-cycle difference and $D/X=mR=o(N)$.

If $|\tau|<1/2$, scale instead by $2/l$, using coefficient one on the first power sum initially. Mark the homogeneous degree of all terms other than this base exponential by a scalar of modulus two. The same bounds for the nonlinear array give $\exp(o(D))$ relative to $F_\gamma$, since its single-cycle coefficients are at most exponential with fixed base and $\theta$ can be arbitrarily small. The tail bound with a possibly smaller $c_6$ remains valid. In marked degree $i\le D$ multiply by $(2\tau)^{D-i}$ to restore the desired first power sum. Cauchy's bound costs at most $\sum_i2^{-i}\le2$. Restoring the alphabet now supplies $(l/2)^D$. The factor $2^{-D}$ absorbs the $\exp(o(D))$ and the replacement of $F_\gamma l^D$ by $H_\gamma(l)$, since $h=o(N)$. Summing the multinomial expansion proves (14).

The same argument for $l<c_5N$ gives
$$
      |B_{f,l}|\le F_\gamma(c_5 N)^D\exp(o(D))
                  \left(\frac{1+x^{f+1}+\exp(-c_6 a)}{|1-\xi|}\right)^l .      \tag{16}
$$
Use the scale $1/(c_5 N)$ for every term and restore the coefficient $(j-t+t/\xi)/(c_5N)$ of the first power sum by the marking device. Its modulus is at most $1/x$ so the additional cost is at most $x^{-D}=\exp(o(N))$.

For $|p|$ outside any fixed small ball the parenthesis in (14) divided by $H_f(x)$ is at most a constant strictly below one by $|1-\xi|^2=(1-x)^2+2x(1-\cos(p/X))$. Everywhere the ratio is at most $1+o(1)$.

## 5. Choosing the radii

At the target $G$ use the real log of a summand with the inverse monomial included, omitting $1-x$,
$$
 \begin{aligned}
    \Phi(l,s,w)={}&(B-n)s/X-nw+\log U_d
                   +l\log(z H_d(x)/x)-\log\Gamma(l+1)\\
                  &+\log H_\gamma(l)+E_d(l)+J_d(l).
 \end{aligned}                                                               \tag{17}
$$
Put $v=l/N$. For $c_5\le v\le 2$, $s$ in a positive compact interval and $w$ as in (7) the scaled derivatives satisfy
$$
 \begin{aligned}
   \Phi_s/N&=1-v/s+o(1),\qquad &\Phi_{ss}/N&=v/s^2+o(1),\\
   \Phi_l&=w-\log R-\log(vs)+(m/v)(1+o(1))+o(1),\qquad
     &-\Phi_{ll}&\sim m/(Nv^2).                                               \tag{18}
 \end{aligned}
$$
Indeed $H_d(x)\sim X/s$ with scaled derivatives, $n/B=o(1)$, and positive-order spatial log derivatives of $U_d$ through order three cost $O(X)=o(N)$ by geometric summation. For example at length $j\ge2$ the spatial factors $(ji/X)^k$ on indices $i\ge1$ can be absorbed in half the geometric exponent, giving $O(X/j^2)$ including the log weight. The derivatives of $\log H_\gamma(l)$ are sums of reciprocals of $l+\operatorname{cont}(\square)$ or their powers, and $h=o(N)$. Now use (8) and Stirling's formula.

Fix $c_5$ sufficiently small, independently of the step grouping. For each $v,w$ minimize over $c_5/2\le s\le4$ at the unique interior point $s=v+o(1)$. Maximize the resulting function in $l$ on the indicated interval. Its second derivative after minimization is $\Phi_{ll}-\Phi_{ls}^2/\Phi_{ss}<0$. At $v=c_5$ the first derivative is positive by $w\ge-2m$, $\log R\le (1+o(1))m$. At $w=-2m$ the maximizer has $v<3/4$. These optimizers depend continuously on $w$, including when the upper endpoint for $v$ is used.

For $G$ set $\omega_i=zx^i$, $0\le i\le d-1$. At the optimizers use
$$
            \Phi_w=l-n+\sum_{i=0}^{d-1}\frac{\omega_i^2}{1-\omega_i}
                              -z/x+o(N/m) .                                 \tag{19}
$$
This holds by the log series for $U_d$ and (8). At $w=-2m$ it is negative. If $m\le8\log R_0$, as $w\uparrow0$ it is positive by the unit. Otherwise $N=a$, $n/N\to1$, and at $w=-m/4$ the maximum has $v\ge 3/2$ by (18), so (19) is positive. Hence a zero exists.

At a zero, $l\le n+o(N)$, so for $N=a$ the maximum is separated from the upper endpoint. For $N<a$ we have $m=\log R_0\sim\log R$ and $\Phi_l<0$ throughout $3/2\le v\le2$ by (18). The lower endpoint also has a fixed separation by (18). This gives a stationary point in all three variables. Denote its fixed-site coordinate by $l_*$ and use these same radii throughout. We have $(1-z)^{-1}=O(n)$ by (19), and all the compact interval choices used only (5), $n,d\sim a$ and $n\ge a$, independently of how $g$ is divided.

Write $\Phi_T=\Phi$ and use $\Phi_S$ for the real log at $P(n-1,d)$ with the unshifted factors and its own inverse monomial. Both at fixed radii have unique interior maxima on the interval, separated from its ends, since their $l$ derivatives differ by $o(1)$ by (8). For either maximum $\bar l$ the relative real summands have upper and lower Gaussian bounds
$$
       \exp(-C_9(l-\bar l)^2/b_0^2)
         \le\exp(\Phi_*(l)-\Phi_*(\bar l))
            \le\exp(-c_9(l-\bar l)^2/b_0^2).                                 \tag{20}
$$

At either endpoint the terms with $l<c_5N$ in (16) have an exponential loss relative to the real maximum. Compare with $l=N$. The log ratio divided by $N$ is at most
$$
           (v-1)(w-\log R-\log s)+m\log c_5+O(1)+o(m).
$$
Here $v\log v$ stays bounded, and $\log(H_\gamma(N)/(F_\gamma N^D))=o(D)$. Choose $\log c_5<-6$ in addition to the earlier restrictions, using $|w|\le2m$ and $\log R\le(1+o(1))m$. The angular modulus of $U_f$ is bounded by a constant times its real value by the log series. For $l>2N$, we need only $l\le n_*$. The case $N=a$ gives no such terms eventually. When $N<a$ use (14) with scale $l$ in place of $N$ in the marking estimates. Equivalently retain $N$ for the free log comparison since $l\ge2N$ decreases all the single-cycle and other array bounds. The proof of (14) is unchanged with $\tau$ still defined using $l$. This gives $H_\gamma(l)\exp(o(N))$ times the same upper envelope to power $l$. Relative to the positive spatial factor $H_f(x)^l$ this costs $\exp(O(l x^d)+o(1))=\exp(o(l))$, which suffices even when $l x^d$ grows. The real log after discarding the marked corrections in (17) has $l$ derivative at most $-c_{10} m$ on $3N/2\le l\le n_*$ by $\log R\sim m$, $w\le0$ and $D/(l-h)\le (2/3+o(1))m$. Thus the loss absorbs $\exp(o(l))$. The same argument applies on both sides. For the larger source cap the changes of the real unmarked factors on this range cost $O((l/X)e x^d+e x^d)$ in the log, also negligible.

Consequently we need only $c_5 N\le l\le2N$ and a small fixed spatial ball about zero, by (14). The discarded terms are negligible even with (13), since the log losses are of order $N$ or larger while $|\log\delta_d|$ is polylogarithmic. For each endpoint we keep all the central indices through $2N$, even if some are above $n_*$. They vanish after count integration, and cutting them off early could change the sum near $l_*$.

## 6. Integrating the fixed-site sum

At the chosen radii put
$$
          V=\sum_{i=0}^{d-1}\sum_{j\ge2} j\omega_i^j,\qquad
          W=\sqrt{b_0^2+V},\qquad
          A_*=\frac{(1-x)\exp(\max_l\Phi_*)}{X\sqrt N}.
$$
For the smaller unshifted cap the sum defining $V$ includes $i=d$ as well, which adds $O(z^2x^{2d})$. The maximum in $A_*$ is the real one on the central interval. On subsequences we will prove
$$
              G\gtrsim (b_0/W) A_T,\qquad
                   |L_0|\lesssim \delta_d (b_0/W) A_S .                     \tag{21}
$$
The scales outside the real exponentials, apart from $\delta_d$, are bounded above and below by powers of $a$. This follows from (5), (19), and $X\to\infty$. The Jacobian in $p$ is $1/X$ and $(1-\xi)/(1-x)=1+O(|p|)$ near zero, with a polynomial bound on the full circle.

### 6.1. Shifting the variable that counts fixed sites

For either endpoint take the central sum of (6) with the inverse monomial, omitting $1-\xi$. Divide by $b_0\exp(\Phi_*(\bar l))$, and for $L_0$ divide also by $\delta_d$. Call the resulting phased sum $D_*(p,\psi)$. For small $|p|$ and $-\pi\le\psi\le\pi$ we claim
$$
    |D_*(p,\psi)|\lesssim
          \exp\big(-c_{11}N p^2-c_{11}b_0^2\psi^2-Q(\psi)/2\big),\qquad
    Q(\psi)=\sum_{i=0}^{d-1}\sum_{j\ge2}
                           \frac{\omega_i^j}j(1-\cos(j\psi)).                 \tag{22}
$$
The angular loss $Q/2$ can be needed when the longer cycles dominate. In other regimes the error in the marked log may exceed $Q$. The $b_0^2\psi^2$ term comes from shifting the whole sum.

In the scalar log series,
$1-\cos(j\psi+jip/X)\ge(1-\cos(j\psi))/2-(jip/X)^2$
where $i$ is the scalar index. Thus $\log U_f$ incurs a loss at least $Q(\psi)/2-O(Xp^2)-O(1)$ by geometric summation, using $-Z$ only at bounded cost and dropping any extra positive-index loss. Keep that part independent of $l$. We may also omit any prescribed fixed number of indices from $Q$ and retain their exact scalar modulus factors instead, by applying the same argument only to the other indices.

Use the analytic formula (8), removing the phase $e^{\mathrm i l\psi}$ for now. For a cap difference retain the bounded analytic multiplier of (13). For real $l$ in the interval, and for real $y$ with $|y|\le \eta_1\pi b_0^2$, evaluate the summand at $l+\mathrm i y$. Relative to $\exp(\Phi_*(\bar l))$ and apart from the count phase just removed, its modulus is bounded by
$$
  C_{12}\exp\left\{-c_{12}\frac{(l-\bar l)^2}{b_0^2}
             -c_{12} Np^2-Q(\psi)/2
             +o(b_0^2)\psi^2 + C_{12} y^2/b_0^2\right\}.                     \tag{23}
$$
Here $\eta_1$ is small and fixed. To verify this at $y=0$ use (20) and the spatial loss $cNp^2$ in $H_f^l$ by bounded third moments and positive scaled variance of the geometric progression. The real-part increases of the marked logs are $o(N/m)(p^2+\psi^2)$ by (8) because the first derivatives in the phases are imaginary at the real point. These derivative bounds hold over the entire count period. For $y\ne0$ the real log in (17) changes in real part by $O(y^2/b_0^2)$, by the analytic second derivative bound from the factorial and contents. There is an additional $O(|y|\,|p|)$ from $H_f$ and the shift by $\xi^{-\iota}$, and $o(|y|/m)(|p|+|\psi|)$ from the marked terms by (8). Absorb the mixed products using the quadratic bounds in (23). In particular the resulting extra $\psi^2$ coefficient is $o(b_0^2)$. The estimate also holds for the half-unit extensions at the two endpoints by slightly enlarging the compact interval in the analytic bounds.

If $b_0|\psi|\le1$, summing (23) at $y=0$ gives (22). Otherwise take the positive count phase first. Integrate the analytic summand including $e^{\mathrm i l\psi}$, now in variable $l$, against
$$
                         \frac{1}{e^{2\pi\mathrm i l}-1}
$$
on the positively oriented rectangle enclosing the integers of the interval, with vertical sides at the neighboring half-integers and imaginary heights $\pm Y_0$, $Y_0=\eta_1 b_0^2\psi$. Its residues give precisely the integer sum upon integration. On the upper horizontal side the combined phase and kernel have magnitude at most $C e^{-Y_0\psi}$. On the lower side the bound is $C e^{-(2\pi-\psi)Y_0}$, at most the same. These bounds apply eventually since $Y_0>\eta_1 b_0\to\infty$. The vertical sides cost a bounded phase and kernel factor and have loss of order $N^2/b_0^2=Nm$ in the exponent by endpoint separation. For negative $\psi$ use the kernel $1/(1-e^{-2\pi\mathrm i l})$ and exchange the sides. Choose $\eta_1$ so that $C_{12}\eta_1^2<\eta_1/4$ and sum the horizontal integrals with (23). This gives (22), after decreasing the constant $c_{11}$. The contour is applied to the chosen analytic interpolation of the summands. It requires no continuation of the scalar multiset through its unit pole.

### 6.2. The case $X(1-z)\to\infty$

Let $\beta=1-z$. If $z$ stays bounded away from one, $V=O(z^2X)=o(b_0^2)$ by (10). If $z\to1$ then
$$
                    V\asymp X/\beta .
$$
Indeed for $j\le X$ the sum $\sum_{i=0}^{d-1}x^{ij}$ is comparable with $X/j$, and for larger $j$ it is bounded. Use $X\beta\to\infty$ for the tail. For $|\psi|$ sufficiently small retain $2\le j\le c\min(1/\beta,1/|\psi|)$ in (22) to get
$$
             Q(\psi)\gtrsim X\psi^2/(\beta+|\psi|)
                      \gtrsim\min(V\psi^2,\sqrt V|\psi|).
$$
For the first lower bound take the count ball small enough that the retained interval includes at least two lengths once $\beta$ is sufficiently small. The bound uses $1-\cos(j\psi)\gtrsim j^2\psi^2$ in this range and $z^j$ bounded below. Outside a fixed small count ball the $b_0^2$ term alone gives exponential decay on a scale larger than any multiple of $\log a$. Thus (22) is uniformly integrable in $\sqrt N p,W\psi$ with negligible scaled tails, either by the $b_0^2$ term if $V\le b_0^2$, or by the $V$ term otherwise. This gives the upper estimate in (21).

At the target use $v'=(l-l_*)/b_0$, $p'=\sqrt N p$, $q'=W\psi$. On bounded boxes the complex log of the original summand with inverse monomial, apart from $1-\xi$ and after subtracting $\Phi(l_*)$, is
$$
       -\tfrac12 c_l (v')^2-\tfrac12 c_s(p')^2-\tfrac12(V/W^2)(q')^2
                +\mathrm i(b_0/W)v'q'+o(1),                                 \tag{24}
$$
where $c_l=-b_0^2\Phi_{ll}$, $c_s=\Phi_{ss}/N$ are bounded above and away from zero. The linear terms vanish by stationarity. The $l$ and spatial mixed term is $O(b_0/\sqrt N)=o(1)$ and the $l$ and count mixed term comes from $e^{\mathrm i l\psi}$ up to $o(1)$ by (8). For the positive log series the spatial and count covariance after scaling is at most $O(\sqrt{X/N})$ by Cauchy–Schwarz. The marked count and mixed terms are negligible by (8). The bounded linear subtraction introduces no leading Hessian term.

For the remainders the purely spatial third-order sum costs $O(N)$. The count third-order sum is $O(X/\beta^2)$ as $z\to1$, which is $o(W^3)$ by $X\beta\to\infty$. Otherwise it is $O(X)=o(b_0^3)$. Bound mixed errors by the cube inequality, using the positive series. For the remaining terms derivatives of order three in $l/N,p,\psi$ are $O(N(1+m))$ by (8), the geometric progression, the content factors and Stirling's estimates. This suffices on the indicated scales. These bounds prove (24).

For bounded $p',q'$ use (23) on the real interval and a Riemann sum in $v'$. The resulting normalized sum is
$$
       \sqrt{2\pi/c_l}\exp\!\left\{-\tfrac12 c_s(p')^2
                 -\frac{V+b_0^2/c_l}{2W^2}(q')^2\right\}+o(1).
$$
Its integral is bounded below by a positive constant uniformly. The ratio $(1-\xi)/(1-x)$ tends to one on the scaled boxes, and (22) controls the tails after the sum. This proves the lower estimate of (21).

### 6.3. The case $X(1-z)$ bounded

Here set $\beta=1-z$. The product
$$
            G_0(\xi,\zeta)=\prod_{i=0}^{f-\iota}
                                       (1-\zeta\xi^i)^{-1}
$$
on the relevant scalar indices has
$U_f=G_0\exp(-ZH_f)$. For the cap difference work with the smaller cap and its multiplier. At real radii let $K$ be the sum of independent geometric occupations $K_i$ with parameters $zx^i$ for this product. Its standard deviation $\sigma$ satisfies
$$
                  \sigma\asymp 1/\beta\asymp W,\qquad
                      \sigma\gtrsim X,\quad X/\sqrt N\to\infty .
$$
The unit gives the lower bound, and the other variances sum to $O(X^2)$ by comparison with $\sum_{i\ge1}(X/i)^2$. The first-length term changes the variance by $O(X)$, and $b_0^2=o(X^2)$.

We use the [geometric count estimate](../fixed-sites/Sites.md#63-count-radius-bounded-below-with-x1-z-bounded) and give details of the passage to our signed sum. The count mass is at most $C/\sigma$ everywhere, and at least $c/\sigma$ at each integer within $o(\sigma)$ of the mean. For recall, convolution of geometric mass functions is log concave. A maximum $p_0$ forces a drop of a factor two on either side within $O(1/p_0)$ positions, giving second moment about the mode $O(1/p_0^2)$. This proves the upper bound. The fourth centered moment is $O(\sigma^4)$ by independence and the geometric moments. Interpolation gives mean absolute deviation at least $c\sigma$. Each side of the mean contributes half, and restricting distances to $[c'\sigma,C'\sigma]$ retains a positive multiple of $\sigma$ on both sides for suitable constants. This supplies points of mass at least $c''/\sigma$ on either side. Log concavity fills the interval.

By (22) first restrict to $|p|\le N^{-2/5}$. Next discard $|\psi|>N^{-2/3}$ to any required polynomial order after normalization. To do this, keep a sufficiently large fixed number of positive scalar indices in the exact factors of $G_0$, applying (22) with them omitted in $Q$. The corresponding exponential subtractions cost a bounded factor. For each retained index $i$ the normalized modulus is at most $C_i/(X|\psi|)$ on the discarded arc since $i|p|/X=o(N^{-2/3})$ there. The bound follows from (5). This estimate also applies to the product $G_0$ alone.

On the remaining box we can return to each real $l$ separately. Divide out $G_0$, leaving $e^{-ZH_f}$ in the integrand. Freeze the remaining count phase at zero after keeping a phase $e^{\mathrm i t_l\psi}$ where $t_l$ is the nearest integer to its real log derivative in $w$, including $Z^l$ and omitting the inverse monomial. For the cap difference do this for the smaller cap and freeze the bounded multiplier separately. The log error in the individual product is
$$
                O\big(|\psi|+N(|p||\psi|+\psi^2)\big)=O(N^{-c_{14}})
$$
with $c_{14}>0$ by (8) and the bounds for $ZH_f$. The multiplier has bounded first count derivative after division by (13). At zero count phase the spatial modulus after dividing out $G_0$ has Gaussian bound $C\exp(-cNp^2)$, since $-ZH_f$ costs $O(Xp^2)$ in the log and $X=o(N)$. The normalized absolute count integral of $G_0$ costs $O(\log N/\sigma)$ by the unit term and $\sigma=O(n)$. Thus the freezing error is $o(1/\sigma)$ times that spatial bound. Restore the full count integral for the frozen term, which gives the exact factor
$$
             \mathbb E\left[
                \exp\left(\mathrm i p\sum_{i=0}^{f-\iota}(i/X)K_i\right)
                    \mathbf1_{\{K=n_*-t_l\}}\right] .
$$
Its modulus is bounded by $C/\sigma$. Integrating in $p$ and summing with (20) proves the upper bound of (21). The same argument gives a fixed-$l$ absolute bound after integration of
$C(1-x)\exp(\Phi_T(l))/(X\sqrt N\,\sigma)$ for the restricted target integral.

For $|l-l_*|\le C_{15}b_0$ with any fixed $C_{15}$ the target count displacement from the mean is $O(1+C_{15}b_0)=o(\sigma)$ by stationarity and (8). Write $B_0=\sum_i (i/X)K_i$. Its unconditional variance is $O(X)$ by summing the geometric variances with the square weights. Its second moment about the same mean conditional on this central count is also $O(X)$. Indeed the unit does not enter $B_0$ and its largest atom is $O(1/\sigma)$, so the unnormalized conditioned moment is $O(X/\sigma)$. Divide by the lower mass bound. Consequently for bounded $\sqrt N p$ the expectation in the display equals its count mass times $\exp(\mathrm i p\,\mathbb E B_0)+o(1)$ inside that multiple, since $X=o(N)$.

The spatial linear phase is now centered up to $O(b_0/\sqrt N)=o(1)$ on these boxes. The scaled spatial Hessian is $c_s+o(1)$, as removing $G_0$ changes the unscaled spatial Hessian by only $O(X)$. The spatial integral is therefore positive to leading order with a uniform lower bound on the same scale as the fixed-$l$ upper bound. For the restricted integral these central contributions through $b_0$ give the desired lower estimate. The further contributions through any larger fixed multiple are eventually positive as well, and (20) makes the remaining tail arbitrarily small in the same normalization. The discarded arcs were estimated for the full sum, so their restoration preserves the lower bound. This proves (21) in the last case.

## 7. The final gain

Use the common real radii and compare at the same $l$ throughout the central interval. In the ratio of the smaller unshifted term to the gain term the inverse monomials contribute $z x^{-n}$ and the fixed powers contribute $x^l$. The scalar products give exactly
$$
                   \frac{\exp(z(x^{-1}-1)H_d(x))}{1-zx^d}=O(1).
$$
This is the same sign as in [the short-side quotient](../short-sides/Sides.md#8-the-limiting-multiplicity-ratio). The free content product cancels. The change of the two remaining logs is $o(R)$ by (8)–(11). Thus
$$
          \delta_d\,\exp(\Phi_S(l)-\Phi_T(l))
              \lesssim e u R\, z\, x^{d+l-n}\exp(o(R)).                      \tag{25}
$$
Choose $c_0<c_5/2$ in the grouping. The bounds used to select $c_5$ in Section 5 were independent of $c_0$. We have $d+l-n\ge c_5N/2$, and $\log(euR)=O(\log R)=o(R)$ by (5). Hence (25) tends to zero uniformly. This passes to the two maxima. Equation (21) now gives $G>0$ and $|L_0|=o(G)$, as claimed. If a nonincreasing step existed infinitely often it could itself have been selected. This proves Proposition 3 and the deductions in Section 2. $\square$

## 8. The content sum and the ratio

We now use every individual step $(n-1,d+1)\to(n,d)$, keeping the same scale $N$. Equations (6)–(24) apply at each such step. The bound on $n-d$ was used only in (25), and here we need the size of the cap change relative to the unshifted multiplicity. Set $P_0=P(n-1,d)$ and define
$$
             J_\gamma(t)=\frac{d}{dt}\log H_\gamma(t)
                         =\sum_{\square\in\gamma}\frac1{t+c(\square)} .
$$

### 8.1. Comparing the signed integrals

Let $r_l$ be the ratio of the individual unshifted to gain integrands in (6), with inverse monomials included. For $l$ in the central interval on the small spatial ball, [the exact quotient](../short-sides/Sides.md#8-the-limiting-multiplicity-ratio) reads
$$
     r_l=\frac{\zeta\,\xi^{l-n}}{1-\zeta\xi^d}
          \exp\left(\zeta(\xi^{-1}-1)H_d(\xi)
                       + E_{\rm un}-E_{\rm gain}
                       + J_{\rm un}-J_{\rm gain}\right).                    \tag{26}
$$
Here $J_{\rm un},J_{\rm gain}$ refer to the cap logs in (8). We reserve $J_\gamma$ for the content sum. The shift in $E$ is a change by $-\log\xi=O(1/X)$ of its logarithmic count argument. This costs $o(R/m)$ with the same bounds for derivatives in $p,\psi,l/N$ by (8) on slightly smaller complex neighborhoods. **This cost need not tend to zero.**

Write $r_*$ for the exact positive value of (26) at $x,z,l_*$. Its log has magnitude at most polylogarithmic in $N$. At real radii the $l$ derivative of its log as a function of $l$ is $O(1/X)$ by the shift estimate and (8), hence
$$
       \max\Phi_S=\max\Phi_T+\log r_*+o(1).
$$
Indeed (20) and $b_0/X\to0$ permit completing the square about $l_*$. The source maximum differs in position by $O(b_0^2/X)=o(b_0)$. On bounded boxes in $(\sqrt N p,W\psi,(l-l_*)/b_0)$ the ratio is $r_*(1+o(1))$, since all angular first log derivatives of (26) grow at most polylogarithmically. In particular the first factor costs $O(a/X)$ per spatial derivative and the last scalar pole has argument of modulus $zx^d=o(1)$.

Consequently
$$
                         P_0\sim r_*G .                                      \tag{27}
$$
For $X(1-z)\to\infty$ apply (22) for the two **sums** to discard the angular tails relative to their respective real normalizations. On bounded angular boxes use (23) with $y=0$ to discard the tails of the $l$ sums. On the remaining box the pointwise quotient applies, and (21) provides a lower bound on the gain. For bounded $X(1-z)$ use Section 6.3. On its restricted arcs first replace (26) for each $l$ by its own real value at that $l$. The relative error is $O((\log N)^{C_{16}}(|p|+|\psi|))$ for a fixed $C_{16}$, sufficient to absorb the factor $\log N$ from the absolute integral. Use the integrated bound of Section 6.3, (20) and the source maximum estimate to restrict to central $l$ and then replace the real quotient by $r_*$ there. This yields (27) even if $r_*$ tends to zero or infinity. The bound of (21) for $L_0$, using $\delta_d=o(1)$, now gives $L_0=o(P_0)$. Both multiplicities in the step are eventually positive and
$$
                 \frac{P(n,d)}{P(n-1,d+1)}
                          =(1+r_*^{-1})(1+o(1)).                              \tag{28}
$$

### 8.2. Cancellation in the count equation

Set $\alpha=s/X$. The real marked difference in (26) is
$$
     E_{\rm un}-E_{\rm gain}
        =-\alpha\,\partial_w E_{\rm gain}+o(1),
$$
since the second derivative costs $o(N/m)$ and $N/X^2=o(1)$. On the other hand stationarity gives exactly
$$
      n-l_*=\sum_{i=0}^{d-1}\frac{\omega_i^2}{1-\omega_i}
                -z/x+\partial_w E_{\rm gain}+\partial_w J_{\rm gain}.
$$
Hence $\alpha(n-l_*)$ from the monomial in (26) cancels the marked derivative, and the cap derivative costs $o(1)$ by (8). Since $(x^{-1}-1)H_d(x)=1+o(1)$,
$$
               \log r_*=\log z+z+
                    \frac{s}{X}\sum_{i=0}^{d-1}
                              \frac{\omega_i^2}{1-\omega_i}+o(1).             \tag{29}
$$
The real $l$ equation gives, with $v_*=l_*/N$,
$$
                  \log z=\log R+\log(v_* s)-J_\gamma(l_*)+o(1),
                                  \qquad s=v_*+o(1).                          \tag{30}
$$

If $z$ stays bounded away from one, the sum including its factor $s/X$ in (29) is $-\log(1-z)-z+o(1)$ by summing powers of the individual letters. Indeed $(s/X)\sum_{i<d}x^{ij}\to1/j$ for each fixed $j\ge2$, with a uniform upper bound. Thus $r_*\sim z/(1-z)$. In this case $n-l_*=o(N/m)$ by (19) since $z^2 X=o(N/m)$ by (10). Therefore $J_\gamma(l_*)=J_\gamma(n)+o(1)$, using the derivative bound $O(m/N)$. Equation (30) becomes $\log z=\log(n^2/B)-J_\gamma(n)+o(1)$, and (28) is asymptotic to $1/z$.

If $z\to1$, retaining any fixed number of powers in (29) gives partial harmonic sums in the limit. Thus $r_*\to\infty$ and (28) tends to one. In this case $l_*\le n+o(N/m)$ by (19), so $J_\gamma(n)\le J_\gamma(l_*)+o(1)$ by monotonicity and the derivative bound. Also $\log R+\log(v_* s)\le\log(n^2/B)+o(1)$. Equation (30) therefore gives $J_\gamma(n)-\log(n^2/B)\le o(1)$. Both cases imply
$$
     \log\frac{P(n,d)}{P(n-1,d+1)}
                        =\big(J_\gamma(n)-\log(n^2/B)\big)_+ +o(1).           \tag{31}
$$
The error tends to zero uniformly along the steps of a given sequence as any violating step could have been selected throughout. Summing gives the log formula of Theorem 4. For fixed $g$, $J_\gamma(n)=J_\gamma(a)+o(1)$ and
$$
          J_\gamma(a)=\log\frac{H_\gamma(a)}{H_\gamma(a-1)}+O(D/a^2)
                   =\sum_{i=1}^{\ell(\gamma)}
                             \log\left(1+\frac{\gamma_i}{a-i}\right)+o(1)
$$
by expanding the logarithms and telescoping along rows. Here $D/a^2=o(1)$ and $h=o(a)$. This proves the product equivalent. $\square$

## 9. Two tails of equal area

Fix $C>0$, $\tau\in\mathbb R$, and fixed $g\ge1$. Put
$$
    b=a+g,\qquad B=\left\lfloor\frac{a^2}{(\log a)^2}\right\rfloor,\qquad
    J=\log(a^2/B),\qquad w=\lfloor Ca/J\rfloor,\quad
                      k=\left\lfloor\frac{a(J+\tau)}{w}\right\rfloor .
$$
Take the two tails $\gamma=(w^k)$ and $\gamma'=(k^w)$. Use the same first row $A=ab-B-wk$. Both satisfy (3), with $D/a=J+\tau+o(1)$, $N\sim a$ and $h\sim Ca/J$. Each content changes sign on transposing the tail. For the first tail the content sum is $D(w-k)/2$, hence
$$
          J_\gamma(a)=D/a-D(w-k)/(2a^2)+O(Dh^2/a^3)
                       =J+\tau-C/2+o(1).
$$
The second tail gives $J+\tau+C/2+o(1)$. The two target-to-source ratios therefore tend respectively to
$$
                \boxed{\qquad e^{g(\tau-C/2)_+},
                               \qquad e^{g(\tau+C/2)_+} .\qquad}
$$
For example $C=2$, $\tau=0$, $g=1$ gives limits $1$ and $\exp(1)$. Both comparisons are eventually strict by Proposition 3, even on the side with limit one. These families violate the small-side hypothesis $h(1+D/a)^2=o(a)$ of the earlier area-only ratio.

## 10. Examples and the remaining restriction

For $b=a+1$ and $B=\lfloor a^2/(\log a)^2\rfloor$, take
$$
      q=\left\lfloor\frac{a}{(\log\log a)^2}\right\rfloor,\qquad
              \gamma=(q^k),\qquad k=\lceil 3a/q\rceil ,
$$
with $A$ adjusted to the total as usual. Eventually $D\sim3a$, $N\sim 3a/(2\log\log a)$ and $h=q=o(N)$. Proposition 3 gives eventual strictness. The previous [fixed-site side allowance](../fixed-sites/Sites.md#1-two-bounds-in-terms-of-the-largest-row-and-column) here has order $a/(\log\log a)^3$, and the side bound of [the short-side theorem](../short-sides/Sides.md#1-a-comparison-without-an-area-hypothesis) is smaller still.

For a different range take the same $a,b,B$ and use $q=\lfloor a/\sqrt{\log\log a}\rfloor$ and $k=\lceil a\log a/q\rceil$. Now $D\sim a\log a$, $N=a$ and $h=o(a)$, but $h(1+D/a)^2/a\to\infty$. Here (2) and Proposition 3 apply even though the uniform condition (1) need not hold.

The argument still needs a small side relative to the fixed-site scale. For instance at fixed $D/a>2$ and growing $R_0$, a third row comparable to $a$ can exceed that scale. Also the use of earlier asymptotic results in Section 2 does not give effective constants. The proof concerns ordinary multiplicities and gives no assertion about injectivity of the canonical map.
