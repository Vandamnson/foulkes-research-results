# Three columns below two rows in ordinary Foulkes multiplicities

Research draft of 21 December 2026. Characteristic zero. The proof and its earlier inputs await independent mathematical review. There is no numerical onset or formal verification. The unrestricted conjecture remains open.

## 1. The comparison and the two boundaries

Let $a\le b$ and let $\lambda=(ab-B-p,B,\nu)$ be a partition of $ab$ with $p=|\nu|$. Use zero padding throughout. Put
$$
             S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem 1.** For all sufficiently large $a$, every $b\ge a$ and all such partitions,
$$
                   \boxed{\qquad\lambda_3\le3\quad\Longrightarrow\quad S\le T.\qquad}       \tag{1}
$$
There is no other restriction on the number of rows, on $B$ or on the gap. The condition concerns the width below the first two rows. It allows a linear number of rows of length three.

Here is the new part of the argument. Write $\nu'=(h_1,h_2,h_3)$ and $M=\sqrt B$. We use the sequence hypotheses
$$
 \begin{gathered}
    a\to\infty,\qquad b>a,\qquad b-a=o(a),\qquad h_1\le a-2,\\
    p=h_1+h_2+h_3=2a+o(a),\qquad
            a/(10^8\log a)\le M=o(a).
 \end{gathered}                                                                   \tag{2}
$$
For $a<n\le b$ put
$$
 \begin{aligned}
    R_1&=2+h_1-h_2-h_3,& d_n&=n-2-h_1,\\
    R_3(n)&=p-2n+6,&
       \beta_n&=(n-2-h_3,n-2-h_2,n-2-h_1).
 \end{aligned}
$$
Use $N(\tau)=\sum_i(i-1)\tau_i$. Define two thresholds by
$$
 \begin{aligned}
     B_1(n)&=1+h_3+d_n+\binom{(R_1)_+}{2},\\
     B_3(n)&=3+N(\beta_n)+\binom{(R_3(n))_+}{2}.
 \end{aligned}                                                                   \tag{3}
$$
For an integer $j$ use $j_+=\max(j,0)$.

**Theorem 2.** Under (2), eventually
$$
       T\ge S,\qquad T>S\quad\Longleftrightarrow\quad
                       B\ge\max(B_1(a+1),B_3(b)).                               \tag{4}
$$
At equality in the threshold the difference is one. Section 11 gives a separate finite formula on a family with $p>2a$, including an index at which $S=1$.

The two expressions in (3) are the width-one and width-three thresholds of the [column calculation, equation (32)](../column-profile/Profile.md#11-where-the-inequality-is-strict), now at subquadratic $B$. In this regime their quadratic terms can be subquadratic but comparable to $B$. The two large thresholds cannot occur together since $R_1+R_3(n)=2h_1-2n+8$ is bounded above.

**Reduction of Theorem 1.** We use the earlier proposed [fixed relative gap result](../relative-gap/Ratio.md#1-main-assertion-and-inputs), [quadratic second row theorem](../quadratic-second/Second.md#1-result-and-outline), [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) and [two-box bound](../slot-complex/Slots.md#1-main-result). On an unbounded sequence of failures, Pieri gives $h_1\le a-2$, hence $p\le3a$. These results give $b-a=o(a)$, $B=o(a^2)$, $B+p>a^2/(10^7\log a)^2$ and $\liminf p/a\ge2$.

There is also a simple support bound. Transpose just the transverse alphabet in the binary branching of the source and specialize to three letters. Each of the $a$ sites uses a subset of these letters. Those using all three have distinct nonnegative scalar levels since they are exterior. If there are $k$ such sites then $p\le 2a+k$ and $B\ge\binom k2$. Indeed a highest vector gives a nonzero weight vector already before the binary raising conditions. The subset expansion is recalled in Section 2. Thus $p\le 2a+o(a)$. This proves (2), and (4) excludes the failures.

**Strategy.** We vary both degrees by one and hold all lower rows fixed. After measuring deficits from a suitable rectangle, a pure site in the original alphabet is a determinant in the deficit alphabet. This makes the change of the outer degree exact. At either support boundary the leading exterior count is large, and the two binary crossing factors can be summed by absolute estimates. In between, their signs are essential. We invert them by finite recurrences, with the error measured on coefficient circles chosen for the positive products.

## 2. Eight types of site

Write $F(n,f)$ for the multiplicity with outer degree $n$, inner degree $f$, and rows after the first equal to $(B,\nu)$. Both the first row $nf-B-p$ and the remaining rows are legal at every step of
$$
             T-S=\sum_{n=a+1}^b \big(F(n,f)-F(n-1,f+1)\big),
                  \qquad f=a+b-n .                                             \tag{5}
$$
We call these two terms the new and old orientations. We prove the step assertions along arbitrary sequences of indices $n$ in this range.

Take $c=1,2$ or $3$. Let $U$ have $3-c$ letters and $Y$ have $c$ letters. Write
$$
      \mu=(h_{c+1},\ldots,h_3),\qquad
      \beta=(n-2-h_c,\ldots,n-2-h_1).
$$
Let $q$ record the second row and $z$ the site count. Put
$$
 \begin{aligned}
 H_m(x)&=\prod_{i=0}^{m-1}(1-xq^i)^{-1},&
 E_m(x)&=\prod_{i=0}^{m-1}(1+xq^i),\\
 G_f(r)&=[x^r]\,H_{f+1}(x),&
 e_m(k)&=[x^k]\,E_m(x),&
 Q_j&=\prod_{v=1}^j(1-q^v).
 \end{aligned}
$$
In particular $G_f(r)=Q_{f+r}/(Q_fQ_r)$ and $e_m(k)=q^{\binom k2}G_{m-k}(k)$ on their supports. For a product of subsets $U_I Y_J$ put $m=f-c-|I|+|J|+1$. Form $\mathcal A$ by multiplying over all eight subsets using
$$
          H_m(zU_I Y_J)\ \text{ if }c+|I|+|J|\text{ is even},
       \qquad E_m(zU_I Y_J)\ \text{ otherwise}.
$$
Then
$$
 F(n,f)=[z^n q^{B-c}s_\mu(U)s_\beta(Y)]\,
 (1-q)\mathcal A
       \frac{\prod_{u\in U,y\in Y}(1-uy)}
       {\prod_{u\in U}(1+u)(1+u/q)\prod_{y\in Y}(1+y)(1+qy)} .                 \tag{6}
$$

This is the [mixed character identity](../mixed-center/Mixed.md) in [the transposed form (7)–(9)](../column-profile/Profile.md#3-transposition-and-moving-the-circles). The excess and deficit lengths before transposition are $h_{c+1}$ and $n-2-h_c$ with $h_4=0$. Their sum plus two is at most $n$. Transposing separately in the two alphabets replaces each site by subsets and changes symmetry to alternation once per selected letter. Subtraction of $c$ columns contributes the parity of $c$ and shifts the second row by $c$. For the unshifted weight calculation in Section 1 just take three positive letters and no deficit, dropping all the Weyl factors. These formulas also follow by applying $p_j\mapsto(-1)^{j-1}p_j$ to each transverse alphabet in the site cycle series.

Call the denominator of (6) $P$. The factors of $\mathcal A$ corresponding to the full subset of $Y$ and no $U$ are $H_{f+1}(z\det Y)$. Write $r$ for their occupation. Here and below $\det Y$ denotes the product of the letters. In every expansion of the other factors the same transverse multiplicity occurs in the two orientations with
$$
                         r\ \text{new},\qquad r-1\ \text{old}.
$$
Indeed $\beta$ loses $(1^c)$ and the site count decreases by one. Use zero for the old term at $r=0$. If a configuration is feasible only on one side because of a finite alphabet length we shall check it separately. On the supports used below all exterior counts and all heights of binary Schur factors are $o(a)$, so no such failures arise.

**Scalar products.** In using Cauchy, an $H$ group gives a factor $s_\tau[A_m]$, where $A_m=1+q+\cdots+q^{m-1}$ is an alphabet. An $E$ group with transverse shape $\alpha$ gives $s_{\alpha'}[A_m]$. The exact scalar factor is
$$
            s_\tau[A_m]=q^{N(\tau)}
                \prod_{x\in\tau}\frac{1-q^{m+\operatorname{ct}(x)}}
                                       {1-q^{\operatorname{hook}(x)}}.          \tag{7}
$$
Every scalar shape below has either bounded height or bounded width. There are boundedly many factors in a product. A group of size $s$ and exterior parity involving $d$ letters at each level uses at most $d$ choices there. Its least scalar cost is at least $s^2/(2d)-O(s)$ by filling the lowest levels first. Here $d$ is bounded. In particular every such group used through degree $B+O(a)$ has size $O(M)$.

For $c=3$ all three deficits by themselves give the pair groups $H_{f-1}(zY_i)$, corresponding to two original transverse letters. The empty type gives $E_{f-2}(z)$. The three types of size two give $E_f(zY_iY_j)$. For $c=1$ the empty type is $E_f(z)$ and the positive single letters give $H_{f-1}(zU_i)$. For $c=2$ the empty type is $H_{f-1}(z)$, each mixed pair gives $H_{f-1}(zuY_i)$, and the other four types besides the pure one are exterior.

## 3. Scalar estimates used in the proof

We detail the uniform estimates because $a/M$ may tend to infinity arbitrarily slowly. In all applications the scalar products of (7) have the following properties.

* There are boundedly many shapes, each with bounded height or bounded width. All alphabet lengths are $a+o(a)$, all heights are $o(a)$ and all sizes are $O(a)$.
* At least one shape has a row of length at least $\eta a$ for a fixed $\eta>0$.

Remove the initial power of $q$ from such a product, obtaining $Z$. Each hook length has bounded multiplicity and at least one row supplies every hook length from one to $\eta a/4$ apart from boundedly many omissions. For the latter assertion take the first row of the long shape. Its hook lengths decrease by one except for the losses from the bounded number of shorter rows. All numerator lengths are at least $a-o(a)$.

**Lemma 3.** Let $K\to\infty$, $K=o(a^2)$. There is a positive $t$ with $L=1/t\asymp\sqrt K$ and $-\partial_t\log Z(e^{-t})=K$. Put $q_0=e^{-t}$ and $V=\partial_t^2\log Z(e^{-t})\asymp L^3$. Then
$$
       [q^K]\,(1-q)Z(q)
       \sim \frac{q_0^{-K}(1-q_0)Z(q_0)}{\sqrt{2\pi V}} .                       \tag{8}
$$
The integral in absolute value has the same order. Inserting a multiplier equal to $D(1+o(1))$ on $|\arg q|\le L^{-7/5}$ and bounded by $O(D L^C)$ on the whole circle multiplies (8) by $D(1+o(1))$ for $D>0$ and fixed $C$. One may also use the estimate at a specified $L\to\infty$, $L=o(a)$, if the mean misses $K$ by $o(L^{3/2})$.

**Proof.** The inverse hooks give mean comparable to $L^2$, variance comparable to $L^3$, and third logarithmic derivative $O(L^4)$, by the geometric series. Use $[L,2L]$ for both lower bounds. On the complex disk of radius $t/2$ the log numerator has modulus $O(a e^{-a/(3L)})=o(L)$. Its derivatives of orders one through three are $o(L^{j+1})$ at order $j$ on a smaller disk by Cauchy. This proves the assertions about the radius and variance by continuity, using small and large constant multiples of $\sqrt K$.

For $q=q_0e^{i\theta}$ the normalized inverse hooks on $[L,2L]$ give modulus at most
$$
            C\exp\{-cL\min(1,L^2\theta^2)\},\qquad |\theta|\le\pi .             \tag{9}
$$
Indeed sum $1-\cos(j\theta)$ over that interval. Use a quadratic bound for $L|\theta|\le1$, a Riemann sum for $1\le L|\theta|\le10$ and the geometric sum for larger angles. Bounded omissions cost only a constant. The numerator contributes a factor $\exp(o(L^3)\theta^2)$ for $|\theta|\le t/4$ by the second derivative and reflection, and $\exp(o(L))$ globally. This gives exponential saving outside $L^{-7/5}$ and Gaussian domination inside. The factor $|1-q|/(1-q_0)$ is at most $1+L|\theta|$. Taylor expansion on bounded intervals of $\sqrt V\theta$ now gives (8) and the two variants.

We will also use the following elementary bounds.

* At $0<t\le 1$, the inverse hooks cost at most $\exp(C/t)$ by summing the geometric logarithm. For $K\asymp B$ the right side of (8) is at least $\exp(c M)$ for some $c>0$. This follows from $K/L\gtrsim M$, $Z(q_0)\ge1$ and the polynomial denominator. The normalized product has nonnegative coefficients and constant term one.
* For bounded height $d$, removing a box from $\tau$ costs at most $C_d q_0^{-d}$ in the ratio of scalar values. To see this use (7) in the form
$$
 s_\tau[A_m]=q^{N(\tau)}
       \prod_{i<j\le d}(1-q^{H_i-H_j})
       \prod_{i=1}^d\frac{Q_{m-d+H_i}}{Q_{H_i}Q_{m-i}},
                  \qquad H_i=\tau_i+d-i .                                     \tag{10}
$$
The changed differences cost at most two each and the removed numerator length is at least $a-o(a)$. For $|\tau|=o(L)$ a single removal costs $O(|\tau|/L)$ with $L\to\infty$ by the same formula. The determinant before division by the Vandermonde can be used for unsorted nonnegative $H_i$, with the usual sign and zero at collisions. Equivalently replace $q^{N(\tau)}\prod_{i<j}(1-q^{H_i-H_j})$ by a fixed power of $q$ times $\prod_{i<j}(q^{H_j}-q^{H_i})$.
* Increasing an alphabet length by one multiplies the scalar product by $1+O(e^{-(a-o(a))/L})$ uniformly on the circle for $L=o(a)$. In (7) the numerators telescope in each row for bounded height, or each column for bounded width, leaving boundedly many factors. This estimate also holds at bounded $L$ and the change starts in degree $a-o(a)$.

**The pure factor.** For a fixed list with pure count $r=o(a)$ the old pure factor divided by the new one is exactly
$$
              \frac{G_{f+1}(r-1)}{G_f(r)}
                          =\frac{1-q^r}{1-q^{f+1}}.                            \tag{11}
$$
Consequently the difference of the products for this list equals the new product times $q^r(1+o(1))$ uniformly on the entire circle whenever $L=o(a)$. The factor after $q^r$ is a power series with constant term one and corrections starting at $a-o(a)$. This is also true with value one for an unpaired list, $r=0$. For a nonnegative list of initial exponent $E_0$ the index used with (8) is therefore
$$
                              K=B-c-E_0-r .                                    \tag{12}
$$
For bounded $K$ the coefficient is zero if $K<0$ and is calculated exactly from $(1-q)$ and the inverse hooks otherwise. In our uses there are at least two nonempty shapes or at least two hooks of length one when asserting strictness at bounded nonnegative $K$.

## 4. The two exterior boundaries

Continue along subsequences in (2), writing $R=R_3(n)$. For $c=3$ the empty type has exterior count
$$
                        k=R+s+2r+J .                                           \tag{13}
$$
Here $s$ counts sites with two deficit letters and $J$ is the total degree in the reciprocal crossing factors. This is obtained by subtracting total deficit degree from site count. For $c=1$ the corresponding count is
$$
         k=R_1+\sum_{|I|+|J|\ge2} (|I|+|J|-1)n_{IJ}+u ,                        \tag{14}
$$
where $n_{IJ}$ is the occupation of type $(I,J)$ and $u$ is the number of transverse letters contributed by all crossing factors including the mixed ones. A mixed numerator letter pair counts twice. Hence if either $R/M$ or $R_1/M$ has limit greater than $\sqrt2$, both orientations vanish eventually by the minimum cost of the exterior count.

Suppose one of these ratios tends to $\sqrt2$. Take the corresponding $c$. Write $R_c$ for that value before division by $M$. In every contributing list $k\sim R_c$ and $k-R_c=o(M)$. Call a list with no crossing terms a base. The single-letter groups, other than the pure group when $c=1$, are symmetric and are kept as Schur factors of height at most three. All other nonempty groups except the pure one have size $o(M)$ by (13) or (14). In (14) the pure count is at most $d_n=o(a)$, since $R_1>0$ and $p=2a+o(a)$ imply $h_1=a-o(a)$. In both cases the single-letter groups contain a row of length comparable to $a$. For $c=3$, $|\beta_n|\sim a$, and for $c=1$, $h_2+h_3\sim a$. Thus the scalar hypotheses of Section 3 hold.

We compare the old and new orientations first, as in (11). The feasible lists match by the pure count shift. In particular a crossing term already has a difference factor $q^r$ using the pure count before restoration on the new side. To estimate it, restore its $u$ crossing letters to their singleton groups in that orientation, including the pure group for deficit letters at $c=1$. At $c=3$ put $u=J$. This reduces the exterior count by $u$. It stays at least $R_c$, and all the restored groups fit. On the transverse side the crossing representations are bounded by tensor powers of the defining spaces. Pieri assigns them to the enlarged singleton shapes. More explicitly, replace each tensor product of crossing characters by ordered one-box factors with the corresponding numbers of positive and deficit letters. Decompose their product with each singleton shape by paths of box additions. The summed bounding multiplicities are the path counts times the resulting base multiplicities. A coefficient below its bound can be split among these bases in proportion to their bounds, independently of the scalar variable. For fixed restored data the number of reverse paths and choices of crossing terms, including scalar monomials, is at most $C^u$, since the widths of the alphabets are bounded.

The least exponent including (11) of any assigned term exceeds that of its base by at least $u(R_c-C)$. The change in $N$ for the singleton shapes, in $r$ and in the Laurent shifts costs $O(u)$, whereas the exterior exponent gains at least $uR_c$. In particular a base with $K<0$ receives nothing. At bounded $K\ge0$ there are no corrections. For $K\to\infty$ here $K=o(B)$, so on its radius from (8) we have $L=o(M)$. Increasing the exterior order from $j$ to $j+1$ costs
$$
                   \frac{q_0^j-q_0^m}{1-q_0^{j+1}}
                          \le 2e^{-R_c/L},\qquad j\ge R_c ,                    \tag{15}
$$
where $m$ is its alphabet length. The other ratios are bounded by $C^u e^{O(u/L)}$ by (10), (11) and the Laurent shifts. For the integral of the assigned list at the base radius use (9) on its own long row. Its absolute integral thus costs at most a constant times its real mass including $1-q_0$, divided by $L^{3/2}$. This proves an $o(1)$ relative error by summing (15). Each base has nonnegative contribution with its assignments, and has positive contribution when $K\ge0$. For bounded $K$ the exterior and the long singleton group supply the two hooks of length one.

For completeness the minimum base exponent including (11) is attained only with all sites outside the empty type in the singleton groups. At $c=3$ this gives $r=0$, $\tau=\beta_n$, $k=R$. At $c=1$ it gives $r=d_n$, positive singleton shape $(h_2,h_3)$ and $k=R_1$. With $k-R_c=v>0$ at most $3v$ singleton letters have been replaced. Their changes in $N$ and pure count can save only $O(v)$ steps, by containment of the singleton shapes in the prescribed shapes. The exterior factor costs at least $vR_c$ more. The unique minimizing list has multiplicity one. This proves strict comparison for this step precisely from $B_c(n)$ in (3), with difference one at that index.

## 5. Three deficit letters in the interior

It remains to consider subsequences with both ratios in Section 4 tending to limits strictly less than $\sqrt2$, allowing $-\infty$. We prove strict comparison at every such step. First assume
$$
                                h_3\ge a^{0.999}.                               \tag{16}
$$
Use $c=3$. We describe the exact lists and the size of an error we can afford.

Put $d=\beta_n$, $F=f-2$, $m=f-1$, and let $s$ count the exterior sites using two deficit letters. Their character is
$$
           \sum_{\alpha\vdash s,\ \ell(\alpha)\le3}
                         s_{\alpha'}[A_f]\,s_{\bar\alpha}(Y),
                 \qquad \bar\alpha=(s-\alpha_3,s-\alpha_2,s-\alpha_1).
$$
This is exterior Cauchy and $\bigwedge^2 Y=(\det Y)Y^\vee$ in dimension three. Write $c_{\gamma,\tau}^\lambda$ for a Littlewood–Richardson coefficient. Use $r\ge0,\alpha,\tau$ with multiplicity
$$
              c_{\bar\alpha,\tau}^{d-(r^3)},\qquad
        k=n-r-s-|\tau|=R+s+2r,\qquad H_i=\tau_i+3-i .                            \tag{17}
$$
Negative parts mean zero. The exact contribution before $[q^{B-3}]$ is
$$
             (1-q)\,G_f(r)\,s_{\alpha'}[A_f]\,
                             \mathcal D_f(H,k).
$$
To describe $\mathcal D$, put $D_m(H)=s_\tau[A_m]$ with the alternating extension (10), zero for negative $H_i$. Write $T_i$ for the shift $(H,k)\mapsto(H-e_i,k+1)$ where $e_i$ is a coordinate vector. Then
$$
 \mathcal D_f(H,k)=\left(\prod_{i=1}^3 (1+T_i)(1+qT_i)\right)^{-1}
                              D_m(H)e_F(k).                                    \tag{18}
$$
Indeed multiply the pair series by the alternant $\det(Y_i^{3-j})$ and take the coefficient at $Y^H$. Each removed letter in the two inverse series leaves one additional site in the exterior group. This proves (18) by expansion in nonnegative shifts. In particular $k$ in (17) can be negative. The inverse is finite at each $H$, and the expression is alternating in its three coordinates. These facts permit recombination with the other groups by the Schur product rule. The lists match exactly across (5) with $r$ increased by one on the new side.

Here we need an approximation before putting back the two inverse series. On each scalar circle we use a polynomial in the three deficit letters in their place. We will bound the remaining rational function directly on other circles in those letters. Two facts are needed. The first is that the desired coefficient of the positive product is sufficiently large. The second is that the exterior count can be restricted to large values when estimating the error on those circles.

**A choice of radii.**

In this section the site variable is also a variable in the choice of radii. At $q_0=e^{-t}$, before applying any denominator or alternant, allow counts $r,k$, pair counts $l_i$ on $Y_i$ and exterior counts $s_i$ on $\prod_{j\ne i}Y_j$. The constrained monomial mass is
$$
 \begin{aligned}
 W&=G_f(r)e_F(k)\prod_i G_{f-2}(l_i)e_f(s_i),\\
 l_i&=d_i-r-\sum_{j\ne i}s_j,\qquad
              k=R+2r+\sum_i s_i .
 \end{aligned}                                                                  \tag{19}
$$
Use nonnegative real counts with the exterior bounds, interpolating the logarithm of each scalar factor linearly in its count between consecutive integers. Truncate all counts at $2a$ in addition, which is harmless since $n\sim a$. The consecutive ratios for a symmetric and an exterior group are respectively
$$
              \frac{1-q_0^{f+r+1}}{1-q_0^{r+1}},\qquad
              \frac{q_0^k-q_0^F}{1-q_0^{k+1}} .                                \tag{20}
$$
In particular the interpolants are concave with strictly decreasing successive slopes.

Minimize over $t>0$ the convex function
$$
                    (B-3)t+\max\log W .
$$
Denote its minimum by $H_\circ$. The minimizing $t$ has $L=1/t\asymp M$, and $H_\circ\gtrsim M$. Here and below the constants can depend on the limiting ratios.

To see this, first produce integral feasible counts with $k,\sum s_i=O(M)$, $r=o(a)$ and exterior initial cost at most $(1-\eta)B$ for some $\eta>0$. If $R\ge0$, use all $s_i=r=0$. If $R<0$, use $r=\min(d_3,\lceil-R/2\rceil)$ and $s_3=(-R-2r)_+$ with $s_1=s_2=0$. If $s_3>0$, it equals $R_1-4$ and $d_2-r-s_3=h_3+2$. Otherwise $k=0$ or $1$. This proves the claim using both strict inequalities on the limiting ratios.

At $t=1/M$ the objective is $O(M)$ by the partition product bound. At larger $t$ the displayed feasible list gives the lower bound $\eta Bt/2$. It contains a pair count at least a fixed fraction of $a$ since $d_1\gtrsim a$. That Gaussian rectangle has log value at least $c\min(1/t,a)$ for small $t$. Indeed it contains all subsets of the first $\lfloor c'\min(1/t,a)\rfloor$ parts. This also excludes smaller $t$ outside the asserted scale and proves the lower bound on $H_\circ$.

At the minimum choose a maximizing array whose mean scalar degree is $B-3$, allowing an error $O(a)$. The one-sided derivatives of the maximum in $t$ are the extreme slopes of its active functions. This follows by compactness, or by taking the maximum over the finitely many vertices after subdivision into unit boxes. All maximizers lie in a common unit box by strict decrease of the successive count slopes. Changing a count by one changes the mean by $O(a)$ by differentiating (20). These facts give the assertion for every maximizing array.

By the partition bound and the exterior initial powers, any maximizer has $k,s_i=O(M)$ and hence $r=o(a)$. In addition
$$
                               k\ge a^{0.997} .                                 \tag{21}
$$
Suppose otherwise. We have $l_1\gtrsim a$ and $l_2+l_3=h_3+2-k-s_1$. If $s_1\ge h_3/4$, decrease $s_1$ by one and increase $r$ by one. This decreases $l_1$ by one, leaves the other $l_i$ alone and increases $k$ by one. The exterior gain is at least $cM/(k+2)$, the cost from reducing $s_1$ is a multiplier at least $c\min(1,s_1/M)$, and the $l_1$ ratio tends to one. This contradicts maximality. Otherwise one of $l_2,l_3$ is at least $h_3/4$. Decrease that count and $l_1$ by one, increasing the complementary $s_i$ and $k$ by one. The $s_i$ multiplier is bounded below by a positive constant since $s_i=O(M)$. The second decreased count supplies at least $c\min(1,h_3/M)$. Again the gain tends to infinity. The same inequalities with counts rounded by at most two follow from (20) for the interpolants.

**A list with comparable mass.** We can choose $s_i$ increasing and $l_i$ decreasing in $i$, weakly in each case. For example if $d_i\ge d_j$ and $s_i>s_j$, also $l_i>l_j$. Equalizing the $s$ pair while decreasing $l_i$ and increasing $l_j$ by the same amount can only improve both products. The analogous adjustment equalizes reversed $l_i,l_j$. More formally, among maximizers minimize the sum of squares of the six counts. Either violation admits a small adjustment decreasing this sum. Round $s_i,r$ down and use (19) for the remaining counts. The two orders persist since the $d_i$ are integers and $l_i=d_i+s_i-r-\sum_j s_j$. Equation (21) guarantees feasibility. Rounding costs a polynomial factor by (20), and the mean changes by $O(a)$.

Use $\alpha=(s_3,s_2,s_1)$ and $\tau=(l_1,l_2,l_3)$ at these integer counts. They give the top constituent $d-(r^3)=\bar\alpha+\tau$ in (17), of multiplicity one. Replacing the monomial factors by the Schur factors in this list costs at most a polynomial, changing the mean by $O(a)$. For the symmetric group of three rows this follows by dividing (10) by the three individual row products. For the conjugate shape use (7) with the hooks transposed. The numerator of each original row of length $\alpha_i$ now uses exponents $f+i-j$, $1\le j\le\alpha_i$. Compared with the individual columns each string is shifted by at most two. In both cases cancellation leaves boundedly many factors $1-q^j$ or their reciprocals with $1\le j=O(a)$. Their log derivatives are $O(a)$ on the stated radius. The list contains a long row and $O(a)=o(M^{3/2})$, so (8) applies on this radius, also after subtracting the shift $r$ in (12).

**Circles for error bounds.** There are log radii for $z,Y_i$ of size $O(\log a)$ such that, after adding the corresponding linear terms to the log masses of the eight types, the maximizing counts are individually maximizing. Indeed the maximization of the sum of the concave piecewise linear functions subject to the four linear constraints is a linear program after introducing their hypographs. The dual multipliers of the four constraints give these log radii. Equivalently the inequalities between the one-sided slopes and the required slopes have a solution by linear programming duality. All finite slopes in (20) are $O(\log a)$ and the coefficient matrix has fixed integer entries. A solution with this bound exists by taking a vertex in a closed orthant containing a solution and using Cramer's rule.

It follows that after division by the extracted monomial radii and multiplication by $q_0^{-(B-3)}$, each term of the truncated positive product on these circles is bounded by $e^{H_\circ}$. The number of terms in the count indices is polynomial. We allow coordinate perturbations of order $a^{-3}$ in log radii to separate the two possible radial poles per variable by at least $a^{-4}$ from the circles. These change costs by bounded factors. We can also replace the new orientation by the old one at polynomial cost. The change in extracted degrees is bounded and the finite products at a count present on both sides change by at most polynomial factors by (20) and the Gaussian formula. For an additional extreme exterior count use the adjacent endpoint count on the new side. Individual maximizers for the new side are still the reference.

For use on these circles, the replacement of the small initial $Y_i$ circles by the indicated ones in (6) is legitimate **after** extracting $q^{B-3}z^n$ and including the Weyl alternant. At $Y_i=-1$ the product of the factors with and without $Y_i$ leaves only levels at $f-O(1)$. In fact each pair $H_m(zX)E_{m+1}(zXY_i)$ reduces to $1-zXq^m$ and each pair $E_m(zX)H_{m+1}(zXY_i)$ to $1/(1+zXq^m)$. At $Y_i=-1/q$ only level $-1$ remains. The factors $1-Y_j/Y_i$ or $1-Y_i/Y_j$ remove the corresponding denominator in each of the other variables, up to monomials. Move one variable at a time and integrate the residues with the other circles at their current radii. At $-1$ the remaining inverse factors are $1/(1+qY_j)$ and at $-1/q$ they are $1/(1+Y_j)$. In either expansion the degrees in the remaining letters fix their total scalar cost up to $O(a)$ since the site polynomial at count $n$ has degree $O(a)$ in those letters. This holds for residues at their poles as well. The factor $1-q$ cancels the other denominator of the first crossed letter up to a Laurent monomial. Hence the possible scalar powers in these residues are $nf+O(a)$ or $O(a)$, disjoint from $B-3$. The same argument holds in the old orientation. For an enlarged circle one expands the remaining inverse in negative powers if necessary. At each monomial of the finite site coefficient there is only one required exponent of that inverse in each letter.

## 6. Inverting the six factors

Set $k_0=\lceil a^{0.995}\rceil$. We construct an alternating array in $H$ to replace $\mathcal D_f$ in (18), with zero entries for $k<k_0$. The replacement applies to the pair and empty groups before multiplying by the other groups. It can be read as a polynomial after fixing their total site count. In the following lemma $L\asymp M$ may vary between fixed multiples of $M$. A central arc means $|\arg q|\le L^{-7/5}$ on $|q|=e^{-1/L}$.

**Lemma 4.** For every fixed $A>0$ there is such a replacement of the form
$$
                  D_m(H)e_F(k)\,C_f(H,k;q),\qquad k\ge k_0,                      \tag{22}
$$
with $C_f$ symmetric in $H$. Its use in either orientation of (5), after all extractions, has additive error at most $a^{-A}e^{H_\circ}$. The multiplier is analytic in the punctured disk up to the circle in use, with at most a bounded order pole at zero. It is polynomially bounded on the circle. Put $u_i=q^{H_i}$ and $v=q^k$. On the central arc
$$
     C_f(H,k;q)=
               \frac{(1-v)^6}{\prod_i(1-u_i v)^2}
                \big(1+O(|q|^{f-4})+O(a^{-1/2})\big) .                        \tag{23}
$$
The absolute values of the main fraction and of its reciprocal are polynomially bounded there.

**Proof.** Use (10), expanding the Vandermonde in its six monomials. Apart from a common scalar independent of $H,k$, a term has the form
$$
          W_b(H,k)= e_F(k)\prod_i\left( u_i^{b_i}
                      \prod_{j=1}^{D}(1-u_i q^j)\right),\qquad D=m-3=f-4 ,
$$
where $b$ here runs through permutations of $(0,1,2)$ and both factors inside the product over $i$ are included. Set $Z=q^F$ and
$$
                       J(v)=\prod_{j=0}^5(1-vq^{-j}).
$$
Applying $\prod(1+T_i)(1+qT_i)$ to $W_b J(v)g(u,v)$ gives $W_b\mathcal L_b g$, where, for $j=(j_1,j_2,j_3)\in\{0,1,2\}^3$ and $d=\sum j_i$,
$$
 \begin{aligned}
 \mathcal L_b g
  &=\sum_j \prod_i\left(c_{j_i}q^{-b_i j_i}
            \prod_{h=0}^{j_i-1}\frac{1-u_iq^{-h}}{1-u_iq^{D-h}}\right)
           \prod_{h=0}^{d-1}(q^h v-Z)\\
  &\hspace{12mm}\cdot\prod_{h=d-5}^{0}(1-vq^h)
            \ g((u_i q^{-j_i})_i,vq^d),\qquad (c_0,c_1,c_2)=(1,1+q,q).
 \end{aligned}                                                                   \tag{24}
$$
Indeed the exterior ratio has denominators $1-vq,\ldots,1-vq^d$, all canceled by $J(vq^d)$. This formula accounts for the shift of every one of the six inverse factors. At an index past $H_i=0$ the numerator already vanishes. Without the cutoff the ansatz also vanishes at $k=0,\ldots,5$, preventing a spurious term from a shift across $k=-1$.

Keeping $q^D,Z$ as parameters and putting the bounded shifts and powers of $q$ equal to one in (24) gives multiplication by
$$
             D_0=\prod_i\left(1-v+(v-Z)\frac{1-u_i}{1-q^D u_i}\right)^2 .
$$
Take $E=\mathcal L_b-D_0$ and set
$$
           g_b=D_0^{-1}\sum_{j=0}^{N-1}(-E D_0^{-1})^j 1 .                      \tag{25}
$$
The residual $\mathcal L_b g_b-1$ is a signed $N$th power of $E D_0^{-1}$ applied to one. This is a finite identity. We choose $N$ fixed and large after $A$.

Here are the analytic bounds in detail. Put $\ell=a^{-0.006}$. For $k\ge k_0$ one has $|v|\le1-10\ell$ eventually. On $|u_i|\le1+2\ell$, $|v|\le1-6\ell$ each unsquared factor of $D_0$ has numerator
$$
               (1-Z)(1-u_i v)+(Z-q^D)u_i(1-v).
$$
On a central arc $|Z-q^D|\le C |q|^D |1-q|$ and $|1-q|\le a^{-1+o(1)}$. For the full disk we use a slight modification of the definition of $D_0$ to avoid any restrictions on the angular variable. Replace $Z$ by $q^D$ **in $D_0$ only**, using this choice also in $E$ and (25). Thus the unsquared factor is exactly
$$
                        \frac{(1-q^D)(1-u_i v)}{1-q^D u_i}.
$$
The additional difference in $E$ has size $O(|1-q|)$ on the central arc. On the indicated polydiscs $\|D_0^{-1}\|\le C\ell^{-6}$. On nested domains losing a fixed fraction of $\ell/N$ per application, $E$ costs at most $C_N |1-q|/\ell$ by (24) and Cauchy's first derivative estimate. In particular all the bounded shifts stay in the larger domains. The residual is $O_N((C_N |1-q|\ell^{-7})^N)$, and $g_b-D_0^{-1}$ is $O_N(|1-q|\ell^{-13})$ there. Off the central arc the rotations cost no loss of domain and the changes of moduli are $O_N(1/L)$. We get polynomial bounds, with degrees depending on $N$.

After summing with signs, divide by the Vandermonde in $u$. This division costs $O(\ell^{-3})$ in the sup norm after shrinking the radii by $\ell$. Indeed the numerator is alternating by permutation covariance of (24)–(25). Divide successively by the three linear factors using the maximum principle on a circle around one of two nearby arguments, or ordinary division for separated arguments. This proves uniformity even at ties. The leading term after division is $J(v)/D_0$. Since $|1-u_i v|\gtrsim\ell$ and $|1-v|\gtrsim\ell$, the bounds just proved imply (23), with room in the exponent $1/2$. At zero the bounded negative powers in the numerators can give a pole of bounded order depending on $N$. Such a pole is harmless in the multiplier and is canceled in (22) by $q^{\binom k2}$. The denominators after substitution are nonzero throughout the disk by the same radial estimates, with inverse polynomial lower bounds on their moduli. The Vandermonde division gives removable singularities at coincidences and at worst a bounded order pole at zero after the common monomial is removed.

**Error after extraction.** Include the transverse alternant with the pair product. Its coefficient at $Y^H z^{\sum H_i-3+k}$ is $D_m(H)e_F(k)$. Retain total site counts through $n$ or $n-1$ as needed. The shifts in (24) preserve this count. Subtract $P$ times the replacing polynomial from this alternated product. Multiplication by the other groups and division by $P$ now give the exact error on the circles in Section 5. The polynomial itself has no crossed poles.

The residual estimate on the central arc holds before division by the Vandermonde, with arbitrary inverse polynomial accuracy by (25). Each of the six unsigned terms of $D_m$ costs at most a fixed polynomial times the mass in (19) at the shifted counts. Indeed each $Q_{D+H_i}/Q_{H_i}$ with its fixed denominator in (10) is a Gaussian product times at most a fixed number of factors $1-q^j$ or their inverses. Assign the bounded alternant shifts to the monomial radii. All $q$ powers from the Vandermonde are nonnegative apart from a common bounded shift. The $q$ circle bound follows either by these Gaussian polynomials, or by the positive row products with the bounded extra factors. This cost is independent of $N$.

Indices $k<k_0$ and those within six steps of the cutoff have exponentially small mass on the chosen circles. Indeed the exterior count in (21) individually maximizes its tilted factor. The consecutive log slopes of $e_F$ decrease by at least $t$ at each step by (20). Thus the relative cost is at most $\exp(-c a^{1.994}/M)$, up to polynomial factors. This applies also to the old orientation by the comparison of products in Section 5. For the rest of the circle at least one Gaussian or exterior factor has exponential decay as in (9). For clarity, if all four exterior counts are less than $a/10$, a symmetric count must be at least $a/10$. Otherwise an exterior count is at least $a/10$ and is exponentially far from the individually maximizing $O(M)$ count, so the same log slope bound suffices. A large symmetric rectangle has both sides comparable to $a$ and has (9) with the numerator estimate of Lemma 3. Thus the off-arc saving absorbs every fixed polynomial, including those depending on $N$. The inverse $P$ on the perturbed circles costs only a fixed polynomial. Summing over the bounded number of count coordinates proves the claimed additive error.

## 7. The contribution of the large exterior counts

After replacement the lists are again (17) with their nonnegative transverse multiplicities. Indeed the replacement is alternating, hence dividing by the alternant gives a symmetric polynomial with precisely (22) as its Schur coefficients. No projection onto individual weight spaces is used in this last step.

In these lists the empty exterior count is $k\ge k_0$ and the initial exponent for (12) is
$$
                E_0=N(\alpha')+N(\tau)+\binom k2 .
$$
Only $E_0\le B+O_N(1)$ matters, by the bounded pole order of the correction. Thus $s,k=O(M)$ and $r=o(a)$ by (17), and $\tau$ has a long row. The number of lists counting multiplicities is polynomial in $a$, since all color representations have dimension polynomial in $a$ in three letters.

At any $L\asymp M$, the leading factor in (23) varies by a relative $o(1)$ on the central arc. The largest exponent in it is $O(a)$ and the denominators are bounded below by $\ell$. Across the two orientations the fraction is identical. Both errors in (23) are $o(q_0^r)$ since $r=o(a)$, $a/L=O(\log a)$ and $a/L\to\infty$. By (11) the new minus old multiplier, relative to the new product without the correction, is therefore
$$
       q^r\,\frac{(1-q_0^k)^6}{\prod_i(1-q_0^{H_i+k})^2}(1+o(1))                \tag{26}
$$
on that arc, with a polynomial bound on the rest of the circle after division by $q^r$. In particular the indicated positive real factor has an inverse polynomial lower bound. This argument is uniform in $r$, including zero.

Fix a small constant $\delta>0$. For $K\ge\delta B$ use (8) with (26). All these contributions are eventually positive. In particular the rounded list of Section 5 has $K\gtrsim B$ by the mean estimate, and contributes at least $a^{-C}e^{H_\circ}$ for a fixed $C$ independent of the requested precision $A$. Here the factor $q_0^r$ is at least $a^{-o(1)}$. For $K<\delta B$ use $L=\sqrt{\delta B}$ and the inverse hook bound in Section 3. The absolute contribution summed over these lists is at most
$$
                         a^{C_N}\exp(C'\sqrt{\delta}\, M)
$$
for an absolute $C'$ after increasing the polynomial cost. The factor from the remaining initial shift $r=o(a)$ costs at most a polynomial for fixed $\delta$. Choose $\delta$ small enough for this to be negligible since $H_\circ\gtrsim M$. Choose $A>C+1$ in Lemma 4. This proves strict comparison in (5) under (16).

## 8. Two deficit letters and one small column

It remains to prove strict comparison in the interior when $m=h_3<a^{0.999}$. In particular $m=o(M)$. Use $c=2$ and set
$$
      (D_1,D_2)=(n-2-h_2,n-2-h_1),\qquad D_1+D_2=m+2-R=o(a).
$$
Besides the pure group, (6) now has the groups
$$
 \begin{gathered}
     H_{f-1}(z),\quad E_{f-2}(zu),\quad E_f(zuY_1Y_2),\\
     E_f(zY_i),\quad H_{f-1}(zuY_i)\qquad(i=1,2).
 \end{gathered}
$$
The numerator $\prod_i(1-uY_i)$ can be incorporated in the last two symmetric factors by Pieri. Use pure count $r$, occupation $j$ of $E_f(zuY_1Y_2)$, and two partitions $\rho,\sigma$ of length at most two. Their multiplicity is
$$
              c_{\rho,\sigma}^{(D_1-r-j,D_2-r-j)} .
$$
Here $\rho$ includes the numerator, whereas $\sigma$ is the shape supplied by the deficit singletons with their inverse factors. Put
$$
        x=m-j-|\rho|,\qquad W=n-r-j-|\rho|-x-|\sigma| .
$$
Require $x\ge0$. Thus $W\sim a$. Sum over $\pi\subseteq\rho$ such that $\rho/\pi$ is a vertical strip of size $d=0,1,2$. The scalar contribution before extracting $q^{B-2}$ is
$$
    (1-q)G_f(r)e_f(j)
        \sum_\pi (-1)^d s_\pi[A_{f-1}]\,
                    \mathcal L_{n-r-j-|\pi|,f}(x,\sigma),                     \tag{27}
$$
where
$$
 \mathcal L_{N,f}=[z^N u^x s_\sigma(Y)]\,
    \frac{H_{f-1}(z) E_{f-2}(zu)\prod_i E_f(zY_i)}
         {(1+u)(1+u/q)\prod_i(1+Y_i)(1+qY_i)} .                              \tag{28}
$$
In the old orientation the displayed counts and shapes are unchanged except for $r\mapsto r-1$. In particular the index $N$ is unchanged.

We estimate (28) separately for each list. Put $w=N-x-|\sigma|=W+d$ and
$$
      Z_{N,f}(x,\sigma)=G_{f-2}(w)e_{f-2}(x)s_{\sigma'}[A_f] .
$$

**Lemma 5.** On the central arc of any circle with $L\asymp M$ in Lemma 4,
$$
 \begin{aligned}
 \mathcal L_{N,f}
   &= Z_{N,f}\,q^{2(x+|\sigma|+1)}
       \left(1+O(q_0^{a-o(a)})+O(a^{-1+o(1)})\right)\\
   &\hspace{8mm}+O_A(a^{-A}) Z_{N,f}\big|_{q=q_0}.
 \end{aligned}                                                                  \tag{29}
$$
The last bound alone holds off that arc, for any fixed $A$. Here $N\sim a$, $0\le x\le m$ and $|\sigma|=o(a)$.

**Proof.** Multiply by $Y_1-Y_2$. Use exponents
$$
        H=(x,\sigma_1+1,\sigma_2),\quad w=N+1-\sum H_i,\quad
        U_i=q^{H_i},\quad V=q^w,\quad (F_0,F_1,F_2)=(f-2,f,f).
$$
Define
$$
 \begin{aligned}
   \mathcal B&=G_{f-2}(w)\prod_{i=0}^2 e_{F_i}(H_i),\\
   d(U)&=\frac{q(1-q^{f+1})(U_2-U_1)}
                            {(U_1-q^{f+1})(U_2-q^{f+1})}.
 \end{aligned}
$$
The product $\mathcal B d(U)$ equals $Z_{N,f}$ by the two terms of the alternant. In fact $e_F(h-1)/e_F(h)=q(1-q^h)/(q^h-q^{F+1})$. We use this alternant expression also at unordered indices.

Let $T_i$ decrease $H_i$ by one, increasing $w$ by one. Denote the denominator operator in (28) by $P$ and set $\mathcal P=\mathcal B^{-1}P\mathcal B$. Each $T_i$ becomes a shift $U_i\mapsto U_i/q$, $V\mapsto Vq$, preceded by multiplication by
$$
       \frac{q(1-U_i)}{U_i-q^{F_i+1}}
                       \frac{1-q^{f-1}V}{1-qV}.                              \tag{30}
$$
The vanishing numerator at $H_i=0$ gives the zero extension there. Define the multiplication operator
$$
       P_0=\prod_{i=0}^2\left(1+
          \frac{1-U_i}{U_i-q^{F_i+1}}\frac{1-q^{f-1}V}{1-V}\right)^2 .
$$
For fixed positive integer $J$ use
$$
       g=P_0^{-1}\sum_{i=0}^{J-1}
                           \big(-(\mathcal P-P_0)P_0^{-1}\big)^i d .
$$
Use the coefficients $\mathcal B g$ on nonnegative indices at most
$D=\lceil\sqrt{a(M+x+|\sigma|+1)}\rceil=o(a)$ in each coordinate, and zero elsewhere, as a polynomial at fixed $N$.

For these indices $a^{-o(1)}\le |U_i|\le1$ and $|V|\le q_0^{a-o(a)}=o(1)$. On the larger domain with lower radii $q_0^D/2$, upper radii $2$ for $U_i$ and $2q_0^{N+1-3D}$ for $V$, we have
$$
             P_0^{-1}=\prod_i U_i^2\left(1+O(q_0^{a-o(a)})\right).
$$
Indeed after multiplying each unsquared factor of $P_0$ by $U_i$ the numerator and denominator differ by a relative $O(q_0^{a-o(a)})$. On a central arc the difference $\mathcal P-P_0$ costs $a^{-1+o(1)}$ in sup norm between nested domains by (30) and Cauchy's inequality. Use a fixed fraction depending on $J$ of each available radial margin per step. The derivative with respect to $V$ costs the reciprocal of its radius and the shift is proportional to that radius. All factors using inverse $U_i$ cost $a^{o(1)}$. Thus $\mathcal P g-d$ costs $a^{-J+o(1)}$, and $g-P_0^{-1}d$ costs $a^{-1+o(1)}$. The latter estimate holds also after division by $U_2-U_1$ since the expression is alternating and the available margin is at least $a^{-o(1)}$ in those variables. This proves the main term in (29), including its relative error, for the proposed polynomial. On the entire circle the coefficients multiplying $\mathcal B$ cost at most $a^{o(1)}$ for fixed $J$, since rotations preserve the annuli.

**Coefficient error.** Choose a positive radius $Z_{\ast}$ such that $G_{f-2}(w)Z_{\ast}^w$ is maximal at the desired $w$. Choose the radii $R_i$ for $u,Y_1,Y_2$ so that each $e_{F_i}(H_i)(Z_{\ast}R_i)^{H_i}$ is maximal at its desired count. These choices are available by (20), evaluated at $q_0$. At count zero take half the reciprocal of the first ratio. We have $Z_{\ast}\sim1$, $R_0=O((x+1)/M)=o(1)$, and the radii and their reciprocals are polynomially bounded. Perturb as in Section 5 to separate the circles from the poles. For any nonnegative indices at the same total $N$ the weighted real product $\mathcal B$ is then at most a constant times the desired weighted product. At the desired indices $|d(U)|$ at $q_0$ has an inverse polynomial lower bound by $H_1-H_2\ge1$.

At fixed $N$, subtract $P$ times the proposed polynomial from the alternated numerator in (28) and divide by $P$. On the indicated circles the reciprocal costs only a polynomial. Through index $D$ in each coordinate the residual estimate just proved applies, at a polynomial cost independent of $J$ for passage from the desired real product to $Z_{N,f}$ and summation over the indices. Beyond that range, including all terms affected by the upper cutoff, an exterior count differs from its maximizing count by at least $D/2$ for large $a$. By (20) its cost is at most $\exp(-c D^2/L)$ up to polynomial factors. This estimate applies to the unsigned numerator as well, using its two separate alternant terms and their bounded shifts of indices. Off the central arc the retained entries and the corresponding numerator terms all have $w\sim a$, so (9) for the long rectangle absorbs every polynomial. This bounds the error on the chosen circles as in (29) by taking $J$ sufficiently large.

It remains to justify the move to those circles. Only the $Y$ circles can cross poles. At $Y_i=-1$ or $-1/q$ the two factors $H_{f-1}(z)E_f(zY_i)$ reduce respectively to $1-zq^{f-1}$ or $1-z/q$. Thus the other $E_f(zY_j)$ must have count at least $N-x-1\sim a$ after extraction of $u^x$. The poles may be crossed successively, leaving the other variable either on its final circle or on a small initial circle, say of radius $1/2$. The inverse factors there and the residue of the crossed pair have at most polynomial cost. By (20), $\log^+ R_j=o(a/L)$ and $H_i\log^+(1/R_i)=O(L+\log a)$ for every target coordinate. Indeed for a positive count $h$ the radius is bounded below by a constant times $\min(h/L,1)$ and above by $C e^{h/L}$. Thus the cost of the powers of the radii, including extraction, is $\exp(o(a^2/L))$. The large exterior factor costs at most $\exp(-c a^2/L+O(a))$ by its initial exponent and the binomial bound at one, with zero allowed outside the alphabet. The other coefficients cost at most $\exp(O(a))$ apart from the indicated radii. Since $Z_{N,f}$ at $q_0$ is at least $\exp(-o(a^2/L))$ by (7) and its initial monomial, these residues are negligible even at arbitrary inverse polynomial precision. This completes the proof of Lemma 5.

## 9. Comparison in the small column range

Use as base in (27) the term $d=0$ with $Z_{N,f}$ in place of $\mathcal L_{N,f}$. Its initial exponent before (11) is
$$
               E_0=\binom j2+N(\rho)+\binom x2+N(\sigma') .
$$
For a nonempty vertical strip the ratio $s_\pi[A_{f-1}]/s_\rho[A_{f-1}]$ at $q_0$ is $O(m/L)$ by (10), uniformly on radii $L\asymp M$. The ratio contributed by $w=W+d$ instead of $W$ is bounded by (20). These estimates also apply on the old side relative to the real new base, by (11) and the finite alphabet bounds. By Lemma 5 and (9) on the long rectangle their total integral costs at most
$$
        O(m/L)\,q_0^{-(B-2)}(1-q_0)
                       G_f(r)e_f(j)s_\rho[A_{f-1}] Z_{n-r-j-|\rho|,f}
                       \, L^{-3/2}                                             \tag{31}
$$
at real $q_0$, including the arbitrary precision errors. When $m=0$ there is no such strip.

For $K=B-2-E_0-r\ge\delta B$ choose the radius by (8) for the new base. The principal factor $q^{2(x+|\sigma|+1)}$ is the same in both orientations. Its central value is $q_0^{2(x+|\sigma|+1)}(1+o(1))$, of magnitude $a^{-o(1)}$. The relative errors in (29) are $o(q_0^r)$. Consequently subtraction as in (11) and (8) give a positive equivalent for the difference, namely (8) for the new base after removal of $q^{E_0}$, multiplied by $q_0^{2(x+|\sigma|+1)}$. The additive errors in (29) are negligible by taking $A$ large, as is (31) since $m/L\le a^{-0.001+o(1)}$ and $q_0^r=a^{-o(1)}$.

There is at least one such term with $K\gtrsim B$. Take $r=D_2$, $j=0$, $\rho=0$, $\sigma=(D_1-D_2,0)$ and $x=m$. Here $D_1-D_2=R_1+m-2$, so the strict upper limit on $R_1/M$ and $m=o(M)$ give the assertion. The contribution is at least $\exp(cM)$ for some $c>0$. For all $K<\delta B$ take $L=\sqrt{\delta B}$ and use (29), (31) and the partition bound. Even if $E_0>B$ the same upper estimate applies, as (29) used the whole real base including its initial exponent. Summed over the polynomially many lists this costs at most $a^C\exp(C'\sqrt\delta\, M)$ with $C'$ independent of $\delta$. Taking $\delta$ small proves strict comparison also in this range of column heights.

## 10. From individual steps to the two thresholds

Choose any sequence in (2) and pass to subsequences so that $R_1/M$ has an extended limit. If the limit is below $\sqrt2$, examine $R_3(b)/M$ first. A limit above $\sqrt2$ gives zero at all steps. At limit $\sqrt2$, Section 4 applies to each step with this limit and steps with larger limit vanish. The minimum of $B_3(n)$ on this interval occurs uniquely at $b$ since advancing $n$ adds three to $N(\beta_n)$ and reduces $R_3$ by two. If the limit at $b$ is below $\sqrt2$, the step at $b$ is strictly positive by Sections 5–9. Every other step is nonnegative by the same alternatives at that step.

If $R_1/M$ tends to $\sqrt2$ or more, $R_3(n)/M$ stays strictly below $\sqrt2$ by the upper bound on their sum. Section 4 gives the comparison at every step, now with $B_1(n)$ strictly increasing in $n$. For a limit above $\sqrt2$ both sides vanish. For a limit equal to $\sqrt2$ the earliest threshold occurs uniquely at $a+1$.

In these arguments a failure of any uniform step conclusion would give a sequence of offending indices with convergent extended ratios, which has just been excluded. A threshold with ratio strictly below $\sqrt2$ is eventually smaller than $B$ by a fixed fraction of $B$, since its other terms are $O(a)$. Thus (5) proves (4), including the value one at the threshold. The reduction in Section 1 gives (1).

**Limitation.** The proof uses three letters in two specific ways. A site with more than two positive letters must be exterior, and with three deficits all two-letter exterior types form the dual of the defining representation up to determinant. At width four a site with four positive letters is symmetric and can be repeated at level zero. The initial support argument imposing $p\le 2a+o(a)$ no longer follows. This leaves the unrestricted comparison open.

## 11. A finite family with more than two boxes per factor

The next calculation needs only (6), with no asymptotic inputs. Write $Q_\infty=\prod_{i\ge1}(1-q^i)$ and interpret coefficients of negative index as zero.

**Theorem 6.** Take integers $t\ge4$, $a\ge3t+6$ and $b=a+1$. Use
$$
        \nu'=(a-2,a-2,t),\qquad
        B_T=6+\binom t2,\qquad B_S=3+\binom{t+2}2 .
$$
Thus $p=2a+t-4$, strictly above $2a$ for $t>4$. Both multiplicities are zero for $3\le B<B_T$. For $B=B_T+i$, $0\le i\le2t-2$, one has
$$
 \begin{aligned}
    S&={\bf1}_{B=B_S},\\
    T&=[q^i]\frac{1}{(1-q^2)Q_tQ_\infty}
             +[q^{i+3-t}]\frac{1}{Q_\infty^2}.
 \end{aligned}                                                                  \tag{32}
$$
In particular the inequality is strict throughout this interval. For example at $a=30$, $t=8$, the first positive target occurs at $B=34$ and at $B=48$ the two multiplicities are $1$ and $4792$.

**Proof.** Use $c=3$. On the source side (13) gives $k\ge t+2$, and equality requires all remaining sites to have a single deficit. Their shape is $(a-2-t)$ and the initial coefficient is one. This gives the stated $S$.

On the target side write $A=a-1-t$ and $\beta=(A,1,1)$. The new empty exterior count is $k=t+v$ with $v=s+2r+J$ as in (13). Relative to $\binom t2$ the available scalar index is at most $2t+1$. Thus only $v=0,1,2$ occur. For $v=0$ the series is
$$
           (1-q)e_{a-2}(t)\,s_{(A,1,1)}[A_{a-1}].
$$
After removing $q^{\binom t2+3}$ its coefficients through $2t-2$ are those of the first series of (32). Indeed the hooks are $A+2$, the integers from $1$ to $A-1$, and $2,1$. By $a\ge3t+6$ the finite numerators and the long hook are all beyond the required indices.

For $v=1$ the additional initial cost is $t$. Use $[m]_q=A_m$ as a scalar and evaluate the following Schur functions on the alphabet $A_{a-1}$. After removing $(1-q)e_{a-2}(t+1)$ the expression is
$$
 \begin{aligned}
      &[a]_q(s_{(A)}+s_{(A-1,1)})
             -(1+q)(s_{(A,1)}+s_{(A-1,1,1)})\\
       &\qquad=\left([a]_q[a-1]_q-(1+q)s_{(1,1)}\right)s_{(A-1)}\\
       &\qquad=(1+q^{a-1})[a-1]_q\,s_{(A-1)} .
 \end{aligned}
$$
The first line removes a vertical pair for $s=1$ or a single box for $J=1$. The next line uses Pieri, and the last uses $(1+q)s_{(1,1)}=q[a-1]_q[a-2]_q$. After restoring the two factors and removing the exterior initial exponent, through degree $t+1$ this gives $1/Q_\infty^2$ as asserted.

For $v=2$ only the lowest coefficient can occur. The four possibilities $(r,s,J)$ contribute as follows.

* $(1,0,0)$ gives $1$ by removing a determinant.
* $(0,2,0)$ gives $1$ since the two exterior pairs at level zero supply $(2,1,1)$ and the remaining row has length $A-2$.
* $(0,1,1)$ gives $-2$ since removing a vertical pair and then a single box gives two paths to $(A-1)$.
* $(0,0,2)$ gives zero since the two crossings at level zero supply a horizontal strip and $\beta/(A)$ is vertical.

These sum to zero. The first summand in (32) is positive for every $i\ge0$ and exceeds one for $i\ge2$. This proves all the assertions. For instance taking $t=\lfloor a/\sqrt{\log a}\rfloor$ for sufficiently large $a$ gives examples in (2) with $S>0$ at $B_S$.
