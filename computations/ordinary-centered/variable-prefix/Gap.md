# A cut by price and a bound on the second row

Companion to [the main proof](Proof.md), denoted P, and [the stability argument](Stability.md), denoted S when referring to sections. Research draft pending independent review. We use neither the estimate nor the proof in [the supplement on squares](Squares.md).

## 1. A second-row criterion

Use $\Lambda=\log a$, $B=\lambda_2$, $q=\lambda_3$ and the hypotheses (2) of P including the distance bound. Take sorted minimizing prices $p$ at rank $K$ as in P Section 2, setting any zero-budget price to one. Define
$$
           Y=1/p_2,\qquad \delta_i=1-p_i,\qquad u=\Lambda^{-.005}.
$$
For the criterion below we may assume $B>0$, since single rows give equality.

**Lemma 3.** For sufficiently large $a$, the ordinary comparison $S\le T$ holds if
$$
              Y\ge a\Lambda^{-.220},\qquad
             \#\{3\le i\le K:\delta_i\ge u\}\le \Lambda^{.125}.                \tag{1}
$$

**Corollary 4.** Under the same interval and rank hypotheses, for sufficiently large $a$ one has
$$
               \boxed{\qquad B\ge a^2/\Lambda^{.115}
                                      \quad\Longrightarrow\quad S\le T .\qquad}
$$
In particular this applies at every height when the Durfee side is at most $a^{1/(4\cdot10^{19})}$.

**Deduction.** On any sequence of failures, [Proposition 1](Margin.md#1-the-reduction) gives the bounds in P (4), in particular $\mathcal C_K\le2a$. Hence $Y\ge B/(2a)$. For each counted axis the sites with one unit there and scalar exponent strictly below $Y u$ have full mass. These disjoint lines give at most $2a/(Yu)\le4\Lambda^{.120}$ axes. This contradicts Lemma 3. For the last claim use $K=\max(3,d_\square)$ and $r=0,d=K$. $\square$

## 2. An empty interval of prices

We prove Lemma 3 on a sequence of failures. Use P (4), and take the minimizing prices in (1) with their exact optimizing occupations. The scalar axis gives $Y\lesssim\sqrt B=o(a)$, so $q/Y\to\infty$ since $q\gtrsim a/(1+\log R)$ and $R=a^2/B\to\infty$. In particular $p_3<1/2$ eventually. Indeed $p_3>1/2$ would allow at most one unit on all later axes combined, giving $q\le Y+1$. At equality, ties of price one on later pairs need separate care. There are at most $K^2=o(Y)$ such sites, so the same contradiction holds.

Choose $z\in[u,2u]$ at distance at least $g_*=\Lambda^{-.130}/8$ from every $\delta_i$ for $3\le i\le K$. For example take the midpoint of the largest subinterval cut out by the points in $[u,2u]$. Let $t$ be the last index with $\delta_t>z$, write $A=\{2,\ldots,t\}$, $D=\{t+1,\ldots,K\}$, and set $\delta=\delta_t$. Thus
$$
      3\le t\le 2+\Lambda^{.125},\qquad
              \delta\ge z+g_*,\qquad
                  \delta_l\le z-g_*\quad(l\in D).
$$
Write $N$ for the mass on the face using only $A$, and $V_A$ for the count there. Each later price satisfies $p_i\ge Y/(16\mathcal C_K)\gtrsim1/R$ by the two-axis box in P (8). All counts at ties through price two on this face are $a^{o(1)}$ by P (9), now with $t=O(\Lambda^{.125})$. Thus $Y\le N\le a+a\Lambda^{-.99}$ and $V_A(1)=N+O(a^{o(1)})$.

The point of this cut is that a site using a deleted axis can use **only one unit in all of $D$**. In particular $\lambda_l\le V_A(\delta_l)$ for every $l\in D$. With no such axes use $\lambda_{K+1}\le r+d+a^{9/10}$ instead. In all cases
$$
 \lambda_{t+1}\le V_A(z-g_*)=O(uN)=o(a),\qquad
 \lambda_t\ge Yu,\qquad N/Y\longrightarrow\infty .                            \tag{2}
$$
The upper estimate uses P (9)–(10). For the last limit, suppose $N/Y$ stays bounded along a subsequence. The two-axis box on $A$ gives $p_3\gtrsim Y/N$, so axis three cannot coexist with a deleted axis since $z\to0$. Then $q\le N/p_3=O(Y)$, a contradiction.

Take
$$
           e_0=\Lambda^{-.140},\qquad \eta=\Lambda^{-.275},\qquad
             E_*=a\Lambda^{-.990},\qquad Z_*=E_*/e_0=a\Lambda^{-.850}.
$$
Use the same groups and box $\mathcal B$ as S with this $\eta$ and take $U_+,U_-$ as in P (15). Rounding prices costs a relative $O(t\eta)=o(e_0)$. In P (16) the scalar line alone now gives
$$
   \dim U_+-\lambda_{t+1}\ \ge\
       V_A(\delta-11e_0)-V_A(z-g_*)\ \ge\ Yg_*/2 .                            \tag{3}
$$
This does not require estimating the relative change of the whole count on a short interval. In particular $U_+$ works for the actual next row, and both spaces have degrees $o(a)$ and the cost bounds of P Section 4.

## 3. The estimates on the retained face

Use $\bar L_i=\sum_{v\ {\rm on\ the\ face},\ p\cdot v<1}v_i$ as in S. The second moment $\bar L_2$ means the sum of the exponents on axis two. We will use
$$
      p_i\bar L_i\gtrsim Yu,\qquad
      p_2\bar L_2\gtrsim Y,\qquad
      \bar L_2\gg q,\qquad \bar L_2=o(aN).
                                                                                \tag{4}
$$
For $i\ge3$ use the line at the later tuple $l_i e_i$ with $l_i=\max(1,\lfloor1/(2p_i)\rfloor)$. Then $1/4\le l_i p_i\le1-u$. For axis two just use the scalar line. Finally $\bar L_2\gtrsim Y^2\gg aR^2$ by (1), while $\bar L_2\le YN=o(aN)$.

With loss $\mathcal E_p$ as in S (2), any occupations of mass $h$, totals $P$ and loss $O(Z_*)$ satisfy
$$
          |h-N|+\max_i p_i |P_i-\bar L_i|
             \lesssim t\sqrt{Z_* N}+a^{o(1)}=o(Yu).
                                                                                \tag{5}
$$
Indeed use the band of relative width $\sqrt{Z_*/N}$ and P (9)–(10) on the face exactly as in S Section 1. Here $t\sqrt{Z_* N}=O(a\Lambda^{-.300})$. In particular $h\sim N$ and $P_i\sim\bar L_i$ uniformly.

If these occupations also satisfy the half-occupancy conditions of S Lemma 1 at $s$, then
$$
                 \max_{i\in A}|s_i/p_i-1|
                        \lesssim\sqrt{Z_*/Y}=o(\eta).                         \tag{6}
$$
Indeed just use the lines at zero and $l_i e_i$ above. On each one S (5) gives $|c-b|\lesssim\sqrt{Z_*/Y}+O(1/Y)=O(\Lambda^{-.315})=o(u)$, and $b\ge u$. Thus $c$ is positive. The zero line recovers $p_2/s_2$ and subtraction on the other line recovers $l_i(p_2s_i/s_2-p_i)$. Use $l_i p_i\ge1/4$. The proof applies unchanged after permuting the later prices and permuting the reference moments.

### 3.1. Signed coefficients and the local estimate

In S Sections 2.1–3 replace the bound $O(\zeta N)$ by $O(Z_*)$, reference moments by $\bar L_i$, and the power $.110$ in S (10) by $.295$. We verify the needed changes.

* Ordering uses (5)–(6) and $a^{.9}+O(t^2)=o(Z_*)$ in the transposition argument. Equations (4)–(5) imply that axis two is dominant among the retained axes, and $tq=o(aN)$ gives the implicit first entry. The segment argument for moving the discrete optimizer uses exactly (6) and the weighted difference bound $O(Z_*)$. The discrete margin in S (11) lies between $cD_0$ and $O(Z_*)$.
* The supporting sites fit since $Y=o(a)$. The coercivity and interior arguments in S Section 3.2 use (4) in place of the bounds on $B$. On the retained scalar lines the sum of squared lengths is $\asymp\bar L_2$, since the total rounding error is $O(N+a^{o(1)})=o(\bar L_2)$. The two-interval argument gives $w\gtrsim\sqrt{p_2\bar L_2/Z_*}\gtrsim\Lambda^{.315}$ when $w\le\Lambda$. If $w>\Lambda$ this lower bound in powers of $\Lambda$ is immediate. The logistic occupations obey (6), since the scalar axis first gives $1/\pi_2=O(\sqrt{\bar L_2})=o(a)$ and the real prices are ordered.
* The strip estimate and upper bound in S Section 3.2 use $1/\pi_2\asymp Y$, $w u\to\infty$, and $\pi_i\gtrsim1/R$ on later axes. Now $U=\exp(t\log\Lambda)$ still satisfies $U^{O(t^2)}=a^{o(1)}$. The gaps between groups are $\gtrsim\eta w/R\gg\Lambda^{-5}$ in the log prices. The Hessian, local integral, dimension division and ratio argument there therefore still apply, using $a\beta_2=O(w\Lambda^{.220})$. In particular $wD_0\gtrsim\Lambda^{.315}e_0\to\infty$ for an error. This gives the claimed coefficient comparison with exponent $.295$.

## 4. Applying the comparison

Use P Section 4.1 with the present $N$ and $t$. The step count gives $(n-a)(j+1)=O(E_*)$, since $j=O(a^{.81})$, $g=b-a=o(a)$ and $N=O(a)$. The step size satisfies $e=O((j+1)\Lambda^2)$ by (1). In (18) of P use the exact equality for $h_0$, without assuming it is positive. In fact, for $j=1$,
$$
           H+K\ge R_{1,K}\ge\mathcal C_K-E_*\ge N-o(N),
$$
so $f-k_0\ge N/2$. For the sizes of the auxiliary shapes the deviations beyond $K$ through row $a$ cost less than $a$ since $R_{j,K}>0$. Beyond $t$ through $K$ there are only lengths below $a$ by (2). Their sum is $O(a\log(2R))$ by [the geometric product estimate](../durfee-interval/Interval.md#13-deducing-the-height-bounds) at $3a$, since $\mathcal C_K<3a$ implies $\prod_{i=3}^K(1+2\lambda_i/(3a))<9R/2$. Thus the total auxiliary size is $O(a\Lambda)$, including $Kj$ and the extra rows at the step, and $\lambda_t\ge Yu>j$ makes the ranks legal.

In P (22) start directly with $\mathcal C_K-R_{j,K}\le E_*$, retain all discarded axes in $C_D$ and use $\mathcal L_K(p)-\mathcal L_t(p)$ as extra slack. The rounding cost $O(Kj)$ is $o(E_*)$. Thus P (22) holds with error $O(E_*)$, and the distinct exterior letter bound P (23) is unchanged. Take $W=N/Y\to\infty$ in P (24). Indeed $s_2\asymp1/Y$ on $\mathcal B$, and $s_i-s_2\gtrsim 1/R$ on later axes. Every discarded charge is $\le\delta-2g_*<\delta-4e_0$. Thus P (24)–(26) hold, with $O(E_*)$ in (25) and $O(Z_*)$ for the weighted differences since $E_*/e_0=Z_*$. Nonzero residuals have $h'\sim N$ by (5), and $h\sim N$ follows from the weighted differences. Nonzero principal coefficients obey the same estimate. If either expansion requests a negative count it contributes zero, and (25)–(26) show that every contributing error has a legal principal replacement.

Finally apply Section 3.1 here in P (27)–(28). The positive dimension gap is at least $Yg_*/2$ by (3), and the negative one is $\gtrsim a/\Lambda^4$ as before. The branching loss is at most $\Lambda^6$ per insertion even with $O(a\Lambda)$ boxes. Use $\Lambda^{.295}e_0=\Lambda^{.155}$ in the sums. The one-site exponent $O(t\log\Lambda)-c\Lambda^{.295}W$ absorbs the later dimensions and the powers of $\Lambda$ from the number of levels. Hence P Section 6 excludes the decreasing step. This proves Lemma 3. $\square$
