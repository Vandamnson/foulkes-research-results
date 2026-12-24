# Long rows and columns in the ordinary Foulkes comparison

Research draft of 24 December 2026. We work over the complex numbers. This is a proposed proof. Independent review and formal verification of the arguments and their earlier project inputs are pending.

## 1. The assertion

For a partition $\lambda$ of $ab$ pad the rows and columns with zeros, denote the transpose by $\lambda'$, and put
$$
      S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
                 \Lambda=\log a,\qquad k=\lfloor(\log\log a)/240\rfloor .
$$

**Theorem 1.** For each fixed $\epsilon>0$, for all sufficiently large $a$ and all $b\ge a$,
$$
         \boxed{\qquad \lambda_{k+1},\ \lambda'_{k+1}\le a^{1-\epsilon}
                                      \quad\Longrightarrow\quad S\le T .\qquad}       \tag{1}
$$
Both the first $k$ rows and the first $k$ columns are unrestricted. In particular one can have height $a$ together with a square of side $\lfloor\sqrt a\rfloor$ below the leading rows and to the right of the leading columns.

**Theorem 2.** More generally fix $0<\epsilon<1$. Suppose a nonnegative integer $r\le(1-\epsilon)a$ satisfies
$$
 \boxed{\quad
    \lambda_{k+1}\le r+a^{1-\epsilon},\qquad
    \lambda'_{r+k+1}\le a^{1-\epsilon},\qquad
    a-\lambda'_r\le a^{1-\epsilon}\quad (r>0).
 \quad}                                                                        \tag{2}
$$
The first two conditions apply also at $r=0$. Then $S\le T$ for all sufficiently large $a$ uniformly in $b\ge a$ and $r$. This implies (1) by taking $r=0$ and decreasing $\epsilon$ if necessary.

Thus there may also be an initial rectangle of arbitrary width up to $(1-\epsilon)a$, with at most $a^{1-\epsilon}$ bottom rows having deficits from that width. The $k$ columns immediately to its right have no length restrictions. Neither statement gives a numerical onset. The unrestricted conjecture is open in this investigation.

### 1.1. A criterion using only the sizes present

For $\ell(\lambda)\le a$ let
$$
   \mathcal D_a(\lambda)=
       \{\lambda_i:3\le i\le a\}\ \cup\
       \{\min(\lambda'_u,a-\lambda'_u):u\ge1\}.
$$
The second set records the smaller of the column height and the number of rows missing from that column. Repetitions do not matter. Allow intervals of the form
$$
    I(\sigma)=\big(a^{1-2\sigma},a^{1-2\sigma/10^{48}}\big],\qquad
             0<\sigma\le1/40,\quad a^\sigma\ge\Lambda^{10^{60}} .
$$

**Theorem 3.** Fix $\delta>0$. For all sufficiently large $a$, uniformly in $b\ge a$, if $\ell(\lambda)\le a$, $\lambda_1\ge\delta a^2$ and **two disjoint** allowed intervals miss $\mathcal D_a(\lambda)$, then $S\le T$.

In particular a failure with a first row of positive area share would need sizes in all but at most one of any disjoint collection of such intervals. This allows either the row sizes or the column data to supply the intervening scales. For example, with $\sigma_i=10^{-2-48i}$ for $0\le i\le\lfloor(\log\log a)/120\rfloor$ these intervals are disjoint and eventually allowed since $48\log(10)/120<1$. Thus the number of distinct values needed grows even if their multiplicities are arbitrarily large. The criterion places no a priori bound on the number of leading rows or columns.

### 1.2. A consequence for the number of distinct parts

**Corollary 4.** Fix $0<\epsilon<1$. If $a$ is sufficiently large and $b\ge a$, the ordinary comparison holds whenever $\lambda$ has at most $\lfloor(\log\log a)/120\rfloor$ distinct positive parts and at least one of
$$
       b-a\ge a^\epsilon,\qquad
       \lambda_{a-\lceil a^\epsilon\rceil+1}\le (1-\epsilon)a,\qquad
       \lambda_1\ge\epsilon a^2
$$
holds. Row multiplicities are arbitrary. In particular, at any fixed bound on the number of distinct parts a sequence of failures would have to satisfy
$$
        b-a=a^{o(1)},\qquad \lambda_1=o(a^2),\qquad
     \#\{i\le a:|\lambda_i-a|\ge\delta a\}\le a^{o(1)}
                          \quad\text{for every fixed }\delta>0.
$$

**Proof using Theorem 3.** On a sequence of failures $b\sim a$ and $\lambda_2=o(a^2)$ by the first inputs of Section 2. If either of the first two conditions holds, pad through $b$. At least $a^\epsilon$ rows have length at most $(1-\epsilon)a$. Use [the absolute row bound, Corollary 2](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) at a fixed $j$ with $1/(j-1)<\epsilon$. From index $j$ through $b$ the total distance to a common integer $u$ is $O(a^{1+1/(j-1)})$. Thus $u\le (1-\epsilon)a+o(a)$, and rows two through $j-1$ have total $o(a^2)$. It follows that $\lambda_1\ge(\epsilon/2)a^2$ eventually. This also holds under the third condition.

By Section 2 under this first-row hypothesis, $\lambda_1>\lambda_2>\lambda_3$ eventually. Match each distinct positive part $v$ with its last row index $i$, the height of column $v$. This accounts for every positive column height once. The first two parts supply no row data and their heights are $1,2$. Each remaining pair contributes at most one entry in the union of the displayed intervals. In fact, if both $v$ and $\min(i,a-i)$ were at least $a^{.95}$, rows three through $i$ alone would contain at least $(a^{.95}-2)a^{.95}$ boxes. This contradicts the first-row area bound $a^{9/5}\Lambda^5$ used in Section 2. Thus at most $D-2$ intervals are occupied for $D$ distinct positive parts, leaving at least two empty. Apply Theorem 3. For the last assertion, when $\lambda_1=o(a^2)$ the same total distance estimate gives $u\sim a$. Taking $j$ arbitrarily large and fixed bounds the number of exceptional rows by every positive power of $a$. $\square$

### 1.3. How the argument is organized

1. Reduce a strict failure to a step with a small number of long rows and columns. The cutoff is chosen **at that step**, so a column nearly full at the original endpoint can become a retained column. The remaining positive and negative diagrams both have short sides, with potentially large area.
2. [The real minimum](Radii.md) includes a first power sum for each large diagram. At an exterior maximum of the site weights, the large areas contribute to the coercivity inequality. The [odd-width result](../unrestricted-interval/Proof.md#3-a-test-using-every-positive-excess) supplies the strict margin, also when the site weights are very large.
3. [The joint character estimate](Characters.md) removes the falling factorials for the two diagrams. [Its application](Marks.md) handles absent, small and large diagrams and the cap changes. The old negative diagram lacks a full row. Its normalized tableau dimensions have a direct hook bound.
4. [The integral comparison](Sign.md) retains the upper levels of each symmetric scalar line, treating the lower levels by Schur expansion. It uses the extra first power sum angles to control the error even when an entire column is restored.

## 2. Sizes and a step

Suppose we have failures $S>T$ with $a\to\infty$ under (2) or under Theorem 3. We may take $b>a$ by diagonal equality and $\ell(\lambda)\le a$ by Pieri. In (2) reduce $\epsilon$ to at most $1/10$. Write
$$
      A_1=\lambda_1,\qquad B=\lambda_2,\qquad q=\lambda_3,\qquad
               R=a^2/B,\qquad M=1+\log R,\qquad g=b-a .
$$
Use $\lesssim$ for bounds up to a fixed constant and $\gg$ when the ratio tends to infinity. We claim
$$
 \begin{gathered}
        g=o(a),\quad A_1\sim a^2,\quad R\to\infty,\quad
                R\lesssim\Lambda^2,\qquad a/M\lesssim q\lesssim aR^2,\\
        r_*\le a^{.81},\quad gr_*\lesssim a R^3,\qquad
                   \sum_{i=3}^{b}|\lambda_i-r_*|\lesssim a R^3
                          \quad\text{for a median }r_*\text{ of rows }3,\ldots,b.                \tag{3}
 \end{gathered}
$$
The [relative-gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs), [quadratic second-row](../quadratic-second/Second.md#1-result-and-outline) and [absolute row](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) estimates give $g=o(a)$, $B=o(a^2)$ and $q=O(a^{3/2})$. Under (2) the area below row two is at most $kq+a(r+a^{1-\epsilon})$, so $A_1\ge(\epsilon/2)a^2$ eventually. For the deduction of (3) under Theorem 3 only its first-row lower bound is needed. The [first-row estimate](../binary-minors/Minors.md#1-the-first-row) bounds that area by $a^{9/5}\Lambda^5$. At least $(b-2)/2$ of the padded lengths are at least the median, giving the claimed bound on $r_*$. Now $A_1\sim a^2$. Use [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) for the upper bound on $R$, and [the third-row estimate](../third-row/Third.md#1-results) for the lower bound on $q$. For [the variation theorem](../thin-classes/Thin.md#1-the-comparison) use two leading rows and $p=2/3$. Its $Z^2$ is $O(R^3)$. The linear term of the variation bounds the sum in (3), including $g$ zeros, by pairing opposite sides of the median. The quadratic term gives $q\lesssim aR^{3/2}+r_*+R^3$ using the resulting bound on the difference between mean and median.

Under (2) we have $r\le r_*\le r+k$ by the two column conditions and $g=o(a)$. Take $\sigma_i=(\epsilon/4)10^{-48i}$ for $0\le i\le 2k$. All the $I(\sigma_i)$ are allowed eventually, since the least $\sigma_i\Lambda$ is at least $(\epsilon/4)\Lambda^{1-(96/240)\log 10}$. Row $k+1$ is below every interval since $r\le a^{.81}$. All columns up to $r$ and beyond $r+k$ have their smaller counts below every interval. There are at most $(k-2)+k$ remaining entries of $\mathcal D_a$ that can meet these $2k+1$ intervals. Thus at least two intervals are empty in this case as well.

Divide $g$ into $\lceil g/R^2\rceil$ positive integers as evenly as possible. At each step increase the outer degree by one, decrease the inner degree by the specified integer and adjust only the first row for the total. All first rows stay of size $(1+o(1))a^2$. Finish by pure outer increases at inner degree $a$, weakly increasing the multiplicity by multiplication by highest vectors. A strictly decreasing step must occur with
$$
        (n-1,f+e)\to(n,f),\qquad n,f\sim a,\quad n>a,\quad
                   f\ge a,\quad n-a=o(a/R),\quad 1\le e\lesssim R^2 .           \tag{4}
$$
Only the first length changes across the step. We keep $\lambda_i$ for $i\ge2$.

## 3. Finding the separation at the new degree

There are scales
$$
 \begin{gathered}
      0<\sigma\le1/40,\qquad a^\sigma\ge\Lambda^{10^{60}},\qquad
       \eta=\sigma/10^{32},\qquad \theta=\sigma/10^{40},\qquad N=a^\theta,\\
     3\le t\le N,\quad 0\le m\le N,\quad 0\le c\le r_*,\quad
              c+m\ge r_*,\qquad \lambda_t\ge a^{1-\eta}.
 \end{gathered}                                                                \tag{5}
$$
Let $h_j=\lambda'_{c+j}-t$ for $1\le j\le m$ be the heights of the retained columns below row $t$. Below those $t$ rows use the diagrams
$$
      \gamma=\big((\lambda_i-c-m)_+\big)_{i=t+1}^n,\qquad
      \xi=\big((c-\lambda_i)_+\big)_{i=n,\ldots,t+1}
$$
in the orders indicated, dropping zeros. Write $D_+=|\gamma|,D_-=|\xi|$. The scales can be chosen so
$$
 \begin{gathered}
    \min(h_j,n-h_j)\ge a^{1-\eta},\qquad
     \max(\gamma_1,\ell(\gamma),\xi_1,\ell(\xi))\le a^{1-\sigma},\\
                 D_++D_-\lesssim aR^3 .                                       \tag{6}
 \end{gathered}
$$
An empty shape has both sides zero. At the old endpoint the same data apply, except that when $c>0$ the first row of $\xi$ of length $c$ is removed. Indeed $n>a$.

**Proof.** Of the two empty intervals choose one $I(\sigma)$ also avoiding $n-a$. Write $J=a^{1-2\sigma}$ and $K=a^{1-2\sigma/10^{48}}$. Take $t$ to be the last row of length greater than $K$. Row three exceeds $K$ by (3) and the lower bound on $a^\sigma$. Row $t+1$ has length at most $J$. Each retained row from row three costs at least $K-r_*$ in (3), so
$$
                   t\le 2+O(aR^3/K)=o(N).
$$

Absorb the initial $c$ columns with $n-\lambda'_u\le2J$ and discard the final columns with $\lambda'_u\le J$. Retain the intervening $m$ columns. Every retained column has both counts through row $n$ greater than $K$. Indeed a height above $J$ is above $K$ since either it is the smaller count through $a$ or it exceeds $a/2$. The missing count through $n$ is $(a-\lambda'_u)+(n-a)$. Each summand is at most $J$ or above $K$, so a sum above $2J$ is above $K$. This is why a second empty interval suffices even when the degree changes.

Every column through $r_*$ has height at least $(b-2)/2$, and every column beyond $r_*$ has height at most $2+(b-2)/2$. Since $b\sim a$, this gives $c\le r_*\le c+m$. A retained column at or before $r_*$ costs at least $n-\lambda'_u>K$ in missing boxes through $b$ in (3), and one after $r_*$ costs more than $K-2$ in excess boxes. Hence
$$
                   m=O(aR^3/K)=o(N).
$$
The first $t$ rows extend through $c+m$ since $K\gg a^{.81}+N$. The lower bounds on $\lambda_t,h_j,n-h_j$ follow since $K-t\gg a^{1-\eta}$. Both widths in (6) are bounded by $\max(J,r_*)$ and the heights by $2J$. The area bound is immediate from $c\le r_*\le c+m$ and (3). $\square$

### 3.1. Large and small diagrams

Choose
$$
       d\in\{\sigma/10^6,\ \sigma/10^{12},\ \sigma/10^{18}\}
$$
so each of $D_+,D_-$ satisfies one of
$$
       D_i\ge a^{1-d}\quad\text{(large)},\qquad
                D_i\le a^{1-10^5 d}\quad\text{(small)}.                      \tag{7}
$$
The three excluded open intervals are disjoint. We use the same designation at the old endpoint. A large diagram still has at least $\tfrac12 a^{1-d}$ boxes since $c\le a^{.81}+k$. Write $\mathcal B$ for the set of large signs, $\mathcal S$ for the small ones and $D_{\rm L}=\sum_{i\in\mathcal B}D_i$. We have $N\ge\Lambda^{10^{20}}$, $\eta=10^8\theta$ and $d\ge10^{14}\eta$. These margins apply also for varying $\sigma$.

## 4. The margin at every exterior choice

Put $F=f-c$, $M'_2=B-c$ and $M'_i=\lambda_i-c+t-i$ for $3\le i\le t$. For scalar exponent vectors $u=(u_2,\ldots,u_t)\in\mathbb Z_{\ge0}^{t-1}$ define
$$
 \mathcal C_t=\min_{p_i>0}\left(\sum_{i=2}^t p_i\lambda_i+
                                 \sum_u(1-p\cdot u)_+\right),\qquad
                             E_*=a\Lambda^{-60}.
$$
For $I\subseteq[m]$ let $l=|I|$, $b_j=n-h_j$ on $I$, $b_j=h_j$ off it. If $j_0=c+l$ is odd, then
$$
                    n-\sum_j b_j
                  \le\mathcal C_t+D_{\rm L}-E_* .                            \tag{8}
$$
Indeed the initial segment of length $l$ minimizes $\sum b_j$. For that segment
$$
       \sum_{i=t+1}^n|\lambda_i-j_0|
                     =D_++D_-+\sum b_j-tl.
$$
For the positive odd width $j_0$ take $C^+_{j_0},D^-_{j_0}$ of [the earlier odd-width criterion](../unrestricted-interval/Proof.md#3-a-test-using-every-positive-excess). Since $j_0=o(a)$ and the original comparison fails,
$$
       a+2E_*<C^+_{j_0}+D^-_{j_0}
                   \le\mathcal C_t+\sum_{i=t+1}^a|\lambda_i-j_0|+tj_0.
$$
For the upper bound keep the minimizing prices through $t$ and price each extra axis at one. Combining gives (8), with the additional term $-(n-a)(j_0-1)\le0$, since $tj_0+\sum_{i\in\mathcal S}D_i=o(E_*)$.

For later use the capped expression with targets $M'$ has a uniform lower bound
$$
      \sum M'_i p_i+\sum_{|u|\le F-l}(1-p\cdot u)_+
                        \ge \min(\mathcal C_t,2a)-o(E_*)                     \tag{9}
$$
for every $p_i\ge0$. At a minimizing price for $\mathcal C_t$ take supporting masses in $[0,1]$ as in [the growing-rank proof](../durfee-interval/Interval.md#3-real-radii-without-a-factor-per-leading-row). They have total mass $\mathcal C_t$, attain the prescribed budgets, and are one strictly below unit price. Every supported monomial of degree $v$ has $v$ such proper prefixes, giving $v(v-1)/2\le B+tq=o(a^2)$. They fit all the caps above. Shrink homogeneously to mass at most $2a$, then by a relative $O((c+t)a^{-1+\eta})$ to meet $M'$. This costs $o(E_*)$ by (5). Evaluating at any prices gives (9).

## 5. Conclusion

The [real calculation](Radii.md) uses (8)–(9) to obtain a stationary point and bounds on the individual coordinates. The [coefficient calculation](Marks.md) includes all auxiliary corrections, with the moment variables for large diagrams left to be integrated. The [sign calculation](Sign.md) then proves that the step (4) strictly increases the multiplicity. This contradiction proves Theorems 2 and 3, hence also Theorem 1. $\square$
