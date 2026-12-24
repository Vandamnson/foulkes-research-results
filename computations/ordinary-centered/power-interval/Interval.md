# An interval of power width in the ordinary Foulkes comparison

Research draft of 23 December 2026. Work in characteristic zero. Both this argument and the project estimates on which it depends await independent mathematical review.

## 1. Result

Append zeros to a partition $\lambda\vdash ab$ and put
$$
  S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad x_+=\max(x,0).
$$
For integers $k\ge3$ and $d\ge0$ let
$$
   D_{k,d}=\min_{r\in\mathbb Z_{\ge0}}
         \sum_{i=k+1}^{a}\big((r-\lambda_i)_++(\lambda_i-r-d)_+\big).
$$
Thus $D_{k,d}$ measures the total distance from one interval of length $d$ below the first $k$ rows, through row $a$.

**Theorem 1.** For every fixed $k\ge3$ and $\sigma>0$ there exist $\eta>0$ and $a_0$ such that for all $b\ge a\ge a_0$,
$$
      \boxed{\qquad D_{k,\lfloor a^\eta\rfloor}\le a^{1-\sigma}
                           \quad\Longrightarrow\quad S\le T .\qquad}          \tag{1}
$$
The starting length of the interval can vary with the partition. In particular for each $k$ there is a positive exponent $\eta_k$ such that
$$
             \boxed{\qquad \lambda_{k+1}\le a^{\eta_k}
                            \quad\Longrightarrow\quad S\le T \qquad}
$$
eventually, uniformly for $b\ge a$. Take $\sigma=1/10$ and $r=0$. The first $k$ rows are unrestricted. [The quantitative supplement](Quantitative.md#1-a-quantitative-version) gives the explicit choice $\eta_k=1/(10^{13}(k+1))$ and a trade between width and exceptional area. The onset is unknown. The unrestricted ordinary conjecture remains open.

### 1.1. The two changes of scale

The [preceding draft](../growing-interval/Interval.md), denoted G, allows width a small multiple of $\log a$. Its moving interval requires a gap restriction. The [earlier fixed-width theorem](../leading-interval/Interval.md), denoted L, permits larger exceptional areas. Here we show that on any hypothetical sequence of failures the width in (1) cannot be $a^{o(1)}$. This proves the existence of a positive exponent by contradiction. Throughout, factors $a^{o(1)}$ may grow faster than any fixed power of $\log a$.

Two issues arise even for a width of $(\log a)^2$.

* Discarding short columns may leave a diagram of area larger than the shortest retained height. Taking absolute values in the entire logarithm of the correction can then give a divergent bound. We transpose the two small diagrams. This converts the problematic roots to elementary factors. [The two-alphabet estimate](Small.md) treats the interaction between these factors and the site product by mixed differences.
* There are exponentially many subsets of the retained columns. Only a small number can have symmetric factors close to a pole. We partition the column variables into groups, select **whole orbits** of those subsets, and expand just the selected factors. The groups keep the required character coefficients nonnegative at ties. The remaining factors participate in the same stationary integral.

We refer to the [three-row paper](../ternary-interval/Interval.md) as I. The following proof gives the estimates needed to use the identities in G at the new ranks. All constants may depend on the fixed ranks and the chosen sequence. Write $\lesssim$ for an upper bound up to a constant and $\asymp$ for the two-sided relation. Logarithms are natural.

## 2. Reduction and choice of columns

If (1) fails, take $\eta$ tending to zero and arbitrarily large failures for each exponent. This gives a sequence with $a\to\infty$, $S>T$, and intervals $[r,r+d]$ of integer widths $d$ with
$$
                   1+d=a^{o(1)},\qquad D_{k,d}\le a^{1-\sigma}.
$$
Choose $r$ realizing the minimum. We can decrease $\sigma$ to at most $1/10$. Take $b>a$ and $\ell(\lambda)\le a$ by diagonal equality and Pieri. Put
$$
  g=b-a,\quad B=\lambda_2,\quad q=\lambda_3,\quad
  R=a^2/B,\quad M=1+\log R,\quad \Lambda=\log a.
$$
The one-row shape gives equality. As in [G Section 2](../growing-interval/Interval.md#2-a-sequence-of-failures),
$$
 \begin{gathered}
       g=o(a),\quad \lambda_1\sim a^2,\quad
       R\to\infty,\quad R\lesssim\Lambda^2,\quad
       a/M\lesssim q\lesssim aR^2,\qquad r\lesssim a^{4/5}\Lambda^5 .
                                                                            \tag{2}
 \end{gathered}
$$
Indeed the relative gap, quadratic second row and full column estimates there give $g=o(a)$, $R\to\infty$, $\lambda_a<6g$. Hence $r\le\lambda_a+a^{1-\sigma}=o(a)$. The area below row two is at most $(k-2)q+a(r+d)+a^{1-\sigma}=o(a^2)$ and at least $(a-k)r-a^{1-\sigma}$. The first-row, redistribution, third-row and variation estimates cited in G then apply unchanged.

### 2.1. Allowing every gap

There is also an estimate
$$
                               gr\lesssim a(1+\Lambda^8).                     \tag{3}
$$
Use [the variation theorem](../thin-classes/Thin.md#1-the-comparison) with two leading rows and exponent $1/2$. Its lower list runs from row three through row $b$, and $Z\lesssim R^2$. By the linear difference term in its variance formula the sum of differences over ordered pairs of indices $i<j$ in the list is $O(a^2R^4)$. Pairs with $k<i\le a<j\le b$ alone give at least $g((a-k)r-a^{1-\sigma})$. This proves (3).

Pass to a subsequence on which $\log(1+r)/\log a$ has a limit. If it is zero, enlarge the interval to $[0,r+d]$, relabel $r=0$ and keep the same upper bound on the distance. The new width is still $a^{o(1)}$ in the sense above. Otherwise (3) gives $g\le a^{1-\sigma_1}$ for some fixed $\sigma_1>0$. Thus after decreasing $\sigma$ again if necessary,
$$
              r=0\quad\text{or}\quad g\le a^{1-\sigma}.                       \tag{4}
$$
Only a bound along the selected sequence is needed here.

Divide $g$ into $\lceil g/((r+1)R^2)\rceil$ positive drops $e$, as evenly as possible. Use the steps $(n-1,f+e)\to(n,f)$ starting at $(a,b)$ and ending at inner degree $a$, holding all parts after the first fixed. We have $f\ge a$, $n,f\sim a$ and
$$
         e\lesssim(r+1)R^2,\qquad n-a=o(a/R),\qquad
                         (n-a)r\lesssim a^{1-\sigma}.                          \tag{5}
$$
For the last inequality use (4), $r\lesssim a^{4/5}\Lambda^5$ and $\sigma\le1/10$. The first part stays legal by (2). The remaining outer increases to $b$ at inner degree $a$ are injective by multiplication by pure highest vectors. Thus some step has strictly decreasing multiplicity. Choose such a step for each failure.

At any fixed rank $3\le t\le k$ use the margin in [L Theorem 2](../leading-interval/Interval.md#5-a-separate-criterion-at-an-odd-width). For a constant $\rho>0$ common to the finitely many ranks and every positive odd integer $j$ we have
$$
 \begin{aligned}
   n-\sum_{i=t+1}^n|\lambda_i-j|&\le(1-\rho)\mathcal C_t,\\
   \mathcal C_t&=\min_{\pi>0}\left(\sum_{i=2}^t\pi_i\lambda_i+
                  \sum_{u\in\mathbb Z_{\ge0}^{t-1}}(1-\pi\cdot u)_+\right).
 \end{aligned}                                                               \tag{6}
$$
Indeed the left side is its value at $a$ minus $(j-1)(n-a)$.

### 2.2. A cutoff between the leading lengths

Pass to limits of $\log(1+\lambda_i)/\log a$ for $3\le i\le k$. Fix
$$
        0<\delta<\min(10^{-4},\sigma/10),\qquad U_*=a^{1-\delta},
$$
so that $1-\delta$ differs from each of these limits. Then there is a fixed $0<\epsilon<\delta/10$ and a rank $3\le t\le k$ with
$$
       \lambda_i\ge U_* a^{4\epsilon}\quad(3\le i\le t),\qquad
       \lambda_i\le U_* a^{-4\epsilon}\quad(t<i\le k).                        \tag{7}
$$
The lower bound on $q$ in (2) ensures $t\ge3$. In bounds below we may shrink $\epsilon$ finitely many times. We write $H=\delta\log a$, so $U_*=a e^{-H}$.

Consider columns $r+1,\ldots,r+d$ below row $t$. For a column of height $u$ there, use the smaller count $\min(u,n-u)$. Take a cutoff $h_*\in[U_*,2U_*]$ at distance at least $U_*/(4(d+1))$ from every smaller count. This is possible by interval lengths. Write $\tau=1/(20(d+1))=a^{-o(1)}$. Include the initial columns with $n-u<h_*$ in the base, now $c$. Discard final columns with $u<h_*$. The retained $m\le d$ columns have heights $h_1\ge\cdots\ge h_m$ with
$$
   \min(h_j,n-h_j)\ge(1+\tau)h_*,\qquad
                c\le r+d\le a^{4/5+o(1)}.                                      \tag{8}
$$
Let $\gamma$ be the positive excesses above $c+m$ below row $t$ through row $n$, and $\xi$ the positive deficits from $c$ in reverse order there. Write $\xi_-$ for the old shape, obtained by deleting an initial row of length $c$ when $c>0$. Then with $D=|\gamma|+|\xi|$,
$$
 \begin{gathered}
       D\le U_* a^{o(1)},\qquad
       \max(\ell(\gamma),\ell(\xi))\le(1-\tau)h_*,\\
                    \max(\gamma_1,\xi_1)\le U_*a^{-3\epsilon}.                \tag{9}
 \end{gathered}
$$
Missing parts are zero. Indeed each discarded or absorbed column costs $O(U_*)$ in area. The original excess, the extra deficit in (5) and the dropped leading rows fit by (7). If there is a discarded column, the first one bounds $\ell(\gamma)$. Otherwise use the original excess area and at most $k$ dropped rows. If there is an absorbed column, the last one bounds $\ell(\xi)$ by its missing count. Otherwise use the initial deficit area, (5), and at most $k$ dropped rows. In both cases the cutoff gap gives (9). The upper bound on $\gamma_1$ uses (7) and the original excess area. That on $\xi_1$ uses $\xi_1\le c$. These bounds hold for both endpoints.

A distinction from G is that $D$ can now exceed $h_*$. It can never exceed $a^{1-\delta+o(1)}$.

## 3. The coefficient and its radii

### 3.1. Products

Put $F=f-c$, $M_i=\lambda_i-c$ for $2\le i\le t$, $x_1=1$, $x_2=x$, $\mathcal T=(1,x,x_3,\ldots,x_t)$. For $I\subseteq[m]$ let $z_I=z\prod_{j\in I}y_j$ and $\varepsilon_I=(-1)^{c+|I|}$. The subset is symmetric when $\varepsilon_I=1$ and exterior otherwise. Use nonnegative scalar exponents $u=(u_2,\ldots,u_t)$, writing $x^u=\prod x_i^{u_i}$. The site product and the leading factors are
$$
 \begin{aligned}
     P_F&=\prod_{I\subseteq[m]}\prod_{|u|\le F-|I|}
                           (1-\varepsilon_I z_I x^u)^{-\varepsilon_I},\\
     \Delta&=\prod_{1\le i<j\le t}(1-x_j/x_i),\qquad
     C(y)=\prod_{j=1}^m\prod_{v\in\mathcal T}(1+y_j/v)^{-1}.
 \end{aligned}
$$
Define $B_F$ as in [G Section 3](../growing-interval/Interval.md#3-the-products-and-the-real-point), with the two auxiliary alphabets $P,Q$ for $\gamma,\xi$. We recall the full expression to fix both signs. Use the coefficient of $s_\gamma(P)s_\xi(Q)$ in
$$
 \begin{aligned}
   &\prod_{p\in P,\,v\in\mathcal T}(1-p/v)
    \prod_{q'\in Q,\,v\in\mathcal T}(1-q'v)\prod_{p,q'}(1-pq')\\
   &\quad\cdot\prod_{j=1}^m\left(\prod_{p\in P}(1+p/y_j)^{-1}
                           \prod_{q'\in Q}(1+y_jq')^{-1}\right)\\
   &\quad\cdot\prod_{i+l>0}\prod_{v'\in h_i[P]h_l[Q]}\prod_I
              \prod_{|u|\le F-|I|+l-i}(1-\varepsilon_I z_I x^u v')^{-\varepsilon_I}.
 \end{aligned}
$$
The last line uses monomials with multiplicity. Truncate in the two alphabets through combined degree $D$.

Use $M_\bullet=(M_2,\ldots,M_t)$ for the scalar vector, and similarly for the shifted entries below. The new multiplicity in the selected step is
$$
                  [x^{M_\bullet} z^n s_h(y)]\,\Delta C(y)P_F B_F .                     \tag{10}
$$
The old multiplicity uses $F+e,n-1,\xi_-$, with $B^-_{F+e}$ denoting its small coefficient. This is [G (8)](../growing-interval/Interval.md#3-the-products-and-the-real-point) at the finite number $m$ of columns. The pole cancellation used to move the integration circles remains valid since $h_j\ge U_*\gg m+t$, and every leading target tends to infinity. In particular after restoring homogeneous scalar letters the exponent in a crossed letter is at most $-h_j+O(m+t)$ in that residue by [I Lemma 3](../ternary-interval/Interval.md#3-the-exact-coefficient).

Use $M'_2=M_2$, $M'_i=M_i+t-i$ for $i\ge3$. This shift comes from factoring $\Delta$ into the polynomial alternant on $x_3,\ldots,x_t$, the corresponding negative staircase monomial and
$$
                    \Delta_0=(1-x)\prod_{i=3}^t(1-x_i)(1-x_i/x).
$$
Use log coordinates $x=e^{-\alpha}$, $s=a\alpha$, $x_i=e^{-\beta_i}$ for $i\ge3$, $z=e^w$, $y_j=e^{v_j}$. Put $\beta_2=\alpha$. We take derivatives in $s,\beta_3,\ldots,\beta_t,w,v_1,\ldots,v_m$ unless specified otherwise.

### 3.2. The real minimum

First take the stationary point $p_0$ of the log of
$$
                     x^{-M'_\bullet} z^{-n} y^{-h}P_F .                               \tag{11}
$$
Use the real domain $\beta_i\ge0$ with $z_I<1$ for every symmetric subset. As in [G, real estimates](../growing-interval/Radii.md), define
$$
 \begin{gathered}
  I_0=\{j:v_j>0\},\quad W=\max(0,\log z_{I_0}),\quad
  A=\sum_I z_I,\quad X=1/\alpha,\quad U=(1+W)X,\quad Y_i=(1-e^{-\beta_i})^{-1},\\
                 b_j=n-h_j\ \ (j\in I_0),\qquad b_j=h_j\ \ (j\notin I_0).
 \end{gathered}
$$
Here and below $U$ differs from the column cutoff $U_*$. The mean count at a site of monomial weight $u'$ is $u'/(1-\varepsilon_I u')$. Write $n_I$ for the total at a subset. Let $N_T$ denote the mean count outside **all** symmetric factors with zero exponents after axis two, whether expanded later or not.

**Lemma 2.** The minimum in (11) exists and is unique, with all scalar prices positive, $\beta_i$ increasing weakly and $v_j$ decreasing weakly. At that point
$$
 \begin{gathered}
       W=o(\Lambda),\quad \sqrt R\lesssim a/U\lesssim R,\quad
       R^{-C}\lesssim\beta_3\le W+\log(CM),\quad
                    \prod_{i\ge3}Y_i\lesssim R^C,\\
       e^W R^{-C}\lesssim A\lesssim e^W(1+W)R,\qquad
             \max_{i\ge3,j}\{e^{\beta_i},e^{|v_j|}\}\le a^{\delta+o(1)},\\
             N_T\gtrsim a/R,\qquad
                  \alpha N_T\gtrsim(1+W)R^{1/10}.                             \tag{12}
 \end{gathered}
$$
The maximum is a bound on the separate lists, including when $m=0$.

**Proof.** We give the changes for the new range. For a maximizing exterior subset the initial segment of the same size minimizes the sum of the $b_j$ at that cardinality. At odd $j=c+|I_0|$ the distance identity and (6) give
$$
                   n-\sum b_j\le(1-\rho)\mathcal C_t+D .
$$
We have $D=o(a/R)$, $\mathcal C_t\ge\sqrt{2B}$ and $M'_i\sim\lambda_i$ by (2),(7)–(9). Thus the coercivity proof of [G, real estimates Section 1](../growing-interval/Radii.md#1-a-real-minimum) applies. In particular truncating the positive parts at the maximizing cap costs $O(B/a)=o(\mathcal C_t)$ by raising all smaller prices to $1/(F-|I_0|)$. The argument gives strict convexity, ordering and positivity of the scalar prices by the count equation and the zero-price directional derivative. All caps are asymptotic to $a$.

The conditional bounds in [G, real estimates Section 2](../growing-interval/Radii.md#2-occupation-and-scale-bounds) give $U\gtrsim a/R$, $e^{\beta_i}\lesssim e^W a/U_*$ and $\beta_3\le W+\log(CM)$. The proof for a nonpositive maximum there uses the total $A$ throughout and applies verbatim. For a positive maximum, the axis-two moment at $I_0$ gives $U\lesssim\sqrt B=o(a)$. By counting a box, with $V_i=(1+W)/\beta_i$ and $n_*=n_{I_0}$,
$$
                    n_*\gtrsim U\prod_{i\ge3}(1+V_i),\qquad V_i\lesssim R.   \tag{13}
$$

We prove $W=o(\Lambda)$ directly. Otherwise take $W\gtrsim\Lambda$. Flipping one bit gives a symmetric subset, so every $|v_j|\ge W$. At distance $l\ge1$ from $I_0$ a fugacity is at most $\exp(-(l-1)W)$. Since $\log(m+1)=o(\Lambda)$, the total at distance at least two, weighted by distance, is $o(1)$ in fugacity. Its count is $o(n_*)$ by geometric summation and (13), also with the distance multiplier. The distance-one subsets have zero coefficient in the identity
$$
               n-\sum b_j=\sum_I (1-|I\mathbin{\triangle}I_0|)n_I .
$$
Consequently $n-\sum b_j=n_*+o(n_*)$.

At prices $\pi_i=\beta_i/W$ all positive parts defining $\mathcal C_t$ fit the maximizing cap, since $U=o(a)$ and $\beta_i\ge\alpha$. The difference between the price of its occupied exponents plus these positive parts and $n_*$ equals
$$
            \frac1W\sum_{|u|\le F-|I_0|}
                    \frac{|W-\beta\cdot u|}{1+\exp(|W-\beta\cdot u|)}
                              =o(n_*).
$$
Indeed each strip $|W-\beta\cdot u|\le l+1$ contains at most
$C(1+(l+1)/\alpha)(l+1)^{t-2}\prod_{i\ge3}(1+V_i)$ points. Summing the exponentially weighted strips gives $O(n_*(1/W^2+1/(UW)))$ without assuming $\alpha$ small. Each other subset has fugacity at most one. On each axis its conditional mean exponent is at most $C/\beta_i$, so their total price is $O(a/W)$. Replacing $M'_i$ by the original budgets changes the price by $o(n_*)$, using $\beta_i\le W+O(\Lambda)$, $c\le a^{4/5+o(1)}$ and (13). Thus
$$
                       \mathcal C_t\le(1+o(1))n_*+O(a/W).
$$
The fixed margin above forces $n_*\lesssim a/W$.

The same conditional estimate, with $C(1+W)/\beta_i$ for the maximizing subset, now gives
$$
              B\lesssim a/\alpha,\qquad q\lesssim a/\beta_3 .
$$
Thus $U\gtrsim aW/R$ and $V_3\gtrsim W/M$. By (13) we obtain $W^3\lesssim RM$, contradicting $W\gtrsim\Lambda$ by (2).

It follows that $X=a^{1+o(1)}$ and $\alpha=o(1)$. The remaining estimates in [G, real estimates Sections 2.3 and 3](../growing-interval/Radii.md#23-uniform-consequences) use only the scalar budgets, the total fugacity, and the opposite-side counts. For example the subsets opposite to $I_0$ on bit $j$ have total fugacity $A/(1+e^{|v_j|})$. If $|v_j|>W+1$ their means are at most twice their monomial weights, giving $U_*\le b_j\lesssim A X e^{-|v_j|}\prod Y_i$. For $N_T$ use the full maximizing subset when $W>0$ and sites with positive third exponent otherwise, exactly as in G. This gives (12). $\square$

## 4. Selecting the factors to expand

At $p_0$ divide the ordered $v_j$ into consecutive groups, joining across adjacent gaps smaller than
$$
                       \omega_0=\frac1{(m+1)^3\Lambda^2}.
$$
Use the product of the permutation groups on the groups of columns. An orbit of subsets consists of all subsets with fixed counts in each group. The log fugacities in one orbit differ by at most $m^2\omega_0=o(1)$.

Select each symmetric orbit containing a subset with $z_I\ge e^{-1}$ at $p_0$. If $c=0$ also select the empty subset. Let $\mathcal J$ be the selected orbits. For $J\in\mathcal J$ let $k_J=|J|$, $j_J=|I|$ for $I\in J$. Then
$$
                        \sum_{J\in\mathcal J} k_J
                               \lesssim 1+(1+W)R=a^{o(1)} .                  \tag{14}
$$
Indeed each selected fugacity except possibly the empty one is at least $e^{-2}$ and less than one. Its sites on axis two alone contribute at least a constant times $X$ to the count. Use $n\sim a$ and (12). We do not use a bound of order $2^m$.

Separate the factors
$$
       K_L(u)=\prod_{j=0}^L(1-u x^j)^{-1},\qquad
       P_F=T_F\prod_{J\in\mathcal J}\prod_{I\in J} K_{F-j_J}(z_I).
$$
Thus $T_F$ keeps all exterior factors, all sites with an exponent on any scalar axis after two, and **all** sites of the unselected symmetric subsets. Use the same selection at the other endpoint. The count $\partial_w\log T_F(p_0)$ is at least $N_T$. Each unselected symmetric subset has log fugacity below $-1$ at $p_0$.

### 4.1. Bounds on the remaining sites

From here on an analytic neighborhood of subpower radius means a complex neighborhood of radius $a^{-o(1)}$, which can be decreased by further such factors. On this scale around $p_0$, $\log T_F$ is analytic and all its fixed positive order derivatives have norm at most $a^{1+o(1)}$. Symmetric weights in this product have a gap at least a constant times $\min(1,\beta_3)$ from one at $p_0$. Exterior weights of modulus at least $1/2$ throughout this argument have $\sum_{i\ge3}u_i=O((1+W)R^C)$, so a subpower radius keeps their arguments small. The summed absolute monomial weights are at most $a^{1+o(1)}$ by (12) and the geometric series. These bounds give the assertion by Cauchy's estimate. They apply also at cap $F+e$.

Use the changed coordinate $w_0=w+\sum_{j\in I_0}v_j$ with $I_0$ fixed at $p_0$. Put $\beta_i$ with $\beta_i(p_0)\ge H/4$ and $v_j$ with $|v_j(p_0)|\ge H/4$ in $E_1$ and the rest in $E_0$. In particular $s,w_0,\beta_3\in E_0$. Write $u_0,u_1$ for the components of a displacement after this change, whose norm and inverse norm are at most $m+1$. Let $\omega$ denote the vector of principal phase increments in the original log coordinates, the first being $-a$ times the angle of $x$. On a real neighborhood of subpower radius, for $Z=T_F$ or $T_F B_F$ we have
$$
 \begin{aligned}
     u^{\mathsf T}(\log Z)''u
          &\ge a^{-o(1)}\left(a^{1-\delta/4}\|u_0\|^2+
                                       a^{1-\delta}\|u_1\|^2\right),\\
     \frac{|Z(\mathrm i\omega)|}{Z(0)}
          &\le\exp\{-a^{1-\delta-o(1)}\min(1,\|\omega\|^2)\}.
 \end{aligned}                                                               \tag{15}
$$
Here the notation in the second line uses increments from the given real radii. The same holds at the old endpoint.

To prove this, use progressions of exponents with $1\le\alpha u_2\le2$ measured at $p_0$. There are $\asymp X=a^{1-o(1)}$ consecutive integers and they fit either cap. For **each** subset take one unit on the third axis and zeros on all later axes. Also take, separately, one further unit on each possible axis $i\ge3$. These sites all belong to $T_F$. The first progression for $I$ has weights bounded below by $z_I a^{-o(1)}$, since $\beta_3=o(\Lambda)$, and the cost of each further unit is $e^{-\beta_i}$. Every weight is at most $a^{o(1)}$. These estimates persist up to fixed factors on a small enough real neighborhood.

By squaring moduli, the log loss at a site of weight $u'$ at angle $\theta$ is at least $a^{-o(1)}u'(1-\cos\theta)$. For the exterior case use $u'/(1+u')^2$ and for the symmetric case use $u'<1$, as in [G Section 4.2](../growing-interval/Interval.md#42-the-remaining-sites). For a progression of length $L$ the mean of $1-\cos(\phi+jv)$ is bounded below by a constant times $\min(1,L^2v^2)$ at principal angle $v$, uniformly in $\phi$, by the geometric sum estimate there.

* Sum the first progressions with total lower weight $A a^{-o(1)}$ per exponent. They control $\min(1,\omega_s^2)$ with cost $a^{1-o(1)}$, since $X/a=a^{-o(1)}$ and $A\ge a^{-o(1)}$.
* To test scalar angle $i\ge3$ subtract the first phase from that for an extra unit at the same exponent and subset. The total lower weight per exponent for the pairs is at least $A e^{-\beta_i}a^{-o(1)}$.
* For a column angle $j$ pair subsets differing only at $j$ in the first progressions. The sum of the lesser fugacities is exactly $A/(1+e^{|v_j|})$. Thus for either kind of angle the total cost after summing the progressions is at least $a^{1-\delta/4-o(1)}$ in $E_0$ and $a^{1-\delta-o(1)}$ in $E_1$ by (12).
* For the angle of $w_0$, use only the first progressions of subsets that agree with $I_0$ in all the $E_1$ bits. Their total fugacity is $(1-o(1))A$ by a union bound with loss at most $m e^{-H/4}$. The phases involve only $w_0$, the first two scalar angles in our coordinates, and the $E_0$ bits. The original count angle follows using all bits.

For these subtractions use the triangle inequality on the unit circle, where squared chordal distance is comparable with squared principal angle. For $|\omega_s|\le1$ removing the axis-two phase costs at most $2|\omega_s|$ in chordal distance, and for larger angles the first bound already suffices. Each addition or averaging of the estimates costs at most powers of $m+1$ and subpower factors. Near zero the changed count angle has no wrapping on a subpower ball, so the argument gives the separate quadratic bounds there. This proves (15) for $T_F$ by passing to the Hessian at zero, with all other factors of the product having modulus ratio at most one.

The estimates for the small diagrams are proved in [Small](Small.md). They give $B_F>0$ locally on the real domain, and a log there and on a complex neighborhood of subpower radius. The derivatives of any fixed positive order have norm at most $a^{1-\delta+o(1)}$, or $a^{1-5\delta/4+o(1)}$ if any differentiation belongs to $E_1$. Thus each block of its log Hessian is negligible against the directional estimate just proved. Near zero the same comparison by Taylor's formula works for the loss of modulus. The first derivative in an imaginary direction has zero real part. Beyond the subpower ball use the [global bound (8)](Small.md#3-applying-the-estimate) of $\exp(a^{1-2\delta+o(1)})$ for the modulus ratio. This proves (15).

### 4.2. The change of degree

At a fixed small shape the absolute changes of the logs of $T_F,B_F$ on increasing the cap by $e$ are bounded together by
$$
            \mathcal E=e(R(1+W))^C\exp\{C(1+W)-\alpha'(F-D-m)\},
                         \qquad \alpha'=\Re s/a .                             \tag{16}
$$
Use a sufficiently small complex neighborhood of subpower radius. For the small coefficient this follows from the stronger [cap estimate](Small.md#32-changing-the-cap). For $T_F$ the new sites have weights $o(1)$ by (12). Fix the exponent on axis two from each added diagonal. The other scalar sums cost $O(R^C)$ using $\Re\beta_i-\alpha'\gtrsim R^{-C}$. Sum over the subsets using $A\lesssim e^W(1+W)R$, which does not introduce a factor depending on $m$. The same bound applies if one includes all the new one-variable diagonals in $P_F$ at real radii satisfying the symmetric constraints.

In particular
$$
     \mathcal E=o(c+1),\qquad
     \mathcal E e^{\alpha' r_0}=o(1)
              \quad\text{if }c=0,\quad 0\le r_0\le F-N_T/3.                  \tag{17}
$$
Indeed $e\lesssim(c+1)R^2$, $\alpha'a\gtrsim(1+W)\sqrt R$, $\alpha' N_T\gtrsim(1+W)R^{1/10}$ and $\alpha'(D+m)=o(1)$. Here a generic loss of $a^{o(1)}$ would not suffice when $R$ grows slowly.

## 5. Characters for the selected orbits

### 5.1. The common point

The log of
$$
                      H_*=x^{-M'_\bullet}z^{-n}y^{-h}P_F B_F
$$
has a stationary point $p_*$ within $a^{-\delta/8}$ of $p_0$ satisfying the symmetric constraints. We also write $H_*$ for its value there. To prove this minimize in the ball as in [G Section 5.1](../growing-interval/Interval.md#51-a-perturbed-point-and-a-polynomial). The additional log gradient on $E_0,E_1$ has norms at most $a^{1-\delta+o(1)},a^{1-5\delta/4+o(1)}$ respectively. Absorbing this linear term with half the lower quadratic estimate in (15) costs at most
$$
       a^{o(1)}\left(\frac{a^{2-2\delta}}{a^{1-\delta/4}}+
                          \frac{a^{2-5\delta/2}}{a^{1-\delta}}\right)
                                \le a^{1-3\delta/2+o(1)} .
$$
The remaining half gives at least $a^{1-5\delta/4-o(1)}$ at the spherical boundary. The selected ground logs are convex and the original log diverges at the symmetric poles. This proves the assertion. The count equation gives total selected ground mean $O(a)$. At $p_*$ and within $a^{-2/5}$ of it,
$$
                     \partial_w\log(T_F B_F)\ge(1-o(1))N_T                   \tag{18}
$$
at real points, by (12),(15) and the derivative bounds, since the loss from displacement is at most $a^{1-\delta/8+o(1)}$.

The column coordinates are ordered decreasingly at $p_*$, and the scalar prices after two increasingly, in the weak sense. We record the justification for later uses of ordering. Remove the linear target terms. The site log alone is convex and symmetric along a transposition segment, with zero derivative at its midpoint towards the other endpoint. For small gaps apply the positive lower Hessian estimate including $B_F$ on the full segment. For larger gaps use the lower estimate for the sites on an initial length $a^{-o(1)}$ in the local neighborhood. A unit interchange direction has a component of norm at least $1/\sqrt2$ in $E_0$ or lies entirely in $E_1$, since the extra count component is a sum over $I_0$. Thus the absolute initial derivative is at least $a^{1-\delta/4-o(1)}$ or $a^{1-\delta-o(1)}$ respectively and the sign persists after adding the small coefficient by [Small (9)](Small.md#31-directions-with-large-prices). This proves the order from the target slopes $h_j,-M'_i$. For $T_F B_F$ without the ground factors, the same argument orders its log derivatives within each column group and on the later scalar list. In this case use only permutations preserving the groups, which keep the remaining thermal constraints invariant. The constraints are convex in log coordinates.

Use the Laurent polynomial $C_J$ of G Section 5.1 with $L_0=e^{4H}$, truncation $J=\lceil e^{12H}\rceil$. The index $J$ in $C_J$ is independent of orbit labels. For every factor of $C(y)$ replace $(1+u)^{-1}$ by
$$
                 \frac1{1+L_0}\sum_{i=0}^J
                      \left(\frac{L_0-u}{1+L_0}\right)^i .
$$
By (12), $|u|\le e^{3H}$ locally, and $\Re u\ge|u|/2$ on a small complex neighborhood. The relative error of the product is at most $\exp(-a^{7\delta})$ there, while the global modulus of the polynomial on the nearby tori costs at most $\exp(a^{14\delta})$.

In each original coefficient (10) the replacement costs at most
$$
                            H_*\exp(-a^{6\delta}).                            \tag{19}
$$
Indeed shift the column log radii down by at most $a^{-5}$ to avoid the scalar crossing radii in log coordinates by at least $a^{-7}$. This costs a bounded factor by the mean bound and monotonicity of the ground occupancies. Before replacement the old value of the integrand without the roots or alternants is bounded in modulus at the real point by a constant times $H_*$. For $c=0$ we have $z<1$, and for $c>0$ the factor $z\le a^{o(1)}$ and the cap cost $\exp(o(c+1))$ are absorbed by [Small (7)](Small.md#3-applying-the-estimate). Both leading and column alternants including their shifts cost at most $\exp(a^{o(1)})$, as do the original reciprocals on the displaced circles. Apply (15) off a neighborhood of radius $a^{-4\delta}$, where its loss is at least $a^{1-9\delta-o(1)}$ in the log. Inside use the relative approximation. Since $\delta<10^{-4}$ this proves (19), and the polynomial integrals may be moved back.

### 5.2. Extraction by groups

Write $\partial$ for the concatenation of descending staircases to zero, one for each column group. Write $V_y$ for the product of the polynomial Vandermondes in these groups, and put
$$
           C_{\rm ext}=\prod_{\substack{i<j\\\text{different groups}}}
                                          (1-y_j/y_i).
$$
The full column Weyl product is $y^{-\partial}V_y C_{\rm ext}$. Every factor outside $y^{-\partial}V_y$ in this expression is symmetric within each group. Hence (10) after the polynomial replacement can be read by extracting the product-group character of highest weight $h$, with $C_{\rm ext}$ in the integrand. The intergroup factors are positive at the real point and stay nonzero in a neighborhood of subpower radius, since their log gaps are at least $\omega_0/2$ after the displacements. Their modulus and its reciprocal at nearby real points are at most $\exp(a^{o(1)})$.

Write $A_L=(1,x,\ldots,x^L)$ and $\mathcal Y_J=(\prod_{j\in I}y_j:I\in J)$ for an orbit $J$. The Cauchy expansion on that orbit is
$$
      \prod_{I\in J}K_{F-j_J}(z_I)
              =\sum_{\ell(\pi_J)\le k_J}
                      z^{|\pi_J|}s_{\pi_J}(\mathcal Y_J)s_{\pi_J}(A_{F-j_J}).
$$
Crucially $\mathcal Y_J$ is the weight list of a tensor product, over the groups, of exterior powers of their defining representations. The counts in the orbit determine these powers. Thus, with $l=\sum_J|\pi_J|$ and $G_0=\prod_J s_{\pi_J}(A_{F-j_J})$, we can use the following lists $\mathcal L$.

1. Use all selected shapes $\pi_J$ with $l\le n$.
2. Decompose $\prod_J s_{\pi_J}(\mathcal Y_J)$ into irreducible characters of the product of general linear groups. Take an occurring dominant weight $\sigma_0$ and a groupwise dominant integral $\kappa$ with tensor multiplicity $c^h_{\sigma_0,\kappa}>0$. We allow negative entries by determinant twists.
3. Weight the list by the restriction multiplicity times this tensor multiplicity. Empty group data use the trivial character.

Each new integral before its positive weight is given by the product of
$$
            H_{\mathcal L}=x^{-M'_\bullet}z^{-(n-l)}y^{-\kappa-\partial}
                                               G_0 T_F B_F                    \tag{20}
$$
and $\Delta_0 C_J C_{\rm ext}V_y \mathcal V(x_3,\ldots,x_t)$, where $\mathcal V$ denotes the ordinary descending Vandermonde. This uses the group character expansion of the remaining symmetric Laurent polynomial at each finite count degree. Its character coefficients may have signs.

As in [G Section 5.2](../growing-interval/Interval.md#52-schur-expansions-of-increasing-rank), the sum of all list weights is at most $\exp(a^{o(1)})$ and
$$
                     H_{\mathcal L}(p_*)\le H_*\exp(a^{o(1)}).                 \tag{21}
$$
Indeed $h-\kappa$ is a weight of $\sigma_0$ by the highest vector argument there on each group. Consequently its entries are bounded by $ml$. Count the indexing integers using (14) and the rank $m=a^{o(1)}$. Weyl dimensions at ranks $k_J$ and the group ranks bound all the multiplicities, with log cost $a^{o(1)}$. For (21) bound $y^{h-\kappa}$ by the character of $\sigma_0$ and then by the full product of the selected characters. Use Cauchy and $y^{-\partial}\le\exp(a^{o(1)})$.

### 5.3. Pairing and localization

If $c>0$, pair the old term for the same list at count $n-1$ with (20), giving an extra $z$. For $l=n$ this old integral is zero. If $c=0$, the empty subset is selected, and its character in the column groups is trivial. Let $r_0$ be its row size. Pair with row size $r_0-1$ at the old endpoint for $r_0\ge1$ and with zero otherwise. Every old term is paired, preserving its weight. For the paired old principal product $G_-$, the local multiplier of (20) in the difference is
$$
             \mathcal W=1-z^{\mathbf1_{c>0}}\frac{G_-}{G_0}
                              \frac{T_{F+e}}{T_F}\frac{B_{F+e}^-}{B_F}.       \tag{22}
$$
Use zero for the old part at $c=0,r_0=0$.

For the fixed shapes the change of log of $G_0$ on increasing the cap has modulus bounded by
$$
                      C e n\alpha' e^{-\alpha'(F-m-\max k_J)}                 \tag{23}
$$
with maximum zero for the empty list. The proof of [G (19)](../growing-interval/Interval.md#53-relative-cap-bounds-for-a-list) telescopes the numerator intervals in the principal specialization. A row of length $b'$ costs at most $C b'\alpha'$ times the geometric tail for one extra level. Sum over the lengths, which total at most $n$. Use (14) to see $\alpha'\max k_J=o(1)$. The initial row change at the empty subset uses
$$
          \frac{h_{r_0-1}(A_{F+1})}{h_{r_0}(A_F)}
                                  =\frac{1-x^{r_0}}{1-x^{F+1}}.
$$
Thus (17) applies also to (23). All fixed positive order derivatives of $\log G_0$ cost $a^{1+o(1)}$ by the same formula as in G, since $\sum k_J^2=a^{o(1)}$. Its real log is convex by the tableau expression. Equations (16),(17),(22),(23) and Small (7) give a bounded old to new ratio locally, uniformly even before localization. In estimating integrals off the local domain, bound the two terms separately by their real moduli and (15), using tableau positivity for principal products.

Call a list close if $\|\nabla\log H_{\mathcal L}(p_*)\|\le a^{11/20}$. On the ball of radius $a^{-2/5}$ about $p_*$ the log Hessian is bounded below by $a^{1-\delta-o(1)}\mathrm{Id}$ and above by $a^{1+o(1)}\mathrm{Id}$. For any other list move $a^{-23/50}$ against the gradient. This lowers its log value by at least $a^{9/100}-a^{8/100+o(1)}$. After the selected expansion there are no ground constraints left except those for unselected symmetric subsets, which have fixed slack. The remaining symmetric sites have at least subpower slack. Thus these motions of the circles are legal. Using (21), the weight sum and $14\delta<7/100$, the total absolute contribution from nonclose lists is at most
$$
                             H_* \exp(-a^{7/100}).                            \tag{24}
$$

Each close list has a stationary point $p$ within $a^{-9/20+\delta+o(1)}$ of $p_*$ by minimizing with the lower Hessian bound. The targets in the later scalar and column coordinates are $-M'_i$ and $\kappa_j+\partial_j$. Within the scalar list and within each column group the corresponding values at $p$ are strictly ordered with consecutive gaps at least $a^{-1-o(1)}$, by the interchange argument of Section 5.1 and the upper Hessian bound for small gaps. All intergroup gaps retain their sign. By (18) we have $n-l\ge(1-o(1))N_T$. For $c=0$ this gives $F-r_0\ge F-l\ge N_T/2$ by (5). It now follows on a neighborhood of subpower radius around $p$ that
$$
             \mathcal W=
                \begin{cases}
                   1+o(1), & c>0,\\
                   x^{r_0}(1+o(1)), & c=0 .
                \end{cases}                                                  \tag{25}
$$
For $c>0$ use (7) of Small and (17). For $c=0$ divide the cap errors by $|x|^{r_0}$ and use the exact row change. The remaining term $x^{F+1-r_0}$ is $o(1)$ by (12). Hence the real multiplier is positive and at least $\exp(-a^{o(1)})$. Its local relative derivatives cost $a^{o(1)}$ by (25), the scaling of $s$ and Cauchy's estimate.

## 6. The local integral and its sign

Put $b_0=t+m$, $L=\log(G_0 T_F B_F)$, $\mathcal H=L''$ and
$$
     V=V_y\mathcal V(x_3,\ldots,x_t),\qquad
          A_0=\Delta_0 C_J C_{\rm ext}\mathcal W .
$$
For a close list the difference of the paired integrals before its common weight is
$$
           \frac{H_{\mathcal L}(p)\,A_0(p)\,V(p)}
                  {a(2\pi)^{b_0/2}\sqrt{\det\mathcal H(p)}}(1+o(1)).          \tag{26}
$$
We justify uniformity as the number of variables can now be much larger than $\log a$.

Outside the cube $\|\omega\|_\infty\le a^{-2/5}$ the cost is at most
$H_{\mathcal L}(p)\exp(-a^{1/5-\delta-o(1)})$ by (15), since $14\delta<1/5-\delta$ and the real ratios and other factors obey the estimates in Section 5. All factors multiplying $H_{\mathcal L}(p)$ in (26) together are positive and at least $\exp(-a^{o(1)})$. Indeed each within-group difference is bounded below by $a^{-1-\delta-o(1)}$ in modulus by (12) and the gap estimate. There are $a^{o(1)}$ pairs, the reciprocal root products have log cost $a^{o(1)}$, the multiplier obeys (25), and the determinant has log of order at most $O(b_0\log a)$. In $\Delta_0$ use $1-x\asymp\alpha$ and $1-x_i/x\gtrsim R^{-C}$. The far region is negligible.

For the cube take the centered integral at a variable complex point $p'$,
$$
 \begin{aligned}
 \mathcal D(p')={}&
       \frac{\sqrt{\det\mathcal H(p')}}{(2\pi)^{b_0/2}}
          \int_{\|\omega\|_\infty\le a^{-2/5}}
              \exp\{L(p'+\mathrm i\omega)-L(p')-
                                   \mathrm i\nabla L(p')\cdot\omega\}\\
 &\hspace{13mm}\cdot
          \frac{A_0(p'+\mathrm i\omega)}{A_0(p')}\,V(p'+\mathrm i\omega)\,d\omega .
 \end{aligned}                                                               \tag{27}
$$
The subtracted derivative at $p$ is the target phase in (20). Its variation in $p'$ maintains permutation symmetry. On a ball of radius $a^{-4\delta}$ around $p$ we have
$$
   \|\mathcal H(p)^{-1/2}(\mathcal H(p')-\mathcal H(p))
                    \mathcal H(p)^{-1/2}\|\le a^{-3\delta+o(1)}
$$
by the third derivative bounds in Sections 4 and 5. Continue the square root from the positive real value. The real part of the Hessian is positive definite. On this ball $A_0$ is nonzero and its local relative derivatives of order one cost $a^{o(1)}$. Use (25) and the intergroup separation for $C_{\rm ext}$. For $C_J$ use the relative approximation in Section 5.1, with the true reciprocal factors having bounded individual log derivatives near the real point. These statements hold also on the cube around the ball, allowing a factor two in the radius.

The numerator $\mathcal D$ vanishes on equality hyperplanes in each group and in the later scalar list. This follows by simultaneous interchange of the two coordinates and their integration angles in (27), since selected orbits are invariant under the group permutations. Thus $\mathcal D/V$ extends analytically, dividing successively by the linear differences and their nonvanishing exponential quotients as in [G Section 6](../growing-interval/Interval.md#6-alternating-integrals).

Here are quantitative details of the contour argument. In each list separately, join adjacent coordinates at $p$ across gaps smaller than $\tau_0=a^{-6\delta}$. For each resulting cluster with real span $[u_1,u_2]$ take the successive rectangles
$$
      [u_1-jr_*,u_2+jr_*]+\mathrm i[-jr_*,jr_*],\qquad
      r_*=\tau_0/(10(b_0+1)),\qquad j=1,2,\ldots .
$$
Keep $w,s$ fixed. The product lies in the ball since $b_0=a^{o(1)}$. On the product of boundaries all same-list differences of log coordinates have modulus at least $r_*$. Dividing differences of exponentials by the larger exponential modulus gives a lower bound by a constant times $r_*$. Thus uniformly on those boundaries and on the integration cube,
$$
       V(p'+\mathrm i\omega)/V(p')
                     =1+O(a^{-2/5+6\delta+o(1)}).
$$
This follows by multiplying factor ratios, with only $a^{o(1)}$ factors.

The exponent beyond its quadratic term in (27) is $O(a^{-1/5+o(1)})$, using $\|\omega\|\le a^{-2/5+o(1)}$. The relative variation of $A_0$ is $O(a^{-2/5+o(1)})$. One more estimate is important at this rank. The normalized absolute Gaussian integral is bounded by
$$
         \left(\frac{|\det\mathcal H(p')|}{\det\Re\mathcal H(p')}\right)^{1/2}
           \le \exp\{O(b_0 a^{-3\delta+o(1)})\}=1+o(1).
$$
This uses the relative matrix bound, with the error tending to zero faster than $1/b_0$. A fixed constant raised to the dimension would be insufficient. The omitted Gaussian tail is negligible by the lower Hessian bound, retaining half the decay at cost $2^{b_0/2}$. The normalized complex Gaussian integral is one by analytic continuation. We obtain $\mathcal D/V=1+O(a^{-1/8})$ on the boundaries, then at $p$ by the maximum modulus principle applied to the analytic quotient minus one. The phase Jacobian is $1/a$. This proves (26).

## 7. One list and the conclusion

The lower bound for one list uses the character and rounding construction of [G Section 7](../growing-interval/Interval.md#7-a-list-of-sufficient-size) within the selected orbits only. At $p_*$ and each selected $I\in J$ put $L_I=F-j_J$ and round the mean of the ground count to $k_I$ using the same nearest-integer rule for ties. The count has masses
$$
                   \frac{z_I^b h_b(A_{L_I})}{K_{L_I}(z_I)}
                                 \qquad (b\ge0).
$$
By the count equation every such mean is $O(a)$ and $(1-z_I)^{-1}=O(a)$. Since $\alpha L_I\to\infty$, [G (26)](../growing-interval/Interval.md#71-ground-counts) gives probability at least $a^{-C}$ at the rounded value, with log derivative in $s$ of that probability at fixed count bounded by $O((1+\Lambda)/s)$. This is a one-variable estimate with constants independent of the orbit.

In each orbit order the subsets by decreasing $y_I=\prod_{j\in I}y_j$, breaking ties lexicographically in increasing lists of indices. The means increase with $z_I$, so take these counts as the partition $\pi_J$. Set
$$
                (\sigma_0)_j=\sum_{\text{selected }I\ni j} k_I.
$$
Replacing an index by a smaller one within the same group sends a nonzero wedge basis vector to an earlier one in this order. Thus the tensor product of the exterior powers has an ordered basis whose flag is preserved by the product upper triangular group. Tensoring the highest lines in the corresponding Schur functors gives a highest line after restriction of weight $\sigma_0$. Take $\kappa$ to be $h-\sigma_0$ sorted decreasingly **in each group separately**. Then $c^h_{\sigma_0,\kappa}>0$ by the PRV theorem applied in each group, with determinant shifts as in [I Section 7.2](../ternary-interval/Interval.md#72-choosing-the-characters).

Equation (14) makes every rounding error in the count and column sums at most $a^{o(1)}$. Thus $n-l=\partial_w\log(T_F B_F)(p_*)+O(a^{o(1)})>0$ by (18). Moreover $h-\sigma_0$ differs coordinatewise by $a^{o(1)}$ from the column log derivatives of $T_F B_F$ at $p_*$. Those derivatives are decreasing within the groups by Section 5.1. Sorting therefore changes each entry by at most $a^{o(1)}$.

For the scalar product $G_0$ use [G (27)](../growing-interval/Interval.md#72-the-two-kinds-of-character) with $\max(1,\max k_J)$ in place of the full exponential rank bound. Explicitly the initial log power costs at most $\alpha n\max(1,\max k_J)$, the displaced numerator intervals lose at most $O(\sum k_J^2)$ factors at indices at least $F-m-\max k_J$, and each pair factor costs at most $O(\Lambda)$ in logarithms. Extra denominator factors help. The cost of the first log derivative in $s$ when comparing to the individual row formulas is $O((n/a)\max(1,\max k_J)+\sum k_J^2)$ by the same cancellations. Therefore
$$
          \|\nabla\log H_{\mathcal L}(p_*)\|\le a^{o(1)},\qquad
                H_{\mathcal L}(p_*)\ge H_* \exp(-a^{o(1)}).
$$
Indeed the value ratio is the product of the rounded probabilities, the principal specialization ratio and $y^{h-\sigma_0-\kappa-\partial}$. This last exponent has entries $a^{o(1)}$ and the log radii cost $O(\log a)$ each. The later scalar derivatives are unchanged. These estimates cover an empty selection as well.

This particular list is close and has positive weight. Moving to its point $p$ costs $o(1)$ in log value by the gradient bound and the local lower Hessian estimate. Its term in (26) is at least $H_*\exp(-a^{o(1)})$. Every close difference has the same sign. This lower bound dominates (19) and (24), because $\delta$ is fixed and positive. The chosen step must strictly increase the multiplicity, a contradiction. This proves Theorem 1. $\square$

## 8. Example and remaining range

For fixed $k\ge3$ take $b=a+1$, $B=\lfloor a^2/(\log a)^2\rfloor$, $q=a$, $d=\lfloor(\log a)^2\rfloor$ and $h=\lfloor(a-k)/2\rfloor$. Use
$$
            \lambda=(A,B,q^{k-2},d^h,0^{a-k-h})
$$
with superscripts denoting repetitions and $A$ determined by total size. These are partitions eventually. Theorem 1 applies since $(\log a)^2=o(a^\eta)$ for any fixed $\eta>0$. The same holds if one adds $\lfloor a^{9/10}\rfloor$ to the first lower row and subtracts it from $A$, using $\sigma=1/10$.

Below any fixed number of initial rows there are still $a/2-O(1)$ pairs of lengths $d,0$. Each pair has total distance at least $d-d_0$ from any interval of width $d_0<d$. Thus the distance from every interval of width $O(\log a)$ divided by $a$ tends to infinity. This distinguishes the criterion from [G Theorem 1](../growing-interval/Interval.md#1-result), even allowing its moving interval. No exclusivity among all other arguments is asserted.

The proof keeps $k$ fixed, and it requires a power saving in total distance. It does not bound all sequences of possible counterexamples. In particular (1) gives no comparison for general lists with widths larger than the power allowed in the proof and no suitable smaller interval. The unrestricted ordinary conjecture remains open in this work.
