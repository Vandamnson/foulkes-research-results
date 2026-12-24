# Distinct lengths in the ordinary Foulkes conjecture

Research draft of 24 December 2026, over $\mathbb C$. Proposed arguments including earlier project inputs, awaiting independent review. No numerical onset is known here.

## 1. Statements

For $\lambda\vdash ab$ use $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. Pad by zeros in row and column notation. Let $p(\lambda)$ be the number of distinct positive row lengths.

**Theorem 1.** Fix $0<\epsilon<1$. For all sufficiently large $a$ and all $b\ge a$, suppose
$$
                              p(\lambda)\le a^{1/10^{30}} .
$$
Then **any one** of the conditions
$$
  b-a\ge a^\epsilon,\qquad
  \#\{1\le i\le a:\lambda_i\le(1-\epsilon)a\}\ge a^\epsilon,\qquad
  \lambda_1\ge\epsilon a^2                                                     \tag{1}
$$
implies $S\le T$. Lengths may occur with arbitrary multiplicity.

Thus along any sequence of failures with at most this many distinct lengths, $b-a=a^{o(1)}$, $\lambda_1=o(a^2)$, and for every fixed $\epsilon>0$ at most $a^{o(1)}$ rows through row $a$ depart from $a$ by $\epsilon a$ or more. Here upper bounds by $a^{o(1)}$ allow a bounded or zero count. The last assertion follows as in [the earlier distinct-parts result](../middle-columns/Proof.md#12-a-consequence-for-the-number-of-distinct-parts), by [the absolute variation bound](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) starting at an arbitrarily large fixed index. The common length there is asymptotic to $a$ by the total size and $\lambda_1=o(a^2)$.

There is a local version without a bound on the total number of lengths. For $\ell(\lambda)\le a$ put
$$
    \mathcal D=\{\lambda_i:i\ge3\}
        \ \cup\ \{\min(\lambda'_j,a-\lambda'_j):j\ge1\}.
$$

**Theorem 2.** Suppose $\lambda_1\ge\epsilon a^2$ and $\ell(\lambda)\le a$. Fix $0<\sigma\le10^{-7}$. Write
$$
        \eta=\sigma/10^{22},\qquad \tau=a^{-\eta},\qquad U=a^{1-\sigma}.
$$
If $\mathcal D\cap[\tau U,3U]$ can be covered by at most $a^\eta/1000$ intervals of length $\tau U$, then $S\le T$ for all sufficiently large $a$, uniformly in $b\ge a$. The intervals may have arbitrary real endpoints. In particular a failure with a quadratic first row needs many separated sizes at **every** such fixed scale.

**Deduction of Theorem 1.** On a sequence of failures we may take $b>a$ and $\ell(\lambda)\le a$ by diagonal equality and Pieri. We have $b\sim a$ and $\lambda_2=o(a^2)$ by the [relative-gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [second-row](../quadratic-second/Second.md#1-result-and-outline) estimates. If either of the first two conditions of (1) holds, there are at least $a^\epsilon$ rows of length at most $(1-\epsilon)a$ through row $b$. By [the absolute variation bound](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds), for a fixed $j$ with $1/(j-1)<\epsilon$ the total distance from a common length after omitting $j-1$ rows is $O(a^{1+1/(j-1)})$. That length is therefore at most $(1-\epsilon)a+o(a)$. Since rows two through $j-1$ have total $o(a^2)$, the first row has length at least $(\epsilon/2)a^2$ eventually. The third condition gives this directly. Each distinct row length determines one positive column height and every positive column height arises in this way. Thus $|\mathcal D|\le2p(\lambda)+1$. Take $\sigma=10^{-7}$, so $\eta=10^{-29}$, and apply Theorem 2. $\square$

The [previous comparison with a power of the degree](../cycle-roots/Proof.md#1-statement) bounded the number of long rows and columns counting repetitions. Here there may be so many copies at the cutoff that their total length exceeds $a$. Two problems arise. First, the crossing factors can exhaust an entire auxiliary diagram, in which case replacing the falling factorial by a power loses an exponential factor. [A bound on strips](Strips.md) accounts for that factorial. Second, adding separate errors over all the long parts could overwhelm the gain. We use a [sum of coordinate weights](#3-moments-without-a-factor-for-every-coordinate) and the [characteristic function of independent variables](Angles.md) to avoid this loss.

## 2. The choice of the cutoff

Assume a sequence of failures in Theorem 2. Use [the size reduction and step](../cycle-roots/Proof.md#2-reduction-to-one-change-of-degrees), which invokes the earlier shape bounds. Only the positive first-row share is needed for these deductions. With $\Lambda=\log a$, $B=\lambda_2$, $q=\lambda_3$, $R=a^2/B$ and $g=b-a$ we have
$$
 \begin{gathered}
  g=o(a),\quad\lambda_1\sim a^2,\quad R\to\infty,\quad R\lesssim\Lambda^2,\quad
       a/(1+\log R)\lesssim q\lesssim aR^2,\\
    r_*\le a^{.81},\qquad gr_*\le\sum_{i=3}^b|\lambda_i-r_*|\lesssim aR^3
 \end{gathered}                                                               \tag{2}
$$
for a median $r_*$ through row $b$ starting at row three. Some step $(n-1,f+e)\to(n,f)$ with $n>a,\ n-a=o(a/R),\ f\ge a,\ f\sim a,\ 1\le e\lesssim R^2$ decreases the multiplicity strictly. It changes only row one.

Choose $H\in[U,2U]$ at distance at least $30\tau U$ from each $\lambda_i$ for $i\ge3$ and each $\min(\lambda'_j,n-\lambda'_j)$. To see this, expand the covering intervals of Theorem 2 by $30\tau U$ at both ends, and do the same after translating each by $n-a$. Exclude also the interval of radius $32\tau U$ about $n-a$. The total excluded length is at most $(122/1000+64\tau)U<U$ eventually. A row or height near the cutoff must appear directly in the original data. For a missing count near it, the original missing count is at most $3U$ and gives the smaller count at $a$ since $U=o(a)$. If below $\tau U$, the additional excluded interval suffices. Otherwise use the translate.

As in [the single cutoff argument](../cycle-roots/Proof.md#3-a-single-cutoff-at-that-step) retain the first $t$ rows above $H$, absorb the initial $c$ columns missing fewer than $H$ rows through $n$, and keep the following $m$ columns with height above $H$. Then $c\le r_*\le c+m$. Every retained row below the second costs at least $H-r_*$ in (2), and every retained column costs at least $H-2$ by measuring missing boxes or excess through $b$ on the corresponding side of $r_*$. Therefore
$$
           3\le t\le N,\quad 0\le m\le N,\quad N=a^{2\sigma}.
$$
Define
$$
 \begin{aligned}
       h_j&=\lambda'_{c+j}-t,\quad
       \gamma=((\lambda_i-c-m)_+)_{i=t+1}^n,\quad
       \xi=((c-\lambda_i)_+)_{i=n,\ldots,t+1},\\
       D_+&=|\gamma|,\qquad D_-=|\xi|.
 \end{aligned}
$$
Since $t=o(\tau U)$ and $c+m=o(U)$, we have
$$
  \lambda_t,h_j,n-h_j\ge(1+10\tau)H,\quad
  \max(\gamma_1,\ell(\gamma),\xi_1,\ell(\xi))\le(1-10\tau)H,\qquad
                     D_++D_-\lesssim aR^3 .                                  \tag{3}
$$
Drop zeros and use side zero for empty shapes. At the old step the first row of $\xi$ of size $c$ is removed if $c>0$. As before choose $d\in\{\sigma/10^6,\sigma/10^{12},\sigma/10^{18}\}$ so each size is either large ($D_i\ge a^{1-d}$) or small ($D_i\le a^{1-10^5d}$). This works by disjointness of the three intervening ranges. Keep these classes on removal, so large sizes stay at least $\tfrac12a^{1-d}$.

We use [the product, notation and real minimum (7)–(9)](../cycle-roots/Proof.md#4-the-real-minimum). The exterior and capped bounds (8) there cost only $t(c+m)+\sum_{\mathcal S}D_i=o(a\Lambda^{-60})$ and a relative $O((c+t)/H)$ change respectively, since $B+tq=o(a^2)$ and (3) holds. This uses [the previous odd-width estimate](../unrestricted-interval/Proof.md#3-a-test-using-every-positive-excess). In [the real calculation](../middle-columns/Radii.md) through its Section 3, use $\sigma$ in the individual price bounds instead of its $\eta$. All arguments at $P_0$ through the count estimate (8) there use $t,m\le a$, $t(c+t)=o(a\Lambda^{-61})$, $B+tq+D_++D_-=O(a^2/R)$ and $tR^3=o(a)$. These hold here. Its Section 3.1 on displacements needs a replacement, given next.

## 3. Moments without a factor for every coordinate

All estimates here are at the real minimum $P_0$ unless a displacement is specified. Write $\mathfrak p$ in bounds for a fixed power of $\Lambda$, which can increase between lines. Recall $x=x_2=e^{-s/a}$, $X=a/s$, later scalar letters $x_j=e^{-\beta_j}$, bits $y_j=e^{v_j}$, count $z=e^w$, $z_I=z\prod_{j\in I}y_j$, $I_0=\{j:v_j>0\}$ and $W=\max(0,\log z_{I_0})$. Use $w_0=\log z_{I_0}$ instead of $w$ for now, with $I_0$ fixed under displacement. Give later scalars and bits respectively the weights
$$
          s_j^*=\min(1,e^{W-\beta_j}),\qquad
          s_j^*=\min(1,e^{W-|v_j|}).
$$
Use weight one for $w_0,s$ and the logarithms of the large marks $p_i$. Here $s_j^*$ is indexed by the coordinate, so row and bit indices are distinct. Then
$$
             \min_j s_j^*\ge a^{-2\sigma},\qquad
                        \sum_j s_j^*\le \mathfrak p .                        \tag{4}
$$
The minimum bound follows from (9) of the previous main proof. To prove the sum bound when $W>0$, the subset $I_0$ is exterior, and every one-bit change is symmetric with weight below one. On $I_0$ take terms with exactly one unit on the later axis $j$ and no other later exponents. Let $\alpha v$, where $\alpha=s/a$ and $v$ is the second exponent, range from $(W-\beta_j)_+$ to $(W-\beta_j)_++1$. There are order $X$ terms with occupation at least a constant times $s_j^*$. For each toggled bit use no later exponents and $0\le\alpha v\le1$. These too have occupation at least a constant times $s_j^*$. The terms fit because $(1+W)X=o(a)$. They are disjoint, so summing and using $a/X\le\mathfrak p$ proves the claim.

For $W=0$, unmarked occupations are at least half the first weight, and marked terms use first weights. The unrestricted first weights have mass
$$
    L_\infty=\left(\sum_I z_I\right)(1-x)^{-1}
             \prod_{j=3}^t(1-x_j)^{-1}\exp(p_++p_-)
                       \ \ge\ a/\mathfrak p.
$$
Mark variables on small colors are set to zero. The normalized distribution has independent geometric scalar exponents, Bernoulli bits and Poisson marks. Its total expected degree including bits is $O(X+tR^3+m+p_++p_-)=o(a)$ by the real bounds. Thus with probability $1-o(1)$ the scalar degree plus bits and marks is below $a/2$. The same holds after prescribing one bit or conditioning on a positive later exponent, by independence and the memoryless geometric law. This ensures the cap. It follows that $M'_j=\lambda_j-c+t-j\gtrsim L_\infty x_j$ for later rows and $\min(h_j,n-h_j)\gtrsim L_\infty e^{-|v_j|}$ for bits. On the other hand (2) gives
$$
               \sum_{j=3}^t M'_j+\sum_{j=1}^m\min(h_j,n-h_j)
                    \lesssim aR^3+tr_*+t^2+m(t+2).
$$
For a column through $r_*$ use the missing boxes plus $t$, and for a later one use its excess plus two. This proves (4).

### 3.1. Perturbations

In these coordinates a hit means a positive exponent on a later scalar or a bit opposite its preferred choice in $I_0$. Let $J$ count all later units with multiplicity, all bit hits and the marks, excluding the second exponent. The probability law above satisfies
$$
           \mathbb E \exp(J/\mathfrak p)\le 2                                 \tag{5}
$$
for a sufficiently large fixed log power. Indeed the mean of a later exponent is at most $\mathfrak p x_j$ by $\beta_3\gtrsim R^{-3}$, and the hit probability of a bit is at most $e^{-|v_j|}$. Use (4) and $p_++p_-\le\mathfrak p$. The same mean bounds hold throughout a tilt by a sufficiently small inverse log power since the least price is bounded below by an inverse log power. Integrating the tilted mean proves (5).

Under any coordinate changes of modulus at most $20a^{-d}$, the unrestricted absolute first weights have total $(1+O(a^{-d}\mathfrak p))L_\infty$. The change of each monomial log is at most $20a^{-d}(1+J+v/a)$, using $w_0$ for the count. The geometric mean of $v$ is $O(X)$ and $s\to\infty$. Use (5) and the independent second exponent. The same proof gives an absolute difference bound $O(a^{-d}\mathfrak p)L_\infty$ on any partial first sum. The shifted finite sums $L_{\pm,F}$ and the ones at the older cap are asymptotic to $L_\infty$ at $P_0$, so the displacement errors are relative there.

This recovers [the diagonal and cap estimates (10)](../cycle-roots/Proof.md#4-the-real-minimum) on these boxes and at arbitrary phases with these real changes. Indeed, on removing axis two the absolute sum is bounded by a constant times $(1+W)R e^W$ by $L_\infty\lesssim a e^W$ and $a/X\lesssim(1+W)R$. Shifting the later and mark variables by $\alpha'=\Re(s)/a$ costs $1+o(1)$ by (5). Prescribing the removed exponent on each added diagonal gives precisely the factor $\exp(-\alpha'(F-m))$ in (10). Also $\alpha' m=o(1)$, and the lower bound on $\alpha N_T$ there is unchanged. In these statements $F=f-c$.

## 4. Conclusion

[The coefficient proof](Coefficients.md) uses (4)–(5) to control the effect of many small coordinates. [The angular proof](Angles.md) gives a weighted lower bound on curvature and controls the change of the real minimum. [The integral argument](Sign.md) then shows that the step in Section 2 must increase the multiplicity strictly. This contradiction proves Theorem 2. $\square$

## 5. An example with repeated lengths

Take $b=a+\lfloor\sqrt a\rfloor$. Below row two start with a square of side $s=\lceil\sqrt{2a}\rceil$. In decreasing order of length extend its first rows to the following lengths with the indicated multiplicities, and extend its first columns by the same rule.
$$
       v_j=\lfloor a/2^{j+1}\rfloor,\qquad
       m_j=\lceil 2^j/(j+1)^2\rceil,\qquad
               0\le j\le\lceil .06\log_2 a\rceil .
$$
All these lengths exceed $s$ eventually and $\sum m_j=O(a^{.06})=o(s)$. This gives a self-conjugate lower diagram of area $O(a)$ since $\sum m_j v_j=O(a)$. Use $\lambda_2=\lfloor a^2/\log a\rfloor$ and fill the first row for the total. There are $O(\log a)$ distinct positive parts, because beyond the square the lengths are cumulative counts of the columns extending that far. Thus Theorem 1 applies.

This family separates the hypotheses from the [previous bound on the number of long rows and columns](../cycle-roots/Proof.md#1-statement). For every fixed $0<\epsilon<1$ choose $\epsilon/10^{31}<u<\min(\epsilon,.06)$. At $j=\lfloor u\log_2 a\rfloor$ the multiplicity is $\gtrsim a^u/(\log a)^2$, exceeding the previous $k$ eventually, while $v_j\gtrsim a^{1-u}\gg a^{1-\epsilon}$. Also the first column has height $\lfloor a/2\rfloor+2$, excluding an initial nearly full rectangle of positive width. The square exceeds the [earlier small-square bound](../unrestricted-interval/Proof.md#1-statement), and the dyadic lengths meet every [earlier allowed gap interval](../middle-columns/Proof.md#11-a-criterion-using-only-the-sizes-present) eventually. Indeed the top length exceeds each upper endpoint, the smallest length is below each lower endpoint, and successive lengths have ratio at most three while the endpoint ratios diverge uniformly. This compares the specific sufficient conditions indicated.
