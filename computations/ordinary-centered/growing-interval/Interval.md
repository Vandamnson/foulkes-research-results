# A growing interval of row lengths in the ordinary Foulkes comparison

Research draft of 23 December 2026. Work in characteristic zero. The arguments below and the earlier project estimates used in them await independent mathematical review.

## 1. Result

For $\lambda\vdash ab$ with zeros appended put
$$
              S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Write $\Lambda=\log a$ with natural logarithms and $x_+=\max(x,0)$. Fix an integer $k\ge3$.

**Theorem 1.** There is $\epsilon_k>0$ such that for all sufficiently large $a$ and all $b\ge a$, uniformly for real $\zeta$ in the range
$$
      (\log\Lambda)^2\le\zeta\le\Lambda/10,\qquad
                 d=\left\lfloor\epsilon_k\zeta\right\rfloor,
$$
we have
$$
     \boxed{\qquad \sum_{i=k+1}^a(\lambda_i-d)_+
                  \le a\exp(-\zeta)\quad\Longrightarrow\quad S\le T .\qquad}       \tag{1}
$$
In particular there exists $\delta_k>0$ such that
$$
           \boxed{\quad\lambda_{k+1}\le\delta_k\log a
                                      \quad\Longrightarrow\quad S\le T.\quad}
$$
Take $\zeta=\Lambda/10$ and $\delta_k=\epsilon_k/10$. There are no conditions on the first $k$ parts or on the height. The same choice permits up to $a^{9/10}$ boxes of excess in (1).

If $b-a\le a\exp(-\zeta)$, the same conclusion holds when some nonnegative integer $r$ satisfies
$$
       \sum_{i=k+1}^a\big((r-\lambda_i)_++(\lambda_i-r-d)_+\big)
                       \le a\exp(-\zeta).                               \tag{2}
$$
The interval can move in this version. The constants and onset are unevaluated. The unrestricted ordinary conjecture remains open.

The [preceding leading-row paper](../leading-interval/Interval.md), abbreviated L, fixes both $k$ and the interval width. It permits larger exceptional diagrams and allows $r$ to vary for every gap. We retain its separate result at odd widths and the exact expansion and scalar identities from [the three-row interval paper](../ternary-interval/Interval.md), abbreviated I. We do not assume that the constants in either fixed-width estimate are uniform in the width.

### 1.1. Where the width enters

The column expansion assigns one site product to each subset of the active columns. Several features of the argument control its cost.

* Choose the active rows and columns separately at each step in the comparison. Averaging over possible cutoffs bounds the combined discarded area. Corrections to the stationary point are estimated separately for columns near the ends of the height range and for columns in the interior.
* First solve the stationary equations without the small diagrams. One exterior subset can have large positive log fugacity. A bound for distinct monomials at the corresponding odd width controls it even with discrete scalar exponents. We also need a lower bound on the number of sites outside the one-variable symmetric products.
* Use the total scalar moment in estimating extra diagonals. In the symmetric products on one variable, telescope the change of cap and sum the lengths of the rows of the indexing partitions. A charge of one full error per subset could exceed the positive increment when $a^2/\lambda_2$ grows slowly.
* At repeated heights and repeated leading lengths, the absolute error of the local integral is insufficient. In [Section 6](#6-alternating-integrals) we take the relative estimate on separated complex contours before continuing the quotient to the real point. This avoids a loss per pair of variables.

The [real estimates](Radii.md) are part of the proof. In the text below constants may depend on $k$ and fixed constants in earlier results. Write $\lesssim$ for an upper bound up to a constant and $\asymp$ for the two-sided relation.

## 2. A sequence of failures

If the assertion fails, take successive $\epsilon_k\downarrow0$ and $a\to\infty$ giving failures $S>T$. Write
$$
   g=b-a,\quad B=\lambda_2,\quad q=\lambda_3,\quad
   R=a^2/B,\quad M=1+\log R.
$$
We may take $b>a$ and $\ell(\lambda)\le a$ by diagonal equality and Pieri. One-row shapes give equality, so $B>0$ on failures. Use (2) with $d=o(\zeta)$ and $r=0$ unless $g\le a e^{-\zeta}$. Pass to subsequences whenever necessary. We will use the bounds
$$
 \begin{gathered}
  g=o(a),\quad \lambda_1\sim a^2,\qquad R\to\infty,\quad R=O(\Lambda^2),
       \qquad a/M\lesssim q\lesssim aR^2,\\
                       r=O(a^{4/5}\Lambda^5).                                \tag{3}
 \end{gathered}
$$
The relative-gap, quadratic second-row and full-column reductions in [L Section 2](../leading-interval/Interval.md#2-reductions) give $g=o(a)$, $R\to\infty$ and $\lambda_a<6g$. So $r\le\lambda_a+a e^{-\zeta}=o(a)$. The area $p$ below row two lies between $(a-k)r-a e^{-\zeta}$ and $(k-2)q+a(r+d)+a e^{-\zeta}=o(a^2)$. Hence $\lambda_1\sim a^2$. As in L, the [first-row estimate](../binary-minors/Minors.md#1-the-first-row) and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) give $p<a^{9/5}\Lambda^5$, the stated bound on $r$ and $R=O(\Lambda^2)$. Apply [the third-row estimate, Theorem 2](../third-row/Third.md#1-results) for the lower bound on $q$.

For the upper bound apply [the variation estimate, Theorem 2](../thin-classes/Thin.md#1-the-comparison) at two leading rows and exponent $1/2$. Indeed $B\ge a^{3/2}$ eventually. Its $Z$ on the lower list through row $b$ satisfies $Z^{1/2}=O(R)$. The variance numerator contains $(q-p/(b-2))^2$, and $p/(b-2)=o(a/M)$. Thus $q\lesssim aZ$, giving (3).

One further estimate applies at **every** positive odd integer $j$. For any $3\le t\le k$ set
$$
 \begin{aligned}
      R_j(n)&=n-\sum_{i=t+1}^n|\lambda_i-j|,\\
      \mathcal C_t&=\min_{\pi_i>0}\left(
                 \sum_{i=2}^t\pi_i\lambda_i+
                  \sum_{v\in\mathbb Z_{\ge0}^{t-1}}(1-\pi\cdot v)_+\right).
 \end{aligned}
$$
By [L Theorem 2](../leading-interval/Interval.md#5-a-separate-criterion-at-an-odd-width), on this failure sequence there is a fixed $\eta>0$ such that
$$
     R_j(n)=R_j(a)-(j-1)(n-a)\le(1-\eta)\mathcal C_t\qquad(n\ge a).          \tag{4}
$$
Use the minimum of the margins for the finitely many $t$. A nonpositive left side needs no estimate.

### 2.1. Choosing the step

Divide $g$ as evenly as possible into $\lceil g/((r+1)R^2)\rceil$ positive parts. Use them as the inner drops $e$ in successive steps
$$
                 (n-1,f+e)\longrightarrow(n,f)
$$
from $(a,b)$ to inner degree $a$. Thus $f\ge a$, $n,f\sim a$, and
$$
       e\lesssim (r+1)R^2,\qquad n-a\le 1+g/((r+1)R^2)=o(a/R),
                   \qquad (n-a)r=O(a e^{-\zeta}).                     \tag{5}
$$
For the last estimate at positive $r$ use $r=O(a^{4/5}\Lambda^5)$. Adjust the first part to the total at each step. This is legal by (3). The remaining outer increases to $b$ at inner degree $a$ are injective by multiplication by pure highest vectors in a symmetric algebra. Choose a step at which the multiplicity strictly decreases.

### 2.2. Separating small counts

Use the following numbers, calculated at this step.

* For $3\le i\le k$ take $\lambda_i$.
* For each column $r+j$, $1\le j\le d$, below row $k$ take $\min(h,n-h)$, where $h$ is its height there.

Let $\mathcal A$ be this multiset of at most $k+d$ numbers. Set $J_*=\lceil\sqrt{\zeta(d+k+\log\Lambda)}\rceil$. There is an integer $H\in[J_*,2J_*]$ such that with $h_*=a e^{-H}$,
$$
                   \sum_{v\in\mathcal A,\,v<h_*} v=o(h_*).
$$
Indeed each fixed $v$ contributes a bounded total to the sum of the ratios $v/h_*$ over all eligible cutoffs, by a geometric series. Average over $H$, using $d+k=o(J_*)$. This avoids needing a separate large gap for each column.

Retain leading rows through the last $t$ of length at least $h_*$, so $t\ge3$ by (3). Include the initial columns with $n-h<h_*$ in the base, making it $c\ge r$, and discard the final columns with $h<h_*$. The remaining $m\le d$ columns have heights $h_1\ge\cdots\ge h_m$ below row $t$ with
$$
                          \min(h_j,n-h_j)\ge h_*/2 .
$$
In fact changing from $k$ to $t$ affects each height by at most $k$. All leading rows exceed $c+m$ eventually.

Through row $n$, take the positive excesses over $c+m$ below row $t$ as $\gamma$, and the positive deficits from $c$ in reverse order as $\eta_0$. Put $D=|\gamma|+|\eta_0|$. At the old endpoint the same data hold except that the initial row $c$ of $\eta_0$ is removed, giving $\eta_-$. Ignore zero parts. Then
$$
                 D=o(h_*) .                                                       \tag{6}
$$
Indeed the exceptional area from (2) and the extra deficit in (5) cost $O(a e^{-\zeta})$. Each dropped leading row costs at most its length plus $c$. Each absorbed or discarded column costs at most its smaller count plus $O(k)$. Apply the averaged bound and $c\le r+d=O(a^{4/5}\Lambda^5)$, using
$$
         \log\Lambda+d=o(H),\qquad H=o(\zeta),\qquad h_*=a e^{-H}=a^{1-o(1)} .
                                                                            \tag{7}
$$
These follow from $d=o(\zeta)$ and $\zeta\ge(\log\Lambda)^2$. In particular $2^d=e^{o(H)}$ and any power of $\Lambda$ is $e^{o(H)}$. The estimate (6) need not save such a power. This distinction will matter for the perturbation in Sections 4 and 5.

## 3. The products and the real point

Take $F=f-c$, $M_i=\lambda_i-c$ for $2\le i\le t$. Write $x_1=1,x_2=x$, and $\mathcal T=(1,x,x_3,\ldots,x_t)$. Use $x^v=\prod_{i=2}^t x_i^{v_i}$ for a vector exponent. For $I'\subseteq[m]$ put $y_{I'}=\prod_{j\in I'}y_j$ and $z_{I'}=zy_{I'}$. Call the subset symmetric for $c+|I'|$ even and exterior for $c+|I'|$ odd. With $\epsilon_{I'}=(-1)^{c+|I'|}$ set
$$
      P_F=\prod_{I'\subseteq[m]}\prod_{|v|\le F-|I'|}
                      (1-\epsilon_{I'}z_{I'}x^v)^{-\epsilon_{I'}},
         \qquad C(y)=\prod_{j=1}^m\prod_{\tau\in\mathcal T}(1+y_j/\tau)^{-1}.
$$
All site exponents $v$ are nonnegative integers. Use $\Delta=\prod_{1\le i<j\le t}(1-x_j/x_i)$.

Define $B_F$ by [I (7)](../ternary-interval/Interval.md#3-the-exact-coefficient) on this $\mathcal T$ for $(\gamma,\eta_0)$. Thus for auxiliary alphabets $P,Q$ take the coefficient of $s_\gamma(P)s_{\eta_0}(Q)$ in
$$
 \begin{aligned}
  &\prod_{p\in P,\,\tau\in\mathcal T}(1-p/\tau)
   \prod_{q'\in Q,\,\tau\in\mathcal T}(1-q'\tau)\prod_{p\in P,\,q'\in Q}(1-pq')\\
  &\quad\cdot\prod_{j=1}^m\left(\prod_{p\in P}(1+p/y_j)^{-1}
                \prod_{q'\in Q}(1+y_jq')^{-1}\right)\\
  &\quad\cdot\prod_{i+l>0}\prod_{w'\in h_i[P]h_l[Q]}\prod_{I'}
            \prod_{|v|\le F-|I'|+l-i}
             (1-\epsilon_{I'}z_{I'}x^v w')^{-\epsilon_{I'}} .
 \end{aligned}
$$
Take monomials with multiplicity. The new ordinary multiplicity is exactly
$$
             [x^{M_{\bullet}}z^n s_h(y)]\,\Delta C(y) P_F B_F .               \tag{8}
$$
The old one uses $F+e,n-1,\eta_-$ instead. This is the column identity [L (10)](../leading-interval/Interval.md#31-steps-and-exact-identity), applied separately for each finite set of columns. The powers from the alternant in $y$ and from crossing a pole at $y_j=-x_i$ cost at most $O(k+m)$ in the restored letter after the cancellations in [I Lemma 3](../ternary-interval/Interval.md#3-the-exact-coefficient). Its exponent in that residue is at most $-h_j+O(k+m)<0$. Thus the contour rule applies also here. The site coefficient may be taken first, then the scalar and column contours moved with generic crossing radii.

Put $\partial=(m-1,\ldots,0)$ and $\partial_i^x=t-i$ for $i\ge3$, $\partial_2^x=0$. Set $M_i'=M_i+\partial_i^x$. Decompose the leading factor using
$$
 \mathcal V(y)=\prod_{i<j}(y_i-y_j),\qquad
 \Delta=x^{-\partial^x}\Delta_0\mathcal V(x_3,\ldots,x_t),\qquad
 \Delta_0=(1-x)\prod_{i=3}^t(1-x_i)(1-x_i/x).
$$
The column coefficient uses the ordinary monomial $h+\partial$ after multiplication by $\mathcal V(y)$. Empty products and lists are allowed.

### 3.1. Coordinates

Use real coordinates
$$
         x=e^{-\alpha},\quad s=a\alpha,\quad
         x_i=e^{-\beta_i}\ (i\ge3),\quad z=e^w,\quad y_j=e^{v_j}.
$$
We use $v_j$ for column log radii when outside a site product. Write $\beta_2=\alpha$. Our coordinates for derivatives and phase estimates are $(s,\beta_3,\ldots,\beta_t,w,v_1,\ldots,v_m)$. The [real estimates](Radii.md) first give a stationary point $p_0$ of the log of
$$
                      x^{-M'} z^{-n} y^{-h} P_F.                              \tag{9}
$$
At this point $\beta_i$ are increasing in the weak sense, $v_j$ decreasing, and every symmetric $z_{I'}<1$. Let
$$
        W=\max(0,\max_{I'}\log z_{I'}),\quad U=(1+W)/\alpha,\quad
                  A=\sum_{I'}z_{I'} .
$$
Separate as ground factors precisely the symmetric sites with zero exponents in $x_i$ for $i\ge3$. Write $T_F$ for the product of all remaining sites and $N_T=\partial_w\log T_F(p_0)$. Among the conclusions of the real estimates are
$$
 \begin{gathered}
 W=O(1+\sqrt m),\quad \sqrt R\lesssim a/U\lesssim R,\quad
   R^{-C}\lesssim\beta_3\lesssim\log\Lambda,\qquad
   A\lesssim R^C(1+W)^C e^W,\qquad
         \prod_{i\ge3}(1-e^{-\beta_i})^{-1}\lesssim R^C,\\
 N_T\gtrsim a/R,\qquad
       \alpha N_T\gtrsim (1+W)R^{1/10},\qquad
       \max_{i\ge3,j}\{e^{\beta_i},e^{|v_j|}\}
                                    \le (a/h_*)\exp(W+o(H)).
                                                                            \tag{10}
 \end{gathered}
$$
The last maximum means a bound for each of the two lists separately. In particular $|w|=O(W+mH+\log R+m)$ from the maximum and the lower bound on $A$ in [Radii (9)](Radii.md#23-uniform-consequences).

## 4. Comparing the two products

We may shrink analytic neighborhoods of radius $e^{-o(H)}$ finitely many times by further such factors. Use neighborhoods of $p_0$ in the coordinates of Section 3.1. In estimates of derivatives also use the coordinate
$$
                w_0=w+\sum_{j\in I_0}v_j,\qquad I_0=\{j:v_j(p_0)>0\}
$$
in place of $w$. Keep this set fixed on the neighborhood. Thus changing $v_j$ at fixed $w_0$ affects only those subset weights that differ from $I_0$ at $j$. Both linear changes have norm at most $m+1$.

In the changed coordinates put $\beta_i$ in a set $E_1$ if $\beta_i(p_0)\ge H/4$ and $v_j$ in $E_1$ if $|v_j(p_0)|\ge H/4$. Put all other coordinates in $E_0$, in particular $s,w_0$ and $\beta_3$ by (7),(10). A displacement $u$ in the original coordinates will have components $u_0,u_1$ in these two groups after the change. The separation is needed because a small diagram can have comparable size to a column count up to a factor that grows arbitrarily slowly.

### 4.1. The two small diagrams

For either cap, either endpoint shape and intermediate shapes obtained by corner deletions the small coefficient is positive on a real neighborhood and has an analytic log on a complex neighborhood of radius $e^{-o(H)}$. With $f_\pi=\dim[\pi]/|\pi|!$ for a symmetric group irreducible and $H_j(x)=\sum_{|v|\le j}x^v$, put
$$
           L_\pm=\sum_{I'} z_{I'} H_{F-|I'|\mp1}(x).
$$
At $p_0$ these are comparable to $A X\prod_{i\ge3}Y_i=a\exp(W+o(H))$ in the notation of [Radii](Radii.md#23-uniform-consequences). Indeed the geometric tails beyond half the cap are negligible by (10). The two sums stay within a small relative change in the stated neighborhood. Indeed the relative cost of differentiating a geometric sum on each later letter is at most a power of $R$. Axis two has exponent at most $2a$ and is scaled by $a$. A change in any subset log weight costs at most $m+1$ times the largest coordinate change. For $B_F$ we have
$$
 B_F=f_\gamma f_{\eta_0}L_+^{|\gamma|}L_-^{|\eta_0|}\exp(E),\qquad
          |E|\le e^{o(H)}\left(\frac{D}{h_*}+\frac{D^2}{a}\right)=:\mathcal R .   \tag{11}
$$
The change in $E$ on deleting a corner is at most $e^{o(H)}(1/h_*+D/a)=o(1)$. Throughout, $\mathcal R$ may be enlarged by factors $e^{o(H)}$. We have $\mathcal R\le a e^{-2H+o(H)}$ by (6),(7). The modulus on the entire phase torus is at most the real $B_F$ times $\exp(\mathcal R)$, with this convention.

Here are details of uniformity in [I Section 3.1](../ternary-interval/Interval.md#31-estimates-for-the-two-smaller-diagrams). For a block of $b'=i+l\ge1$ auxiliary labels, the powered site sums at cycle length $u'\le b'$ are bounded by
$$
           C^{b'} A e^{(u'-1)W} X\prod_{i'\ge3}Y_{i'} .
$$
This uses $\sum |z_{I'}|^{u'}\le C^{u'} A e^{(u'-1)W}$ and geometric sums with the real parts of the prices. The powers of complete symmetric functions in the cycle expansion have power-sum coefficient norm one.

For the roots we need a bound with an absolute constant per label. Put $L_{\min}=\min(L_+,L_-)$ at $p_0$. At this point
$$
                \max_{i\ge3,j}\{e^{\beta_i},e^{|v_j|}\}
                                          \lesssim L_{\min}/h_* .
$$
For radii at most $e^{W+1}$ this follows from $L_{\min}=a e^{W+o(H)}$ and $a/h_*=e^H$. If $\beta_i>W+1$, all monomials using scalar $i$ have weight at most $e^{-1}$ and their mean occupancies are at most twice their weights. Thus
$$
  h_*/2\le M_i'\lesssim A X\prod_{l\ge3}Y_l\,(Y_i-1)
                        \lesssim L_{\min} e^{-\beta_i}.
$$
If $|v_j|>W+1$, use $\xi_j\gtrsim h_*$ and the opposite-bit estimate in [Radii (9)](Radii.md#23-uniform-consequences) to obtain $\xi_j\lesssim L_{\min}e^{-|v_j|}$. The displayed root bound persists with a fixed constant on the complex neighborhood, since the radii and singleton sums change by bounded ratios there. It also holds at the larger cap since both singleton sums are comparable to the same scale.

Normalize each block by $i!l!L_+^{-i}L_-^{-l}$. Put $P_*=(k+m+1)^2$. The singleton differs from the identity by at most $C P_*/h_*$. For $b'\ge2$ the bound is
$$
          b'!\left(K^{b'}a^{1-b'}+P_*(C/h_*)^{b'}\right),
                     \qquad K=e^{o(H)},\qquad C=O(1).
$$
The site sums use $A X\prod Y_i=a e^{W+o(H)}$. For the roots in the log, each term is a single power sum or a product of two power sums from the two alphabets. Apply the preceding root bound to each occurrence, with at most $P_*$ choices of root. In particular the factor $P_*$ is paid once per block.

Apply the central group algebra deletion argument of I. The sum for blocks meeting the deleted label of sizes at least two is bounded by
$$
 \begin{aligned}
 &\sum_{j=2}^D \binom{D-1}{j-1} j!2^{j-1}
                    \left(K^j a^{1-j}+P_*(C/h_*)^j\right)\\
 &\hspace{18mm}=O(D K^2/a+P_*D/h_*^2)=o(1).
 \end{aligned}
$$
Indeed the two geometric parameters are $2DK/a=o(1)$ and $2CD/h_*=o(1)$ by (6),(7), with a factor at most linear in $j$ after cancellation of factorials. Thus the inductive inverse bound two holds by the singleton estimate as well. Along the branches this gives the log corner estimate and (11), since $P_*=e^{o(H)}$ and $D/h_*=o(1)$. For the entire torus normalize at the real radii. The singleton norm is at most $1+C P_*/h_*$ there and the other absolute bounds persist. Bounding the sum over partitions of labels recursively by deleting a block gives at most $(1+C P_*/h_*+O(D K^2/a+P_*D/h_*^2))^D$ after normalization. Divide by the lower real estimate in (11) to get the claimed torus bound.

The old shape at fixed cap satisfies
$$
                 |B_F^-/B_F|\le(D e^{-W+o(H)}/a)^c                           \tag{12}
$$
for $c>0$, by branching for the $f_\pi$ factors. For $c=0$ this quotient is one.

All derivatives of $\log B_F$ of fixed positive order cost at most $D e^{o(H)}$. Crucially, if any differentiation is in $E_1$, the bound improves to
$$
                      D e^{-H/4+o(H)}+\mathcal R\le a e^{-5H/4+o(H)}.
$$
For the error in (11) use Cauchy's estimate. For the two main sums $L_\pm$, differentiating in such a $\beta_i$ requires a positive exponent, contributing a geometric tail of relative size $e^{-H/4+o(H)}$. Differentiating in such a $v_j$ at fixed $w_0$ keeps only the subsets opposite to $I_0$ in this bit. They have total fugacity $A/(1+e^{|v_j|})$. Unrestricted geometric sums bound their contribution, with the same relative saving. These estimates hold on the complex neighborhood by the absolute bounds and the lower bounds for $|L_\pm|$. Cauchy's estimate gives the higher mixed derivatives.

### 4.2. The remaining sites

Let $\omega$ denote principal phases of the coordinates $x,x_i,z,y_j$, with the first multiplied by $a$ and the scalar phases negated, so the complex log coordinates have increments $\mathrm i\omega$. With the ground sites omitted, a symmetric monomial has log weight at most $-\beta_3$ on the real constraints. The log of $T_F$ is analytic in a neighborhood of radius $e^{-o(H)}$ even when some ground constraints are no longer imposed, and its derivatives of each fixed order are bounded by $a e^{o(H)}$. Indeed on a small enough neighborhood the moduli of symmetric monomials are separated from one by $\gtrsim R^{-C}$. The exterior monomials with modulus at least $1/2$ have $\sum_{i\ge3}v_i\lesssim(1+W)R^C$ for their site exponents by (10), so their arguments stay small near the real radii. For subsets with fugacity at most one at $p_0$, sum absolute monomial weights using their total fugacity $O((1+W)R)$ from [Radii Section 2.3](Radii.md#23-uniform-consequences). For the possible exterior subset of greater fugacity restrict first to $\sum_{i\ge3}v_i\le C(1+W)R^{C'}$, with the constants large enough that beyond this cutoff half the decay on those axes already absorbs $e^{W+1}$. There are $O(a\Lambda^{C''})$ sites within the cutoff, with each individual analytic log bounded by $O(1+W)$ there. The tail is bounded by a geometric sum. Cauchy's estimates give the derivative bounds. All these statements apply to $F+e$ too.

On this real neighborhood we have, for some $H_0=h_* e^{-o(H)}$,
$$
 \nabla^2\log T_F\succeq H_0\,\mathrm{Id},\qquad
       |T_F(\omega)|/T_F(0)\le
                         \exp\{-H_0\min(1,\|\omega\|^2)\}.                    \tag{13}
$$
We give details, including a stronger directional form of the first bound. In $I_0$ take the progression of sites with $\alpha v_2\in[1,2]$ at $p_0$, exponent one on axis three and zero on later axes. In the same subset take another such progression for each $i\ge3$ with one additional unit on axis $i$. In each subset differing from $I_0$ in one bit use the first progression. All these sites belong to $T_F$. Each progression has length comparable to $X=1/\alpha=a e^{-o(H)}$ and fits in either cap.

The first progression has monomial weights between $e^{-o(H)}$ and $e^{o(H)}$ since the maximal fugacity is at least $A 2^{-m}$, $W=o(H)$, and $\beta_3=O(\log\Lambda)$. For any other progression the extra cost is exactly one factor $e^{-\beta_i}$ or $e^{-|v_j|}$ at $p_0$. Thus the weights are bounded below by $e^{-H/4-o(H)}$ for a change in $E_0$ and by $e^{-H-o(H)}$ for a change in $E_1$, using (10). These bounds persist on the real neighborhood. Squaring the modulus of each elementary factor shows that the log loss at angle $\theta$ is at least its corresponding lower bound times $e^{-o(H)}(1-\cos\theta)$. For the exterior factors one may use $u/(1+u)^2$ at weight $u$. For the symmetric factors $0<u<1$ the loss is $\tfrac12\log(1+2u(1-\cos\theta)/(1-u)^2)$, which is at least a fixed constant times $u(1-\cos\theta)$.

For $b'\asymp X$ consecutive integers and principal angle $v$, the average of $1-\cos(\phi+jv)$ is bounded below by a constant times $\min(1,(b'v)^2)$ uniformly in $\phi$. Use the modulus of the geometric sum for $b'|v|$ large, the uniform limit of the normalized modulus on compact intervals away from zero, and the second moment of differences for $b'|v|$ small. Apply this to the first progression to control $\min(1,\omega_s^2)$, allowing a loss $(a/X)^2=e^{o(H)}$. For each other progression subtract its phase from the first at identical exponents on axis two. By the triangle inequality on the unit circle this controls the squared principal angle of its changed coordinate, with the indicated cost. Finally, for $|\omega_s|\le1$ the phase of the first progression controls the count angle modulo $2\pi$ after subtracting the axis-two phase, the third angle and the column contributions. The axis-two phase has absolute value at most $2|\omega_s|$ and there are only $m+1$ further angles to subtract. Squared principal angle and squared chordal distance are comparable. Summing all these bounds costs at most powers of $m+1$ and $a/X$, proving the second part of (13). Unused sites cannot increase the modulus.

For small angles the same subtraction gives the stronger bound
$$
             u^{\mathsf T}(\nabla^2\log T_F)u
                \ \ge\ e^{-o(H)}
                  \left(a e^{-H/4}\|u_0\|^2+h_*\|u_1\|^2\right).
$$
Indeed to recover the angle of $w_0$ from the first progression we need subtract only the axis-two phase and the third angle, both in $E_0$. The other differences each use only the first progression and the one for the changed coordinate. Take the limit of the log loss divided by half the squared scale of the angle. This proves the first part of (13) as well since changing coordinates costs $e^{o(H)}$.

All these bounds hold with $T_F B_F$ in place of $T_F$, after a possible change in the factors $e^{-o(H)}$. For the Hessian use the final bounds in Section 4.1. Its $E_0$ block for $\log B_F$ costs at most $a e^{-H+o(H)}$ and all other blocks at most $a e^{-5H/4+o(H)}$. Near zero in the modulus estimate apply these same bounds to Taylor's formula for $\log B_F$, whose first derivative in imaginary directions has zero real part. The directional lower bound on the site loss holds also on this small ball by the same progression proof, since there is no wrapping of the changed count angle on a sufficiently small ball of radius $e^{-o(H)}$. Beyond that radius use the torus bound $\exp(\mathcal R)$ and $\mathcal R\le a e^{-2H+o(H)}$. The same conclusions apply at the old endpoint.

### 4.3. The change of cap

For points in a sufficiently small complex neighborhood of $p_0$ write $\alpha'=\Re s/a$. The absolute changes in the logs of $T_F$ and $B_F$ on increasing the cap by $e$ at fixed shape are bounded in total by
$$
       \mathcal E=e (R(1+W))^{C} \exp\{C(1+W)-\alpha'(F-D-m)\}.                \tag{14}
$$
Constants in this estimate are independent of the number of columns. In each added diagonal of total scalar degree $L\ge F-D-m$, summing monomials gives at most $C R^{C} e^{-\alpha' L}$ since $\Re\beta_i-\alpha'\gtrsim R^{-C}$ for $i>2$. For the thermal product sum over subsets using $A$, and note that each added weight is $o(1)$. For $B_F$ the added powered sums in a block at cycle length $u'$ cost at most
$$
           e\,C^{u'}A e^{(u'-1)W} R^C e^{-\alpha'(F-D-m)}
$$
by the same argument. In the block numerators interpolate the added quantities with a complex parameter. On a disk of radius
$$
        c_0 X\exp\{\alpha'(F-D-m)\}/(e R^{C_0})
$$
the singleton changes by at most a small relative constant and the other block bounds in (11) persist. Choose $C_0$ large and $c_0$ small. The disk radius tends to infinity since $e=O((r+1)R^2)$ and $r=O(a^{4/5}\Lambda^5)$. The log variation on this disk is $O(D)$ by (11) including the singleton terms. Cauchy's estimate and $D/X\lesssim (1+W)R$ give (14). In particular
$$
          \mathcal E=o(c+1),\qquad
      \mathcal E e^{\alpha'r_0}=o(1)
                 \quad\text{if }c=0,\quad F-r_0\ge N_T/3 .                  \tag{15}
$$
Indeed $\alpha' a\gtrsim (1+W)\sqrt R$, $\alpha' N_T\gtrsim(1+W)R^{1/10}$, $D+m=o(a/R)$ and $e\lesssim(c+1)R^2$.

## 5. Separating the ground factors

### 5.1. A perturbed point and a polynomial

There is a stationary point $p_*$ of the log of
$$
                     H_*=x^{-M'} z^{-n} y^{-h}P_F B_F
$$
with $\|p_*-p_0\|\le e^{-H/8}$ and all the symmetric constraints. We use $H_*$ also for its value there. Indeed minimize within this ball subject to the constraints. The log tends to infinity at symmetric poles. Its Hessian has the directional lower bound of Section 4.2, with the ground terms also convex. At $p_0$ the added gradient has norms at most $a e^{-H+o(H)}$ on $E_0$ and $a e^{-5H/4+o(H)}$ on $E_1$ in the changed coordinates. Using half the lower quadratic bound to absorb this linear term costs at most
$$
        e^{o(H)}\left(\frac{(a e^{-H})^2}{a e^{-H/4}}+
                       \frac{(a e^{-5H/4})^2}{h_*}\right)
                            \le h_*e^{-H/2+o(H)} .
$$
The remaining half gives at least $h_*e^{-H/4-o(H)}$ on the spherical boundary. This places the minimum in the interior and proves uniqueness in the ball. The count equation gives total ground mean $O(a)$ and remaining mean $N_T+O(a e^{-H/8+o(H)})\sim N_T$ by (6),(10)–(13).

We give a detail on ordering, used again below. At $p_*$ the column coordinates are decreasing and the later scalar prices increasing, weakly. For either pair interchange subtract the linear target term. The log of the site product alone is convex and symmetric on the segment to the transposed point. For a gap small enough that the segment stays in the local neighborhood, the Hessian of the log including the symmetric small coefficient is strictly positive there. For a larger gap use convexity of the site log on the whole segment, with the directional lower bound of Section 4.2 only on the initial portion of length $e^{-o(H)}$. The derivative of this site log at the midpoint vanishes in the direction of interchange by symmetry.

To quantify the resulting sign, a unit direction of interchange either has an $E_0$ component of norm at least $1/\sqrt2$ in the changed coordinates, or lies entirely in $E_1$. This follows because the two entries are $\pm1/\sqrt2$ and the extra count component is their sum over the fixed subset. In the first case the derivative of the site log at the initial point towards the midpoint is at most $-a e^{-H/4-o(H)}$, which dominates the possible error $a e^{-H+o(H)}$ from $\log B_F$. In the second case it is at most $-a e^{-H-o(H)}$, which dominates $a e^{-5H/4+o(H)}$. Thus each pair of derivatives of the combined log is ordered like its coordinates. The target slopes are $h_j$ and $-M_i'$, proving the assertion by stationarity. At equal coordinates the corresponding derivatives agree. This argument uses no bound on the small coefficient far along the segment. It applies also to the thermal and small factors alone after removal of the ground terms, using the thermal constraints.

Replace $C(y)$ by the Laurent polynomial $C_J$ of [I Section 5](../ternary-interval/Interval.md#5-expanding-the-ground-sites). More explicitly replace each $(1+u)^{-1}$ by
$$
     \frac1{1+L_0}\sum_{i=0}^J
                  \left(\frac{L_0-u}{1+L_0}\right)^i,\qquad
         L_0=e^{4H},\qquad J=\lceil e^{12H}\rceil .
$$
Here $u=y_j/x_i$ has real radius at most $e^{3H}$ by (10). Near $p_*$, on a complex neighborhood of radius $e^{-O(H)}$, the relative error in the whole product is at most $\exp(-e^{7H})$. Use the geometric remainder. On this neighborhood $\Re u\ge|u|/2$ and $|u|\le e^{3H}<L_0$, so $|L_0-u|^2\le L_0^2-L_0|u|+|u|^2\le L_0^2$. On the whole torus the polynomial and its product with both alternants cost at most $\exp(e^{14H})$.

In each original coefficient the absolute replacement error is at most
$$
                         H_*\exp(-e^{6H}).                                    \tag{16}
$$
For this bound first decrease the $v_j$ by at most $a^{-5}$ to avoid all the crossing log radii $0,-\beta_i$ by at least $a^{-7}$. The log value of $H_*$ changes by $O(1)$ by the ground mean bound and (11)–(13), since the shifts can only decrease the ground means. At the displaced point the old real value divided by the new is bounded, using (12),(14),(15) and the sum of the new one-variable diagonals bounded by $C e A e^{-\alpha'(F-m)}$. The count change contributes $z\le e^{W+1}$. For $c=0$ we have $z<1$ by the empty symmetric subset. For $c>0$ the factor $e^{-Wc}$ in (12) absorbs $e^W$, and its remaining cost $(D e^{o(H)}/a)^c\le e^{-cH+o(cH)}$ absorbs the cap changes of size $\exp(o(c+1))$. Near zero the replacement error and the elementary modulus estimates give (16), allowing the factors $\exp(O((d+k)^2H))$ from both alternants and the column shift. Elsewhere (13) gives loss $\exp(-a^{1-o(1)})$ beyond the indicated neighborhood. The original reciprocals on the displaced torus cost at most $\exp(O_k(m\Lambda))$. The polynomial integrals can now be moved back.

### 5.2. Schur expansions of increasing rank

We recall [I Sections 5.1–5.2](../ternary-interval/Interval.md#51-schur-expansion-and-the-lists-of-indices) to make the dependence on rank explicit. At each symmetric cardinality $j$ let $k_j=\binom mj$, $\mathcal Y_j=(y_{I'}:|I'|=j)$ and $A_L=(1,x,\ldots,x^L)$. Expand the ground factors by Cauchy, taking $\pi_j$ of length at most $k_j$. Put
$$
       l=\sum_j|\pi_j|,\qquad G=\prod_j s_{\pi_j}(A_{F-j}).
$$
Here $k_j\le2^m=e^{o(H)}<F-m$ eventually. Decompose $\prod_j s_{\pi_j}(\mathcal Y_j)$ into irreducibles of highest weight $\sigma$ and use all rational dominant $\kappa$ with $c^h_{\sigma,\kappa}>0$ in the tensor product rule. A list $\mathcal L$ consists of these shapes with $l\le n$, weighted by the restriction multiplicity times $c^h_{\sigma,\kappa}$. For $m=0$ omit the column data. The new coefficient for a list is the integral with positive real factor
$$
             H_{\mathcal L}=x^{-M'}z^{-(n-l)}y^{-\kappa-\partial}
                                                G T_F B_F                    \tag{17}
$$
times $\Delta_0 C_J\mathcal V(y)\mathcal V(x_3,\ldots,x_t)$, using the same expressions at the complex phases. The list weight is external.

These weights are nonnegative and their sum is at most $\exp(e^{O(m+1)}\Lambda^{O(1)})\le\exp(e^{H})$ eventually. Indeed $h-\kappa$ is a weight of $\sigma$ by the highest vector argument of I. Thus the entries are bounded in modulus by $O((m+1)n)$, as $\sigma$ has degree at most $ml$. Count possible lists by their entries, with at most $2^m+2m$ entries. Bound multiplicities by dimensions using Weyl's formula at ranks $m$ and $k_j$, allowing determinant twists. Also
$$
                   H_{\mathcal L}(p_*)\le H_* e^{O(m^2 H)}                      \tag{18}
$$
since $y^{h-\kappa}$ is bounded by the corresponding character and the cost of $y^{-\partial}$ is bounded by $e^{O(m^2 H)}$.

When $c>0$, pair the old integral with the same list at cap $F+e$, count $n-1$ and shape $\eta_-$. The extra $z$ gives zero after integration if $l=n$. When $c=0$ let $r_0=|\pi_0|$. Pair with the list having $r_0-1$ in place of $r_0$ at the old cap, using a zero old term at $r_0=0$. This pairs every old term since $\mathcal Y_0$ is trivial. Write $G_-$ for the corresponding product at the old endpoint.

### 5.3. Relative cap bounds for a list

The log of $G$ has derivatives of fixed positive orders bounded by $a e^{o(H)}$ locally, and is convex as a function of $s$ on the real interval. Indeed in [I (22)](../ternary-interval/Interval.md#52-principal-specializations) each elementary log factor $\log(1-x^v)$ has bounded such derivatives since $s\gtrsim1$, with at most $O(n+\sum k_j^2)$ factors in all. The initial monomial contributes at most $O(2^m n/a)$ to the first derivative. Convexity follows from the tableau expansion.

Crucially, with all $\pi_j$ fixed, the change in $\log G$ under the cap increase has modulus at most
$$
                  C e\, n\alpha' e^{-\alpha'(F-m-2^m)}.                        \tag{19}
$$
For one unit of increase at cap $L$ on a row $i$ the numerator interval in I (22) gives the quotient
$$
                   \frac{1-x^{L+2-i+\pi_{j,i}}}{1-x^{L+2-i}} .
$$
Its difference from one is bounded by $C e^{-\alpha'(F-m-2^m)}\pi_{j,i}\alpha'$ since $|1-x|\lesssim\alpha'$. Sum the row lengths over the whole list, then the steps. In particular (15) applies to (19) too, since $\alpha' 2^m=o(1)$.

When $c=0$, $r_0\ge1$, use first the exact quotient for the empty subset
$$
             \frac{h_{r_0-1}(A_{F+1})}{h_{r_0}(A_F)}
                                   =\frac{1-x^{r_0}}{1-x^{F+1}},
$$
then (19) for the remaining cap changes. Write
$$
       \mathcal W=1-z^{\mathbf1_{c>0}}\frac{G_-}{G}
                               \frac{T_{F+e}}{T_F}\frac{B_{F+e}^-}{B_F}.       \tag{20}
$$
On a complex neighborhood of $p_*$ of radius $e^{-O(H)}$ this is bounded, uniformly in the lists, by (12),(14),(15),(19). The old term in (20) is zero at $c=0,r_0=0$. We only divide by the products locally. Elsewhere estimate the two integrands separately at real radii using their moduli as in (13).

### 5.4. Localizing the sums

Call a list close when $\|\nabla\log H_{\mathcal L}(p_*)\|\le a^{11/20}$. Within distance $a^{-2/5}$ of $p_*$ we have
$$
       H_0\,\mathrm{Id}\preceq \nabla^2\log H_{\mathcal L}\preceq
                                      a e^{o(H)}\,\mathrm{Id}              \tag{21}
$$
with $H_0=h_*e^{-o(H)}$ as in (13). After the ground expansion the only constraints needed to move the circles are the thermal ones, which hold here. For a list outside this threshold move $a^{-23/50}$ against the gradient. The log decrease is at least $a^{9/100}-a^{8/100+o(1)}$. Use (18), (20), absolute bounds on $G$ and $G_-$ by the tableau formula, (13) at both endpoints and the polynomial bound after (15). Even including all weights, the total absolute contribution of the nonclose differences is at most $H_*\exp(-a^{7/100})$.

Each close list has a stationary point $p$ of $\log H_{\mathcal L}$ within $a^{-9/20+o(1)}$ of $p_*$, by minimizing in a ball of radius $3a^{11/20}/H_0$. At $p$ the later scalar and column coordinates are ordered as in Section 5.1, now strictly within each list of coordinates. The targets are $-M_i'$ and $\kappa_j+\partial_j$, respectively, with successive differences at least one. On the transposition segment the maximum symmetric subset log fugacity stays at most $a^{-9/20+o(1)}$ by convexity of the maximum. Thermal constraints hold since the prices on axes after two stay at least a constant times $R^{-C}$ there. For small gaps the upper Hessian estimate gives a gap at least $a^{-1-o(1)}$ in each of the two lists. The larger gaps satisfy this automatically.

At the stationary point $n-l=\partial_w\log(T_F B_F)\sim N_T$ by (6),(10)–(13) and both displacement bounds. Thus for $c=0$, $F-r_0\ge F-l\ge N_T/2$ eventually by (5). Equations (12),(15),(19),(20) give, locally even on a complex neighborhood of radius $e^{-O(H)}$,
$$
           \mathcal W=\begin{cases}
                    1+o(1),& c>0,\\
                    x^{r_0}(1+o(1)),& c=0 .
                         \end{cases}                                         \tag{22}
$$
For the second line divide the cap errors by $|x|^{r_0}$ and use the exact quotient above. The factor $x^{F+1-r_0}$ tends uniformly to zero. Thus at $p$ the multiplier is positive and at least $\exp(-O((1+W)R))$. Its derivatives relative to its value cost $e^{O(H)}$ on a smaller such neighborhood by (22) and Cauchy's estimate.

## 6. Alternating integrals

Fix a close list. Write $b_0=t+m$, $L=\log(G T_F B_F)$ and $\mathcal H=L''$ in the coordinates of Section 3.1. Define
$$
     V=\mathcal V(y)\mathcal V(x_3,\ldots,x_t),\qquad A_0=\Delta_0 C_J\mathcal W .
$$

**Lemma 2.** With the polynomial replacement of Section 5.1 the new coefficient minus its paired old coefficient, before multiplication by the list weight, is
$$
       \frac{H_{\mathcal L}(p)\Delta_0(p) C(y(p))\mathcal W(p)V(p)}
                 {a(2\pi)^{b_0/2}\sqrt{\det\mathcal H(p)}}(1+o(1)).          \tag{23}
$$
The error is relative, uniformly in the two sets of gaps, including when the original column heights or leading lengths agree.

**Proof.** The phase coordinates of (13) give Jacobian $1/a$. Outside the cube $\|\omega\|_\infty\le a^{-2/5}$, the absolute error is at most
$$
                    H_{\mathcal L}(p)\exp(-a^{1/5-o(1)})
$$
by (13), the real ratio bounds in Section 5, the tableau formula for $G,G_-$ and the global polynomial bound. This is negligible even after division by the other factors of (23). Indeed there are $O(b_0^2)$ differences, each at least $a^{-1-o(1)}$ in absolute value by Section 5.4 and (10). For $\Delta_0$ use $1-x\asymp\alpha$ and $1-x_i/x\gtrsim R^{-C}$. The reciprocal of $C$ costs $\exp(O_k(m H))$. Use (21) and (22) for the remaining factors. Together these losses are at most $\exp(e^H)$ eventually.

For the cube we use the simultaneous version of [I (30)](../ternary-interval/Interval.md#62-alternation-at-the-stationary-point). For a complex point $p'$ near $p$ put
$$
 \begin{aligned}
 \mathcal D(p')={}&\frac{\sqrt{\det\mathcal H(p')}}{(2\pi)^{b_0/2}}
     \int_{\|\omega\|_\infty\le a^{-2/5}}
       \exp\{L(p'+\mathrm i\omega)-L(p')
                             -\mathrm i\nabla L(p')\cdot\omega\}\\
 &\hspace{13mm}\cdot
       \frac{A_0(p'+\mathrm i\omega)}{A_0(p')}\,
                            V(p'+\mathrm i\omega)\,d\omega .
 \end{aligned}                                                               \tag{24}
$$
At $p$ the subtracted derivative agrees with the target in (17). Varying this derivative with the center makes the integrand alternating under simultaneous permutation of column variables and their angles, and separately under permutation of later scalar variables and their angles. In particular $\mathcal D$ vanishes on each corresponding equality hyperplane in its domain. The factors $G,\mathcal W$ have this symmetry since $\pi_j$ are fixed and all column character data have already been extracted in (17).

Take a fixed sufficiently large $K_1$ and use a complex ball of radius $e^{-K_1 H}$ around $p$. Throughout this ball,
$$
      \|\mathcal H(p)^{-1/2}(\mathcal H(p')-\mathcal H(p))
                                      \mathcal H(p)^{-1/2}\|\le 1/4
$$
by (21), $h_*\ge a e^{-H}$ and the third derivative bounds $a e^{o(H)}$ of Sections 4 and 5. In particular the real part of $\mathcal H(p')$ is at least $3\mathcal H(p)/4$. Continue the square root from the positive real value. The nonvanishing and relative derivative bounds $e^{O(H)}$ of (22) hold for $A_0$ on this ball. For $\Delta_0$ use that differentiation of $1-x$ in $s$ gives $x/a$. For $C_J$ use its relative approximation in Section 5.1. These bounds apply also on the integration cube around such points, by increasing $K_1$ if necessary.

The analytic function $\mathcal D$ vanishes on each same-list equality hyperplane, and is divisible by the product of the corresponding linear differences. Divide successively since the next vanishing persists off the previous hyperplanes and then by continuity on their intersections. The exponential differences differ from the linear ones by nonvanishing analytic factors on the ball, as the imaginary parts are small. Thus $\mathcal D/V$ extends analytically across all the equalities there. We estimate the quotient directly on suitable contours.

Put $\tau=e^{-2K_1 H}$ and $\rho=\tau/(10(b_0+1))$. In each ordered list $v_1,\ldots,v_m$ and $\beta_3,\ldots,\beta_t$ at $p$, join adjacent entries across gaps smaller than $\tau$. In one resulting group let $[u_1,u_2]$ be the real span of its entries. Use for the $j$-th coordinate in the group, starting at one, the rectangle
$$
       [u_1-j\rho,u_2+j\rho]+\mathrm i[-j\rho,j\rho].
$$
The product of the rectangles, with the two other coordinates fixed, contains $p$ in its relative interior and lies inside the ball. When every varying coordinate is on its boundary, each same-list log gap has modulus at least $\rho$. Indeed the rectangles for a single group are nested with boundary distances at least $\rho$, and distinct groups are separated by their real parts.

On these boundaries the modulus of each exponential difference, divided by the larger of the two exponential moduli, is at least a constant times $\rho$. Use $|1-e^{-v}|$ for $\Re v\ge0$ and small imaginary part. For every $\omega$ in the cube it follows by multiplying the factor ratios that
$$
        \frac{V(p'+\mathrm i\omega)}{V(p')}=1+
                  O(b_0^2 a^{-2/5}/\rho)=1+O(a^{-2/5+o(1)}).
$$
Here $1/\rho=a^{o(1)}$ by (7). This estimate charges the number of pairs once. Dividing an absolute error by the whole product of the gaps could be much more costly.

Using (24) with this ratio yields, uniformly on the product of the boundaries,
$$
                   \frac{\mathcal D(p')}{V(p')}=1+O(a^{-1/8}).               \tag{25}
$$
Indeed the exponent beyond its quadratic part is $O(a^{-1/5+o(1)})$ and the relative change of $A_0$ is $O(a^{-2/5+o(1)})$. The normalized integral of the absolute Gaussian costs at most
$$
        \left(\frac{|\det\mathcal H(p')|}{\det\Re\mathcal H(p')}\right)^{1/2}
                        \le (5/3)^{b_0/2}=a^{o(1)}
$$
using the relative matrix estimate and $b_0\le k+d=o(\Lambda)$. The Gaussian outside the cube is negligible by the same estimate with half the decay retained, since $H_0=a^{1-o(1)}$. The full normalized complex Gaussian integral equals one by analytic continuation from real positive matrices.

Apply the maximum modulus principle successively in the rectangles to the extended quotient minus one. This proves (25) at $p$ as well. Empty lists require no contours.

Now substitute in the integral at $p$, using $C_J(p)/C(y(p))\to1$. This proves (23). All its leading factors are positive by the ordering in Section 5.4. $\square$

## 7. A list of sufficient size

To complete the comparison we need a quantitative lower bound for at least one term of (23). Work at $p_*$ before changing the point for each list.

### 7.1. Ground counts

For a symmetric subset $I'$ write $j=|I'|$, $L'=F-j$, $u=z_{I'}<1$ and $g_b(L')=h_b(A_{L'})$. Put
$$
     K_{L'}(u)=\prod_{i=0}^{L'}(1-ux^i)^{-1},\qquad
     \mathbb P(Z=b)=u^b g_b(L')/K_{L'}(u).
$$
Thus $Z$ is a sum of independent geometric counts. Round its mean $\mu$ to $k_{I'}=\lfloor\mu+1/2\rfloor$. Uniformly over the subsets,
$$
 \mathbb P(Z=k_{I'})\ge a^{-C},\qquad
 \left|\partial_s\log g_{k_{I'}}(L')-\partial_s\log K_{L'}(u)\right|
                                \lesssim (1+\Lambda)/s .                      \tag{26}
$$
Keep the integer count and $u$ fixed in the derivatives.

Here are details on the scales in [I Section 7.1](../ternary-interval/Interval.md#71-rounding-one-ground-count). We have $\mu=O(a)$ by Section 5.1, so $(1-u)^{-1}=O(a)$ and $\mathbb E Z^2=O(a^2)$ by adding geometric variances. The successive probability ratio $u(1-x^{L'+b})/(1-x^b)$ decreases in $b$. If a mode is below the rounded mean, then $\mathbb E(Z-k_{I'}+1)_+\ge1/2$ gives probability $\gtrsim a^{-2}$ above or at the rounded mean by Cauchy–Schwarz. Removing the tail above $a^3$ loses $O(a^{-4})$. On the remaining interval the largest mass is at the rounded mean. For a mode above, use $(k_{I'}+1-Z)_+$ on the other side. For equality use the cutoff directly. This proves the first bound.

For the other bound write
$$
     k_*=\alpha^{-1}\log\frac{1-u e^{-\alpha L'}}{1-u},\qquad
                      Q(v)=v/(e^{\alpha v}-1).
$$
The first expression is the integral of the decreasing mean summand on $[0,L']$, so $0\le\mu-k_*\le u/(1-u)$. The integral identity [I (34)](../ternary-interval/Interval.md#71-rounding-one-ground-count) gives
$$
       \int_0^{k_*}\big(Q(v)-Q(v+L')\big)\,dv
              =\int_0^{L'} \frac{v u e^{-\alpha v}}{1-u e^{-\alpha v}}\,dv .
$$
The right integrand is unimodal and the two $Q$ terms are decreasing, all bounded by $1/\alpha$. Thus replacing integrals by sums at integer endpoints costs $O(1/\alpha)$. Moving the upper limit on the left from $k_*$ to the rounded count costs at most
$$
              O(1/\alpha)+O(Q(k_*)/(1-u))=O((1+\Lambda)/\alpha),
$$
since $\alpha k_*=O(\Lambda)$ and $e^{-\alpha k_*}=O(1-u)$ by $\alpha L'\to\infty$. These sums are the negative log derivatives in $\alpha$ by the row formula of Section 5.3. Divide by $a$ to prove (26).

### 7.2. The two kinds of character

For each symmetric size order the subsets by decreasing $y_{I'}$, with ties in increasing lexicographic order. The rounded counts form a partition $\pi_j$ since the means are increasing in fugacity. Put
$$
             \sigma_i=\sum_{I'\ni i} k_{I'},\qquad
             \kappa=\operatorname{sort}_{\downarrow}(h-\sigma).
$$
As in [I Section 7.2](../ternary-interval/Interval.md#72-choosing-the-characters), the ordered exterior basis gives a flag preserved by the upper triangular group, since replacing an index by a smaller one gives an earlier subset whenever nonzero. Tensor the highest lines for these ordered bases. This gives an occurrence of the dominant weight $\sigma$ in the restriction. The PRV theorem as used there gives $c^h_{\sigma,\kappa}>0$ because $\sigma$ plus a permutation of $\kappa$ is the dominant weight $h$. Determinant shifts allow negative entries in $\kappa$.

Each entry of $h-\sigma$ differs from the corresponding entry of $\nabla_v\log(T_F B_F)(p_*)$ by at most $2^m$. The latter vector is decreasing by Section 5.1. Sorting therefore changes each entry by at most $2^{m+1}$. Also $n-l=\partial_w\log(T_F B_F)(p_*)+O(2^m)\sim N_T$, so $l\le n$. This constructs a list of positive weight, including for $m=0$ with the empty character convention.

We compare the principal specializations in the list with the one-row counts. From [I (22)](../ternary-interval/Interval.md#52-principal-specializations),
$$
           \log\frac{G}{\prod_{I'}g_{k_{I'}}(F-|I'|)}
                \ge -C\left(2^m n\alpha+(1+\Lambda)\sum_j k_j^2\right),       \tag{27}
$$
where only symmetric subsets occur. The initial power of $x$ has exponent at most $2^m n$. The numerator intervals shift by at most $k_j$ per row, so only $O(k_j^2)$ factors at indices at least $F-m-2^m$ can differ at that size. They are bounded away from zero. Extra denominator factors help, and each pair factor is at least $1-x\gtrsim 1/a$. The difference of the log derivatives in $s$ is at most $C(2^m n/a+\sum k_j^2)$ by the same cancellations and the elementary derivative bound from Section 5.3.

It follows that for this list
$$
  \|\nabla\log H_{\mathcal L}(p_*)\|\le e^{o(H)},\qquad
                  H_{\mathcal L}(p_*)\ge H_*\exp(-e^{2H}).                  \tag{28}
$$
In fact use (26),(27) for $s$, leave the later scalar derivatives unchanged, and use the rounding and sorting bounds for the count and columns including $\partial$. These losses are polynomial in $\Lambda,2^m$ and $m+1$, which gives the first assertion. For the value, the quotient equals the product of the probabilities in (26), the ratio in (27), and $y^{h-\sigma-\kappa-\partial}$. The last factor has log of size $O(m(2^m+m) H)$. This gives (28) by (7),(10).

### 7.3. Conclusion

The chosen list is close. Its change of log value on moving to $p$ is $o(1)$ by the lower Hessian bound (21) and the gradient estimate in (28), or by completing a square in the lower quadratic estimate. From (23) and the bounds at the start of its proof, the contribution is at least
$$
                              H_*\exp(-e^{3H}).
$$
All close contributions have the same positive sign. The displayed lower bound dominates both (16) and the nonclose error of Section 5.4 since $H=o(\Lambda)$. This gives strict increase at the step chosen for strict decrease, a contradiction. Hence Theorem 1 holds. $\square$

## 8. Comparison of the criteria

Fix $k\ge3$. Take
$$
 \begin{gathered}
      b=a+1,\qquad B=\lfloor a^2/(\log a)^2\rfloor,\qquad
      q=a,\qquad m_0=\lfloor(a-k)/2\rfloor,\qquad
      d_a=\left\lfloor\frac{\log a}{\sqrt{\log\log a}}\right\rfloor,\\
      \lambda=(A,B,q^{k-2},d_a^{m_0},0^{a-k-m_0})
 \end{gathered}
$$
where superscripts denote repetition and $A$ is set by total size. This is a partition eventually. Theorem 1 applies at $\zeta=\Lambda/10$ since $d_a=o(\Lambda)$. Even adding $\lfloor a^{9/10}\rfloor$ to the first length after row $k$ and subtracting it from $A$ is allowed eventually by (1).

For any fixed initial block size and any fixed width $d_0$, the distance below that block from **every** interval of width $d_0$ is at least $(a/2-O(1))(d_a-d_0)$ eventually. Pair one row of length $d_a$ and one of length zero. Their combined distance is at least $d_a-d_0$. This rules out the hypothesis of L Theorem 1 for every fixed choice, since $U_k\le a$. The comparison here concerns those sufficient conditions and makes no exclusivity claim about other arguments.

For the moving interval in (2), one may instead take $b=a+\lfloor a^{3/4}\rfloor$ and add $r=\lfloor a^{1/3}\rfloor$ to each of the last $a-k$ entries, adjusting $A$. The same distance calculation applies. Replacing $d_a$ by $\lfloor(\log a)^2\rfloor$ in either basic example leaves the growing interval criterion as well. The proof provides no general comparison at that scale. The unrestricted ordinary conjecture remains open in this work.
