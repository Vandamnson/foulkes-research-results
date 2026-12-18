# The probability of all caps along a restriction

Use [Step](Step.md), including its hypotheses (1). Let $D=D_r(\rho)$ and let $K$ denote the weight multiplicity at $(d^n)$ in the full $(L,\rho)$. Write
\[
                  P=K/D,\qquad h_r=\log P-r f(u).
\]
Here $P$ is the probability of survival of the tail chain of [Separated](../logarithmic-traces/Separated.md). We prove, for every fixed $c_1,c_2>0$ in Step (1),
\[
                 |h_r|\le C(r/H^2+w^{2/3} r^{1/3}) .              \tag{1}
\]
The coefficient $C$ is absolute for sufficiently large $b$, with onset allowed to depend on the two constants. We will use the probability bound (5) below in addition to (1).

## 1. Bounds at the end of a short recursion

Whenever $w\ge c_1 M$ and $g>0$, even without a lower bound on $u$,
\[
           \log P\le r\log l(u)+C r,\qquad
            \log P\ge r\log l(u)-C r\quad\text{if }g\ge4F.         \tag{2}
\]
We give details since an error of order $r\log H$ would cause a problem near the bottom of the recursion. For the upper bound use $P\le1$ when $u\ge1$. When $u<1$, survival requires every degree in the ordinary tail path to be at most $d$. Such ordered degree lists have nonnegative deficits of total $r(g-1/2)$ and hence number at most $(C g)^r$ by stars and bars. Here $g\ge1/2$ since $L\ge d$. The maximum weight probability of the tail is at most $(C/\sigma)^r$. Indeed apply the Fourier upper bound (4) in [Terminal](Terminal.md) at rank $r$ with identity permutation and no deleted row, using [Pairwise](../logarithmic-traces/Pairwise.md) as its character input. The loss of one $\sigma$ is absorbed in $C^r$ since $\log\sigma=O(H)$ and $r\ge c w$. This argument permits any content and nonintegral tail mean.

For the lower bound Weyl dimension gives
\[
      D_n(L,\rho)/D=\prod_{i=1}^r(1+(L-\rho_i)/i)\ge(c g)^r
\]
since $L-\xi=n(g-1/2)$, $\rho_1-\xi\le rF$ and $g\ge4F$. Multiply by (5) of Terminal, which uses only entropy and the variance identity and has no upper restriction on $z$. The one remaining factor $1/(\sigma(1+z))$ has logarithmic cost $O(H)$ because $d\le b$ and $\sigma\le C b^2$. This proves (2).

## 2. An arbitrarily small initial error per rank

Under Step (1), for any fixed $\epsilon>0$,
\[
                             |h_r|\le\epsilon r                     \tag{3}
\]
eventually. Fix a small $\delta>0$, take $s=\lfloor\delta r\rfloor$, and observe that every interlacing label down to rank $s$ has width bounded by $C F/\delta$. For a small fixed $\tau>0$, the probability in ordinary dimension restriction of leaving $|x_j/x-1|\le\tau$ is at most $2\exp(-c_{\delta,\tau}r w)$. Indeed repeat [Upper, (2)](../logarithmic-traces/Upper.md) with ranks at least $\delta r/2$. The unit change in variance is at most $C_\delta F/r$, the sum of log moment bounds through the first exit is $C_\delta t^2 x F^2/r$ for $|t|\le c_\delta r/F^2$, and testing at both signs of $c_\delta\tau r/F^2$ suffices. This cost can be added directly to the upper estimate on $P$ since $f(u)\ge-C-\frac12\log H+\min(0,\log c_2)$.

For the upper bound keep the scale $\sigma$ fixed and use $u_j^*=g_j/\sigma$ with $g_j=d+1/2-\xi_j$. Extend $f$ by its tangent below $h=c_2 H^{-1/2}/2$, and denote the extended function by $f_*$, with derivative $\beta_*$. Then
\[
       \int_{-\infty}^v e^{\beta_*(v)y}\varphi(y)dy
                   \le e^{f_*(v)}\qquad(v\ge0).
\]
This is equality for $v\ge h$. Below $h$ it follows by concavity of the log integral in the cutoff for the fixed parameter $\beta(h)$, as in [Tilt, Section 1](../logarithmic-traces/Tilt.md). We have $e^{f_*(v)}\asymp\min(1,\max(h,v))$ and $v\beta_*(v)\le1$.

At each retained step with $X\le d$, concavity bounds the increment
$(j-1) f_*(u_{j-1}^*)-j f_*(u_j^*)$ by
$-f_*(u_j^*)+\beta_*(u_j^*)(X-\xi_j)/\sigma$.
On the variance window the expected exponential times the cutoff indicator is at most $1+C\tau+o(1)$ uniformly. To check this use (4) of Step with the actual variance and convert to the fixed scale. The Gaussian difference is at most $C\tau(1+y^2)e^{-c y^2}$ in density, yielding $O(\tau)$ relatively by the scaled integrations of Step. For $v<h$ those integrations use $h$ in place of $l$ and only a shorter upper interval, and the lattice mesh is still $o(h)$. Constants on the $\tau$ term are absolute. At rank $s$, (2) bounds the remaining $\log P_s$ by $s f_*(u_s^*)+C s$ since the scales are comparable. Multiplying the step bounds, telescoping and adding the exit probability gives
\[
                     h_r\le C(\tau+\delta)r+o(r).
\]

For the lower bound use the moving multipliers $Q$ of Step down to $s$, stopping at the first exit of either $x_j/x$ or $g_j/g$ from $[1/2,3/2]$. The working width $C F/\delta$ and the two windows give Step (1) with changed fixed constants up to the stopping step. Normalize each row to probability. The relative increments in the two statistics, with the original denominators $x,g$, are respectively $(x_j/x)V/j$ and $(g_j/g)Y/((j-1)u_j)$, where $u_j=g_j/\sqrt{x_j}$. By Step (8), the sum of the absolute conditional drifts is $o(1)$ and the sum of conditional variances is $O_\delta(1/r)$. The stopped second moment bound for the centered sum therefore gives no exit with probability $1-o(1)$. Row sums differ from one by $o(1)$ uniformly. On these paths $g_s\ge4 B_s$ since $g/F\to\infty$. Thus (2) gives $\log P_s\ge s f(u_s)-C s$. Undoing the multipliers on the retained paths proves $h_r\ge-C\delta r-o(r)$. Choose $\tau,\delta$ small to obtain (3).

## 3. Half the ranks under the weighted measure

Use $Q$ from Step, with moving $x_j,g_j,u_j$. Stop at $s=\lfloor r/2\rfloor$ or at the first exit, including the crossing step, from
\[
           |x_j/x-1|\le\eta,\quad |g_j/g-1|\le\eta,\quad
                              B_j\le(1+\eta)F.                     \tag{4}
\]
Assume $H^{-1}\le\eta\le1/5$ and $r\eta^3\ge L_* w$ with $L_*$ sufficiently large absolute. Use $Q_{\rm stop}$ for the product of the unnormalized multipliers against ordinary restriction. Then
\[
 \begin{split}
        |\log Q_{\rm stop}(\text{all})|&=o(r/H^2),\\
                  Q_{\rm stop}(\text{exit})&\le e^{-c_* r\eta^2} . \tag{5}
 \end{split}
\]
Every endpoint obeys (4) with $2\eta$ in place of $\eta$. Indeed the variance jump relative to $x$ is $O(1/w)$ and the gap jump relative to $g$ is $O(1/(u\sqrt w))=o(H^{-1})$. The normalized width increases by at most $C F/r$ since the mean changes by $O(F)$. The estimates apply at a first exit.

Within the bands Step gives the first line of (5) by row normalization. Under the normalized rows, the two relative increments from Section 2 have total absolute drift $o(H^{-2})$, and their centered conditional log moments sum to at most $C t^2/r$ for $|t|\le c r$ by (8) of Step and $l(u_j)\le u_j$. Testing at both signs of a small constant times $r\eta$ gives probability $O(e^{-c r\eta^2})$ of an exit in either quantity. This includes simultaneous width exits. The normalization cost is absorbed.

For a width exit use the moment of Step (9) at both signs, with the common original $\xi$. At the initial row its log is at most $Cw/\eta$ by [Chain, (2)](../balanced-flags/Chain.md). Its integral under the stopped measure is at most $\exp(Cw/\eta+o(r/H^2))$. At an exit the matching moment centered at the endpoint's own mean is at least $\exp(c r\eta^2-C)$ by Chain, Section 2. To control the change of center here, the relative gap window alone could cost $C\eta u\sqrt w$ when $u$ is very large. Impose also the window
\[
                       |g_j-g|\le\eta\sigma .                       \tag{6}
\]
We may stop at its first exit as well. The stopped increment relative to $\sigma$ is $(\sqrt{x_j}/\sigma)Y/(j-1)$ and satisfies the same drift and exponential bounds as above since $l(u_j)\le1$. Thus a first exit of (6) costs $O(e^{-c r\eta^2})$. To obtain (5) for the original stopping rule, after any such earlier exit the remaining unnormalized mass is at most $\exp(o(r/H^2))$ by the same row sums while (4) holds. With (6) the center penalty at a width exit is at most $C\eta\sqrt w+C$, using also the deterministic final mean jump $O(F)$. This is absorbed together with $Cw/\eta$ since $r\eta^3\ge L_*w$. This proves (5) with absolute $c_*>0$.

## 4. Accuracy induction

For a stopped prefix with terminal rank $j$, telescoping by [Separated](../logarithmic-traces/Separated.md) gives
\[
                         e^{h_r}=\int e^{h_j}\,dQ_{\rm stop}.        \tag{7}
\]
All prefixes are allowed by the exact interlacing condition of Step. Repeat [Accuracy, Section 3](../logarithmic-bound/Accuracy.md) with $R=11/20$, $\epsilon_i=R^i\epsilon_0$ until the first $I$ with $\epsilon_I\le H^{-2}$ and $\eta_i=D\sqrt{\epsilon_{i-1}}$. Choose $D$ sufficiently large for (5), including $c_*D^2\ge4$ and $D^3\ge L_*$. Take $\epsilon_0$ small enough that $\sum\eta_i<1/20$. The estimate $|h_r|\le\epsilon_i r$ holds whenever $r\ge w\epsilon_i^{-3/2}$ and the lower bounds on $w,u$ of Step hold with suitable constant margins at level $i$.

Here are the margins explicitly. Set $a_I=c_1,b_I=c_2$ and recursively $a_{i-1}=(1-6\eta_i)a_i$, $b_{i-1}=(1-4\eta_i)b_i$. Use $w\ge a_i M,\ u\ge b_i H^{-1/2}$. All coefficients stay above fixed positive constants uniformly in $H$. At every endpoint take $F'=(1+2\eta_i)F$. Then $(1-6\eta_i)w\le w'\le w$ and $u'\ge(1-4\eta_i)u$ by the endpoint bounds. The endpoint rank is at least $R^{3/2}r$, enough for the preceding rank cutoff. The base (3) needs no cutoff. At a positive index (5) applies because of the current cutoff. With $N=r\epsilon_{i-1}$ the nonexit contribution to (7) lies between $e^{-N/2}(e^{-o(N)}-e^{-4N})$ and $e^{N/2+o(N)}$, and the exit contribution is at most $e^{-3N}$. The estimates are uniform since $\epsilon_{i-1}>H^{-2}$, $N\ge w$ and the margins have fixed positive lower bounds. This proves $|h_r|\le R N$. At the first failed cutoff the preceding estimate gives $|h_r|\le R^{-1}w^{2/3}r^{1/3}$, and otherwise index $I$ gives $r/H^2$. This proves (1).

