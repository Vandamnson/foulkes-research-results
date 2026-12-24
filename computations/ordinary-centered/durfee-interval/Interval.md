# Growing leading rank and a necessary condition at odd widths

Research draft of 24 December 2026. Work in characteristic zero. This argument and its earlier project inputs await independent mathematical review. The unrestricted ordinary Foulkes conjecture remains open in this investigation.

## 1. Height bounds and a test at every height

For $\lambda\vdash ab$ padded by zeros, write
$$
     S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a],\quad
     L=\ell(\lambda),\qquad d_\square=\max\{i:\lambda_i\ge i\}.
$$
Thus $d_\square$ is the side of the Durfee square. Put $B=\lambda_2$, $q=\lambda_3$ and $R=a^2/B$ when $B>0$. All logarithms are natural.

**Theorem 1.** Fix any constants $C_0>0$ and $\eta>0$. For all sufficiently large $a$ depending on these constants, all $b\ge a$ and
$$
                        d_\square\le a^{1/(4\cdot10^{19})},
$$
each of the following suffices for $S\le T$.
$$
  \boxed{\begin{aligned}
   &L\le C_0 a/(\log a)^{2/3},\\
   &q\le C_0 a \quad\text{and}\quad L\le C_0 a/(\log a)^\eta,\\
   &\lambda_{\lceil 2\log\log a\rceil}\ge a .
  \end{aligned}}                                                            \tag{1}
$$
For $B>0$ the first two tests also hold with the height bounds $C_0 a/R^{1/3}$ and $C_0 a/R^\eta$, respectively. The last test has no further condition on $L$. There is no numerical onset. The exponent controlling the square is very small. For example, it eventually allows side $\lceil\exp(\sqrt{\log a})\rceil$.

The earlier [polynomial-height comparison](../polynomial-height/README.md) allows a positive power of $a$ in the height. The [power-width comparison](../power-interval/Interval.md#1-result) allows a positive power in the next row after **a fixed number** of unrestricted leading rows. Here the number of unrestricted rows and the width below them can grow together. A condition involving the distribution of lengths remains. [Section 7](#7-examples-and-the-remaining-boundary) gives examples and a necessary condition on any failures in the range of growing rank.

### 1.1. A test by distinct monomials

Write $\Lambda=\log a$. For $3\le k<a$ define
$$
 \begin{aligned}
 D_k(r,d)&=\sum_{i=k+1}^a ((r-\lambda_i)_++(\lambda_i-r-d)_+),\\
 R_{j,k}&=a-\sum_{i=k+1}^a|\lambda_i-j|,\qquad
 R_k^*=\max_{j\ge1\ \mathrm{odd}}R_{j,k},\\
 \mathcal C_k&=\min_{\pi_i>0}\left(\sum_{i=2}^k\pi_i\lambda_i+
       \sum_{u\in\mathbb Z_{\ge0}^{k-1}}(1-\pi\cdot u)_+\right).
 \end{aligned}                                                              \tag{2}
$$
Here $x_+=\max(x,0)$ and $j,r,d$ are integers with $r,d\ge0$. The distance $D_k$ counts changes needed to bring the lower rows through row $a$ into $[r,r+d]$. Each distinct monomial of exponent $u$ costs at least one in price plus positive part. Thus $\mathcal C_k$ bounds the number of distinct monomials with coordinate totals bounded by $\lambda_2,\ldots,\lambda_k$. The minimum is finite and attained by the compactness argument in [the fixed-rank draft](../leading-interval/Interval.md#5-a-separate-criterion-at-an-odd-width), applied to each finite list. A zero-budget axis may have price one.

**Theorem 2.** Put $C=10^{13}$. For all sufficiently large $a$, all $b\ge a$ and $0<\rho\le1/2$, suppose
$$
              D_k(r,d)\le a^{1-\sigma},\qquad
                    R_k^*\le(1-\rho)\mathcal C_k .                            \tag{3}
$$
Then $S\le T$ under either of the following sets of bounds.

* Take $\Lambda^{-1/4}\le\sigma\le1/10$, $N=a^{\sigma/C}$ and
  $$
            \rho\sigma\ge\Lambda^{-3/10},\quad d\le N,\quad 3\le k\le N^{\rho/10^5},\quad
                    r=0\ \text{or}\ b-a\le a^{1-\sigma}.                      \tag{4}
  $$
* Take $\Lambda^{-1/5}\le\sigma\le1/10$, $N'=a^{\sigma/(3C^2)}$ and
  $$
                   \rho\sigma\ge\Lambda^{-1/4},\quad d\le N',\qquad 3\le k\le (N')^{\rho/10^5}.                 \tag{5}
  $$
  Here the interval can start anywhere and the degree gap is arbitrary.

The [earlier comparison near an odd width](../leading-interval/Interval.md#5-a-separate-criterion-at-an-odd-width) treats the opposite side of the test for each fixed $k$, independently of $d$. The range near equality remains a separate problem at growing $k$.

### 1.2. Inputs and deductions

Use P for [the power-width paper](../power-interval/Interval.md), Q for [its quantitative estimates](../power-interval/Quantitative.md), and G for [the earlier real calculations](../growing-interval/Radii.md). The new [simultaneous root estimate](Roots.md) is part of the proof. We refer to equations of P and Q with those prefixes. The main changes are a simultaneous cutoff, estimates of real prices that avoid a constant per scalar axis, and the treatment of elementary and reciprocal factors on the same labels. In particular applying P separately at a sequence of growing ranks would be invalid.

On a hypothetical sequence of failures $S>T$ with $D_k(r,d)\le a^{1-\sigma}$ in either parameter range, we have
$$
 \begin{gathered}
    g=b-a=o(a),\quad \lambda_1\sim a^2,\quad
    R=a^2/B\to\infty,\qquad R\lesssim\Lambda^2,\qquad M=1+\log R,\\
               a/M\lesssim q\lesssim aR^2,\quad
            r\lesssim a^{4/5}\Lambda^5,\qquad gr\lesssim a(1+\Lambda^8).
 \end{gathered}                                                              \tag{6}
$$
This uses only the distance condition in (3). As in [P Section 2](../power-interval/Interval.md#2-reduction-and-choice-of-columns), we may take $L\le a$, $b>a$, $B>0$, and the relative-gap, quadratic second-row and full-column results give $g=o(a)$, $B=o(a^2)$, $\lambda_a<6g$. Thus $r=o(a)$. For the initial area bound use also [the absolute row bound, Corollary 2](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds), which gives $q=O(a^{3/2})$. The area below row two lies between $(a-k)r-a^{1-\sigma}$ and
$$
                     k q+a(r+d)+a^{1-\sigma}=o(a^2).
$$
Hence $\lambda_1\sim a^2$. The [first-row argument](../binary-minors/Minors.md#1-the-first-row) bounds this area by $a^{9/5}\Lambda^5$, giving the bound on $r$. [Redistribution](../redistribution/Comparison.md#1-the-proposed-bound) gives the lower bound on $B$. Use [the third-row estimate](../third-row/Third.md#1-results) and [the variation theorem](../thin-classes/Thin.md#1-the-comparison) as in P for the two bounds on $q$. In the variation theorem take just two leading rows. Its linear term contains the contribution $g((a-k)r-a^{1-\sigma})$ as a lower bound from pairs with the last $g$ zeros. This gives the last inequality in (6). All these inputs have fixed parameters.

To reduce (5) to (4), work along a hypothetical sequence of failures. If $r\le N^{1/2}$ for $N=a^{\sigma/C}$, take $[0,r+d]$ in (4), keeping $k$ unchanged. Otherwise (6) gives $g\le a^{1-\sigma/(3C)}$ eventually. Use (4) with $\sigma/(3C)$, which is at least $\Lambda^{-1/4}$ eventually and gives exactly $N'$ for the width bound. The product with $\rho$ is at least $\Lambda^{-1/4}/(3C)\ge\Lambda^{-3/10}$ eventually. Neither operation changes $R_k^*$ or $\mathcal C_k$.

### 1.3. Deducing the height bounds

Here is a useful estimate that uses every leading coordinate, including those too small for an integral approximation. Let $U>0$ and give the vectors $v=(u_3,\ldots,u_k)$ any probability distribution $P$ with $\mathbb E u_i\le\lambda_i/U$ for $3\le i\le k$. Then
$$
 \boxed{\qquad \sum_v P(v)^2\le 2B/U^2
                    \quad\Longrightarrow\quad \mathcal C_k\ge U .\qquad}      \tag{7}
$$
Indeed above each $v$ fill $s=U P(v)$ units along the $u_2$ axis, using one unit at each of $0,\ldots,\lfloor s\rfloor-1$ and the remainder at $\lfloor s\rfloor$. The sum on this axis is at most $s^2/2$, by integrating the increasing coordinate function from zero to $s$. The resulting weights lie in $[0,1]$, have mass $U$, and respect every budget. Multiplying the pointwise inequality $1\le\pi\cdot u+(1-\pi\cdot u)_+$ by these weights and summing proves (7) at every price. This argument allows infinite support by monotone convergence. One application is to independent geometric variables of means $\lambda_i/U$. Their joint squared probability sum is
$$
                        \prod_{i=3}^k(1+2\lambda_i/U)^{-1}.                  \tag{7a}
$$

Assume failures in Theorem 1. Take $\sigma=1/10$, $\rho=1/4$, $k=\lfloor a^{1/(4\cdot10^{19})}\rfloor$, $r=0$, $d=k$. The square condition gives $D_k=0$. We have (6), including $R\to\infty$ and $R\lesssim(\log a)^2$. By Theorem 2,
$$
         \tfrac34\mathcal C_k<R_k^*\le\max(k,L)
$$
eventually, where the upper bound counts padded zeros. Also $\mathcal C_k\ge\sqrt{2B}$ by (7) using just the zero vector. Thus $L>k$ eventually. Taking $U=2L$ in (7) and (7a) gives the necessary bound
$$
                      \prod_{i=3}^k(1+\lambda_i/L)<2L^2/B .                 \tag{7b}
$$

In either of the first two tests we have $L=o(a)$, so the odd width giving the positive $R_k^*$ must be one, by the $a-L$ zeros. Thus
$$
    \sum_{i>k}\lambda_i\le 2L,\qquad
    \sum_{i=3}^k\lambda_i\le 2L^3/B ,
$$
using $R_{1,k}=L-\sum_{i>k}(\lambda_i-1)_+$ and the linear terms in (7b). In the first test $L=O(a/R^{1/3})$, so $q=O(a)$. Both tests therefore imply $q=O(a)$ and $L=O(a/R^\zeta)$ for some fixed $\zeta>0$. For the tests in logarithms use (6) to obtain these power bounds in $R$.

Choose a fixed integer $m\ge2$ with $m\zeta>1$. We claim that the sum of the entries from $\lambda_{m+2}$ through $\lambda_k$ is $o(a)$. Otherwise on a subsequence it is at least $\epsilon a$ for some fixed $\epsilon>0$. The sum of the products over all ordered choices of $m$ distinct indices from $3,\ldots,k$ is at least $(\epsilon a)^m$, since after any $m-1$ or fewer deletions mass at least $\epsilon a$ remains. The degree-$m$ terms in (7b) would give
$$
             (\epsilon a/L)^m/m!\le 2L^2/B\le 2R ,
$$
which contradicts $m\zeta>1$. Consequently the area below row two is $O(a)$, and after the first $m-1$ rows of that area only $o(a)$ boxes remain. This contradicts [the two-box comparison, Theorem 7](../slot-complex/Slots.md#10-setting-aside-a-fixed-number-of-rows), where the number of rows set aside is fixed.

For the last test take $U=4a/3$, $m=\lceil2\log\log a\rceil-2$, and take $P$ uniform on vectors of total degree at most $\lfloor3m/4\rfloor$ in the first $m$ coordinates after axis two, setting the others to zero. Each mean is at most $3/4$ by symmetry, so the moment constraints hold. The support size is $\binom{m+\lfloor3m/4\rfloor}{m}$. Its log is
$$
      m\,\mathcal H(3/4)+O(\log m),\qquad
      \mathcal H(x)=(1+x)\log(1+x)-x\log x ,
$$
by Stirling. Since $\mathcal H(3/4)>1$, the support size exceeds $U^2/(2B)=O((\log a)^2)$ eventually. This proves $\mathcal C_k\ge4a/3$ by (7), contradicting $R_k^*\le a$. More generally $\lambda_{\lceil c\log\log a\rceil}\ge\gamma a$ suffices for any fixed $\gamma,c>0$ with $c\mathcal H(3\gamma/4)>2$, by using degree $\lfloor3\gamma m/4\rfloor$ with $m=\lceil c\log\log a\rceil-2$. This proves Theorem 1 subject to (4).

## 2. A simultaneous cutoff

Assume failures in (4) along a sequence $a\to\infty$. In addition to (6), we use
$$
   \delta=\sigma/10^4,\qquad H=\delta\Lambda,\qquad U_*=a^{1-\delta},
   \qquad a^\delta=N^{10^9},\qquad \log a=N^{o(1)} .
$$
In particular $\delta\le10^{-5}$ and
$$
                 (\rho\log N)^3/(\Lambda^2(1+\log\Lambda)^4)\to\infty .           \tag{8}
$$
Indeed $\rho\log N\ge\Lambda^{7/10}/C$. In the proof of (4), $\lesssim$ allows an absolute constant and $\asymp$ means bounds both ways. The constants are uniform in $\rho$.

Take a step $(n-1,f+e)\to(n,f)$ at which the multiplicity decreases, as in [P Section 2.1](../power-interval/Interval.md#21-allowing-every-gap). Divide $g$ as evenly as possible into $\lceil g/((r+1)R^2)\rceil$ positive inner drops, keeping all rows after the first fixed. The first row remains dominant by (6). The remaining outer increases at inner degree $a$ are injective by multiplication by a highest vector in the symmetric algebra. Thus a strict decrease exists among the steps, with
$$
     n,f\sim a,\quad n>a,\quad f\ge a,\quad
     e\lesssim(r+1)R^2,\quad n-a=o(a/R),\quad (n-a)r\lesssim a^{1-\sigma}.       \tag{9}
$$

Below row $k$ count the heights $u_j$ of columns $r+j$ for $1\le j\le d$ through row $n$. Choose $h_*\in[U_*,2U_*]$ at distance at least $U_*/(4(k+d+1))$ from each of
$$
          \lambda_3,\ldots,\lambda_k,\qquad
              \min(u_j,n-u_j)\quad(1\le j\le d).
$$
The excluded intervals have total length less than $U_*$. Put $\tau=1/(100(k+d+1))\ge N^{-2}$ eventually. Keep the rows through $t$, the last index at most $k$ with $\lambda_t\ge h_*$. We have $t\ge3$ by (6). Counting the same columns below row $t$ changes their heights by at most $k$, negligible compared with $\tau h_*$. Absorb the initial columns with missing count from $n$ below $h_*$ into the base, now $c$. Omit the final columns of height below $h_*$. The $m$ retained heights $h_j$ satisfy
$$
  \lambda_t\ge(1+4\tau)h_*,\qquad
  \min(h_j,n-h_j)\ge(1+4\tau)h_*,\qquad
               r\le c\le r+d\le a^{4/5}\Lambda^{O(1)}.                        \tag{10}
$$
Here and below empty lists are allowed. Let $\gamma$ be the positive excesses above $c+m$ in rows $t+1,\ldots,n$ and $\xi$ their positive deficits from $c$, in reverse order for the deficits. Then
$$
 \begin{aligned}
   D=|\gamma|+|\xi|&\le U_*N^2,\\
   \max(\gamma_1,\xi_1,\ell(\gamma),\ell(\xi))&\le(1-\tau)h_* .                \tag{11}
 \end{aligned}
$$
The original distance, (9) and the $k$ dropped rows cost at most $O(a^{1-\sigma}+k U_*)$. Each absorbed or omitted column adds at most $2U_*$. For the length bounds use the missing count of the last absorbed column and the height of the first omitted one, or the original exceptional area and at most $k$ dropped rows if there is no such column. For the width of $\gamma$ the dropped rows are separated below the cutoff. Below row $k$ every part is at most $r+d+a^{1-\sigma}=o(U_*)$. Also $\xi_1\le c$. The old endpoint has the same heights and excess and deletes the first row of $\xi$ of length $c$ if $c>0$. These facts give (11) there as well.

For every odd $j=c+l$ with $0\le l\le m$, put $R_{j,t}(n)=n-\sum_{i=t+1}^n|\lambda_i-j|$. As $j\ge1$,
$$
 \begin{aligned}
 R_{j,t}(n)&\le R_{j,k}\le (1-\rho)\mathcal C_k,\\
 \mathcal C_t\le\mathcal C_k&\le\mathcal C_t+\sum_{i=t+1}^k\lambda_i
                        \le\mathcal C_t+2kU_* .
 \end{aligned}                                                               \tag{12}
$$
For the second line set the dropped prices to one. Since $\mathcal C_t\ge\sqrt{2B}\gtrsim a/\Lambda$, the final error and $D$ are $o(\rho\mathcal C_t)$. This is the margin needed in the real calculation.

Use the exact expansion [P (10)](../power-interval/Interval.md#31-products) with these finite ranks and the same notation. In particular $F=f-c$, $M_i=\lambda_i-c$, $M_2'=M_2$, $M_i'=M_i+t-i$ for $3\le i\le t$. The smaller alphabets in that formula will be denoted $P_1,P_2$ to distinguish them from the paper P. The leading letters are $\mathcal T=(1,x,x_3,\ldots,x_t)$ and for $I\subseteq[m]$ the weights and signs are
$$
     z_I=z\prod_{j\in I}y_j,\qquad
     \varepsilon_I=(-1)^{c+|I|},\qquad
     P_F=\prod_I\prod_{|u|\le F-|I|}
                     (1-\varepsilon_I z_I x^u)^{-\varepsilon_I}.
$$
Here $u$ has $t-1$ nonnegative coordinates, $x^u=x^{u_2}\prod_{i=3}^t x_i^{u_i}$. The positive sign denotes the symmetric choice. The finite identity uses the [mixed character formula](../mixed-center/Mixed.md) followed by column insertion. The leading positive rows after the base contain all of the first $t$ rows by (10), and the positive and negative lists before insertion fit the given number of slots. The residue cancellation of [the three-row paper, Lemma 3](../ternary-interval/Interval.md#3-the-exact-coefficient) is independent of the ranks. Crossing one letter against one column leaves exponent at most $-h_j+O(m+t)$ on the crossed letter, since only factors involving that letter or that column need cancellation. This is negative by (10). It permits the same changes of circles.

## 3. Real radii without a factor per leading row

Use $x=e^{-\alpha}$, $s=a\alpha$, $x_i=e^{-\beta_i}$ for $i\ge3$, $\beta_2=\alpha$, $z=e^w$, $y_i=e^{v_i}$. At the real minimum $p_0$ of the log of $x^{-M'_\bullet}z^{-n}y^{-h}P_F$ use
$$
 \begin{gathered}
  I_0=\{j:v_j>0\},\quad W=\max(0,\log z_{I_0}),\quad
  A=\sum_I z_I,\quad X=1/\alpha,\quad U=(1+W)X,\quad
  Y_i=(1-e^{-\beta_i})^{-1},\\
      Y=\prod_{i\ge3}Y_i,\quad K_0=A X Y,\qquad
      b_j=\begin{cases}n-h_j& j\in I_0,\\ h_j& j\notin I_0.\end{cases}
 \end{gathered}
$$
The site of weight $w'=z_I x^u$ has mean $w'/(1-\varepsilon_I w')$. Write $n_I$ for its sum at $I$ and $N_T$ for total count excluding the symmetric sites with all exponents after two zero. The constraints are $\beta_i\ge0$ and $z_I<1$ at each symmetric subset.

**Lemma 3.** The minimum is unique and interior with ordered scalar prices increasing and column log radii decreasing, allowing ties. There
$$
 \begin{gathered}
   W\le3\log N,\qquad \sqrt R\lesssim a/U\lesssim R,\qquad
            R^{-C_1}\lesssim\beta_3\le W+\log(C_1 M),\\
   aR^{-C_1}\lesssim K_0\lesssim a e^W,\qquad
           A Y\lesssim e^W(1+W)R,\qquad
           \max\{e^{\beta_i},e^{|v_j|}\}\le a^\delta N^4,\\
   N_T\gtrsim a/R,\qquad \alpha N_T\gtrsim(1+W)R^{1/10}.                       \tag{13}
 \end{gathered}
$$
Here $C_1$ is fixed and the maximum is over the separate lists. Neither $A$ alone nor $1/Y$ is required to have a polynomial lower bound.

**Proof.** In the coercivity proof of [G Section 1](../growing-interval/Radii.md#1-a-real-minimum), if the maximizing subset is exterior and has size $l$, then (12) gives
$$
               n-\sum_j b_j\le R_{c+l,t}(n)+D-tl
                                  \le(1-\rho/2)\mathcal C_t.                 \tag{14}
$$
Indeed the initial segment minimizes the sum at that cardinality. A truncation error of order $B/a$ could exceed the margin for varying $\rho$. Here we can keep the entire dual certificate inside the cap.

Specifically, at a minimum for $\mathcal C_t$ there exist masses $0\le w_u\le1$ equal to one below price one and zero above, with $\sum w_u u_i=\lambda_i$ for all $2\le i\le t$. To see this, the objective locally involves finitely many positive parts. If the stated budgets lay outside the compact convex set of totals obtained by varying the tied masses, strict separation would give a direction with negative one-sided derivative. Indeed in direction $v$ the derivative is the maximum of $v\cdot(\lambda-\sum w_u u)$ over such masses, with $\lambda$ here restricted to these coordinates. The prices are interior. Thus the masses exist, and their total is $\mathcal C_t$ by evaluating the objective. For a vector of positive mass and degree $h$, all $h$ proper prefixes along a path of unit increases from zero have mass one. Consequently $h(h-1)/2\le\sum_{i=2}^t\lambda_i=o(a^2)$ by (6). All these vectors are within $F-l$.

Now $M_i'/\lambda_i=1+o(\rho)$ uniformly by (6),(10). Reduce every mass by the same relative amount $o(\rho)$ if necessary to respect these budgets. The argument of (7) applied to the capped sum gives
$$
       \sum M_i'\pi_i+\sum_{|u|\le F-l}(1-\pi\cdot u)_+
                      \ge (1-o(\rho))\mathcal C_t
$$
for every nonnegative trial price, including zeros. At $\pi_i=\beta_i/W$ for $W>0$ this supplies a strict coercivity margin over (14), as required in G. The minimization at each finite $a$ needs only a positive margin. The total expected count is $n$ and the scalar and column totals are $M_i'$ and $h_j$. The zero-price exclusion uses $\sum M_i'=o(a^2)$, so the same proof gives strict positivity of the scalar prices. Strict convexity and order follow as in G from the spanning site vectors and transposition symmetry.

Conditionally on one scalar axis, with other exponents and subset fixed, the mean exponent under the occupation weights is at most $C_2(1+W)/\beta_i$ and at most $C_2 e^{W-\beta_i}$ when $\beta_i\ge W+1$, with an absolute constant. This is the one-dimensional geometric comparison of [G Section 2](../growing-interval/Radii.md#2-occupation-and-scale-bounds). Thus $U\gtrsim a/R$, $\beta_3\le W+\log(C_1 M)$ and $e^{\beta_i}\lesssim e^W a^\delta$.

### 3.1. A positive maximum

Suppose $W>0$. The maximizing subset is exterior and every other subset has weight at most one by flipping bits. Its axis two alone gives $U\lesssim\sqrt B=o(a)$ by summing the first small multiple of $\min(U,a)$ exponents. With $n_*=n_{I_0}$ and $V_3=(1+W)/\beta_3\le U$, the first two scalar axes give
$$
                   n_*\gtrsim U(1+V_3),\qquad V_3\lesssim R.                 \tag{15}
$$
Use a small fixed fraction of each of the two lengths with all other exponents zero. This already gives the lower bound on $\beta_3$.

Suppose towards a contradiction that $W\ge3\log N$. For every $\eta\in[\rho/1000,1]$,
$$
             \prod_{i=3}^t (1-e^{-\eta\beta_i})^{-1}\lesssim R .              \tag{16}
$$
Indeed let $J$ count vectors on the later axes with energy $\sum_{i\ge3}\beta_i u_i\le W/2$. Each admits at least a constant times $U$ axis-two choices in the cap with weight at least one, since $\beta_i\ge\alpha$ and $U=o(a)$. Thus $J\lesssim R$. The axes with individual cost greater than $W/4$ contribute a factor $1+o(1)$ in (16), by $t\le N^{\rho/10^5}$. On the other axes order the individual units by index. Cut off successive pieces when their cost first reaches $W/4$ until less than $W/4$ remains. Each piece has cost at most $W/2$ and so at most $J$ possibilities. The list of pieces and remainder determines the vector. The weighted sum is at most $J\sum_{s'\ge0}(J e^{-\eta W/4})^{s'}\le2J$, proving (16).

The subsets at Hamming distance $l\ge2$ from $I_0$ have fugacity at most $e^{-(l-1)W}$. Their distance-weighted total count is $O(m^2e^{-W}(1+X)R)=o(\rho n_*)$ by (16). Subsets at distance one have zero coefficient in
$$
                    n-\sum b_j=\sum_I (1-|I\triangle I_0|) n_I .
$$
Hence the left side is $n_*+o(\rho n_*)$.

Evaluate the objective of $\mathcal C_t$ at $\pi_i=\beta_i/W$. All positive parts fit the maximizing cap. At that subset the sum of the price of the occupied exponents and the positive parts, less $n_*$, equals
$$
       \frac1W\sum_{|u|\le F-|I_0|}\frac{|f_u|}{1+e^{|f_u|}},
                           \qquad f_u=W-\beta\cdot u .
$$
For $|f_u|\le\rho W/20$ the sum including its prefactor is at most $\rho n_*/20$ by comparison to the occupation itself. At $f_u>\rho W/20$ it is $o(\rho n_*)$ since each occupation there is at least $1/2$ and $\rho W\ge 3\Lambda^{7/10}/C$. For $f_u<-\rho W/20$, the summand including its prefactor is $O(\exp(-(\rho/1000)(W+\beta\cdot u)))$ by $\beta\cdot u>(1+\rho/20)W$. Indeed with $y=\beta\cdot u-W$ we have $y/2\ge(\rho/1000)(2W+y)$ and $y e^{-y/2}=O(1)$. By (16) and the first-axis geometric series the sum here is $O(e^{-\rho W/1000}(1+X/\rho)R)=o(\rho n_*)$, using (15).

On every other subset the mean price per site is $O(M/W)$. Indeed conditional on any axis the mean exponent is at most $2/(e^{\beta_i}-1)$, and
$$
             \sum_{i=3}^t \frac{\beta_i}{e^{\beta_i}-1}
            \lesssim \sum_{i=3}^t-\log(1-e^{-\beta_i/2})=O(M)
$$
by (16). Replacing $M_i'$ by the original budgets costs $O(t(c+t)(1+\Lambda))=o(\rho n_*)$ by the conditional bounds. Thus
$$
                     \mathcal C_t\le(1+\rho/20+o(\rho))n_*+O(a M/W).
$$
Together with (14) this forces $n_*\lesssim a M/(\rho W)$. The one-axis bounds on the maximizing subset and elsewhere now give $B\lesssim a M/(\rho\alpha)$ and $q\lesssim a M/(\rho\beta_3)$. Consequently $U\gtrsim a\rho W/(R M)$ and $V_3\gtrsim \rho W/M^2$. Applying (15) yields $(\rho W)^3\lesssim R M^4$, contradicting (8). We have proved the bound on $W$ without any power of the number of scalar axes in the comparison of prices.

### 3.2. A nonpositive maximum

Suppose $\log z_{I_0}\le0$. If $z_{I_0}\ge1/2$, the axis-two moment at this subset gives $X\lesssim\sqrt B$ as above. Otherwise, condition on all exponents after two and the subset. The occupations on axis two are within fixed positive factors of geometric weights. At least half the total count has later exponent sum at most $a/4$ by $\sum_{i\ge3}M_i'=o(a^2)$. On each such line the mean exponent is at least a constant times $\min(a,X)$, since $X\gtrsim a/R$. Hence $X\lesssim B/a$ in this case. In both cases $a/R\lesssim X\lesssim a/\sqrt R$.

We establish the bound on $Y_3$ before using an infinite product. Let $K_{\rm cap}$ denote the sum of first powers of the site weights in the finite caps. For fixed later exponents and subset let $u'$ be the starting weight of the axis-two line. For $j\ge1$ its $j$-th occupation times $j$ is at most
$$
          \frac{j u'e^{-\alpha j}}{1-e^{-\alpha j}}
                          \le C_2 X u'e^{-\alpha j/2}.
$$
On every initial segment the sum of the last exponential is at most twice the sum with exponent $-\alpha j$ including zero. Thus
$$
          K_{\rm cap}\gtrsim B/X\gtrsim a/\sqrt R .
$$
The first powers on the region $|u|>a/3$ total at most $O((B+tq+t^2)/a)=o(K_{\rm cap})$ by comparison with twice the occupations. On the lines in axis three meeting $|u|\le a/3$ there is length at least $a/2$ available for this exponent. If $Y_3\ge2$ their geometric mean exponent is at least a constant times $\min(a,Y_3)$. Consequently $q\gtrsim K_{\rm cap}\min(a,Y_3)$ in this case, giving $Y_3\lesssim R^{5/2}$.

### 3.3. Summing the scalar monomials

In both cases $X=o(a)$, $a/X\lesssim(1+W)R$, $Y_i\le Y_3\lesssim R^3$ for $i\ge3$. Thus replacing any scalar cap of size $(1+o(1))a$ by the infinite orthant in the sum of **first powers** incurs relative error $o(1)$. Indeed the geometric mean total degree is at most $X+tY_3=o(a)$. The same holds with one moment, by the geometric second moments or by size bias on the corresponding coordinate. We obtain total first power sum $(1+o(1)) K_0$, and $K_0\lesssim ae^W$ by comparison to the occupations. In the positive case $K_0\ge X e^W\gtrsim a/R$ and in the nonpositive case use $K_{\rm cap}$ above. This proves the two bounds on $K_0$ and the upper bound on $A Y$ in (13). For $|v_j|>W+1$ the sites opposite the maximizing bit have total first power at most $O(K_0/(1+e^{|v_j|}))$, and their occupations are at most twice their weights. Use $b_j\ge U_*$ to obtain (13) for the column prices.

For the nonpositive case, more precisely,
$$
            B\asymp K_0 X,\qquad q\asymp K_0(Y_3-1).
$$
The lower bounds use the first powers. The first upper bound was proved on the finite cap. For the second, sum the geometric powers of each monomial. At power $l$ all other axes cost at most their first-power sums. The differentiated third-axis sum is at most $Y_3(Y_3-1)/l^2$ by $\sinh(l x)\ge l\sinh x$ for $x\ge0$. The subset fugacities here are at most one. Thus no constant per axis is introduced. If $z_{I_0}\ge1/2$, $K_0\gtrsim X Y_3$ gives $K_0^3\gtrsim B q$. Otherwise $K_0\asymp a$ by the upper bound of twice each first power on the means. Sites with a positive third exponent give
$$
       N_T\gtrsim K_0(1-1/Y_3)\asymp\min(K_0,q)
                                  \gtrsim a/(RM)^{1/3}.
$$
For the truncated sum here condition the geometric third exponent to be positive, adding exactly one unit of mean. Thus $\alpha N_T\gtrsim R^{1/3}/M^{2/3}$.

For the positive case $N_T\ge n_*$, giving $N_T\gtrsim a/R$ by (15). If $V_3\ge R^{1/10}$ we have $\alpha N_T\gtrsim (1+W)R^{1/10}$. Otherwise the conditional third-axis mean given a positive exponent is at most $O(1+V_3)$ by translating by one, so $q\lesssim(1+V_3)N_T$. Using $a/U\gtrsim\sqrt R$ gives the last bound of (13) again. This proves Lemma 3. $\square$

## 4. Both kinds of factors at the cutoff

In the exact formula P (10) let $B_F$ denote the coefficient of $s_\gamma(P_1)s_\xi(P_2)$ with the roots, mixed contraction and marked sites as in [P Section 3.1](../power-interval/Interval.md#31-products). Put
$$
        L_\pm=\sum_I z_I\sum_{|u|\le F-|I|\mp1}x^u .
$$
Then $L_\pm\sim K_0$ at $p_0$ by Section 3.3. Work on complex balls of radius $N^{-20}$ there in the log coordinates of P, including the changed count coordinate $w_0=w+\sum_{j\in I_0}v_j$. Each subset weight changes relatively by $O((m+1)N^{-20})$. The uncapped scalar sum changes by a relative $O((1+tY_3)N^{-20})$ by its product formula and the scaling of $s$. The finite sums have the same bound with an absolute constant, by taking absolute moments at the least real prices and comparing to the uncapped product. It follows that $L_\pm$ change relatively by at most $N^{-15}$ there for large $a$, and
$$
                         a/N\le |L_\pm|\le a N^4 .                            \tag{17}
$$
The statements persist for the larger cap at the same prices. For later use, the uncapped product in the later axes at $\Re\beta_i-\Re\alpha$ is $(1+o(1))Y$ by $t Y_3(N^{-20}+\alpha)=o(1)$.

Divide the two alphabets by $L_+,L_-$ respectively. The leading scalar roots in $B_F$ now have elementary lists
$$
                C_1=(L_+ v:v\in\mathcal T),\qquad
                C_2=(L_-/v:v\in\mathcal T),
$$
and the column factors have inverse lists
$$
                   E_1=(L_+ y_j)_j,\qquad E_2=(L_-/y_j)_j .
$$
For these lists we claim the modulus lower bound $(1+\tau/4) h_*$. For $E_1,E_2$ use the toggle proof of [P, two small diagrams Section 1](../power-interval/Small.md#1-separation-after-transposition), with $e^W a^{-\delta/2}=o(\tau)$ and (10). For $C_2$ it follows directly on the positive real point, and for $C_1$ it is immediate when $v\ge a^{-\delta/2}$. For the remaining $v=x_i$, the sites with $u_i>0$ have weight at most $N^3 x_i$. Remove one unit of exponent $i$. This gives a bijection to the sites in $L_+$ with the same subset. The factor $u_i$ in the moment becomes one plus the new exponent. The geometric mean of that new exponent on the truncated axis is bounded above by $x_i/(1-x_i)$. Thus at $p_0$
$$
             M'_i\le(1+O(N^3 x_i)) x_i L_+/(1-x_i).
$$
By (10) we have $M_i'\ge(1+3\tau)h_*$, so this proves the claim, including room for the small relative changes on the balls. At the old cap the real singleton sums can only increase. All center moduli are at most $a^3$ by (13),(17). This argument needs the finite singleton sum, since the error on extending a geometric sum beyond the cap need not be $o(\tau)$.

Apply [Roots Lemma 1](Roots.md#1-statement) at $U=U_*$ on $(\gamma,\xi)$ without transposition of the two whole alphabets. The site log after the two linear terms has homogeneous norm at degree $l\ge2$ bounded by $N^{12l}a^{1-l}$. Indeed before normalizing, at cycle length $s'\le l$ the absolute scalar sum costs at most $C_2^l aN^4 N^{3(s'-1)}$ using $A X Y=K_0$ and the largest subset weight. The complete functions in powered letters have norm one at one. The choices of bidegree and cycle length cost at most a constant to the $l$-th power and the normalization uses (17). The contraction $\prod(1-pq'/(L_+ L_-))$ contributes log norm $O(D^2/|L_+L_-|)=O(a^{-2\delta}N^6)$ at $4D$, so it is an allowed perturbation.

Consequently
$$
 \begin{aligned}
 B_F&=d_\gamma d_\xi L_+^{|\gamma|} L_-^{|\xi|}\exp(E),
                 & |E|&\le a^{1-2\delta}N^{40},\\
 |B_F^-/B_F|&\le (a^{-\delta}N^5)^c ,
 \end{aligned}                                                               \tag{18}
$$
where $B_F^-$ uses the old deficit. The first bound follows from $D^2N^{24}/a$ and the log bound on the content products. The analytic log is real on the real domain. Each corner changes $E$ by $o(1)$. The branching ratio for $d_\xi$ costs at most $D$ per deleted box, proving the second bound. On tori at real points of the smaller balls the modulus ratio to the real coefficient is at most $\exp(a^{1-2\delta}N^{40})$. Use [the root majorant](Roots.md#2-a-uniform-majorant) at real singleton scales, where the linear coefficients have modulus at most one, and the higher log norm at $D$ costs $O(D^2 N^{24}/a)$. These estimates hold at either cap.

We specify the derivative and cap estimates needed below. As in P, partition the coordinates $s,w_0,\beta_i$ for $i\ge3$ and $v_j$ into two sets. Put $\beta_i\ge H/4$ or $|v_j|\ge H/4$ at $p_0$ into the large-price set, and the remaining coordinates into the other set. The latter includes $s,w_0,\beta_3$. On concentric balls of radius $N^{-22}$ the first three log derivatives of $B_F$ cost at most $a^{1-\delta}N^{150}$, improved to $a^{1-5\delta/4}N^{150}$ when any derivative is in the large-price set. Indeed the first derivative of a singleton sum uses the opposite subsets in a column variable at fixed $w_0$, or a positive exponent in a later scalar variable. This saves $a^{-\delta/4}$ up to a factor $N^{10}$ using the full scalar product and (17). Cauchy on nested balls for (18) and the remaining derivatives costs at most $N^{21}$ per order. The dimension $t+m\le 2N$ permits this bound also in norm.

For the same shape, writing $\alpha'=\Re s/a$, we have
$$
       |\log B_{F+e}-\log B_F|
                     \le e\,a^{-\delta}N^{40}\exp(-\alpha'(F-D-m)).           \tag{19}
$$
Interpolate the added powered sums by one complex parameter as in [Q Section 3.2](../power-interval/Quantitative.md#32-two-lists-and-the-cap-increment). A single diagonal at cycle length $s'\le l$ costs at most $C_2^l N^{4+3(s'-1)}\exp(-\alpha'(F-D-m))$. Determine the exponent on axis two from the diagonal, and use $A Y\lesssim e^W(1+W)R$ and the shifted scalar product after (17). On the parameter disk of radius $a\exp(\alpha'(F-D-m))/(e N^{30})$, the singleton sums change relatively by at most $N^{-20}$. This leaves the margins for Roots, and its site norm bounds still hold. This disk grows by (9). The logarithm relative to the center is bounded by $O(D)+O(a^{1-2\delta}N^{40})$. Cauchy's estimate yields (19). All increments denoted by $e$ here are the integer drop in (9).

## 5. The integral with many scalar variables

Use the orbits and the selection in [P Section 4](../power-interval/Interval.md#4-selecting-the-factors-to-expand) unchanged. Group consecutive columns across log gaps below $\omega_0=1/((m+1)^3\Lambda^2)$. Select symmetric subset orbits having some $z_I\ge e^{-1}$ and also the empty subset at $c=0$. Expand their sites with zero exponents after axis two, writing $T_F$ for all the factors of $P_F$ left over. For an orbit $J$ let $k_J$ be its size and $j_J$ its subset cardinality. The count equation on axis two gives $\sum k_J\lesssim1+(1+W)R=N^{o(1)}$. The proof uses only $m^2\omega_0=o(1)$ and (13). Use the same selection at both caps.

On complex balls of radius $N^{-20}$ about $p_0$, $\log T_F$ has a branch of size at most $aN^{10}$ as in [Q Section 4.1](../power-interval/Quantitative.md#41-directional-estimates). For a symmetric site the gap follows from the selection or the positive exponent after axis two, with $\beta_3\gtrsim R^{-C_1}$. An exterior site of modulus at least $1/2$ has later degree bounded by $O((1+W)R^{C_1})$, so its argument stays small. The sum of the absolute monomial weights is $O(K_0)$ by Section 4. Thus the log derivatives through order three have norm at most $aN^{100}$ on balls of radius $N^{-22}$.

### 5.1. Averaging over the later exponents

There is an important change in [P (15)](../power-interval/Interval.md#41-bounds-on-the-remaining-sites). If $Y$ is large, keeping just one progression of later exponents per subset can lose too much. Use the probability
$$
       \Pr(V=v)=Y^{-1}\exp(-\textstyle\sum_{i=3}^t\beta_i v_i)
                      \qquad(v\in\mathbb Z_{\ge0}^{t-2})
$$
at $p_0$. Its mean total degree is at most $O(tR^3)$, so $|V|\le N^2$ with probability $1-o(1)$ by (4). It agrees with zero on all large-price scalar axes with probability $1-o(1)$ by a union bound. Independently give subsets probability $z_I/A$. The subset then agrees with $I_0$ on all large-price bits with probability $1-o(1)$.

For $I$ and $|v|\le N^2$, take the consecutive sites with $1\le\alpha u_2\le2$ at $p_0$ and later exponents $v+e_3$, where $e_i$ denotes a unit in axis $i$. Also take the versions $v+e_3+e_i$ for each $i\ge3$. They all fit the cap since $X=o(a)$ and belong to $T_F$. There are at least $a/N$ consecutive exponents eventually. The first progression has weights bounded below by $N^{-5} z_I\exp(-\sum\beta_i v_i)$, by the upper bound on $\beta_3$. The extra unit has its price factor $e^{-\beta_i}$. These bounds hold up to constant factors on real balls of radius $N^{-30}$. Each weight is at most $2N^3$ and the site log modulus loss at angle $\phi$ is at least its weight times $N^{-8}(1-\cos\phi)$ by the squared modulus formula. In each family of progressions with a prescribed extra unit, different $I,v$ give different sites. We use the separate lower bounds by averaging, so overlap between families is harmless.

In the proof of P (15) the first progressions now give mass $A Y(1-o(1))$ before the factor $N^{-5}$, and $A Y\gtrsim R^{-C_1}$. The geometric sum tests the axis-two angle, with cost at most $O(N^2)$ for its rescaling by $a$. Subtraction of phases at the same $I,v$ with an extra scalar unit tests that angle. Pairing the first progressions at subsets differing in bit $j$ gives total lesser mass $A Y(1-o(1))/(1+e^{|v_j|})$. Thus the scalar and bit tests lose at most $2N^4 a^\delta$ or $2a^{\delta/4}$ on small prices, in addition to the common progression bounds.

To recover the angle of $w_0$ use the pairs $(I,v)$ satisfying both agreement conditions above and $|v|\le N^2$. They have at least half the mass eventually. Removing the other angles involves only small-price coordinates, with sums of absolute integer coefficients at most $m+N^2+1$ apart from the axis-two phase. When the rescaled axis-two phase has modulus at most one, each progression term costs at most twice this modulus to remove, since $u_2/a\le2$. For larger angles the first progression bound suffices for the global estimate. The triangle inequality on the circle followed by squaring costs at most $O((m+N^2+2)^2)$ times the sum of the squared angle bounds. Recovery of the original count angle needs at most $m$ further bits. Combining these tests, including averaging over $t+m$ directions, costs less than $N^{15}$ eventually. This proves P (15) for $T_F$ with loss factor $N^{-60}$, taking the quadratic limit at zero in the changed coordinates. In particular it accounts for all principal angles, even far from zero.

For $Z=T_F$ or $T_F B_F$ we therefore have, in the notation of P (15),
$$
 \begin{aligned}
   u^{\mathsf T}(\log Z)''u
       &\ge N^{-100}(a^{1-\delta/4}\|u_0\|^2+a^{1-\delta}\|u_1\|^2),\\
    |Z(\mathrm i\omega)|/Z(0)
       &\le\exp(-a^{1-\delta}N^{-100}\min(1,\|\omega\|^2)).
 \end{aligned}                                                               \tag{20}
$$
Here $u_0,u_1$ are the components on small and large prices in the changed coordinates. The phases $\omega$ are principal increments in the original ones with the axis-two angle multiplied by $-a$. To include $B_F$, use the directional derivatives after (18) for norms at most $N^{-30}$ and its global bound beyond that ball. The global log cost $a^{1-2\delta}N^{40}$ is $o(a^{1-\delta}N^{-120})$. Both endpoints obey (20).

### 5.2. Comparing the caps

P (16) and (17) hold with fixed constants. For $T_F$ sum the new diagonals after determining the axis-two exponent. The shifted scalar product is $(1+o(1))Y$ and $A Y\lesssim e^W(1+W)R$. Each new weight is small by $\alpha'a\gtrsim(1+W)\sqrt R$ and $\Re\beta_i>\alpha'$. Together with (19) this bounds the absolute log changes for $T_F$ and $B_F$ at the same shape by
$$
        \mathcal E=e (R(1+W))^{C_2}
                        \exp(C_2(1+W)-\alpha'(F-D-m)).
$$
Here $C_2$ can be increased by a fixed amount. The same bound includes any newly added unmarked axis-two factors at real radii with the symmetric constraints. By (9),(13), $\alpha'(D+m)=o(1)$ and $e\lesssim(c+1)R^2$. It follows that
$$
     \mathcal E=o(c+1),\qquad
     \mathcal E \exp(\alpha' r_0)=o(1)
           \quad(c=0,\ 0\le r_0\le F-N_T/3).                                 \tag{21}
$$
In this step a factor $N^c$ for any fixed $c>0$ could be too large. Only the estimates with $A Y$ together have been used.

## 6. Passing to the sign

We check that the proof in [P Sections 5–7](../power-interval/Interval.md#5-characters-for-the-selected-orbits) with [Q Sections 4.2–5](../power-interval/Quantitative.md#42-moving-the-radii) applies with these changes. Its finite character expansions are exact for every $t$. The following details record the dependence on the number of scalar variables.

1. The perturbed point $p_*$ for $H_*=x^{-M'_\bullet}z^{-n}y^{-h}P_F B_F$ is within $a^{-\delta/8}$ of $p_0$ by (18),(20). As in Q, the linear perturbation absorbed by half the curvature costs at most $a^{1-3\delta/2}N^{410}$ and the other half on the boundary is at least $a^{1-5\delta/4}N^{-110}$. The count lower bound for the remaining factors is $(1-o(1))N_T$ at that point and within $a^{-2/5}$ of it, since the derivative loss is at most $a^{1-\delta/8}N^{160}$. The ordering proof uses one transposition at a time in the scalar list or a column group, with a local length $N^{-40}$ when the midpoint is farther away. Each interchange direction has just two entries before the count change. The bounds of Q therefore apply uniformly.
2. At most $mt\le N^2$ reciprocal factors $\prod_{1\le j\le m,\,v\in\mathcal T}(1+y_j/v)^{-1}$ occur, with the product here indexed by $1\le j\le m$ and $v\in\mathcal T$. Each quotient has modulus at most $a^{2\delta}N^8$. The polynomial replacement of P (19) uses scale $a^{4\delta}$ and degree $\lceil a^{12\delta}\rceil$. The log cost on the torus is at most $a^{14\delta}$ and the relative local error is at most $\exp(-a^{7\delta})$. In the preliminary displacement of each column circle through a log distance at most $a^{-5}$, we now avoid $t$ crossing radii by at least $a^{-7}$. This is possible since $2t a^{-7}<a^{-5}$. All reciprocals, alternants and shifts cost at most $\exp(N^5)$ there by $(t+m)^2\log a\le N^3$. The real ratio for the old endpoint at $c>0$ is at most $2N^3(a^{-\delta}N^5)^c\exp(o(c+1))$ before roots, by (18),(21). For $c=0$ use the empty symmetric constraint. Hence (20) and the local approximation give the same error $H_*\exp(-a^{6\delta})$ in each coefficient.
3. Use the Cauchy expansion on each selected orbit and decompose its characters within the column groups as in [P Section 5.2](../power-interval/Interval.md#52-extraction-by-groups). The weight list of the orbit is that of a product of exterior powers. The list weights are positive integers. Their sum and the value bound in P (21) each cost a factor at most $\exp(N^5)$, since these use only $m$ and $\sum k_J$. The scalar Vandermonde remains an alternating factor on all $t-2$ later axes. The logarithmic cost for the principal products on increasing the cap is at most
   $$
            C_3 e n\alpha'\exp(-\alpha'(F-m-\max k_J))
   $$
   at fixed indexing shapes by P (23), with maximum zero for no selection. The sum of the indexing row lengths is at most $n$. Thus (21) holds for this charge as well.
4. Pair the old and new lists exactly as in [P Section 5.3](../power-interval/Interval.md#53-pairing-and-localization), decreasing the empty row $r_0$ by one at the old endpoint when $c=0$. Every old list is paired. Use zero when this would require row $-1$. At $c>0$ the old integral at full new count is zero. For each list the Hessian in Q (9) lies between $a^{1-\delta}N^{-110}$ and $a N^{160}$ in the original coordinates, and the third derivative bound $aN^{160}$ remains valid. This uses $t+m\le2N$, estimates (18),(20), and the one-variable bounds for the principal product. For gradients above $a^{11/20}$ move $a^{-23/50}$ against the gradient. The quadratic cost is at most $a^{8/100}N^{160}=o(a^{9/100})$. The total error of these lists is at most $H_*\exp(-a^{7/100})$. The remaining lists have stationary points within $a^{-9/20+\delta}N^{120}$, with ordered gaps at least $a^{-1}N^{-170}$ in each alternating list by transposition and the staircase shifts. At $c=0$ the count estimate gives $F-r_0\ge N_T/2$ using (9). Hence (21) gives the positive relative multiplier P (25), asymptotic to $x^{r_0}$ there and to one at $c>0$.
5. The relative alternating integral [P (26)](../power-interval/Interval.md#6-the-local-integral-and-its-sign) uses the dimension only through $t+m\le2N$ in [Q Section 5](../power-interval/Quantitative.md#5-the-sign-and-the-lower-bound). In particular the at most $t-2$ factors of each kind in $\Delta_0=(1-x)\prod_{i\ge3}(1-x_i)(1-x_i/x)$ have logarithmic derivatives bounded individually by $O(R^{C_1})$ by (13). The other positive factors have the bounds of Q. The normalized Hessian variation times $t+m$ is at most $2a^{-3\delta}N^{281}=o(1)$. On the nested rectangles the relative variation of both Vandermondes is $O(a^{-2/5+6\delta}N^4)$. The numerator of the analytic quotient vanishes on the required diagonals by simultaneous permutation of scalar variables and their phases, and independently within column groups. Thus the $O(a^{-1/8})$ relative error in Q persists for all close lists, including at ties before inserting the staircases.
6. The positive list of [P Section 7](../power-interval/Interval.md#7-one-list-and-the-conclusion) rounds only the selected one-dimensional ground counts. Its character construction and the sorting of the remaining weight involve the column groups only. All later scalar derivatives are unchanged when replacing the selected factors by the principal specializations, since those factors use only $x,z,y$. Therefore the gradient is at most $N^4$ and the value is at least $H_*\exp(-N^5)$ as in Q. With the Gaussian and alternating factors included the contribution is at least $H_*\exp(-N^7)$. It dominates the two absolute errors above by $N^7=o(a^{6\delta})$.

All close differences have positive sign. The selected step strictly increases the multiplicity, contradicting the choice of that step. This proves Theorem 2 and completes the proof of Theorem 1. $\square$

## 7. Examples and the remaining boundary

Take $b=a+1$, $B=\lfloor a^2/(\log a)^2\rfloor$ and fill the first part $A$ by total size. Superscripts indicate repetitions.

* Let $u=\lfloor\log a\rfloor$, $v=\lfloor a/\log a\rfloor$, $w=\lfloor(\log a)^2\rfloor$ and take
  $$
               \lambda=(A,B,\lfloor a/2\rfloor^u,w^v).
  $$
  The square has side at most $\max(u+2,w)$ and $L\sim a/\log a$. The first condition of (1) holds eventually for every $c_0>0$.
* Let $u=\lceil2\log\log a\rceil$. Use
  $$
               \lambda=(A,B,a^u,1^{a-2-u}).
  $$
  This has full height $a$ with last part one and square of side $u+2$. The third condition applies. In both families after any fixed number of leading rows there remain a growing number of disjoint pairs whose lengths differ by at least $a/3$. Their total distance from every interval of width $o(a)$ is therefore $\omega(a)$. This distinguishes the hypotheses from P, including P's exceptional area. Neither example asserts exclusivity among all other comparisons.

**Corollary 4.** On a sequence of failures with $k+1,d+1=a^{o(1)}$, $k\ge3$, and $D_k(r,d)\le a^{1-\sigma}$ for any fixed $\sigma>0$, there is eventually a unique odd $j\ge1$ with $R_{j,k}\ge\mathcal C_k/2$, and
$$
                 \frac{R_{j,k}}{\mathcal C_k}\to1,\qquad
                     \mathcal C_k\le(1+o(1))a .                              \tag{22}
$$
In particular this applies when the Durfee side is $a^{o(1)}$, taking $k=\max(3,d_\square)$, $d=k$, $r=0$. It is necessary here that $k\to\infty$, by P at each fixed rank. When $r=0$ and $\log k\le\Lambda^{2/3}$, the lower bound in (22) can be strengthened to $R_{j,k}>(1-\Lambda^{-1/4})\mathcal C_k$ by (4) with $\rho=\Lambda^{-1/4}$, since $\sigma$ is fixed.

**Proof.** Reduce $\sigma$ to at most $1/10$. For every fixed $\rho>0$ at most $1/2$, (5) holds eventually, so $R_k^*>(1-\rho)\mathcal C_k$ eventually. Two distinct positive odd integers have $R_{j,k}+R_{j',k}\le2k$ by the triangle inequality. Since $\mathcal C_k\ge\sqrt{2B}\gg k$, the asserted uniqueness follows. The maximizing $j$ is at most $r+d+O(1)$ by $D_k(r,d)=o(a)$ and $R_{j,k}>0$. Thus $j=O(a^{4/5}\Lambda^5)$.

Let $t\le k$ be the last index with $\lambda_t\ge j$, or take $t=k$ if all $k$ parts reach $j$. Then $t\ge3$ by (6). By [the mixed character support inequality](../leading-interval/Interval.md#21-a-bound-for-distinct-sites), $S>0$ implies $R_{j,t}\le\mathcal C_t$ since $j\le b$ and $j$ is odd. This is a finite monomial bound at each rank. Hence
$$
                  R_{j,k}\le\mathcal C_t+k j
                             \le\mathcal C_k+o(\mathcal C_k),
$$
proving (22). $\square$

There is a finite calculation at the exact threshold when the base is one. [The shell formula](Shell.md) identifies the common multiplicity as an exterior-power coefficient on the last price level, with no restriction on the number of leading rows. The shifted budgets in that calculation are important. Condition (22) alone does not give exact saturation. The close but unsaturated range at growing rank and more general diagrams with large Durfee side remain possible in this investigation.

Two further consequences describe what the remaining range means. With fixed rows from the third down, [the second-row interval](Window.md) places all possible failures in one interval of vanishing relative width under the stated rank and width bounds. With prescribed long rows and a suffix of ones, [the prefix result](Frontier.md) reduces the number of long rows to one possible index under its hypotheses. It gives a [logarithmic density result](Frontier.md#5-a-logarithmic-density-conclusion) when those rows have a common length.
