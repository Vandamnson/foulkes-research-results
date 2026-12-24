# A growing number of unrestricted leading rows in ordinary Foulkes multiplicities

Research draft, 24 December 2026. The arguments and earlier project results used below await independent review. We work over the complex numbers.

## 1. The comparison

Put $\Lambda=\log a$, $C=10^{13}$ and $\lambda\vdash ab$ with zeros appended, $b\ge a$. Let
$$
   S=[s_\lambda] h_a[h_b],\qquad T=[s_\lambda] h_b[h_a],\qquad
   B=\lambda_2,\quad q=\lambda_3,\quad
   m_0=\lfloor\Lambda^{1/100}\rfloor .
$$

**Theorem 1.** For all sufficiently large $a$, the ordinary inequality $S\le T$ holds if
$$
                  \boxed{\quad \lambda_{m_0+1}\le a^{1/(10^{14})} .\quad}     \tag{1}
$$
In particular this includes every partition whose Durfee square has side at most $m_0$, at every height. The first $m_0$ lengths are unrestricted.

More generally use $K,r,d$ satisfying
$$
   D_K(r,d):=\sum_{i=K+1}^a((r-\lambda_i)_++(\lambda_i-r-d)_+)\le a^{9/10}
$$
with nonnegative integers $r,d$, under either set of conditions
$$
 \begin{array}{ll}
      3\le K\le a^{1/(4\cdot10^{19})},& r=0,\quad d\le a^{1/(10 C)},\\
      3\le K\le a^{1/(10^{34})},& d\le a^{1/(30 C^2)} .
 \end{array}                                                                  \tag{2}
$$
Put $m=\min(K,m_0)$. Each of the following suffices for $S\le T$.
$$
          \boxed{\qquad \sum_{i=m+1}^K\lambda_i^2\le B\Lambda^{-3/10}
                    \qquad\text{or}\qquad
                          \lambda_{m+1}\le a/\Lambda^{23/10} .\qquad}         \tag{3}
$$

The empty sum in (3) proves the deduction of (1) by taking $K=m_0$, $r=0$, $d=\lfloor a^{1/(10 C)}\rfloor$. If $d_\square\le a^{1/(4\cdot10^{19})}$ with $d_\square=\max\{i:\lambda_i\ge i\}$, take $K=\max(3,d_\square)$ and $d=K$. Thus in this larger range of squares a failure needs $\lambda_{m_0+1}>a/\Lambda^{23/10}$ and a lower bound on the sum of squares. The onset is unevaluated and the exponents are small. In particular $m_0$ does not even reach three until $\log a\ge3^{100}$. This is a partial result on the unrestricted conjecture.

The [supplement on squares](Squares.md#1-statement) improves the first condition in (3) to $\sum_{i=m+1}^K\lambda_i^2\le(2-\varepsilon)B$ for any fixed $0<\varepsilon<2$. In particular [Corollary 5](Squares.md#5-a-height-test-and-a-sharper-sum) allows $\ell(\lambda)\lambda_{m+1}\le(2-\varepsilon)B$ under (2). A [separate cut in the price list](Gap.md#1-a-second-row-criterion) gives another sufficient condition $B\ge a^2/\Lambda^{.115}$ under (2), irrespective of the sum of squares.

The [previous long-prefix comparison](../long-prefix/Proof.md#1-the-result), denoted L, allowed a growing list with a **lower** bound on each of the long rows. To handle unrestricted lengths we choose a cut by the amounts assigned to the coordinates at minimum cost. A counting argument ensures that the space of cheaper monomials is large enough for the shorter rows. Controlling the cost of all choices at once requires keeping the prices of the shorter rows in the error estimate, even after those rows have been transferred into an auxiliary Schur function.

## 2. Removing a tail of small squares

Assume failures for $a\to\infty$. We take $b>a$ and $\ell(\lambda)\le a$ by Pieri and diagonal equality. Use the odd $j$ of [the absolute margin estimate](Margin.md#1-the-reduction), together with its notation $R_{j,l},\mathcal C_l$ at any rank $l$, and $R=a^2/B$. In particular
$$
 \begin{gathered}
  R\to\infty,\quad R\lesssim\Lambda^2,\quad
  a/(1+\log R)\lesssim q\lesssim a R^2,\quad b\sim a,\quad \lambda_1\sim a^2,\\
  j=O(a^{81/100}),\quad
           \mathcal C_K-R_{j,K}\le a\Lambda^{-99/100},\qquad \mathcal C_K\le2a .
 \end{gathered}                                                               \tag{4}
$$
Write $\mathcal L_l(p)=\sum_{v\in\mathbb Z_{\ge0}^{l-1}}(1-p\cdot v)_+$ on axes $2,\ldots,l$. At a minimum of the cost for any rank we can choose sorted prices at most one. A zero budget may always be given price one. On positive budgets the subgradient identity in [L, discrete prices](../long-prefix/Saddle.md#21-the-discrete-minimum) gives masses one below cost one, zero above and fractional at ties, with mass $\mathcal C_l$ and totals $\lambda_i$. Thus a price above one is impossible on a positive budget.

Take a minimizing price $v$ at rank $K$ and put $F_m=\sum_{i=2}^m v_i\lambda_i+\mathcal L_m(v)$. We have
$$
       1-v_i\le v_2\lambda_i\quad(i\ge3),\qquad v_2\le 2a/B .
$$
Indeed the unit on axis $i$ together with any second exponent strictly below $(1-v_i)/v_2$ has full mass. Comparing the objectives after deletion gives
$$
        F_m-R_{j,m}\le a\Lambda^{-99/100}
                          +Kj+\sum_{i=m+1}^K(1-v_i)\lambda_i .                \tag{5}
$$
Here $|\lambda_i-j|\le\lambda_i+j$, and deletion decreases the positive-part sum. The last sum in (5) is $O(F_m\Lambda^{-3/10})$ by (3). For the first alternative use $v_2 B\le F_m$. For the second, $v_2\lambda_{m+1}\le 2R\Lambda^{-23/10}=o(1)$, so all deleted prices exceed $1/2$, and their budgets sum to at most $4a$. Then use $\sum\lambda_i^2\le4a\lambda_{m+1}\lesssim B\Lambda^{-3/10}$ on that range.

Write $N=\mathcal C_m$ and $\rho=\Lambda^{-3/10}$. A two-axis integral on coordinates two and three gives $N\gtrsim (Bq)^{1/3}$ by minimizing $p_2 B+p_3 q+1/(6p_2p_3)$. Consequently
$$
   N\gtrsim a\Lambda^{-68/100},\qquad
   W=N/\sqrt B\gtrsim R^{1/6}/(1+\log R)^{1/3}\to\infty .
$$
Also $R_{j,m}\le N+mj$. To see this, keep just the initial rows through $m$ reaching $j$ and apply [the distinct-site support inequality](../leading-interval/Interval.md#21-a-bound-for-distinct-sites) to $S>0$ there. Reinstating the other indices costs at most $mj$ and capacity cannot decrease. Since $F_m\ge N$, (5) now implies
$$
             N-R_{j,m}=O(\rho N),\qquad N\le(1+o(1))a.                         \tag{6}
$$
A notation change is important here. The capacity $N$ is evaluated **after** discarding the tail in (5). The mass before this operation could be much larger.

## 3. Counting monomials near a cut

### 3.1. An elementary balancing inequality

For any list of $l$ positive prices $p$, let $V(x)$ count nonnegative integer vectors with $p$-cost at most $x$, with zero for $x<0$. For $0\le u\le v$ and $0\le h\le v-u$,
$$
                   V(u)V(v)\le (l+1)V(u+h)V(v-h).                            \tag{7}
$$
Take a pair of vectors $x,y$ with costs at most $u,v$. We transfer cost from $y$ to $x$, allowing the loss of one unit in one coordinate.

If $h>(v-u)/2$, replace it by $v-u-h$, which interchanges the two output bounds. Thus take $h\le(v-u)/2$. If $y$ already costs at most $v-h$, keep both vectors and record zero. Otherwise $p\cdot(y-x)>v-h-u\ge h$. In that case take the first index $i$ at which the partial cost of $y-x$ reaches $h$, and let $s$ be the preceding partial cost. Exchange the coordinates before $i$. At $i$ put $b=\lceil(h-s)/p_i\rceil$. Remove $b$ units from $y_i$ and add $b-1$ to $x_i$. This is possible since $1\le b\le y_i-x_i$. The first vector gains at most $h$ and the second loses at least $h$. Record $i$. Undoing the initial exchange reconstructs $s$ and hence $b$. Thus the output and its record determine the input. The case $h=0$ uses only the zero record. $\square$

### 3.2. Level counts at a minimizing price

Now let $p$ minimize the rank $m$ objective, with the choices in Section 2. Use $V$ at this price and $Y=1/p_2$. We have
$$
     B/N\le Y\lesssim\sqrt B,\qquad
                     p_i\ge1/(1000R)\quad (i\ge3).                            \tag{8}
$$
Indeed the linear term gives the lower bound on $Y$, the full scalar axis up to but excluding $Y$ gives the upper bound by summing exponents, and counting the box of side lengths $Y/4$ and $1/(4p_i)$ on two axes gives $p_i\ge Y/(16N)$. Use $N\le2a$. There are at most $\exp(O(m\log\Lambda))=a^{o(1)}$ later tuples of cost at most two. Consequently any one level through cost two has at most $a^{o(1)}$ points. Also
$$
   V(1)=N+O(a^{o(1)}),\qquad
   V(z)=Y F(z)+O(a^{o(1)}),\qquad F(z)=\sum_{u\ge0}(z-p_{\ge3}\cdot u)_+
                                  \quad(0\le z\le2).                          \tag{9}
$$
The sum runs over integral later tuples, and the latter estimate counts along the scalar axis. The same formulas for level size and $F$ hold after deleting any later axes. For $0<x\le z\le2$,
$$
                (x/z)^m F(z)\le F(x)\le (x/z) F(z).                           \tag{10}
$$
Indeed $F(y)\le yF'(y)\le m F(y)$ away from the finitely many breakpoints. For the second bound, sum the slack differences in direction $i$ times the $i$-th exponents as in [the discrete price estimates](../long-prefix/Saddle.md#21-the-discrete-minimum). Each coordinate moment below level $y$ times its price is at most $F(y)$. Integrate the inequalities for $\log F$.

Write $\delta_i=1-p_i$ and use (7) with the two initial bounds $1-p_i-p_l$, $1$. For $i,l\ge3$, allowing equality of indices,
$$
            V(1-p_i-p_l)\le m\,V(\delta_i)V(\delta_l)/N .                     \tag{11}
$$
A negative starting bound gives zero directly. This controls both simultaneous occurrences and repeated units.

### 3.3. Selecting the last retained row

Use the scales
$$
 \theta=\Lambda^{-45/1000},\qquad e_0=\Lambda^{-68/1000},\qquad
 \eta=\Lambda^{-80/1000},\qquad \zeta=\rho/e_0=\Lambda^{-232/1000}.
$$
Choose $z\in[\theta,2\theta]$ at distance at least $\theta/(4m)$ from every $\lambda_i/N$ for $3\le i\le m$. The excluded length is at most $\theta/2$. Let $t$ be the last such index with $\lambda_i/N>z$, which exists since $q/N\gtrsim1/(1+\log R)$. Keep $A=\{2,\ldots,t\}$ and write $D=\{t+1,\ldots,m\}$. Use $V_A$ for the count with only $A$ and set $\delta=\delta_t$.

For every $i\ge3$ we have $V(\delta_i)\le\lambda_i+a^{o(1)}$ by the unit shift and (9). If $V(\delta_i)\le4\theta N$ for $i\ge3$, then $p_i\ge1/(3m)$ eventually by (9)–(10). The repeated units in the moment give
$$
    \lambda_i\le V(\delta_i)+p_i^{-1}V(1-2p_i)
                          \le (1+O(m^2\theta))V(\delta_i) .                   \tag{12}
$$
The count at $\delta$ lost by deleting $D$ is at most $\sum_{l\in D}V(\delta-p_l)\le O(m^2\theta)V(\delta)$ by (11). We therefore have
$$
 \begin{aligned}
  V_A(\delta)&\ge (z+\theta/(6m))N,\qquad
             \delta\gtrsim\theta ,\\
  V(\delta_l)&\le(z-\theta/(5m))N\quad(l\in D),\qquad
                p_l-p_t\gtrsim \delta/m^2\quad(l\in D).                     \tag{13}
 \end{aligned}
$$
For the first bound use (12) or $V(\delta)>4\theta N$, and $m^3\theta=o(1)$. The second follows from the upper estimate (10). For the last, (10) on the full list forces $(\delta_l/\delta)^m\le 1-c/m$ for an absolute $c>0$, giving the claim. In particular $\delta/m^2\gg e_0$, where $\gg$ denotes a ratio tending to infinity. The first row after $t$ satisfies
$$
                        \lambda_{t+1}\le (z-\theta/(5m))N.                   \tag{14}
$$
If $D$ is empty use (3) or the tail interval directly. When $K>m$ the sum-of-squares hypothesis gives $\lambda_{m+1}\le\sqrt B\,\Lambda^{-3/20}=o(\theta N)$, and $a/\Lambda^{23/10}$ is also $o(\theta N)$. When $m=K$ use $\lambda_{K+1}\le r+d+a^{9/10}$ from (2) and the bound on $r$ in the margin estimate.

## 4. Two spaces of single labels

Use the price groups and box
$$
                   \mathcal B=\{s:|s_i/p_i-1|\le\eta/10\text{ on } A\}
$$
from [the stability estimate](Stability.md). The later groups are formed at successive relative price gaps at most $\eta$. For a later group round all its prices up to the largest in the group, writing $p_i^+$ and keeping $p_2^+=p_2$. Thus $1\le p_i^+/p_i\le 1+O(m\eta)=1+o(e_0)$. On the retained leading variables use the group $\mathcal G$ consisting of the scalar $\mathrm{GL}_1$ at $x=x_2$ and a full general linear group for each later group. The first variable is set to one. Take
$$
 \begin{aligned}
  U_+&=\langle x^v: p_A^+\cdot v\le\delta-10e_0\rangle,\\
  U_-&=\langle 1,x,\ldots,x^{\lfloor a/\Lambda^4\rfloor}\rangle .
 \end{aligned}                                                               \tag{15}
$$
These are representations for $\mathcal G$ since the first cutoff includes entire multidegrees on the groups. Their degrees are $o(a)$ by (8). On $\mathcal B$ the cost of any weight in $U_+$ is at most $\delta-9e_0$, and in $U_-$ it is $o(e_0)$ since $p_2\le N/B\lesssim\Lambda^2/a$. By (9)–(10), (13) and $\delta\gtrsim\theta$,
$$
       \dim U_+\ge V_A(\delta-11e_0)\ge (z+\theta/(8m))N .                    \tag{16}
$$
Indeed $m e_0/\delta=o(1/m)$ and the level error is $a^{o(1)}$. This is the advantage of admitting more than just scalar powers in the positive space.

### 4.1. Exact comparison to be estimated

As in [L (8)](../long-prefix/Proof.md#22-steps), divide $g=b-a$ as evenly as possible into $\lceil gN/(a(j+1)\Lambda)\rceil$ positive drops of inner degree. Increase outer degree by one at each step. Adjust only the first row, which remains legal by (4). After reaching inner degree $a$ any remaining outer increases are injective by multiplication by pure highest vectors. Some step $(n-1,f+e)\to(n,f)$ therefore strictly decreases the coefficient, with
$$
        n,f\sim a,\quad f\ge a,\qquad
        e=O((j+1)\Lambda^2),\qquad (n-a)(j+1)=O(\rho N).                     \tag{17}
$$
Here we used $j=O(a^{81/100})$, $g=o(a)$ and $N\gtrsim a\Lambda^{-68/100}$.

Use [the exact expansions and bookkeeping in L Sections 3–4.1](../long-prefix/Proof.md#3-what-an-error-term-must-supply) at rank $t$ with the group $\mathcal G$ above. We recall all counts needed below. The common exterior cap is $F=f-j$ and $M_i=\lambda_i-j$ for $i\in A$. The positive auxiliary diagram $\gamma$ consists of the positive excesses over $j$ below row $t$. At $j\ge3$ the negative diagram $\xi$ consists of the reversed positive deficits through row $n$. The old endpoint omits its first row of length $j$. At $j=1$ use the deficit column through a multiset variable, with $H=\ell(\lambda)$. Thus
$$
 h_0=
 \begin{cases}
 n-|\gamma|-|\xi|,&j\ge3,\\ H-|\gamma|,&j=1
 \end{cases}
  = R_{j,t}-(n-a)(j-1)\sim N .                                                \tag{18}
$$
Indeed $R_{j,m}-R_{j,t}\le 2m\theta N+mj=o(N)$ by the cut. All auxiliary sizes are at most $n$ and the numbers of rows fit because $\lambda_t>j$. Moreover
$$
 \dim U_+-\gamma_1\gtrsim\theta N/m,\qquad
 \dim U_- - \xi_1\gtrsim a/\Lambda^4                                          \tag{19}
$$
when present, by (14), (16), and $\xi_1\le j$. The two spaces fit their respective common singleton caps.

Write $P(n,f)$ for the ordinary coefficient with the lower rows unchanged. At $j\ge3$ the principal contribution uses the trivial correction in $P(n,f)$, and the errors comprise the other corrections there and the whole old endpoint. At $j=1$ put
$$
             G=P(n,f)-P(n-1,f),\qquad E=P(n-1,f+e)-P(n-1,f).
$$
The principal contribution uses the trivial correction in $G$ with the multiset unit omitted. The errors comprise the other corrections in $G$ and the terms in $E$ with at least one genuinely new site.

Use the following conventions from L.

* For the correction in L (9) record the auxiliary and multiset-variable degrees $J_R,f_R$, putting $q_R=J_R+f_R$. After extracting its sign it is bounded by individual auxiliary labels and at most $q_R$ leading letters or their duals.
* A high site is a newly available marked site, a new unmarked exterior site, or in $E$ an unmarked multiset site of degree at least $f$. Use $s_I,f_I$ for high marked exterior and multiset counts, $l_V,l_H$ for high unmarked counts, $l_{\rm hi}=s_I+f_I+l_V+l_H$, $J_I$ for the high auxiliary degree, and $D_{\rm hi}$ for the high total on leading axes after axis two. At auxiliary degree $l$ the leading degree $u$ satisfies $F+1-l\le u\le f+e+l$ with at most $e+1$ possibilities at fixed type and auxiliary split. High powers within each class may be bounded by tensor powers.
* Common marked sites have total auxiliary degree $J_c$ and exterior and multiset counts $s_c,f_c$. Put $\delta_c=J_c-s_c$. They retain their exact powers. In the multiset inclusions of L use $k_0=n-H-f_c$ and shifts $x^{-f_R}$ in $G$ and $x^{-k_0}$ in $E$. The latter shift occurs only with $l_{\rm hi}>0$ and $f-k_0\ge H-(n-a)\ge N/2$ by (17)–(18).
* At the old endpoint for $j\ge3$ use $(l_0,s_0)=(j,j-1)$, and otherwise $(0,0)$. The two exterior counts and number of labels to insert are
$$
      h=h_0+\delta_c,\qquad h'=h+q_R+J_I-s_I+s_0-l_V,\qquad
              b_*=J_R+J_I+l_0.                                               \tag{20}
$$

For the leading representations $Z$ outside the common exterior power, the signed extraction is
$$
                \sum_{P'} A(h',P') [V_M\otimes Z^*]_{P'} .                   \tag{21}
$$
Here $V_M$ is the irreducible of $\mathcal G$ of weight $M$, and $A$ uses all leading roots, as in [the stability estimate, Section 2.1](Stability.md#21-residual-order-before-signs-are-used). This is [L (11)](../long-prefix/Proof.md#41-reading-the-coefficient) applied separately to the groups. In particular for any contributing type one has
$$
                     P'=M-u_c-u_R ,
$$
with $u_c$ a common weight and $u_R$ a weight of the correction, high sites and shift. This holds also through an intermediate constituent. Before a multiset inclusion put the actual low letters into $u_c$ and omit the shift. We will check positivity of all nonzero residuals before using any representation bounds.

## 5. Charging the discarded coordinates

We need a sharper estimate than charging the whole area of the rows in $D$ to the slack. Set
$$
 \mathcal L_{\rm extra}=\mathcal L_m(p)-\mathcal L_t(p),\qquad
           C_D=\sum_{i\in D}\delta_i(\lambda_i-j)_+ .
$$
The first quantity is the sum of positive slacks on the rank $m$ orthant at sites using at least one unit in $D$. Directly from (6), (17) and (18),
$$
       p_A\cdot M+\mathcal L_t(p)-h_0
                      \le C_D-\mathcal L_{\rm extra}+O(\rho N).               \tag{22}
$$
Indeed the change per removed coordinate on the right of $N-R_{j,m}$ is $|\lambda_i-j|-p_i\lambda_i$, at most $\delta_i(\lambda_i-j)_++j$. The sum of these extra $j$ terms is negligible.

### 5.1. A common weight still pays for the dropped letters

At a nonzero auxiliary multiplicity take the weight of the requested auxiliary shape itself. In particular the first positive auxiliary letters indexed by $i\in D$ occur $(\lambda_i-j)_+$ times. Give each such occurrence a charge $\delta_i$, and other labels charge zero. Write $C_c,C_R$ for the charges assigned to the common sites and to the correction and high sites, respectively, so $C_c+C_R=C_D$. Restoring the missing negative row at the old endpoint does not change this accounting.

The key inequality is
$$
                        p_A\cdot u_c+\delta_c
                                     \ge C_c-\mathcal L_{\rm extra}.         \tag{23}
$$
In fact a common marked exterior site with leading vector $v$, auxiliary degree $l$ and multiplicities $w_i$ on $D$ contributes, after subtracting its charge,
$$
           p_A\cdot v+l-1-\sum_{i\in D}\delta_i w_i
             =p_A\cdot v+p_D\cdot w-1+(l-|w|).
$$
This can be negative only for $l=|w|\ge1$. In that case **all** auxiliary letters are positive letters in $D$, and the pair $(v,w)$ specifies a unique exterior letter. Its remaining first exponent is forced by the cap. These pairs are distinct, so the sum of their negative parts is bounded by $\mathcal L_{\rm extra}$. A common marked multiset site has $l$ in place of $l-1$ and is harmless, as are low unmarked multiset letters.

To clarify the use of weights here, decompose the common product by auxiliary irreducibles, retaining their leading multiplicity spaces. A chosen leading weight in such a space occurs with every weight of the corresponding auxiliary irreducible. If the final auxiliary multiplicity is positive, its highest weight occurs in the product, and can be split into auxiliary weights of the factors. Therefore one may realize the chosen common leading weight and this split simultaneously in the original common product. This uses only genuine common characters. It holds equally after separating the single-label spaces of (15) by exterior Cauchy. We never bound the common exterior powers by tensor powers. Any enlarged correction or high character may use ordered labels, since (23) requires distinctness only for the common sites.

### 5.2. Correction and high charges

Define
$$
            D_0=e_0(q_R+J_I)+s_0+l_{\rm hi}W+D_{\rm hi}/R .
$$
It is at least $e_0$ for each error. Uniformly in $s\in\mathcal B$, for some absolute $c>0$,
$$
 \begin{split}
    h'-h+s\cdot u_R
       &\ge (\delta-4e_0)(q_R+J_I)+\tfrac34 s_0
                        +c\big(e_0(q_R+J_I)+l_{\rm hi}W+D_{\rm hi}/R\big).   \tag{24}
 \end{split}
$$
Indeed a dual leading letter costs at least $-p_t(1+\eta/10)$. Even after the possible $-f_R s_2$ shift, the $q_R$ contribution with the correction is at least $(\delta-e_0)q_R$ eventually. For the high sites we have $s_i-s_2\gtrsim1/R$ on later axes. Therefore the high price is at least
$$
                   ((F+1)l_{\rm hi}-J_I)s_2+c_1 D_{\rm hi}/R.
$$
If the $-k_0 s_2$ shift occurs we have $F+1-k_0\ge N/2$, and otherwise $F+1\ge N/2$. Thus this scalar term after shift is at least $c_2 l_{\rm hi} W-J_I s_2$ since $s_2\gtrsim1/\sqrt B$. The subtractions $s_I+l_V\le l_{\rm hi}$ are absorbed by $W\to\infty$. The remaining $(1-s_2)J_I$ suffices since $\delta\le1$. This gives (24) also before the inclusions.

By (13) we have $C_R\le(\delta-4e_0)(q_R+J_I)$ for large $a$, with the same conclusion if there are no discarded letters. Apply (24) at $p_A$. For any nonzero coefficient in (21), some term of the Weyl expansion has the desired weight and every root has nonnegative $p_A$-cost. Combining (20), (22), (23) and (24), we get
$$
       0\le p_A\cdot P'+\mathcal L_t(p)-h'\le O(\rho N)-cD_0 .                 \tag{25}
$$
This also applies to every principal term with $D_0=0$. We have proved the needed nonnegativity of all the coefficient extractions by [Section 2.1 of the stability estimate](Stability.md#21-residual-order-before-signs-are-used). Thus the representation bounds of Section 4.1 are legitimate.

### 5.3. Residual comparison

Take a contributing intermediate type $\mu=M-u_c$, so $P'=\mu-u_R$ with $A(h',P')>0$. Insert the $b_*$ single labels using $U_+$ on the positive side and $U_-$ on the negative side. For every type $P$ of $V_\mu$ tensored with the duals of those spaces, $P=\mu-u_*$ where $u_*$ is a sum of weights of the corresponding spaces. Of the inserted labels $l_0$ are specifically negative. The remaining count is $J_R+J_I\le q_R+J_I$. For every $s\in\mathcal B$ we thus have
$$
      s\cdot u_*\le(\delta-9e_0)(q_R+J_I)+o(e_0)l_0,\qquad
      h'-h+s\cdot(P-P')\ge c_3 D_0                                            \tag{26}
$$
by (24) and $l_0\le2s_0$. Here the cheap negative space matters when $j$ is small and $\delta$ approaches one.

We check both size bounds for [the residual comparison lemma](Stability.md#3-a-comparison-at-two-neighboring-budgets). From (25), $q_R+J_I+s_0+l_{\rm hi}=O(\zeta N)$, giving $|h'-h|=O(\zeta N)$. Also (22)–(23) and the nonnegative left side of (25) give
$$
              h'-h+p_A\cdot u_R\le C_R+O(\rho N)=O(\zeta N).
$$
The sum of absolute negative costs in $u_R$ is bounded by $q_R+O(a p_2)=O(\zeta N)$, since only the correction and the shift have negative exponents. This and (26) give $\sum p_i|P_i-P'_i|=O(\zeta N)$. For the other bound, the high leading degree is at most $(f+e)l_{\rm hi}+J_I$, its later degree at most $RD_0$, and inserted weights cost at most one each with later prices $\gtrsim1/R$. The single scalar shift has size $O(a)$ and each inserted scalar exponent has size $O(a)$. Thus $|h'-h|+|P_2-P'_2|/a+\sum_{i\ge3}|P_i-P'_i|\le\Lambda^{O(1)}(1+D_0)$.

Consequently, writing $d(P)$ for the product of the group dimensions, for some fixed $c_4>0$ we have on every such pair
$$
          A(h,P)>0,\qquad
            \frac{A(h',P')}{d(P')}\le
                    e^{-c_4\Lambda^{.110}D_0}\frac{A(h,P)}{d(P)} .              \tag{27}
$$
This estimate is simultaneous over all the terms, since every bound used above holds uniformly on the sequence.

## 6. Taking the trace and summing

We give the changes in the last step of [L Section 5](../long-prefix/Proof.md#5-summing-the-replacements). Write $U_i=U_+,U_-$ for the respective colors, omitting the second at $j=1$. Separate the degree-one common marked exterior factors on these subspaces. Exterior Cauchy assigns to auxiliary shapes $\alpha_i$ the leading factor $C_\alpha=\bigotimes_i\mathbf S_{\alpha_i'}U_i$, with prime denoting transpose. The other common leading multiplicity spaces and the unmarked multiset factor are denoted together by $F_0$. After replacing correction and high labels by individual ones, and appending $l_0$ negative labels to reach the new deficit shape when needed, use Pieri to move each color's $b_i$ labels into its $\alpha_i$. This gives endpoints $\tilde\alpha_i$ with the standard tableau path counts $f^{\tilde\alpha_i/\alpha_i}$. A path restoring the missing negative row exists by containment. Every contributing endpoint is contained in the requested auxiliary shape and its transpose fits $U_i$ by (19). The change of common count and auxiliary degree is the same for inserted singletons, so $\delta_c$ does not change. The unmarked exterior counts being compared are exactly (20).

Write $Z_R$ for the leading error representation. For fixed data and a single path the error contribution in (21) with outside factor $F_0\otimes C_\alpha\otimes Z_R$ is at most the principal contribution with outside factor $F_0\otimes C_{\tilde\alpha}$ times
$$
        \exp(-c_4\Lambda^{.110}D_0)\,\dim Z_R
                          \frac{\dim C_\alpha}{\dim C_{\tilde\alpha}} .        \tag{28}
$$
Indeed take the projection onto the transposed Pieri copy of $C_{\tilde\alpha}^*$ inside $C_\alpha^*\otimes\bigotimes_i(U_i^*)^{\otimes b_i}$. Its partial trace over the added factors is scalar by irreducibility under the independent full unitary groups of the $U_i$, with scalar $\dim C_{\tilde\alpha}/\dim C_\alpha$. The projection commutes with the total $\mathcal G$ type operator with values $A(h,P)/d(P)$. Their product is positive semidefinite by (25) on the range of the projection. Compress the trace to each type space of $V_M\otimes F_0^*\otimes C_\alpha^*$, as in [the general trace calculation](../leading-interval/Insertion.md#4-the-trace-calculation). Whenever the error trace there is positive, (27) bounds its maximum type value by the stated exponential times the minimum principal type value on the enlarged space. The partial trace then gives (28). The scalar argument of L extends in this way even though $U_+$ carries nontrivial later actions.

For each endpoint of size $l$ in one color, hook-content and branching give the sum over predecessors
$$
     \sum_\alpha f^{\tilde\alpha/\alpha}
              \frac{\dim\mathbf S_{\alpha'}U_i}{\dim\mathbf S_{\tilde\alpha'}U_i}
         \le\frac{(l)_{\downarrow b_i}}{(\dim U_i-\tilde\alpha_1)^{b_i}}
         \le\Lambda^{6b_i}.
$$
Here $\alpha$ has $b_i$ fewer boxes. Use $l\le n$, (19) and $N\gtrsim a\Lambda^{-.68}$. For fixed data the counts outside the separated spaces are unchanged, and the smaller singleton counts are recovered by subtracting the $b_i$. This accounts for the preimages. The loss is absorbed in (28) since $e_0 b_*\le2D_0$ and $\Lambda^{.110}e_0=\Lambda^{.042}\gg\log\Lambda$.

Decrease the constant in the exponential by a fixed factor. The correction choices and dimensions sum to at most
$$
        \sum_{q_R\ge0}(C_6 m e^{-c_5\Lambda^{.042}})^{q_R}=1+o(1)
$$
with positive part $o(1)$. Each high site of auxiliary degree $l$ allows at most $l+1$ color splits and a bounded number of types. Summing with $e^{-c_5\Lambda^{.042} l}$ costs a bounded factor. At later total degree $d_*$ the dimension summed over group degrees is $\binom{t-3+d_*}{d_*}$ by the direct sum formula. Therefore summing all these degrees with $e^{-c_5\Lambda^{.110} d_*/R}$ costs at most $\exp(O(m\log\Lambda))$. With the at most $e+1$ levels, the total one-site bound is
$$
            O(e+1)\exp\big(O(m\log\Lambda)-c_5\Lambda^{.110} W\big)=o(j+1).
$$
Each class costs $o(1)$ uniformly before summing the levels. As in [L Section 5.3](../long-prefix/Proof.md#53-high-sites-and-final-comparison), multiply the geometric series for the occupation numbers of the classes. Tensor powers within a class bound the original power there. The logarithm of the product is $o(j+1)$. At $j=1$ the nonempty part is $o(1)$ and covers $E$. At $j\ge3$ the old endpoint has the additional factor $\exp(-c_5\Lambda^{.110}(j-1))$. The other errors require a nontrivial correction and have no high site.

Every principal summand is nonnegative and the sum of the absolute error bounds is at most $o(1)$ times the principal sum. This remains true for a vanishing principal sum by (28). Thus the step in (17) cannot decrease the multiplicity. This proves Theorem 1. $\square$
