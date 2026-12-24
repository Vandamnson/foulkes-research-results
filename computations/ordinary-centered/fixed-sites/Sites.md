# Counting fixed sites in the ordinary Foulkes comparison

Research draft of 23 December 2026. Work in characteristic zero. This argument, the [supporting character estimate](Marks.md) and the earlier project inputs await independent mathematical review.

## 1. Two bounds in terms of the largest row and column

Let $b>a$, $\lambda=(A,B,q,\ldots)\vdash ab$, with zeros appended, and put
$$
           S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Use natural logarithms. We assume $\ell(\lambda)\le a$, since otherwise $S=0$ by Pieri. We record the result first for the part below the first two rows.

**Theorem 1.** For every fixed $C>0$ there are $\epsilon>0$ and $a_0$ such that for $a\ge a_0$, writing
$$
        D=\sum_{i=3}^a\lambda_i,\qquad
        V=\min\{a,\max(\sqrt B,a/\log a)\},\qquad
        J(V,D)= V+\frac{D}{(1+\log(1+D/V))^3},
$$
we have $S\le T$ whenever
$$
    D\le Ca+\epsilon a\log(a/V),\qquad
         \max\{q,(\ell(\lambda)-2)_+\}\le\epsilon J(V,D).                     \tag{1}
$$
In particular for every fixed $C$ there is a constant $\epsilon_C>0$ such that for all sufficiently large $a$ it suffices that
$$
              \boxed{\quad D\le Ca,\qquad
           \max(q,\ell(\lambda))\le\epsilon_C a/(1+\log\log a)^3 .\quad}       \tag{2}
$$
Indeed the [two-box comparison](../slot-complex/Slots.md#1-main-result) covers $D\le a$, and for $D\ge a$ in this range $J(V,D)\gtrsim_C a/(1+\log\log a)^3$. This permits every fixed multiple of $a$ in the area bound under the indicated restrictions on the shape. The two-box result itself allows areas below $(2-\delta)a$ with no restrictions on the shape, for fixed $\delta>0$.

**Theorem 2.** For a nonnegative even integer $r$, form $\gamma$ from the positive differences $\lambda_i-r$ for $4\le i\le a$ and $\eta$ from the positive deficits $r-\lambda_i$ in reverse order. Put
$$
 \begin{gathered}
    D=|\gamma|+|\eta|,\qquad
    V=\min\{a,\max((Bq)^{1/3},a/(\log a)^{2/3})\},\\
    h_*=\max\{\gamma_1,\ell(\gamma),\eta_1,\ell(\eta)\}.
 \end{gathered}
$$
For every fixed $C,\delta>0$ there are $\epsilon>0$ and $a_0$ such that for $a\ge a_0$,
$$
  \boxed{\quad D\le Ca+\epsilon a\log(a/V),\quad h_*\le\epsilon J(V,D),
        \quad (r>0\text{ or }q\ge\delta a)
                 \quad\Longrightarrow\quad S\le T.\quad}                    \tag{3}
$$
The gap and $r$ may grow. In particular for a positive even base the first three parts are unrestricted. Many different lengths are allowed on both sides. The [previous one-length bound](../ternary-completion/Steps.md#1-results) required $D\le\epsilon V$ at positive even $r$. The [neighboring-length comparison](../ternary-three/Three.md#1-statement) allows more rows of length $r+1$ or $r-1$ but charges the remaining boxes at scale $V$.

The constants and onsets are unevaluated. Neither assertion proves the unrestricted comparison.

### 1.1. Idea

In the cycle expansion for the outer symmetric power, keep the number $l$ of fixed sites separate. At a fixed site the small alphabets for the two diagrams give, after removal of the degree bound, the product of their complete series. At $l$ such sites the first power sum in either color has coefficient $l$ in the logarithm. We take that contribution exactly, even when $D/l$ diverges. The remaining cycles are controlled by the largest row and column via [the moving-position estimate](Marks.md#2-an-analytic-estimate-with-two-sets-of-labels). We track the small error from the actual degree bound.

A positive even base gains a whole new deficit row in each step. Its hook factors see only the length of the new row and the height of the deficit diagram. At base zero this gain is absent. There we compare the change of outer degree with the change of the inner bound by removing a unit letter and shifting the scalar alphabet. A first-order estimate for the change of cap is necessary in that case.

## 2. Scales and steps

If either theorem is false take failures with $a\to\infty$, fixed $C,\delta$ as applicable and $\epsilon\to0$. Use $k=1$ for (1) with $r=0$, $\gamma=(\lambda_3,\ldots)$ and $\eta=\varnothing$, and $k=2$ for (3). We have $D=O(a(1+\log\log a))$ and $J(V,D)=O_C(a)$, the latter by bounding $D$ separately above and below $a$. In particular $h_*=o(a)$, with the corresponding height and width for $k=1$. By [the relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [second row](../quadratic-second/Second.md#1-result-and-outline) estimates, $g=b-a=o(a)$ and $B=o(a^2)$. For $r>0$ the [full column comparison](../three-blocks/Comparison.md) gives $r\le\lambda_a+h_*<6g+h_*=o(a)$. The height is then $a-o(a)$, so $q\gtrsim a$ by [the height estimate](../tail-prefix/Prefix.md#2-two-previous-estimates-and-a-short-initial-sum). This last lower bound holds by hypothesis when $k=2,r=0$.

Thus $A\sim a^2$ by summing the parts. By [the first row estimate](../binary-minors/Minors.md#1-the-first-row) the area below row two is less than $a^{9/5}(\log a)^5$, giving $r=O(a^{4/5}(\log a)^5)$ since this area is at least $(a-3)r-D$. [Redistribution](../redistribution/Comparison.md#1-the-proposed-bound) gives $B\gtrsim a^2/(\log a)^2$. Define
$$
       M=B-r,\qquad Q=q-r\ (k=2),\qquad
       W=(M Q)^{1/(k+1)}
$$
with the convention $Q=1$ for $k=1$. Then
$$
    V\asymp\min(a,W),\qquad a^2/(\log a)^2\lesssim M=o(a^2),\qquad
    a\lesssim Q=o(M)\quad(k=2).                                              \tag{4}
$$
For $k=1$ we may assume $D\ge a$ by the two-box comparison.

Hold all parts after the first fixed, adjusting the first to the total at each pair of degrees. These are legal partitions throughout since the tail is $o(a^2)$. Use steps $(n,c+e)\to(n+1,c)$ starting at $(a,b)$, dividing $g$ as evenly as possible among the indicated number of steps. After reaching inner degree $a$, the remaining outer increases follow by multiplication by pure highest vectors.
* For $r>0$ take $\lceil gV/(ar)\rceil$ steps. The added deficits through the last step have total size at most $r+gV/a=o(V)$. At one step $e=O(ra/V)$ and the target deficit shape is $(r,\eta_S)$ with $\eta_S$ the source shape for that step.
* For $r=0$ take $\min(g,\lfloor c_0 N\rfloor)$ steps with a small fixed $c_0>0$ and the common scale $N$ below. Here $e=O(1+a/N)$ and $n+1-c\le c_0 N$. We will choose $c_0$ after obtaining a lower bound for $l/N$ in the central range. The scale estimates use only $n,c\sim a$, $c\ge a$.

On an arbitrary sequence of selected steps now use $D,\gamma,\eta$ for the **target** at the step. For positive $r$ this changes $D$ by $o(V)$ and does not affect the asymptotic assumptions. At zero base the shapes stay fixed. Pass to a subsequence and choose the parameters as follows.
$$
 \begin{array}{c|c|c}
    & N & \rho\\ \hline
  W=o(a) & N^{k+1}=M Q\exp(D/N) & 1\\
  W\gtrsim a & a & a^{k+1}/(M Q)
 \end{array}                                                                 \tag{5}
$$
In the first line the positive root is unique. Put
$$
      m=D/N,\quad u_0=1+m,\quad X=M/N,\quad
      Y=Q/N\ (k=2),\qquad H=XY,\quad Y=1\ (k=1).
$$
For $W=o(a)$ one has $N=o(a)$ since $D\le Ca+o(a\log(a/W))$ and $m=(k+1)\log(N/W)$. If $N\gtrsim a$ the last identity contradicts this upper bound. Also
$$
          u_0\asymp1+\log(1+D/V),\qquad N\asymp V+D/u_0,\qquad
                    J(V,D)\asymp N/u_0^2.                                    \tag{6}
$$
Indeed $D/W=m e^{m/(k+1)}$ and $N/W=e^{m/(k+1)}$. For $W\gtrsim a$ (6) holds with $u_0=O(1)$. Consequently, for **both** shapes in both orientations,
$$
 \begin{gathered}
   h_*=o(N/u_0^2),\quad u_0=O(1+\log\log a),\quad
   a/(\log a)^2\lesssim X=o(a),\quad X=o(N),\\
   Y\longrightarrow\infty,\quad Y=o(X)\quad(k=2),\qquad
             \log N\sim\log X\sim\log a .
 \end{gathered}                                                               \tag{7}
$$
For $W=o(a)$ use $H=N e^{-m}$, so $N/X=Y e^m$, with $Y\gtrsim a/N$ for $k=2$. For $k=1$ use $D\ge a$, so $m\to\infty$ and $a/N\le m$. In this first regime $a/X\gg 1$ and $(a/X)/(1+m)\to\infty$. Here and below $\lesssim$ means an upper bound by a fixed multiple and $\asymp$ means both bounds. In the second regime only $k=2$ occurs and $\rho H=N$, $\rho=O(1)$. Thus $N/X=\rho Y\to\infty$. When $\rho$ stays bounded below, $Y=O((\log a)^2)$ in either regime. In fact $N/X=N^2/M=O((\log a)^2)$ by (4). We will use $Q=o(M)$ from the upper bound for the area below row two.

## 3. The fixed-site expansion

Write $P(n,c)$ for the multiplicity at the adjusted partition in $h_n[h_c]$. At $r>0$ compare $P(n+1,c)$ with $P(n,c+e)$. At $r=0$ compare instead
$$
         G=P(n+1,c)-P(n,c),\qquad
         L=P(n,c+e)-P(n,c).                                                  \tag{8}
$$
At the target put $\iota=1$ for $G$ and $\iota=0$ for $r>0$. At either source term use $\iota=0$. Write $n_*$ for the outer degree, $d$ for the inner degree minus $r$, and $D_*,\eta_*$ for the total and negative diagram at that endpoint. Thus $n_T=n+1$, $n_S=n$.

Use variables $x,y$ for the second and third rows, omitting $y$ throughout for $k=1$. Let
$$
 \begin{gathered}
 \mathcal T=(1,x,y),\quad
 \Delta=(1-x)(1-y)(1-y/x),\quad
 \mathcal H_j=\{x^v y^i:v,i\ge0,\ v+i\le j\},\quad
 H_j=\sum_{t\in\mathcal H_j}t ,\\
 \mathcal C=\prod_{p\in P,\ t\in\mathcal T}(1-p/t)
           \prod_{v\in R,\ t\in\mathcal T}(1-tv)
           \prod_{p\in P,v\in R}(1-pv).
 \end{gathered}
$$
For $k=1$ take $i=0$, $\mathcal T=(1,x)$, $\Delta=1-x$ and omit $y^Q$. Use empty alphabets at negative caps. $P,R$ here are alphabets for the two shapes. Set $Z=z/x^\iota$ and use superscript $(t)$ for substituting $t$th powers of all letters. Put
$$
 \begin{aligned}
     T_d&=\sum_{i,j\ge0} H_{d+j-i} h_i[P]h_j[R],\\
     U_d&=\exp\left(-\iota Z+\sum_{t\ge2}\frac{Z^t}t(H_d^{(t)}-\iota)\right),\\
     B_d&=\log\mathcal C+\sum_{t\ge2}\frac{Z^t}t(T_d^{(t)}-H_d^{(t)}),\\
     B_{d,l}&=[s_\gamma(P)s_{\eta_*}(R)]\, T_d^l e^{B_d}.
 \end{aligned}
$$
The desired target or individual source coefficient equals
$$
 [x^{M-\iota n_*}y^Q z^{n_*}]\,
        \Delta\, U_d \sum_{l\ge0}\frac{Z^l}{l!}B_{d,l}.                        \tag{9}
$$
Use the [mixed character identity](../mixed-center/Mixed.md) at even base, as in [the earlier even calculation](../ternary-deviations/Deviation.md#2-exact-generating-series). The ordinary cycle expansion uses $T_d^{(t)}$ for a cycle of length $t$. The integer $l$ counts the cycles of length one. The length of the positive partition including the leading rows plus the length of the negative partition is at most $n_*$. For $G$ the shapes are independent of $n_*$. Multiply the generating series by $1-Z$ and put $Z=z/x$. Its log removes the unit in the cycles of length at least two and gives the separate $-Z$ term at length one. The factor of $x^{n_*}$ after extraction accounts for the changed exponent. In particular $Z$ can exceed one in this case, with $z<1$. The products converge on $0<y<x<1$, $0<z<1$, after the small extractions.

## 4. Estimating the two small shapes

Use real radii
$$
     x=e^{-s/X},\qquad y=e^{-t/Y},\qquad
     z=\rho e^w<1 ,                                                         \tag{10}
$$
with $s,t$ in positive compact intervals and $w$ bounded. Write $F_\lambda=f^\lambda/|\lambda|!$ as in [Marks](Marks.md). Uniformly for $l/N$ in any fixed positive compact interval,
$$
      B_{d,l}=F_\gamma F_{\eta_*}l^{D_*}H_d^l
                              \exp(E_d(l)+R_d(l)).                           \tag{11}
$$
Here $E_d=o(N)$, $R_d=o(1)$, both real at real radii. They are analytic with the same bounds on fixed small complex neighborhoods in $l/N,s,t,w$. These neighborhoods concern the marked coefficient only. It is finite in powers of $Z$. We give precise phase, change and tail estimates next.

### 4.1. Separating the first power sum

Let
$$
          K=\sum_{i,j\ge0}h_i[P]h_j[R]=
                      \exp\left(\sum_{j\ge1}(p_j+q_j)/j\right),
$$
where $p_j,q_j$ are power sums. In (11), $E_d$ is defined by using $H_d K$ in place of $T_d$ in **the first cycles only**. Scale $P,R$ by $1/l$. After removing $e^{p_1+q_1}$ the remaining log is
$$
          \sum_{j\ge2}\frac{l^{1-j}}j(p_j+q_j)+B_d[P/l,R/l].                  \tag{12}
$$
This is an array of the kind in [Lemma 2 of Marks](Marks.md#2-an-analytic-estimate-with-two-sets-of-labels), with scale $N$ and $u$ a fixed multiple of $u_0$. Indeed each small degree $b\ge2$ from cycles of length at least two uses $2\le j\le b$ and has no power sums of index one. The two complete functions on powered letters have power sum norm one. The geometric sum is $O(H)$ in the complex neighborhood. After multiplication by $N^{b-1}$ the contribution from these cycles has power sum norm at most
$$
                            C^b \frac{z^2H}{N}.                              \tag{13}
$$
Here and below $z$ on the right denotes the original real radius. Bound $|Z'|^j\le C^j z^2$ for phased or nearby parameters. The contributions of $\log\mathcal C$ after normalization have norm at most $C^b/N$, including the two singletons and their product. This proves the bound for $E_d$ and the following facts by (3) and [Section 2.4 of Marks](Marks.md#24-consequences-used-in-the-comparison).
* Adding one box to $\eta_*$ changes $E_d$ by $o(1/u_0)$ at fixed cap. The limits hold uniformly for intermediate subshapes.
* The part of $E_d$ that changes on turning on the cycles of lengths at least two is $o(z^2 H)$, also for arbitrary phases. The same holds for its derivatives of any fixed order on smaller neighborhoods in the scaled coordinates. In particular this estimates all derivatives involving $w$.
* At fixed $Z$ the change of cap $d\to d+e$ costs $o(z^2 eY x^d)$ for $E_d$ at real radii. More generally its log difference due to the cycles has this bound at all phases. For each powered sum the change is bounded by $C^b eY x^d$ by summing the new diagonals, using $y/x\le e^{-c_1/Y}$ for $k=2$. The shift of a diagonal at cycle length $j$ is at most $b/j$ and costs at most a factor $C^b$. Thus the change in (13) has the extra factor $(e/X)x^d=o(1)$.
* At fixed cap the change of $Z$ from $z$ to $z/x$ costs $o(z^2H/X)$ for $E_d$, by the derivative estimate. All these log estimates refer to continuations from the zero array.

### 4.2. The cap in the fixed sites

On the small power sums use the absolute coefficient norm with weights $C_2u_0$ for $p_1,q_1$ and $\epsilon_1^j$ for $p_j,q_j$ at $j\ge2$, with $C_2$ sufficiently large and $\epsilon_1$ sufficiently small for the insertion bound of Marks applied after scaling by $1/l$. Until applying that bound we use the unscaled series. For any fixed $C_3$ with $C_3\epsilon_1<1/2$,
$$
       \sum_i C_3^i\|h_i[P]\|\le \exp(O(u_0)),\qquad
                                \|K^{\pm1}\|\le\exp(O(u_0)).
$$
The first estimate follows from the complete generating series and also holds for $R$. At all phases put $H'_d$ for the phased sum and write
$$
                    T'_d=K(H'_d+J'),\qquad
      \|J'\|\le Y x^d\exp(O(u_0)),\qquad
        \|J'_{d+e}-J'_d\|\le eY x^d\exp(O(u_0)).                              \tag{14}
$$
In fact the difference of $H_{d+j-i}$ from $H_d$ sums at most $i+j$ diagonals of size at most $C Y x^d e^{(i+j)s/X}$ each, and similarly for the cap change. Choose $C_3$ fixed large first, then choose $\epsilon_1$. On the complex neighborhood one can replace $x^d$ by $\exp(-c_2 a/X)$.

Near the real radii $|H'_d|\gtrsim H$ by geometric summation and its first derivatives. Insert $(1+J'/H'_d)^l$ using (4) of Marks after the scaling. The log of the change satisfies
$$
                  |R_d|\lesssim (l/X)\exp(O(u_0)-c_2 a/X)=o(1).               \tag{15}
$$
Indeed $a/X\to\infty$ and $u_0=o(a/X)$. The inserted norm after subtracting one is bounded by the same expression by the binomial series, including for complex $l\asymp N$ near the real interval. Thus the branch in (11) exists and gives the stated derivative bounds. At all phases with $|H'_d|\gtrsim H$, the same bound holds, with $x^d$ in place of $\exp(-c_2 a/X)$ at exact radii.

### 4.3. Global bounds and the change of cap

Let $h=(X\arg x,Y\arg y)$, with the second entry omitted for $k=1$, and let $\psi=\arg z$. The real letters with $v/X$ and, when present, $i/Y$ between one and two give
$$
                 |H_d'|\le H_d\exp(-c_3\min(1,|h|^2)).                       \tag{16}
$$
This follows by the geometric sum bound for the rectangle away from zero and its positive definite covariance near zero. Equivalently, normalize the sum of its letters as a probability measure of mass comparable with one inside the full distribution. Use a smaller $c_3$ so the right side is at least $H_d/2$.

For $l\asymp N$ one can use this right side in the absolute estimate of $(H'_d+J')^l$, keeping the other factors summed by (12). By (14) the relative bound from the insertion is $1+o(1)$. Globally this gives a factor $\exp(o(N))$ beyond the real normalization in (11) and the decay in (16) to power $l$. On a fixed small ball in $h,\psi$, the marked log modulus increase in (11), apart from $H_d^l$, is at most
$$
                   o(N)|h|^2+o(z^2H)\psi^2                                  \tag{17}
$$
by analyticity, (13), (15) and imaginary first phase derivatives. Here $z^2H\to\infty$ since in the second regime it is comparable to $\rho a=a^4/(MQ)$, and in the first it is comparable to $H$. On a small $h$ ball with arbitrary $\psi$, the bound $o(N)|h|^2+o(z^2H)+o(1)$ follows instead by separating the cycles as in Section 4.1.

We will also need the absolute estimates for the **difference** between the two unshifted caps at base zero. In all these estimates one can gain the factor
$$
             \delta_d=e(N/X)\exp(C_4 u_0)\,x^d=o(1),                         \tag{18}
$$
with a sufficiently large fixed $C_4$, for the difference of $U_d H_d^l\exp(E_d+R_d)$, for $l\asymp N$. The estimates for $U_d$ itself will be used with its actual angular decay. Here $e=O(1+a/N)$. To check this, the difference of the log of $U_d$ is $O(z^2 eY x^d)$ on the full circles, by summing the added diagonals in the convergent log series. The same bound works for a fixed number of $\psi$ derivatives since the added letters have modulus $o(1)$. Use (13) for $E_d$ and (14)–(15) for each insertion, with $x^d$ retained. The two $H_d^l$ terms differ by a telescoping bound with factor $O(le x^d/X)$ in the envelope from (16), allowing a smaller decay constant. On a small $h$ ball these estimates also hold for the ratio minus one as a function of $l/N$ on a fixed complex neighborhood. This follows by applying the same estimates to the log difference, including $l\log(H_{d+e}'/H_d')$, and will allow differencing in $l$. No differentiation of $x^d$ in the spatial variables is needed.

## 5. A real stationary point with the number of fixed sites free

For the target put, with $t$ omitted if $k=1$,
$$
 \begin{aligned}
   \Phi(l)={}&N(s+t)-\iota n_*s/X-n_*\log z+\log U_d\\
       &+l\log(ZH_d)-\log\Gamma(l+1)
        +\log(F_\gamma F_\eta)+D\log l+E_d(l)+R_d(l).
 \end{aligned}                                                               \tag{19}
$$
Use the analytic extension of (11) on a real interval $c_5N\le l\le C_5N$ containing $[N/2,2N]$. We first maximize over the real variable $l$, then minimize over $s,t,w$ in (10). The derivatives in (20) hold at fixed radii. The constants can be chosen so that the extrema are interior. Write $l_*$ for the maximizing value at the final radii. On this interval, uniformly,
$$
       -\Phi''(l)\asymp u_0/N,\qquad
          \partial_l\Phi=\log(ZH_d/l)+D/l+o(1),                               \tag{20}
$$
by the factorial estimates and the derivative bounds in Section 4. In particular the maximum is unique.

Here are details of compactness. Remove $\log(F_\gamma F_\eta N^D)-n_*\log\rho$ from (19), and add $D$ in the regime $W=o(a)$. Write $v=l/N$ and $P_0=s t$ or $s$, respectively for two or one spatial variables. On fixed boxes $H_d\sim H/P_0$ by summation, since $a/X\to\infty$. After division by $N$, the expression apart from $\log U_d/N$ equals, up to $o(1)$ uniformly,
$$
 \begin{split}
     s+t-(n_*/N)w+v(1+w-\log(vP_0))
        +\begin{cases}
            m(1-v+\log v),&W=o(a),\\
            m\log v,&W\gtrsim a .
          \end{cases}
 \end{split}                                                                  \tag{21}
$$
Indeed $n_*/(XN)=O(a/M)=o(1)$. The omitted log is bounded below by $-O(1)$ before division. At $s=t=1$ use $z=1-1/a$ if $W=o(a)$, and $z=\min(1/2,\rho/2)$ otherwise. The trial value after normalization is bounded above independently of $c_5,C_5$ for fixed endpoints. For $\log U_d$ at the trial, isolate the count unit, costing $O(\log a)$, and sum the geometric log series over other letters, costing $O(z^2H)$. With the shift by $x^{-1}$ the scalar nonunit powers are the same with one fewer term, and for positive powers $i$ of $y$ use $y^i/x\le e^{-ti/(2Y)}$.

Take $v=1$ in the lower bound. For $W=o(a)$ this controls $s,t$ above and away from zero and excludes $w\le-1$ since $n_*/N\to\infty$. For $W\gtrsim a$, take also $v=1/2,2$. Here $m$ is bounded, $n_*/N\to1$, and each $s-v\log s$ and $t-v\log t$ is bounded below. The last two trials control both ends of $w$, then $v=1$ controls $s,t$. Choose a fixed large box excluding its artificial faces by these tests. For fixed $a$ the product $U_d$ diverges as $z\uparrow1$ because of the unit, also in the shifted case. Finally choose $c_5$ small and $C_5$ large so (20) has opposite strict signs on the $l$ faces on this box. For $W=o(a)$ the additional term in the derivative is $m(1/v-1)$ after using $H=N e^{-m}$. Thus the choices work also for unbounded $m$. Shrinking $c_5$ and enlarging $C_5$ further is allowed. Differentiation at the interior extrema in all the variables gives the stationary equations, since the maximum is unique.

### 5.1. Count variance and separation of regimes

In the unmarked multiset, use weights
$$
             \omega_{vi}=z x^{v-\iota}y^i,\qquad
           v+i\le d,\quad (v,i)\ne(0,0)\ \text{if }\iota=1 .
$$
For $k=1$ take $i=0$. Its count unit is $(\iota,0)$. Equivalently
$$
           U_d=\exp(-ZH_d)\prod_{vi}(1-\omega_{vi})^{-1}.                    \tag{22}
$$
When using log series directly, only lengths at least two occur apart from $-\iota Z$. The count derivative of $\log U_d$ is the sum of $\omega_{vi}^2/(1-\omega_{vi})$ minus $\iota Z$. The $w$ equation is
$$
                n_*=l_*+\partial_w(\log U_d+E_d+R_d).                        \tag{23}
$$
In particular $(1-z)^{-1}=O(a)$ by (13), (15) and $z^2H=O(N)$. If $W=o(a)$, (21) gives $z\to1$. The nonscalar rows $i\ge1$ contribute $O(H)$ to the mean, by summing the log series with one derivative, using $Y=o(X)$ when present. The scalar rows excluding the unit contribute at most $C X(1+\log(1/(1-z)))$ by comparison with an integral. Hence either $1-z\le1/X$ or $1-z\le C\exp(-c_6 a/X)$ in this regime.

Put $\mathcal V=\partial_w^2\log U_d$. For $z$ bounded below, the rectangle of letters with $X\le v\le2X$ and, when present, $Y\le i\le2Y$ gives $\mathcal V\gtrsim H$. If $z\to1$, the scalar nonunits give in addition
$$
                 \mathcal V\gtrsim X/(1-z+1/X)                                \tag{24}
$$
by summing over $1\le v-\iota\le 1+X(1-z)$. Thus $\mathcal V\gtrsim N$ whenever $z$ is bounded below. In fact if $W=o(a)$ the last lower bound divided by $N$ diverges, since $N/X=Y e^m\le O((\log a)^2)$ and $a/X=(a/N)(N/X)$. For $z\to0$ the count from longer cycles has variance $O(z^2 H)=o(N)$, so the variation of $l$ must then be retained when taking the count coefficient.

The estimates for the other endpoint use the target radii. The unshifted scalar weights there are exactly the same beginning at index zero, with possibly additional terms at the end. In positive $i$ the two spatial energies before inserting $z$ are comparable since $Y=o(X)$. In particular (24) and the count variance orders hold at either end.

### 5.2. Terms far from the fixed-site maximum

After possibly enlarging the interval of Section 5, terms in (9) with $l$ outside it are negligible in absolute value compared with $\exp(\Phi(l_*))$ times any fixed inverse power of $a$. This holds after circle integration at either endpoint. We give details since small $l$ may be less than a side of one of the diagrams.

For $l>C_5N$ take the marked scale to be $l$ instead of $N$ in (12). The label bounds only improve, the cycle coefficient bounds are uniform and the total log error is $o(N)$ by (3) of Marks with $u$ a fixed multiple of $u_0$. We need only $l\le n_*$ since higher $l$ do not contribute. The insertion in (14) costs $o(1)$ even up to $l=O(a)$. Hence for the absolute estimate use $F_\gamma F_{\eta_*} l^{D_*} H_d^l\exp(o(N))$. For $l<c_5 N$ put $L=c_5 N$ and scale by $1/L$ in the first-cycle calculation. Keep $e^{p_1+q_1}$ as base for the moment. The remaining array uses $l L^{-j}/j$ in place of $l^{1-j}/j$ in (12). Mark its total degree and that of the insertion by one scalar variable of modulus two. The same bounds hold, by increasing the fixed constants. For marked degree $j$ restore the desired base exponential $e^{(l/L)(p_1+q_1)}$ by multiplying by $(l/L)^{D_*-j}$. Only $j\le D_*$ occurs, so Cauchy's bound and summation give
$$
               |B_{d,l}'|\le F_\gamma F_{\eta_*} L^{D_*}H_d^l \exp(o(N)).
$$
Use $0^0=1$. Both bounds use the positive real $H_d$ as envelope in (14), with no division by a potentially zero phased sum.

For large $v$ the resulting expression in (21) is below the value at $v=1$ by a fixed constant, uniformly, since the term $-v\log v$ dominates the linear terms and $1-v+\log v\le0$. For unbounded $v$ the approximation to $\log(H_d/H)$ incurs $o(1)v$, which is absorbed. For $v<c_5$ replace $\log v$ multiplying $m$ by $\log c_5$. In the first regime $1-v+\log c_5<0$ for small $c_5$. In both regimes $v(1+w-\log(vP_0))$ tends uniformly to zero at zero, and at a sufficiently small **fixed** positive $v_1$ it is strictly positive uniformly on the box. Choose $c_5<v_1$ so the $m$ term at the small end is also bounded above by its value at $v_1$. This proves a fixed gap on the scale $N$. The arguments use the same comparisons with the target even when the data change by one step. Indeed the change of $D$, the hook factors and the inverse monomials cost at most $O((r+1)\log a+a/X)=o(N)$ on the log scale, by (4), (7) and the new-row hook product. The caps change $\log H_d$ by $O((e/X)x^d)$, and $\log U_d$ by $O(z^2 eY x^d)$ at common shift. For changes of shift compare the scalar products in (22) by matching their units. The nonunit rows with $i\ge1$ cost $O(zH/X)$ by integrating the count mean along the shift, and the explicit exponential in (22) costs $O(zH/X)$ apart from the cap change. All these changes are $o(N)$. At zero base the cap difference estimate in the tails also gains (18), allowing a polynomial factor in $a$. Indeed the same absolute bounds apply to the differences by interpolation in (13), (14) and telescoping powers of $H_d$ up to $O(a)$. The marking variable of modulus two leaves these bounds valid.

## 6. Inverting the count and spatial variables

Write $\Phi_*(l)$ for (19) at the corresponding endpoint, with its own shapes, counts, cap and shift, using the common target radii. For a cap difference use the **smaller** unshifted cap as reference. Put
$$
             b_N=\sqrt{N/u_0},\qquad
             \mathcal A_*=\frac{\Delta}{H N^{k/2}}
                \exp\!\left(\max_{c_5N\le l\le C_5N}\Phi_*(l)\right).
$$
On subsequences the following estimates hold with one common factor $B_0$.
$$
 \begin{array}{ll}
       P(n+1,c)\gtrsim B_0\mathcal A_T,\quad
       |P(n,c+e)|\lesssim B_0\mathcal A_S & (r>0),\\
       G\gtrsim B_0\mathcal A_T,\quad
       |L|\lesssim B_0\delta_d\mathcal A_S & (r=0).
 \end{array}                                                                 \tag{25}
$$
Here $B_0=b_N/\sqrt{\mathcal V}$ if $z$ stays bounded below, and $B_0=1$ if $z\to0$. For the estimates on $\mathcal V$ use the target. Every normalization outside the exponential is bounded above and below by powers of $a$ by (4), (7), (23). In particular $\Delta^{-1}$ is polynomially bounded, and $\Delta'/\Delta=1+o(1)$ on $|h|\le N^{-2/5}$ by $Y=o(X)$ when present. The Jacobian for the spatial angles is $1/H$.

Here and below the bound on the cap difference always incorporates (18). To be explicit, on a small spatial ball the log difference from $U_d$ is analytic in $\psi$ near the real line with derivatives $O(\delta_d)$, since only the added diagonals occur. For $E_d,R_d$ the corresponding estimates in $\psi$ follow by (13)–(15) on a small complex neighborhood of that phase, with unchanged spatial radii. Thus the multiplier giving the difference divided by $\delta_d$ is bounded with bounded first $\psi$ derivative, and is analytic and bounded on a fixed complex neighborhood in $l/N$ there. These statements hold for all real count phases and small spatial phases. On the complementary spatial region only the absolute estimates of Section 4.3 are used.

### 6.1. Angular decay at fixed $l$

For $l\asymp N$, normalize the integrand of (9) by its real value and suppress $\Delta'/\Delta$ and the phases of the inverse monomial. Call the result $D_l(h,\psi)$. For a cap difference use this notation for the smaller cap before multiplying by the difference factor. For $z$ bounded below, or for $z\to0$ with $|\psi|\le\pi/2$, equations (16)–(17) and the log series of $U_d$ give
$$
       |D_l(h,\psi)|\lesssim
          \exp\{-c_7 N\min(1,|h|^2)-c_7 z^2H\psi^2\}.                          \tag{26}
$$
Indeed on the usual rectangle the terms of lengths two and three in $U_d$ have losses proportional to $z^2$ and $z^3$ per site times $1-\cos$ of the respective multiple of the phase. For $z$ bounded below their sum controls the phase modulo $2\pi$, and consequently gives the asserted count loss for small spatial phases. For $z\to0$, use (26) **only for $|\psi|\le\pi/2$**, with the length-two term. For the other count phases in that regime use the spatial part alone with factor $\exp(o(z^2H))$ at first. We refine this last bound below. The negative linear term in $\log U_d$ costs only a bounded factor. The spatial loss in (16) applies independently. Away from a fixed spatial ball it absorbs $\exp(o(N))$ from the marked estimate, and on a small spatial ball the separate bounds after (17) apply.

For the refinement at $z\to0$, the degree-two cycle terms in $E_d$ depend on $Z^2$ only when all other longer cycles are omitted. The logarithm with those terms kept is periodic in $\psi$ with period $\pi$. The part varying upon including cycles of lengths at least three is $o(z^3 H)$ with the same analytic bounds, by the interpolation in Section 4.1 with $z^3$ in place of $z^2$. In the region $|\psi|>\pi/2$ use $\psi'=\psi\pm\pi$ in the degree-two bound. The count loss at length two controls $(\psi')^2$ and at length three controls a fixed constant near $\psi'=0$. Thus on the whole period, with $\|\psi\|_\pi$ denoting distance to $\pi\mathbb Z$,
$$
             |D_l(h,\psi)|\lesssim
                \exp\{-c_8 N\min(1,|h|^2)-c_8 z^2H\|\psi\|_\pi^2\}.          \tag{27}
$$
For (26)–(27) one can obtain the count losses by using
$1-\cos(u+v)\ge(1-\cos u)/2-v^2$ on the rectangle and spending a sufficiently small fixed fraction of (16). In (27) an additional loss $c z^3H$ in the negative exponent near $\pi$ absorbs the higher-cycle error even when $z^3H$ diverges. When it stays bounded no absorption there is needed.

### 6.2. Count radius bounded below, with $X(1-z)\to\infty$

In this case longer cycles at fixed $l$ give a joint Gaussian local estimate. Put $\beta=1-z$ and, for the following bounds, take $H_1=1+\log\min(Y,1/\beta)$ when $k=2$. We have at both endpoints
$$
       \mathcal V_*\asymp X/\beta+
             \mathbf1_{k=2} H H_1,\qquad \mathcal V_*\asymp\mathcal V
                       \gtrsim N .                                          \tag{28}
$$
For the scalar terms sum $\sum_{j\ge2} j z^j\sum_{v} x^{j(v-\iota)}$ with the appropriate starting index. For $j\le X$ the inner sum is comparable with $X/j$, and for larger $j$ it is bounded. For positive $i$ the sum of the $j$th powers after removing $z^j$ is at most $C H j^{-2}e^{-c j/Y}$, using $Y=o(X)$ and geometric summation. It is at least $c H j^{-2}$ for $2\le j\le Y$, by using $v\le X/j$, $1\le i\le Y/j$. The same upper estimates hold with up to three powers of the scaled spatial exponents multiplied by $j$, by absorbing those powers into half the geometric exponent. These bounds prove (28). The hypothesis gives $Y=O((\log a)^2)$ when present.

The bound (26) has sufficient additional decay for integration in $\sqrt{\mathcal V}\psi$. Here are details. In the log series keep a small fraction of the terms of lengths
$$
       2\le j\le c_9 \min(X,1/\beta,1/|\psi|)
$$
on scalar letters and the analogous range with $Y$ in place of $X$ on positive $i$. For these terms use
$1-\cos(j\psi+\xi)\ge c j^2\psi^2-\xi^2$.
The total spatial cost is at most a constant times $H|h|^2$, so is absorbed by choosing the fraction small. Thus for small $|\psi|$ there is scalar decay with negative exponent at least
$c X\psi^2/(\beta+|\psi|)$, using (26) also when the length interval is short. This dominates a fixed multiple of $\min((X/\beta)\psi^2,\sqrt{X/\beta}|\psi|)$ since $X\beta\to\infty$. The positive rows give a further $c H H_1\psi^2$ for $|\psi|\le c_9/Y$, again using (26) for the bounded part. Outside that interval the basic loss $c H/Y^2$ exceeds every fixed multiple of $\log a$ when $k=2$. For $k=1$ use the scalar bound and (26) alone. In particular the integrals outside growing boxes in $(\sqrt N h,\sqrt{\mathcal V}\psi)$ are negligible after scaling. All log losses discussed here are in addition to a fixed fraction of the spatial decay.

After centering the phases, the quadratic expansion on bounded scaled boxes has a uniformly positive definite covariance matrix with bounded eigenvalues. For the lower bound use the preceding modulus bounds near zero. For the upper bound the spatial orders are $O(N)$ by the geometric estimates and the $l$ independent choices in $H_d^l$, and the count order is (28). Mixed terms are controlled by Cauchy–Schwarz in the positive log series. The small log factors satisfy (17) and the linear subtraction in $U_d$ is bounded. The spatial third derivatives cost $O(N)$ and the pure count third derivatives from the series cost $O(X/\beta^2+\mathbf1_{k=2} H Y)$. Dividing by the respective scales cubed makes both errors $o(1)$ by $X\beta\to\infty$ and (28). Mixed Taylor errors follow by bounding the absolute cube of a sum by four times the sum of cubes. For (11) use the analytic bounds, and for $H_d^l$ use the uniform bounded moments of scaled coordinates up to order three. This proves the quadratic approximation.

Consequently the absolute contribution at a fixed $l$ is bounded by
$$
                C\frac{\Delta\exp(\Phi_*(l))}
                            {H N^{k/2}\sqrt{\mathcal V}},                     \tag{29}
$$
with the additional factor (18) for the cap difference. On the target side for $|l-l_*|\le A_1 b_N$ and any fixed $A_1$, the signed integral is also bounded below by a positive multiple of (29) without $C$. Indeed the inverse monomial centers all the gradients at $l_*$. The change of each first derivative is $O(|l-l_*|)$ by (11), (19) and Cauchy's estimate in $l/N$. The scaled displacement is therefore bounded by (28). Fourier integration of the quadratic approximation gives the value of a Gaussian density at that displacement with an additive $o(1)$ error in the normalization (29). The assertion is uniform by the tail bounds.

### 6.3. Count radius bounded below, with $X(1-z)$ bounded

Let $G_0$ be the scalar multiset product on the powers $x^j$, $0\le j\le d-\iota$, with radius $z$. Write $\sigma$ for the standard deviation of its total count $K$ under independent geometric occupations. Thus
$$
          \sigma\asymp(1-z)^{-1}\gtrsim X,\qquad
          \mathcal V\asymp\sigma^2 .
$$
Indeed the unit gives the lower bound and the other scalar variances sum to $O(X^2)$ by comparison with $\sum_{j\ge1}(X/j)^2$. The positive rows cost $O(H\log(2Y))$ and the Poisson subtraction in (22) only $O(H)$. The mass function of $K$ has maximum $O(1/\sigma)$ and is bounded below by $c_{10}/\sigma$ at any integer a distance $o(\sigma)$ from its mean. This is the geometric count bound in [Lemma 3 of the two-column calculation](../ternary-three/Three.md#7-the-shared-count). For clarity the mass is log concave by the complete symmetric function inequality. At a mode of mass $p$ this implies geometric decay by at least a factor two per interval of length $\lceil4/p\rceil$, proving the upper bound from the variance. The fourth centered moment is $O(\sigma^4)$ by independence. Hölder bounds the absolute centered first moment below by $c\sigma$. Each side of the mean contributes half and removing distances outside $[c'\sigma,C'\sigma]$ retains at least a fixed positive fraction for suitable constants. This puts points of mass $\gtrsim1/\sigma$ on both sides, and log concavity fills the interval.

Before count integration restrict to $|h|\le N^{-2/5}$ by (26). One can further restrict to $|\psi|\le a^{-2/3}$ with error smaller than any prescribed inverse power of $a$. Indeed keep any fixed number $J_0$ of the first positive scalar indices in $G_0$. Outside this arc each gives a normalized modulus at most $C_{J_0}/(X|\psi|)$ since its spatial angle is $O_{J_0}(|h|/X)$. In the original log series this separation only costs the corresponding bounded negative linear terms. The rectangle and the marked estimates still give (26) on the remaining product. Take $J_0$ sufficiently large using (7). This argument also applies to $G_0$ alone.

Divide out $G_0$ using (22). In the remaining count phase freeze the normalized factors at $\psi=0$ after retaining $e^{\mathrm i t_l\psi}$ where $t_l$ is the nearest integer to their real logarithmic count derivative, including $Z^l$. For a cap difference do this for the smaller cap, retaining the difference multiplier at $\psi=0$. The first derivative change with spatial phases is $O(N\log(2Y)|h|)$ and the second count derivative of the remaining log is $O(N\log(2Y))$, by the positive-row sums in Section 6.2 and (11), (22). The same bounds hold on this small real arc by absolute summation of the log series. Thus the error of the log after rounding is at most
$$
        C\{|\psi|+ N\log(2Y)(|h|\,|\psi|+\psi^2)\}=O(a^{-c_{11}})
$$
for some $c_{11}>0$. The difference multiplier has the bounded derivative stated before Section 6.1. The product apart from $G_0$ retains spatial decay $O(\exp(-c_{12} N |h|^2))$ at $\psi=0$ since the subtracted scalar linear term costs $O(X|h|^2)$ in the log and $X=o(N)$. Integration of the normalized $G_0$ in absolute value costs at most $O(\log a/\sigma)$, by the unit factor alone. Consequently the freezing error after integration is $o(1/\sigma)$ times this spatial envelope. Restoring the full count period for the frozen term gives, in addition to the remaining factors,
$$
      \mathbb E\big[e^{\mathrm i h_1 V_0}\mathbf1_{K=n_*-t_l}\big],
        \qquad V_0=\sum_{j=0}^{d-\iota}(j/X)L_j ,
$$
where $L_j$ are the geometric occupations and $h_1=X\arg x$. This proves (29).

For the central target values of $l$, (23) gives $|n_*-t_l-\mathbb E K|=O(1+A_1 b_N)=o(\sigma)$. At this count the conditional second moment of $V_0-\mathbb E V_0$ is $O(X)$. Indeed its unconditional variance is $O(X)$ by summing $(j/X)^2 z x^j/(1-zx^j)^2$. The unit has zero spatial weight and maximum mass $O(1/\sigma)$, so conditioning first on all other variables bounds the unnormalized second moment by $O(X/\sigma)$. Thus on $|h|\sqrt N$ bounded the expectation equals the count mass times $e^{\mathrm i h_1\mathbb E V_0}+o(1)$ inside that multiple, since $X=o(N)$. The remaining spatial quadratic estimate is as in Section 6.2. Removing the scalar multiset changes the spatial Hessian by $O(X)$ and the linear term is restored by that unconditional mean. Gaussian integration again gives the central lower bound at scale (29).

For both Sections 6.2 and 6.3, (20) and its source counterpart give a sum of the real exponentials bounded by $C b_N$ times the maximum exponential. The target terms with $|l-l_*|\le b_N$ contribute at least a fixed positive multiple of that scale in (29). For any fixed $A_1>1$ all further target terms through $A_1 b_N$ are eventually positive by the same lower estimates. The absolute bound and (20) make the tail beyond $A_1 b_N$ arbitrarily small on this scale for large fixed $A_1$. Together with Section 5.2 this proves (25) for $z$ bounded below.

### 6.4. Vanishing count radius

Here $N=a$, $k=2$, $\rho\to0$, $u_0=O(1)$ and $z^2H\asymp zN=o(N)$. In particular the leading count variance comes from summing over $l$. We provide details of that summation to cover the second peak of the length-two terms.

At either endpoint let $\bar l$ maximize its real objective on the common interval. It is interior by (20), since the bounds for the interval apply uniformly with both data. Retain the factor $e^{\mathrm i l\psi}$ separately. Divide the sum of the phased terms by $\sqrt N\exp(\Phi_*(\bar l))$ and include the inverse monomial, omitting $\Delta'$. Denote the resulting function by $D_*(h,\psi)$. For a difference divide also by (18). We claim
$$
      |D_*(h,\psi)|\lesssim
           \frac{\exp(-c_{13} N |h|^2)}{1+N\psi^2}
                    \qquad (|h|\text{ sufficiently small}).                 \tag{30}
$$
Outside this ball exponential decay in $N$ is enough by Section 4.3.

For (30) the pointwise bound without the denominator follows from (20) and (27). View the summand with $e^{\mathrm i l\psi}$ removed as a smooth function of real $l$. Its log derivative for either individual product has modulus
$$
       O\big(|l-\bar l|/N+|h|+z\|\psi\|_\pi+z^2|\psi|+N^{-1}\big),              \tag{31}
$$
and its second log derivative is $O(1/N)$. Indeed the real derivative vanishes at $\bar l$, and the change from $\log H_d$ is $O(|h|)$. For the marked log, first use the array without any longer cycles, then include lengths two and finally lengths at least three. The corresponding bounds on the $l$ derivatives from (12)–(13) are $o(1),o(z),o(z^2)$ by Cauchy's estimate on the $l/N$ neighborhood. These bounds apply also to their first phase derivatives. The second contribution is periodic modulo $\pi$ in $\psi$. The cap insertion has derivative $o(1/N)$. For the difference multiplier the first two ordinary derivatives are $O(1/N)$ and $O(1/N^2)$ by Section 6.1's preceding bounds, without taking its log.

Multiply the square of (31) and the second derivative bound by the absolute envelope. Each costs $O(1/N)$ after weakening the Gaussian constants in $h,l-\bar l,\|\psi\|_\pi$. For the term $z^4\psi^2$ near the second peak use $z^4 e^{-c z^3H}\lesssim1/N$ since $z^3H\asymp z^2N$. Thus the integral of the absolute second derivative in $l$ is
$O(N^{-1/2}\exp(\Phi_*(\bar l)-c_{13}N|h|^2))$ before normalization. The same bound holds for the sum of absolute second differences by integrating over unit intervals. Truncation at the two ends costs exponentially little by (20) and the choice of interval. Twice differencing the finite Fourier series gives (30) using $|1-e^{\mathrm i\psi}|\gtrsim|\psi|$.

The sum here runs over the whole central interval. Even when $l_*$ is close to $n_*$ we keep indices $l>n_*$ during Fourier inversion. Their count integrals vanish exactly because the original factor $Z^l$ is multiplied by a series with only nonnegative powers of $Z$. Cutting the sum at $n_*$ before differencing would introduce a boundary term.

For the target set $v=(l-l_*)/\sqrt N$, $p=\sqrt N h$, $q'=\sqrt N\psi$. On bounded sets Taylor expansion of the full complex log, including the inverse monomial, after removal of $\Phi(l_*)$ gives
$$
        -\tfrac12 a_1 v^2 -\tfrac12 p^{\mathsf T}A_1 p
                    +\mathrm i v(q'+d_1\cdot p)+o(1).                        \tag{32}
$$
Here $a_1=-N\Phi''(l_*)\asymp1$, $A_1$ is the scaled spatial Hessian with eigenvalues bounded above and away from zero, and $d_1$ is bounded. Indeed the first derivatives vanish by stationarity. The mixed derivative between $l$ and the count phase is $\mathrm i(1+o(1))$ by (13), and the purely angular terms involving the count are $o(N)$ in the Hessian because $\log U_d$ and the varying cycle part have derivatives $O(z^2H+1)$. The leading spatial Hessian comes from $l\log H_d$ and the two scaled coordinates have a positive definite limiting covariance by quadrant summation. The third derivatives in $l/N,h,\psi$ are $O(N)$ by (11)–(13), the factorial estimates and geometric summation at $z=o(1)$. These prove (32).

For bounded $p,q'$ sum first over $l$ by a Riemann sum in $v$ using the Gaussian tail from (20), (27). The resulting factor is
$$
       \sqrt{2\pi/a_1}\exp\left(-\tfrac12 p^{\mathsf T}A_1p
                            -(q'+d_1\cdot p)^2/(2a_1)\right)+o(1).
$$
It has integral bounded below by a positive constant. By (30) one may extend the angular integral using a uniform integrable majorant, first restricting $|h|\le N^{-2/5}$ for $\Delta'/\Delta$. The $\sqrt N$ from the sum cancels the extra $1/\sqrt N$ from the count phase. This proves (25) in the last regime.

## 7. Comparing the endpoints

The estimates in (25) are at common radii and have the same factor $B_0$. We compare the real expressions pointwise throughout the central $l$ interval. A bound throughout this interval passes to the maxima.

### 7.1. Positive even base

The inverse count monomial changes by $z^{-1}\ge1$ in the target to source ratio. Changing the cap costs
$$
        O(z^2 eY x^d)+O(N(e/X)x^d)+o(1)=o(r)
$$
in the log by (13)–(15) and geometric summation. Indeed $e=O(ra/V)$ and $N/V=O(\exp(m/(k+1)))$ in the first regime, bounded in the second. The decay $x^d\le e^{-c_{14}a/X}$ absorbs $(a/X)N/V$.

At fixed cap add the new deficit row $(r)$ above $\eta_S$. All previous hook lengths stay fixed. Each of the $r$ new hooks is at most $r+\ell(\eta_S)$, so
$$
           \frac{F_{(r,\eta_S)}}{F_{\eta_S}}
                   \ge (r+\ell(\eta_S))^{-r}.
$$
The increase in $D_*$ adds a factor $l^r$. The combined log errors from changing the shape in (11) are $o(r)$ by the one-box estimates and (15). Consequently
$$
             \frac{\mathcal A_T}{\mathcal A_S}
                 \ge \left(\frac{c_5 N}{r+\ell(\eta_S)}\right)^r
                          \exp(o(r))\longrightarrow\infty .                   \tag{33}
$$
Here $r=o(N)$ and the height through the actual selected step is $o(N)$ by (7). This proves the strict comparison along such steps.

### 7.2. Zero base

In (25) the target is $G$ and the smaller cap for the difference $L$ is $d=c$. The scalar part of (22) in the target has exponents $0,\ldots,c-1$, whereas the unshifted source has $0,\ldots,c$. The extra last factor has log $O(z x^c)$. All terms in the nonscalar part of the multiset increase when shifting to $Z=z/x$, including the terms at horizontal index zero. The explicit exponential in (22) changes by at most $O(zH/X)=O(N/X)$ in the log. We need a smaller bound for this last cost when $zH\asymp N$. For a bound valid at all radii use the **series of lengths at least two on the nonscalar rows** throughout. Their sums are nondecreasing. On the scalar rows the first-length correction in (22) is
$$
        -z(x^{-1}-1)\sum_{j=0}^c x^j=O(1).
$$
Therefore the loss in the log of $U_d$ is at most $O(1)$ in all regimes. By Section 4 the shift costs $o(z^2H/X)+o(1)=o(N/X)$ in the remaining log correction. This leaves the inverse monomials and the $l$ fixed factors. With $\alpha=s/X$ we obtain
$$
    \delta_c \exp(\Phi_S(l)-\Phi_T(l))
          \lesssim e(N/X)\exp(C_4 u_0+o(N/X))\,
                              z\exp\big(\alpha(n+1-c-l)\big).                \tag{34}
$$
The $e$ before $(N/X)$ is the size of the cap change. Indeed $z x^{-(n+1)}$ comes from the inverse monomials and $x^l$ from the change of fixed-site weight. These powers are the reason for keeping the fixed-site count in the comparison.

Choose $c_0<c_5/2$ in Section 2. The interval constants can be chosen before this grouping since the trial bounds and derivatives used only $n,c\sim a$, $c\ge a$, and the scale data fixed by the input at base zero. Hence $n+1-c-l\le -c_5 N/2$. Also
$$
                   u_0+\log(1+a/N)=o(N/X).
$$
For $W\gtrsim a$ this follows from $N=a$, $u_0=O(1)$ and (7). Otherwise use $N/X=Y e^m$, with $Y\gtrsim a/N$ when $k=2$ and $m\ge a/N$ when $k=1$. Thus (34) tends uniformly to zero. By (25) we have $G>0$ and $|L|=o(G)$, proving the step comparison at zero base.

A violating step occurring infinitely often could have been selected throughout. The resulting contradiction, with the final outer multiplications, proves both theorems. $\square$

## 8. Examples and limitations

For the first theorem take $b=a+\lfloor a^{3/4}\rfloor$, $B=\lfloor a^2/(\log a)^2\rfloor$ and
$$
          \lambda=(A,B,w^h),\qquad
          h=\lfloor\sqrt a\rfloor,\qquad
          w=\lfloor\sqrt{a\log\log a}\rfloor .
$$
Choose $A$ to give the required size. Here $D\sim a\sqrt{\log\log a}$, $V\sim a/\log a$, $D=o(a\log(a/V))$ and $\max(w,h)=o(J(V,D))$. Thus the comparison applies though $D/a$ tends to infinity.

For the second theorem keep $a,b,B,h,w$, choose
$$
   r=2\lfloor a^{2/5}\rfloor,\qquad q=4a,\qquad l=\lfloor a^{3/5}\rfloor,
      \qquad
   \lambda=(A,B,q,(r+w)^h,r^{a-3-h-l},(r/2)^l).
$$
Here $V\asymp a/(\log a)^{2/3}$ and $D=wh+rl/2\sim a\sqrt{\log\log a}$. Both deviation diagrams have largest row and column $o(V)$. The remaining cost after deleting the first column on each side is $D-h-l\sim D$, much larger than $V$. Thus the [earlier two-sided allowance](../ternary-three/Three.md#1-statement) at this base does not yield the comparison. Again the hypotheses of the asymptotic estimates hold directly.

These examples are legal partitions eventually. The first example can also be taken with many distinct tail lengths by adding $0,1,\ldots,h-1$ to the rows in reverse order. The added area is $O(a)$, which does not change the stated equivalents. The shape restriction is substantive. For example, at $D\asymp a$ the argument can still miss a diagram with one row or column of length comparable with $a$. The proof uses the smallness condition (2) of [Marks](Marks.md) for a simultaneous bound on all moving patterns.
