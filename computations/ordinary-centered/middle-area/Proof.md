# An arbitrary area below separated long rows

Research draft of 24 December 2026. All proofs here and the earlier project results used in them await independent review. We compare ordinary multiplicities over the complex numbers.

## 1. Statements

Write $\lambda\vdash ab$ with zeros appended and put
$$
         S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
                  H=\ell(\lambda).
$$

**Theorem 1.** For all sufficiently large $a$, uniformly for $b\ge a$ and integers $k\ge3$, put $\Lambda=\log a$ and $C_k=10^{24+10(k-3)}$. Then
$$
       \boxed{\qquad \max(H,\lambda_{k+1})\le a/\Lambda^{C_k}
                                \quad\Longrightarrow\quad S\le T .\qquad}      \tag{1}
$$
The first $k$ rows are unrestricted. The lower diagram can have any area allowed by the two bounds. The logarithmic powers are very large. A simpler consequence, for each fixed $\epsilon>0$ and sufficiently large $a$, is
$$
        \boxed{\qquad k=\lfloor(\log\log a)/25\rfloor,\quad
           \max(H,\lambda_{k+1})\le a^{1-\epsilon}
                                \quad\Longrightarrow\quad S\le T .\qquad}     \tag{1a}
$$
Indeed $C_k\le \Lambda^{(2/5)\log 10}$ eventually, so $C_k\log\Lambda=o(\Lambda)$. In particular this covers any fixed number of leading rows and a square of side $\lfloor\sqrt a\rfloor$ below them. Both the height and next-row bounds matter in this result.

**Theorem 2.** For all sufficiently large $a$ and $b\ge a$, take any $0<\sigma\le1/10$ with $a^\sigma\ge\Lambda^{10^{23}}$. Put
$$
          \delta=\sigma/10^5,\qquad \eta=\sigma/10^{10},
                             \qquad \theta=\sigma/10^{20}.
$$
Then $S\le T$ if there is a $t$ with
$$
      3\le t\le a^\theta,\qquad \lambda_t\ge a^{1-\eta},\qquad
                    \max(H,\lambda_{t+1})\le a^{1-\sigma}.                   \tag{2}
$$
Here we use a gap in the lengths and allow a larger rank. Neither theorem gives an onset or a proof of the unrestricted conjecture.

### 1.1. Reduction and the choice of rank

Suppose there are failures $S>T$ as $a\to\infty$, under either hypothesis. We can take $b>a$. Put
$$
   B=\lambda_2,\quad q=\lambda_3,\quad R=a^2/B,\quad M=1+\log R,\quad
      \Lambda=\log a,\qquad g=b-a.
$$
The following restrictions hold eventually, with $\lesssim$ denoting an absolute or fixed-parameter upper bound up to a constant.
$$
 \begin{gathered}
    g=o(a),\quad \lambda_1\sim a^2,\quad R\to\infty,\quad R\lesssim\Lambda^2,\\
           a/M\lesssim q\lesssim a R^2,\qquad
                         \sum_{i\ge3}\lambda_i\lesssim aR^3.                  \tag{3}
 \end{gathered}
$$
Here are the previous results used for this deduction. The [relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [quadratic second row](../quadratic-second/Second.md#1-result-and-outline) give $g=o(a)$ and $B=o(a^2)$. The [absolute row bound](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) gives $q=O(a^{3/2})$. The area after row two is then $o(a^2)$ by the hypotheses, bounding the leading block there by $kq$ or $tq$. Hence $\lambda_1\sim a^2$. The [first-row estimate](../binary-minors/Minors.md#1-the-first-row) and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) give the bound on $R$. The [third-row comparison](../third-row/Third.md#1-results) gives the lower bound on $q$. In [the variation estimate, Theorem 2](../thin-classes/Thin.md#1-the-comparison), use just two leading rows, with $p=2/3$. Thus $Z^2=O(R^3)$. Since $H=o(a)$ the linear part of its variance compares each nonzero part below row two with order $a$ zeros. This gives the area bound. The quadratic term gives $q=O(aR^{3/2}+R^3)$, which suffices.

For (1), since $H\ge1$, we must have $C_k\log\Lambda\le\Lambda$, so $k=O(\log\Lambda)$, as used in (3). Consider the $k-2$ disjoint half-open intervals
$$
       (a^{1-\sigma_i},a^{1-\sigma_i/10^{10}}],\qquad
       \sigma_i=\min(1/10,C_k \log\Lambda/\Lambda)\,10^{-10 i},
                              \quad 0\le i\le k-3.
$$
Here $\min(1/10,C_k\log\Lambda/\Lambda)\ge C_k\log\Lambda/(10\Lambda)$, so $\sigma_{k-3}\Lambda\ge10^{23}\log\Lambda$ in both cases. Row three is above all the intervals eventually by (3), and rows after $k$ are below or at their lower endpoints. At most $k-3$ further lengths among rows four through $k$ can meet these intervals. Take an empty interval and $t$ the last index above it. This gives (2) since $t\le k\le a^{\sigma_i/10^{20}}$. This proves the reduction.

### 1.2. The part that requires a large area estimate

Use (2), set $\gamma=(\lambda_{t+1},\ldots,\lambda_H)$ and $D=|\gamma|$. For $D\le a^{1-\delta}$ we give a [direct small-area proof](Small.md) using the same comparison of counts. In Sections 2–6 we treat
$$
                          a^{1-\delta}<D\lesssim aR^3 .                        \tag{4}
$$
The estimates are uniform since $a^\theta\ge\Lambda^{1000}$, $a^\eta=(a^\theta)^{10^{10}}$ and $a^\delta=(a^\eta)^{10^5}$. All asymptotic deductions from earlier results used in (3) have fixed parameters.

Use $J=\lceil g/R^2\rceil$ steps, each increasing the outer degree by one and decreasing the inner degree by one of $J$ positive integers with sum $g$ chosen as evenly as possible. Adjust only the first row to the total size. The first row remains of size $(1+o(1))a^2$ throughout. Finish with outer increases at inner degree $a$ by multiplication by highest vectors, which gives weak increase of the multiplicity. A strict decrease must therefore occur at a step
$$
            (n-1,f+e)\to(n,f),\qquad n,f\sim a,\quad f\ge a,\quad
                      n-a=o(a/R),\qquad 1\le e\lesssim R^2 .                  \tag{5}
$$
We will show that every such selected step strictly increases the multiplicity in the range (4). In particular it is the comparison after fixing the first power sum that must be sharp enough to see a single increment.

## 2. Exact extraction

Use letters $\mathcal T=(1,x_2=x,x_3,\ldots,x_t)$ and an auxiliary alphabet with power sums $p_i$. Write
$$
    H_d^{(j)}=\sum_{|u|\le d} x^{ju},\qquad
    x^{ju}=\prod_{i=2}^t x_i^{ju_i},\qquad H_d=H_d^{(1)}
$$
for nonnegative integer tuples $u$, with $H_d^{(j)}=0$ if $d<0$. Use $z$ for the outer count and $y$ for the first power sum. Define
$$
 \begin{aligned}
  \mathcal P_f&=\prod_{|u|\le f}(1-z x^u)^{-1},
       &K_f&=\prod_{j=0}^f(1-zx^j)^{-1},\\
  A_f&=z\sum_{i=1}^f H_{f-i}\frac{y^i}{i!},
       &T_f&=(\mathcal P_f/K_f)e^{A_f}.
 \end{aligned}                                                               \tag{6}
$$
For a partition $\nu$ write $\mathfrak z_\nu=\prod_l l^{m_l}m_l!$ with $m_l$ the multiplicities of its parts. Let $(j\nu)_{\ge2}$ be the list obtained by multiplying the parts by $j$ and removing ones. Put
$$
 \begin{aligned}
   B_f={}&\sum_{\substack{j\ge1,\,1\le i\le f\\ji\le D}}\frac{z^j}{j}
          H_{f-i}^{(j)} y^{ji}
          \sum_{\substack{\nu\vdash i\\(j\nu)_{\ge2}\ne\varnothing}}
                       \frac{P_{(j\nu)_{\ge2}}}{\mathfrak z_\nu}
       -\sum_{v\in\mathcal T}\sum_{l=2}^D\frac{(y/v)^l P_l}{l},\\
   Q_f={}&\exp\left(-y\sum_{v\in\mathcal T} v^{-1}\right)
                                  \mathcal X_\gamma(e^{B_f}).
 \end{aligned}                                                               \tag{7}
$$
In this expression and throughout, $P_l$ in a cycle monomial means the formal cycle variable of [the character estimate](Cycles.md#1-the-functional).

Set $M'_2=B$, $M'_i=\lambda_i+t-i$ for $3\le i\le t$, and
$$
     \Delta_0=(1-x)\prod_{i=3}^t(1-x_i)(1-x_i/x),\qquad
                         V=\prod_{3\le i<j\le t}(x_i-x_j).
$$
For the new endpoint the ordinary multiplicity equals
$$
                 f^\gamma [z^n x^{M'} y^D]\,
                           \Delta_0 V K_f T_f Q_f .                           \tag{8}
$$
Use $f+e$ and $n-1$ for the old one, with the same $M',D,\gamma$. To see (8), before the first power sum substitution the outer generating series is
$$
     \exp\left(\sum_{j\ge1}\frac{z^j}j
         \sum_{i=0}^f H_{f-i}^{(j)}\sum_{\nu\vdash i}p_{j\nu}/\mathfrak z_\nu\right).
$$
The leading Weyl factors shift the exponents as indicated and give $\Delta_0 V$. The crossing between the leading letters and the auxiliary ones gives $\exp(-\sum_{v,l}p_l/(lv^l))$. Apply [the linear identity (1)](Cycles.md#1-the-functional). The terms with $i=0$ give the whole product $\mathcal P_f$, and those with $j=1$ and $\nu=1^i$, $i>0$, give $A_f$. The other terms give (7). Terms with $ji>D$ on the marked sites only affect powers of $y$ above $D$. The leading letter equal to one is recovered by homogeneity. This proves (8). In particular the entire exponential $e^{A_f}$ is retained even when $D/a$ grows.

## 3. The real point

Use coordinates
$$
      x=e^{-\alpha},\quad s=a\alpha,\quad x_i=e^{-\beta_i}\ (i\ge3),
                          \quad z=e^w,\quad y=e^v,\qquad X=1/\alpha .
$$
Let $p_0$ be the minimum of the log of
$$
                         x^{-M'} z^{-n} y^{-D} K_f T_f                         \tag{9}
$$
for $\alpha,\beta_i\ge0$, $w<0$ and $v$ real. The last factor in (8), $Q_f$, is included later.

This minimum exists uniquely and is interior. Indeed the logarithm of $K_f T_f$ majorizes the sum of exponentials at the empty site, the pure scalar powers of degree $f$ and the pure $y^f$ term with coefficient $1/f!$. Their log monomial vectors form a full dimensional cone containing the required moments in its interior since all are positive and $\sum M'_i+D<n f$. Writing the target as a strictly positive combination, each corresponding exponential minus a positive multiple of its exponent is coercive in that exponent. The empty site gives a pole at $w=0$. Strict convexity follows from spanning, with all log series having positive terms. On a face with some scalar price zero, that letter has the same moments as the leading letter one by symmetry. A minimizing point there has realized moments at most the targets at zero prices and equal to them elsewhere by the one-sided derivatives. Its count and $y$ moments equal $n,D$. Thus the first letter must have moment $nf-\sum M'_i-D$ or larger, impossible since it equals the moment of a zero-price letter. Symmetry and strict convexity order the scalar prices increasingly in row order.

### 3.1. Sizes of the first powers

Call the terms with $i=0$ unmarked and those with $1\le i\le f$ marked. A site $(u,i)$ with $|u|+i\le f$ has first weight $z x^u y^i/i!$. For its contribution to the count use this weight if marked and $z x^u/(1-zx^u)$ otherwise. The sums against $1,u_j,i$ give the targets $n,M'_j,D$. Define
$$
       L=z\sum_{i=0}^f H_{f-i}y^i/i!,\qquad
       Y=\prod_{i=3}^t(1-x_i)^{-1},\qquad
       N_T=\partial_w \log T_f .
$$
These quantities here are evaluated at $p_0$. We claim
$$
 \begin{gathered}
     a/R\lesssim X\lesssim a/\sqrt R,\qquad
           a/\sqrt R\lesssim L\le n,\qquad L\sim z X Y e^y,\\
     R^{-3}\lesssim\beta_3\le\log(C_1 M),\qquad
        e^{\beta_i}\lesssim a^\delta\quad(3\le i\le t),\qquad
         D/n\le y\lesssim D/L\lesssim R^4,\\
              N_T\gtrsim a/R,\qquad
                             \alpha N_T\gtrsim R^{1/10}.                       \tag{10}
 \end{gathered}
$$
The constants here can be taken uniformly under (2)–(4), with the constants in (3) fixed.

Conditioning on a scalar axis, the mean exponent under the count weights is at most the full geometric mean at that price. For an unmarked line the factor beyond first weights decreases with the exponent. This gives the lower bound for $X$ from $B$, and the upper bounds on $\beta_i$ from (2)–(3). If $z\ge1/2$, the unmarked axis alone gives $B\gtrsim\min(X,a)^2$, so $X\lesssim\sqrt B$. If $z<1/2$ the count weights are within a factor two of the first weights. Lines with $i+\sum_{l\ge3}u_l\le f/2$ carry at least half the count since $D+\sum_{l\ge3} M'_l=o(a^2)$. On these lines the mean scalar exponent is at least a constant times $\min(a,X)$, giving $X\lesssim B/a$.

On each unmarked line of starting weight $b$, the scalar moment at exponent $j\ge1$ is at most $C_2 X b e^{-\alpha j/2}$ since $b\le1$. Its sum up to any cap costs at most $C_3 X$ times the sum of first weights from zero to that cap by geometric summation. The same holds on marked lines. Thus $B\lesssim XL$, proving the estimate for $L$.

The first weights with $|u|+i>f/3$ total at most $3(\sum M'_l+D)/f=O(a/R)=o(L)$ by (3). Increasing $i$ by one gives $D=y$ times the sum of the first weights through cap $f-1$. This proves the bounds on $y$. On an axis-three line carrying terms in the inner third of the cap, its mean under first weights is at least a constant times $\min(a,1/\beta_3)$ when $\beta_3\le1$. Hence $q+t\gtrsim L\min(a,1/\beta_3)$ in this case. By (3) we obtain $\beta_3\gtrsim R^{-5/2}$. Extending all first weights to infinity changes their sum relatively by $o(1)$, since their unrestricted normalized mean total degree is $O(X+tR^3+y)=o(a)$. This yields $L\sim z X Y e^y$.

Finally the count on sites with a positive third exponent is at least a constant times $L e^{-\beta_3}$, by adding a unit to first weights in the inner third. This is part of $N_T$. If $\beta_3\ge R^{-1/4}$ the conditional bound **given a positive third exponent** is $1+(e^{\beta_3}-1)^{-1}\lesssim R^{1/4}$. Thus $N_T\gtrsim a/(M R^{1/4})$, sufficient for both conclusions. Otherwise $N_T\gtrsim L$. For $z<1/2$ we have $L\ge n/2$, and for $z\ge1/2$ we have $L\gtrsim X/\beta_3$ from the product formula. This proves (10).

## 4. Uniform coefficient estimates

Take real parts within distance $2a^{-\delta}$ of $p_0$ in $(s,\beta_3,\ldots,\beta_t,w,v)$ and arbitrary angular parts. Write $\alpha'=\Re s/a$. Use absolute values for weights and radii in estimates on such tori. In particular the $z$ radius can now exceed one. The factor $K_f$ will be extracted separately. Equations (10) give, uniformly,
$$
      |z|\,|Y|_{\rm abs}\exp(|y|)\lesssim R,\qquad
               |Y|_{\rm abs}=\prod_{i=3}^t(1-|x_i|)^{-1}.                    \tag{11}
$$
Indeed the change in the log of the product of positive factors is $O(a^{-\delta}(1+tR^3+R^4))=o(1)$. In (11) we can replace each $|x_i|$ for $i\ge3$ by $|x_i|e^{\alpha'}$ and $|y|$ by $|y|e^{\alpha'}$, since $\alpha'=O(R/a)$. Also $|z|\le 1+O(a^{-\delta})$.

### 4.1. The character correction

On this whole region, for $d=f,f+e$, we have analytic logs continued as in [the character estimate](Cycles.md) with
$$
       |\log Q_d|\le a^{1-5000\delta},\qquad
       |\log Q_{f+e}-\log Q_f|\le e\,a^{-4000\delta}e^{-\alpha' f}.            \tag{12}
$$
The first $e$ in the second bound is the integer from (5).

Here are details checking the coefficient sizes. At degree $l\ge2$ in the formal cycle variables of (7), the $j=1$ site terms have $l$ units in parts above one and any number of ones. The sum of $1/\mathfrak z$ on partitions of $l$ is one. Extending the number of ones to infinity bounds the total absolute coefficients by
$$
                       C_4 X |z|\, |Y|_{\rm abs}\exp(|y|)|y|^l .
$$
When $j\ge2$, $l=ji$. Use $|z|^j\le |z|2^{j-1}$ and bound each powered sum by the unpowered positive one. There are at most $l$ choices of $j$. The total at degree $l$ from the second sum in (7) is at most $t(C_5 a^\delta |y|)^l$. Since $|y|\lesssim (D/a)\sqrt R$, all coefficients together at this degree have absolute sum at most $a(a^{3\delta}D/a)^l$ eventually.

For the difference of the two site logs, use one of the $e$ added diagonals $|u|+i=f+k$, $1\le k\le e$. Determine the exponent on axis two from this equation. The unpowered weight contributes
$$
        e^{-\alpha'(f+k)} e^{\alpha'i}
                           \prod_{r\ge3}(|x_r| e^{\alpha'})^{u_r}.
$$
The powered weight is bounded by the unpowered one. For $j=1$ sum the singletons with the shifted $|y|$ in (11), and for $j\ge2$ use $i\le l$. The absolute sum at degree $l$ in the difference is at most $e\,e^{-\alpha'f}(a^{3\delta}D/a)^l$. This argument allows $D>f$.

Thus $B_f+\zeta(B_{f+e}-B_f)$ obeys (2) of the character estimate for $|\zeta|\le a\exp(\alpha'f)/e$, since $3\delta<\sigma/1000$. Its lemma applies by (2)–(4) of the present proof. Cauchy's estimate gives the difference in (12). The crossing linear in $y$ is the same at both caps and has magnitude $O(t a^\delta R^4)$ in the log. The bound $Da^{-\sigma/10}\le a^{1-9000\delta}$ eventually leaves room for it.

### 4.2. The unmarked sites and the first power sum

On the same region,
$$
           |\log T_d|\le a^{1+\delta},\qquad
           |\log(T_{f+e}/T_f)|\lesssim e R\exp(-\alpha' f).                   \tag{13}
$$
For the remaining unmarked sites in (6) a later exponent is positive. Hence their moduli are bounded by $\exp(-c R^{-3})$ for fixed $c>0$, by (10). Sum their log series using (11) and $(1-|x|)^{-1}\asymp X$. The marked terms in $A_d$ are bounded in absolute sum by $O(XR)$ by (11). For the changes use the same diagonal estimate, now summing the first power series in $y$ including the constant term. The new unmarked weights are at most $2e^{-\alpha'f}=o(1)$ since all later prices exceed $\alpha'$. This proves (13).

Write $Z_d=T_d Q_d$. On balls of radius $a^{-\delta}$ the log derivatives of orders one through three of $Z_d$ are bounded in norm by $a^{1+6\delta}$ by Cauchy's estimates and $t+1\le a^{2\theta}$ eventually. For $\log Q_d$ alone the corresponding bound is $a^{1-4900\delta}$.

### 4.3. Control of all angles

On the real ball of radius $a^{-\delta}$, for either cap, we claim
$$
    \frac{|Z_d(p+\mathrm i\omega)|}{Z_d(p)}
       \le\exp\{-a^{1-8\delta}\min(1,\|\omega\|^2)\},\qquad
                    (\log Z_d)''(p)\ \ge a^{1-8\delta} I .                   \tag{14}
$$
Use principal angles of all variables with the angle of $x$ multiplied by $-a$ and those of $x_i$ for $i\ge3$ negated. The logarithms at real points are real by (12)–(13).

We first prove this for $T_d$ with $7\delta$ in place of $8\delta$. For a remaining unmarked site of weight $r<1$ and phase $\phi$ the loss in log modulus is at least a constant times $r(1-\cos\phi)$ by the first term of its log series. For a marked term with weight $r$ including its factorial, the loss is exactly $r(1-\cos\phi)$ in the exponential.

Use the following common probability weights chosen at $p_0$. Draw the later tuple $u$ with independent geometric weights $(1-x_i)x_i^{u_i}$. Keep $|u|\le a^\delta$, of probability $1-o(1)$ by (10). Fix $i_0=\lfloor y\rfloor$ at $p_0$. The Poisson mass $e^{-y} y^{i_0}/i_0!$ is at least a constant times $(1+y)^{-1/2}$ by Stirling, including $i_0=0$. The next mass is this times $y/(i_0+1)\gtrsim a^{-\delta}$ by (4) and (10). Use scalar exponents $j$ in $X\le j\le2X$, later tuple $u+e_3$ and mark count $i_0$. Here $e_r$ denotes a unit vector. Take also the variants adding a single later unit $e_r$ for each $r\ge3$ separately, or increasing the mark count by one. Every site fits since $X=o(a)$ and $i_0=O(R^4)$. All the required sites with zero marks have a later unit.

Within each family distinct tuples and scalar exponents give distinct sites. Their weights are at least $c_6 a^{-2\delta}$ times the geometric probability of $u$. Indeed $zY e^y\gtrsim L/X\gtrsim 1$ by (10), $x_3\gtrsim 1/M$ and each additional price or mark ratio costs at most $O(a^\delta)$ in the denominator. Moving to the stated real ball changes these weights by bounded factors, since $|u|\le a^\delta$. Overlap between families is allowed by applying the loss bound separately to each.

Let $\mathscr L$ be the total log loss and $E_0=C_7 a^{2\delta}\mathscr L/X$. The mean squared chordal distance of the phases from one in each family is bounded by $E_0$, averaging in the scalar exponent and the conditioned tuple. Subtracting phases of paired sites bounds each later angle and the $y$ angle in square by $O(E_0)$. The geometric sum on consecutive scalar exponents bounds $\min(1,X^2|\arg x|^2)$ by $O(E_0)$, uniformly in the starting phase. This follows by averaging squared differences for pairs of exponents at distance at most one quarter of the interval length when $X|\arg x|\le 8$, and using the geometric sum formula at larger distances. Thus $\min(1,a^2|\arg x|^2)\lesssim (a/X)^2 E_0$. When $a|\arg x|<1$, remove all these phases in the base family by the triangle inequality. The $z$ angle in square is at most $O((1+a^{2\delta}+i_0^2+(a/X)^2)E_0)$. Summing costs at most a further factor $O(t+1)$. This proves the claimed estimate for $T_d$ since $X\gtrsim a/R$.

For $\log Q_d$ take a second-order estimate using the real first derivatives when $\|\omega\|\le a^{-\delta}/2$, using the derivative bounds also on the slightly larger ball of radius $3a^{-\delta}/2$ by the same Cauchy estimate. At larger angles use (12). Both errors are negligible. Taking the quadratic limit proves (14).

## 5. Pairing the counts

The unperturbed minimum $p_0$ in (9) can now be replaced by a real minimum $p_*$ for the logarithm of
$$
                       x^{-M'} z^{-n} y^{-D} K_f Z_f .
$$
Denote the value of the product there by $H_*$. To see existence, minimize inside the ball of radius $a^{-100\delta}$ about $p_0$ in $w<0$. The term $\log K_f$ has nonnegative Hessian and diverges at the pole. The initial log gradient costs at most $a^{1-4900\delta}$ by (12) and its derivative bound. The quadratic increase on the sphere by (14) dominates this linear cost. The minimum is interior and has all the moment equations for this product. By (10) and the derivative bounds,
$$
                \partial_w\log Z_f=(1+o(1))N_T                               \tag{15}
$$
there and within distance $a^{-2/5}$ of it. In particular the mean count of $K_f$ at $p_*$ is $O(a)$.

Let $g_r(f)=h_r(1,x,\ldots,x^f)$ for $r\ge0$ and $g_{-1}=0$. In (8) expand $K_f$ and pair $r$ at the new end with $r-1$ at the old. This uses all old counts once. For each $0\le r\le n$ the coefficient difference divided by $f^\gamma$ is the integral in log angles of
$$
 \begin{aligned}
        &H_r\,\Delta_0 V\,\mathcal W_r,\qquad
          H_r=x^{-M'} z^{-(n-r)} y^{-D}g_r(f) Z_f,\\
        &\mathcal W_r=1-\frac{g_{r-1}(f+e)}{g_r(f)}
                                  \frac{Z_{f+e}}{Z_f}.                       \tag{16}
 \end{aligned}
$$
Here and below (16) denotes the summand for this $r$ and one sums all such integrals. Use normalized angular measure, with Jacobian $1/a$ after scaling the angle of $x$. Interpret products before division at any apparent pole. After expansion the count radius may pass through one, since the remaining unmarked sites stay inside by Section 4.2.

At $p_*$,
$$
           H_r/H_*=\frac{z^r g_r(f)}{K_f}
$$
is a probability, that of a sum of geometric random variables. On the real ball about $p_0$ of radius $a^{-\delta}/2$, the log Hessian of $H_r$ is bounded below by $a^{1-8\delta} I$ by convexity of $\log g_r$ and (14). The second and third derivatives on the complex ball are bounded in norm by $a^{1+7\delta}$. Indeed
$$
              g_r(f)=\prod_{l=1}^r\frac{1-x^{f+l}}{1-x^l}
$$
by the Gaussian binomial identity. Each log factor has its first three derivatives in $s$ bounded by a constant, using $\Re s\to\infty$ and $\Re(s)l/a$ as the scale. For instance the first derivative is $(l/a)/(\exp(sl/a)-1)$ for the log of a denominator term. Together with Section 4.2 this proves the asserted bounds.

### 5.1. Changes of cap and localization

The same formula gives
$$
 \begin{aligned}
  1-\frac{g_{r-1}(f)}{g_r(f)}
       &=x^r\frac{1-x^f}{1-x^{r+f}},\\
  \frac{g_{r-1}(f+e)}{g_{r-1}(f)}
       &=\prod_{l=1}^e\frac{1-x^{f+r-1+l}}{1-x^{f+l}}
                =1+O(e\exp(-\alpha'f))\qquad(r\ge1).
 \end{aligned}                                                               \tag{17}
$$
The first formula includes $r=0$. By (10), (12), (13), (17), at nearby positive radii the old product without $\Delta_0 V$ is bounded by a constant times the new one. For separate modulus bounds on the tori use (14) at each endpoint and positivity of each $g$ as a polynomial. In particular small $g_r$ on parts of the torus causes no division loss.

Call an index close if $\|\nabla\log H_r(p_*)\|\le a^{11/20}$. For other indices move a distance $a^{-23/50}$ against this gradient, for both integrals. Taylor's formula saves at least $a^{9/100}-a^{8/100+7\delta}$ in the logarithm. The log modulus of the Weyl factors is bounded above by $O(t^2)$ throughout the tori. Therefore the sum of all nonclose integrals in absolute value is at most $H_*\exp(-a^{7/100})$.

For each close index minimize $\log H_r$ near $p_*$ to get a stationary point $p$ within distance $3a^{-9/20+8\delta}$. This follows by the same lower Hessian bound on the sphere. Equations (5),(10),(15) imply
$$
                n-r=(1+o(1))N_T,\qquad f-r\ge N_T/2 .
$$
Hence, uniformly on complex balls of radius $a^{-2\delta}$ about these points,
$$
                        \mathcal W_r=x^r(1+o(1)).                              \tag{18}
$$
Indeed the errors in (12), (13), (17) after division by $|x|^r$ are $O(e R\exp(-\alpha'(f-r)))=o(1)$, since $e\lesssim R^2$ and $\alpha N_T\gtrsim R^{1/10}$. The remaining ratio in (17) tends to one. In particular $\mathcal W_r$ is positive at the real point.

### 5.2. Ordering

At a close point $\beta_i$ for $i\ge3$ are strictly increasing with adjacent gaps at least $a^{-1-8\delta}$. The stationary derivatives of $\log Z_f$ there are $-M'_i$, strictly increasing with gaps at least one. For the transposition of two prices whose midpoint is inside the ball of radius $a^{-\delta}/2$ about $p_0$, the directional derivative along their difference is zero at the midpoint by symmetry, and strictly increasing toward the point in the direction of motion by (14). The upper Hessian bound gives the minimum gap. If the midpoint is further away, apply this argument to $\log T_f$ alone. It is symmetric and convex throughout the segment to the transposed point since all remaining unmarked sites have a positive later exponent. Integrating its lower Hessian bound on just the first $a^{-\delta}/4$ already gives a directional derivative of magnitude at least $a^{1-10\delta}$, exceeding the derivative cost for $\log Q_f$. This proves the ordering. Also $\beta_3\gtrsim R^{-3}\gg\alpha$ and $e^{\beta_t}\lesssim a^\delta$ in these neighborhoods by (10). Here $\gg$ means that the ratio tends to infinity.

## 6. The sign of the integral

For each close index put $L_r=\log(g_r(f)Z_f)$, $\mathcal H=L_r''$, $A_r=\Delta_0\mathcal W_r$ and $d_*=t+1$. Its paired integral equals
$$
             (1+o(1))\frac{H_r(p) A_r(p) V(p)}
                        {a(2\pi)^{d_*/2}\sqrt{\det\mathcal H(p)}}.             \tag{19}
$$
In particular every close index contributes positively. We include the relative estimate near ties, following [the earlier alternating integral](../power-interval/Interval.md#6-the-local-integral-and-its-sign).

At $p$, all factors on the right apart from $H_r(p)$ have combined log bounded in absolute value by $a^\delta$ eventually. Use the price gaps in Section 5.2 for the exponential differences, (10) for $\Delta_0$, (18) with $\alpha r=O(R)$ and the eigenvalue bounds for the determinant. Outside the cube of angular radius $a^{-2/5}$ in maximum norm the two tori cost at most $H_r(p)\exp(-a^{1/5-9\delta})$ by (14) and Section 5.1.

For $p'$ in a complex ball of radius $a^{-40\delta}$ around $p$, define
$$
 \begin{aligned}
   \mathcal D(p')={}&\frac{\sqrt{\det\mathcal H(p')}}{(2\pi)^{d_*/2}}
       \int_{\|\omega\|_\infty\le a^{-2/5}}
       \exp\big(L_r(p'+\mathrm i\omega)-L_r(p')
                           -\mathrm i\nabla L_r(p')\cdot\omega\big)\\
     &\hspace{18mm}\cdot
                    \frac{A_r(p'+\mathrm i\omega)}{A_r(p')}
                             V(p'+\mathrm i\omega)\,d\omega .
 \end{aligned}                                                               \tag{20}
$$
The gradient term at $p$ gives exactly the target phase. The Hessian changes by a relative operator norm $O(a^{-25\delta})$ by (14) and the third derivative bound, using the real Hessian to normalize. Its real part stays positive definite. Continue the square root from the positive value. The factor $A_r$ is nonzero on twice this ball by (18) and the separation of the first two scalar letters from the others. Its relative first derivative costs at most $a^{5\delta}$ by (18) and Cauchy's estimate for $\mathcal W_r/x^r$, the factor $1-x$ in the $s$ coordinate, and the prices in (10).

The quotient $\mathcal D(p')/V(p')$ extends analytically. Indeed each equality of two later log coordinates forces the numerator to vanish by simultaneous interchange of the angles in (20). The factors of $V$ have simple zeros on these hyperplanes, so division extends successively, using continuity on intersections. This requires the centered gradient in (20) to vary with $p'$.

Join adjacent later prices at $p$ across gaps less than $\tau=a^{-50\delta}$. For each cluster of real span $[u_1,u_2]$ take nested rectangles
$$
           [u_1-jr_*,u_2+jr_*]+\mathrm i[-jr_*,jr_*],
                   \qquad r_*=\tau/(10(d_*+1)),
$$
with distinct indices $1\le j\le d_*$ in that cluster. Keep $s,w,v$ fixed. These products lie in the indicated ball since $d_*^{3/2}\tau=o(a^{-40\delta})$. On the product of the boundaries distinct later log coordinates differ in modulus by at least $r_*$. Dividing differences of exponentials by the larger modulus gives a lower bound by a constant times $r_*$. The relative variation of $V$ across the cube on the boundaries is thus $O(t^2 a^{-2/5}/r_*)=o(1)$.

The cubic error on the cube is $O(a^{-1/5+7\delta}d_*^{3/2})=o(1)$. The normalized integral of the absolute Gaussian is at most
$$
          (|\det\mathcal H(p')|/\det\Re\mathcal H(p'))^{1/2}
                        \le \exp(O(d_*a^{-25\delta}))=1+o(1).
$$
The normalized complex Gaussian integral is one by continuation. The omitted Gaussian tail is negligible by retaining half the decay at cost $2^{d_*/2}$. Together with the variation of $A_r$, these facts give $\mathcal D/V=1+o(1)$ on the product of boundaries. The maximum modulus principle applied to this quotient minus one gives the same at $p$. With the phase Jacobian and the far estimate this proves (19).

### 6.1. One close index suffices

At $p_*$ take $r$ nearest the mean of the count in $K_f$. By (15) it is at most $n$. The [one-variable rounding estimate (26)](../growing-interval/Interval.md#71-ground-counts) gives
$$
          H_r(p_*)/H_*\ge a^{-C_8},\qquad
               |\partial_s\log (H_r/(x^{-M'} z^{-n} y^{-D} K_f Z_f))(p_*)|
                           \lesssim (1+\Lambda)/s .
$$
Its hypotheses are mean $O(a)$, $(1-z)^{-1}=O(a)$ from the zero level, and $\alpha f\to\infty$ by (10). It allows arbitrarily small $z$. The count derivative differs by at most one and all other derivatives of the logs agree. Thus the chosen index is close, and the log cost in moving to $p$ is $o(1)$ by the lower Hessian bound. Equation (19) supplies a contribution at least $H_*\exp(-a^{2\delta})$. This exceeds the total nonclose error. Restoring $f^\gamma>0$, the step in (5) strictly increases the multiplicity, as claimed. This contradiction proves Theorem 2 and hence Theorem 1. $\square$
