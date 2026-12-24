# Retaining a fixed share of the second row

This supplement to [the comparison](Proof.md) keeps all prices until the marked-site estimate. It gives a larger sum of squares than in its first reduction. It has the same status as that draft, pending independent review.

## 1. Statement

Use (2) of [Theorem 1](Proof.md#1-the-comparison), with $m=\min(K,\lfloor(\log a)^{1/100}\rfloor)$, $\Lambda=\log a$.

**Theorem 2.** Fix $0<\varepsilon<2$. For sufficiently large $a$ depending only on $\varepsilon$, one has $S\le T$ if
$$
 \boxed{\quad
       \sum_{i=m+1}^K\lambda_i^2\le(2-\varepsilon) B.
       \quad}                                                                \tag{1}
$$
Here $B=\lambda_2$. This result permits a fixed positive fraction of $B$ in the sum of squares. The coefficient 2 comes from a one-dimensional count. No claim of optimality is intended.

Use P for [the proof of Theorem 1](Proof.md) and S for [its price stability argument](Stability.md) when referencing sections. The multiplicity $S$ retains its usual meaning in the comparison. Work on a sequence of failures and take the odd $j$ of P (4) by the same absolute margin estimate. We can assume $K>m$ by Theorem 1. All estimates are uniform for fixed $\varepsilon$.

## 2. A bound for the removed moments

Take sorted minimizing prices $p$ and optimizing fractional occupations $b_v$ at rank **$K$**, with zero-budget prices set to one. Keep the same $p$ when restricting to the first $m$ rows. Denote by $N$ the mass on the face where all coordinates after $m$ are zero. Write $L_i$ for that face's moments, $2\le i\le m$, and $B_0=L_2$. These face occupations maximize the mass for their moments, by equality in the price inequality.

For each $i>m$ take the sites with $v_i\ge1$. On a line parallel to axis two these masses fill an initial interval with at most one final fractional weight. If their mass on this line is $l+u$ with $l$ integral and $0\le u<1$, their total second exponent is
$$
                   \binom l2+lu\le (l+u)^2/2 .
$$
The sum of the line masses is at most $\lambda_i$. Sum the squares first on this slice, then over $i>m$, allowing multiple counting. This yields
$$
                    B_0\ge B-\tfrac12\sum_{i=m+1}^K\lambda_i^2
                                  \ge \varepsilon B/2 .                       \tag{2}
$$

Let $\mathcal L_{\rm out}$ be the sum of positive slacks off that face. Telescoping on coordinates two and three, which stay on the same side of the face, gives
$$
  p_3(q-L_3)\le\mathcal L_{\rm out}
       \le p_2(B-B_0+\mathcal C_K-N)\lesssim p_2 B_0
       \le\mathcal L_m(p)\le p_3(L_3+N).
$$
We used [the two inequalities for a price](../long-prefix/Saddle.md#21-the-discrete-minimum), which apply line by line, together with $\mathcal C_K\le2a=o(B)$. Thus $q\lesssim L_3+N$. On the face we have $N\gtrsim\sqrt B$ and $N^3\gtrsim B L_3$ by the integral bounds of P. Hence
$$
           N^3\gtrsim Bq,\qquad N\gtrsim a\Lambda^{-.670},\qquad
           W=N/\sqrt B\to\infty,\qquad N\le(1+o(1))a .                       \tag{3}
$$
The second bound uses $R=a^2/B\lesssim\Lambda^2$ and $q\gtrsim a/(1+\log R)$, and the last uses $\mathcal C_K\le a+a\Lambda^{-.99}$. To use the cut of P we want $\lambda_{m+1}$ small compared with $N$. If $W\le\Lambda^{.052}$, we can already exclude the failure by [the price gap lemma](Gap.md#1-a-second-row-criterion). Here are the details. From $W\gtrsim R^{1/6}/(1+\log R)^{1/3}$ we have $R\le\Lambda^{.32}$ eventually. Then $Y=1/p_2\ge B_0/N\gtrsim\sqrt B/W\ge a\Lambda^{-.212}$. Each axis $i>m$ with $1-p_i\ge\Lambda^{-.005}$ satisfies $\lambda_i\ge Y\Lambda^{-.005}$ by the scalar line with one such unit. By (1) there are at most
$$
               2B\Lambda^{.010}/Y^2\lesssim W^2\Lambda^{.010}\le\Lambda^{.114}
$$
of them. Including the first $m$ indices, we have both bounds in the price gap lemma. That argument uses only P, its stability argument and the absolute margin estimate, with no reliance on the present theorem.

Thus take $W>\Lambda^{.052}$. By (1),
$$
             \lambda_{m+1}\le\sqrt{2B}=o(\theta N),\qquad
                         \theta=\Lambda^{-.051}.                             \tag{4}
$$

## 3. Relating the actual row lengths to the face counts

Write $V(x)$ for the number of monomials of price at most $x$ on the first $m$ rows, omitting row one as usual. Apply P (8)–(11) on this face, with $B_0$ replacing $B$ in the scalar price bound, so $B_0/N\le Y=1/p_2\lesssim\sqrt B$ and the later prices are $\gtrsim_\varepsilon 1/R$. Ties at any cost through two have size $a^{o(1)}$ **on this face**.

For $3\le i\le m$ write $\delta_i=1-p_i$ and $\alpha=V(\delta_i)/N$. If $\alpha\le4\theta$, we claim
$$
         V(\delta_i)-a^{o(1)}\le L_i\le\lambda_i
                   \le (1+O(m^4\theta))V(\delta_i).                           \tag{5}
$$
The lower bound uses the shift by one unit on the face, and $L_i\le(1+O(m^2\theta))V(\delta_i)$ is P (12) for the face moments. In particular $p_i\ge1/(3m)$ by P (10). The extra upper bound in (5) requires controlling sites off the face. The number of axes there may be much larger than $m$.

### 3.1. Why an interacting axis has a large moment

If $p_i>1/2$, no site using both axis $i$ and an axis beyond $m$ can be occupied. Otherwise let $J$ count the tuples on axes $3,\ldots,m$ of cost at most $p_i$. We have
$$
              N\le V(1)\lesssim m J V(1-p_i),\qquad
                           J\gtrsim 1/(m\alpha).                              \tag{6}
$$
To see this, for later cost at most $p_i$ use at most $1+Y$ choices on axis two, which is $O(V(1-p_i))$. For larger later cost, put the later units in index order and take the first partial cost exceeding $p_i$. Record the preceding tuple of cost at most $p_i$ and the crossing index. The rest including the scalar exponent has cost at most $1-p_i$. The record and rest recover the point.

Let $l>m$ with $\delta_l=1-p_l\ge p_i$. The sites on the face shifted by a single unit on axis $l$ show that
$$
        \lambda_l\ge V(\delta_l)-a^{o(1)}
                     \gtrsim Y\delta_l J/m
                     \gtrsim Y/(m^3\alpha).                                   \tag{7}
$$
For the middle inequality use $F(\delta_l)$ in P (9). The estimate $m F(x)\ge x\#\{u:p_{\ge3}\cdot u\le x\}$ holds also at ties by the right derivative in P (10), on face tuples. Thus $F(\delta_l)\ge\delta_l J/m$. The scalar rounding error is negligible by $Y\gtrsim a/\Lambda^2$ and $p_i\ge1/(3m)$. Summing (7) using the square bound gives
$$
       \sum_{\substack{l>m\\ \delta_l\ge p_i}}\lambda_l
                       \lesssim m^3\alpha B/Y \lesssim m^3\alpha N .           \tag{8}
$$

### 3.2. Counting repeated units on each slice

Fix a nonzero tuple beyond $m$ with remaining cost $x=1-p_{>m}\cdot v_{>m}\ge p_i$. On this slice of the orthant the contribution to the $i$-th moment is at most
$$
          \sum_{h\ge1}V(x-hp_i)\le 2m\alpha V(x).                             \tag{9}
$$
Indeed for $p_i\le y\le1$ the balancing inequality P (7) gives
$$
        V(y-p_i)V(1)\le m V(y)V(1-p_i).
$$
Iterate with $m\alpha=o(1)$. Each slice in (9) has actual mass at least $V(x)-a^{o(1)}\ge V(x)/2$ eventually because $x\ge1/(3m)$ and the scalar line alone suffices to absorb the rounding error. Each such slice uses an axis $l>m$ with $\delta_l\ge p_i$, so the sum of their masses is bounded by (8). Combining (8) and (9) bounds the extra moment by $O(m^4\alpha^2 N)$, proving (5). This avoids summing an absolute rounding error over the potentially large number of slices.

## 4. Completing the comparison

We give the parameter and bookkeeping changes to P and [the stability argument](Stability.md) explicitly. Use
$$
       m\le\Lambda^{.010},\quad \rho=\Lambda^{-.318},\quad
       \theta=\Lambda^{-.051},\quad e_0=\Lambda^{-.072},\quad
       \eta=\Lambda^{-.084},\quad \zeta=\rho/e_0=\Lambda^{-.246}.
$$

**Choice of the cut.** Choose $z,t$ as in P Section 3.3 using the actual $\lambda_i/N$ through $m$. We still have $q/N\gtrsim1/(1+\log R)$. Use (5) instead of P (12). The relative loss $O(m^4\theta)$ is $o(1/m)$ since $m^5\theta=o(1)$. Removing axes $t+1,\ldots,m$ from the face has the same $O(m^2\theta)$ relative cost in P (13) by P (11). For $i>m$, $V(1-p_i)\le\lambda_i+a^{o(1)}$ by shifting the **face** sites, so (4) gives the same gap in P (13) for every $t<i\le K$. In particular (14) of P holds. The ratios $m^2e_0/\theta$ and $m\eta/e_0$ tend to zero, as needed for (15)–(16) of P. The space $U_+$ has enough room for the actual next row.

**Stability.** On the face use the reference moments $L_i$ in place of $\lambda_i$ in Sections 1–2 of the stability argument. For $i\le t$ these satisfy $L_i\gtrsim\theta N$ by the lower bound from shifting on the face and P (13). For $t<i\le m$ we have $L_i\le\lambda_i\le 2\theta N$. Thus (1) of that argument holds with these reference moments. The same proof of (3)–(4) works, since
$$
  m^2\sqrt\zeta=o(\theta),\quad
       m\sqrt{\zeta/\theta}\le\Lambda^{-.0875}=o(\eta),\quad
       \sqrt{\zeta/\theta}=o(\theta/m).
$$
The square sum of line lengths is still $\asymp B$ by (2) and the retained second moment estimate. All later reference moments are at most $q$, so the full-label dominance test is unchanged. The scalar bound uses $B_0\asymp B$. The lower bound on log fugacity is now $\gtrsim(m\zeta)^{-1/2}\gtrsim\Lambda^{.118}$, more than needed for (10) in the stability argument. In particular the same coefficient comparison holds at these new scales.

**Bookkeeping.** The auxiliary labels to charge now include **all** $D=\{t+1,\ldots,K\}$. Use (17)–(21) in P, retaining the identity in (18) for $h_0$ but dropping the conclusion $h_0\sim N$. We give the needed substitutes.

* The auxiliary diagrams fit the outer ranks since $\lambda_t\ge\theta N>j$. Their total size is $O(a\Lambda)$, sufficient for P Section 6. Indeed the area of deviations beyond $K$ from $j$ through row $a$ is less than $a$ by (4) of P. Extra rows at the step cost $O(\rho N)$ by (17). Also $\sum_{3\le i\le K,\ \lambda_i\le a}\lambda_i=O(a\log(2R))$, by [the geometric product test](../durfee-interval/Interval.md#13-deducing-the-height-bounds) at mass $3a$ since $\mathcal C_K<3a$. More precisely $\prod_{i=3}^K(1+2\lambda_i/(3a))<9R/2$, which bounds that partial sum by taking logarithms. Every row beyond $t$ has length less than $a$ by P (14). The subtractions of $j$ cost at most $Kj=o(a)$. The dimension gaps in P (19) hold unchanged.
* In the multiset case $j=1$, $H+K\ge R_{1,K}\ge\mathcal C_K-a\Lambda^{-.99}\ge N-o(N)$, so $f-k_0\ge N/2$. The lower bound on $h,h'$ at a nonzero contribution comes from (3) of the stability argument after P (25). No lower bound on $h_0$ is required. A negative requested count gives zero.
* In P (22) use $C_D=\sum_{i=t+1}^K(1-p_i)(\lambda_i-j)_+$, and $\mathcal L_{\rm extra}=\mathcal L_K(p)-\mathcal L_t(p)$. Start with $\mathcal C_K-R_{j,K}\le a\Lambda^{-.99}=O(\rho N)$ by (3) above. The $Kj$ rounding allowance is $o(\rho N)$. This proves exactly the same inequality by subtraction. All prices in the extra coordinates have the gap of P (13). The proof of P (23) therefore charges the full collection of deleted labels. It uses their weighted sum, with no factor for the number of discarded axes. Only the common exterior letters must be distinct.

Consequently P (24)–(28) follow at the new scales. In the path sum $O(a\Lambda)$ endpoint boxes still permit the bound $\Lambda^{6b_i}$ by P (19). For the final sums replace $.042$ by $.038$ since $\Lambda^{.110}e_0=\Lambda^{.038}$. The penalty for high sites still dominates $m\log\Lambda$. This excludes a decreasing step and proves Theorem 2. $\square$

## 5. A height test and a sharper sum

Let $H=\ell(\lambda)$, and for each integer $L\ge0$ read the rows $m+1,\ldots,K$ from top to bottom, counting only their first $L$ boxes in total, or all their boxes if there are fewer. For each counted box add the full length of its row. Denote this sum by $Q(L)$, so that $Q(L)\le\sum_{i=m+1}^K\lambda_i^2$ and $Q(L)\le L\lambda_{m+1}$.

**Corollary 5.** With the interval and rank hypotheses of P (2), fix $0<\varepsilon<2$. For all sufficiently large $a$, each condition below gives $S\le T$.
$$
  \begin{aligned}
             H\lambda_{m+1}&\le(2-\varepsilon)B,\\
                       Q(H)&\le(2-\varepsilon)B,\\
             Q(\max(0,R_K^*))&\le(2-\varepsilon)B,\qquad
                  R_K^*=\max_{j\ge1\ {\rm odd}} R_{j,K}.
  \end{aligned}                                                               \tag{10}
$$
In particular the first two tests require no choice of an odd width.

**Proof.** On a sequence of failures P (4) gives
$$
         (Bq)^{1/3}\lesssim\mathcal C_K\le R_K^*+a\Lambda^{-.99},
                    \qquad R_K^*\le\max(K,H).
$$
Use the two-coordinate integral in P for the first bound, and count the zero rows after $K$ for the last. Thus $R_K^*\gtrsim a\Lambda^{-.68}\gg K$ and $\mathcal C_K\le(1+o(1))R_K^*$. It suffices by monotonicity to treat the last condition in (10).

Write $L=R_K^*$, $Q=\sum_{i=m+1}^K\lambda_i^2$. Let $h$ be the length of the row containing the $L$-th counted box, taking $h=0$ if there are fewer than $L$ boxes. Then
$$
                 Q(L)=hL+\sum_{i=m+1}^K\lambda_i(\lambda_i-h)_+ .
$$
Use a minimizing price at rank $K$. By telescoping, $\mathcal L_K(p)\ge p_2 B$, so $2p_2 B\le\mathcal C_K$. Also $1-p_i\le p_2\lambda_i$ by P Section 2. In particular
$$
       \sum_{i=m+1}^K\lambda_i
              \le\mathcal C_K-2p_2B+p_2 Q .
$$
Subtract $h$ times this upper bound from $Q$, using $\lambda_i-h\le(\lambda_i-h)_+$. We get
$$
       (1-hp_2)(2B-Q)\ \ge\
               2B-Q(L)-h(\mathcal C_K-L)\ \ge\ (\varepsilon-o(1))B.
$$
Here $hL\le Q(L)\le(2-\varepsilon)B$, so $hp_2\le1-\varepsilon/2+o(1)$. The factor on the left is positive and at most one. Thus $Q\le(2-\varepsilon/2)B$ eventually. Apply Theorem 2 with $\varepsilon/2$ to contradict the failure. $\square$
