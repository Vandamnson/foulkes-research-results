# Two-column tails for ordinary Foulkes multiplicities

Research draft of 21 December 2026. Independent review of this argument and its earlier inputs is pending.

We propose the ordinary comparison for every partition with third part at most two, once the smaller degree is sufficiently large. The threshold is uniform in the larger degree and in both column heights. Up to ratio three we also determine when the inequality is strict. A separate result, valid without an asymptotic threshold, identifies the first positive difference and gives an explicit interval of strictness.

## 1. Statements and earlier results

Work in characteristic zero. For $a<b$ and $\lambda\vdash ab$ put
$$
   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad c_\lambda=T-S .
$$
Consider $\lambda=(A,B,2^n,1^{m-n})$. Here $m$ counts all rows below the first two, $n$ counts the twos and $s=A-B$. Set
$$
 \begin{gathered}
  w=m+n,\qquad d=b-a,\qquad x=a-m-1,\qquad y=x+d,\qquad \alpha=m-n+1,\\
  B_0=a-m+\binom{m-n+2}{2},\qquad K=B-B_0 .
 \end{gathered}
$$

**Theorem 1.** There exists an absolute $a_0$ such that
$$
        \boxed{\quad b\ge a\ge a_0,\qquad \lambda_3\le2
                              \quad\Longrightarrow\quad S\le T .\quad}          \tag{1}
$$
For $a_0\le a<b\le3a$ and $1\le n\le m\le a-2$, the inequality is strict precisely for $B\ge B_0$, except that there is equality also in the following two cases.
$$
 \begin{aligned}
  &d=1,\qquad m=n=1,\qquad B=B_0+1,\\
  &d=1,\qquad m=a-2,\qquad n=1,\qquad a\equiv1\pmod4,\qquad A=B .
 \end{aligned}                                                                 \tag{2}
$$
The diagonal is equality. For $m>a-2$ the source vanishes by Pieri. For $m\le a-2$, empty and one-column tails give equality by [the binary calculation](../super-characters/One-two.md). Missing parts are zero.

**Theorem 2.** For every $a<b$, $1\le n\le m\le a-2$, the difference vanishes below $B_0$ and is one at $B_0$. For $m\ge2$ define
$$
 \begin{aligned}
 H&=(m+1)(d-1)+2mx+(n-1)(m-n),\\
 P&=2\left(x\left\lfloor\frac m2\right\rfloor+
       \left\lfloor\frac{d-1}2\right\rfloor\left\lfloor\frac{m+1}2\right\rfloor+
       \left\lfloor\frac{n-1}2\right\rfloor\left\lfloor\frac{m-n}2\right\rfloor\right),\\
 L&=\left\lfloor\frac{H+m-(n-1)(d-w)_+}{2}\right\rfloor,\\
 I&=\min\left\{L,\ \max_{r=0,2,\ldots,P}\big(r+\min(m-1,H-2r)\big)\right\}.
 \end{aligned}                                                                 \tag{3}
$$
For legal top rows,
$$
          K\le L\ \Longrightarrow\ c_\lambda\ge0,\qquad
          0\le K\le I\ \Longrightarrow\ c_\lambda>0 .                           \tag{4}
$$

For example, at $a=100$, $b=103$, with 83 twos and three ones, the finite theorem gives equality up to $B=23$ and strictness for $24\le B\le1394$. The [exact series calculation](rows.txt) continues the strict interval to the last legal value $5065$. Neither theorem implies injectivity of the canonical map. We give no numerical $a_0$ in (1). The unrestricted conjecture remains open in this work.

**Scope of the extension.** We use the earlier [shifted character identity](../super-characters/Shifted.md), abbreviated S, and the [collapsed identity](../binary-asymptotics/Two-columns.md), abbreviated C. S (1) proves nonnegativity of the sum over all second rows through $B$ at every gap. A nonnegative cumulative sum can have negative increments. The non-strict range $K\le L$ for individual increments comes from S (3). We determine a positive contribution there and use its length in the asymptotic proof. The previous drafts already cover [gap one](../super-characters/Adjacent.md), [full height](../root-contraction/Width-four.md), [fixed gap and fixed number of missing rows](../binary-asymptotics/Dense.md) for large $a$, and [heights with $b-m$ at least a fixed fraction of $a$](../binary-asymptotics/Bridge.md) for large $a$ at bounded ratios. For gap two see also [Mingchang Liu, Theorem A](https://hexagonmath.org/pdf/2612.05490v1#page=1), which gives explicit ranges including $a\ge10^{12}$.

The new uniform argument treats $b-m=o(a)$ with $n$ proportional to $a$, including growing gaps and growing numbers of missing rows simultaneously. One example is $a=t^2$, $b=t^2+t$, $m=t^2-t-2$, $n=\lfloor 3m/4\rfloor$. Both the number of missing rows and the gap tend to infinity in this example. Sections 4 to 9 use consecutive ratios to analyze the entire sum on a single circle. This avoids approximating a product of a growing number of factors by its value at a single index.

## 2. The first positive difference

Write $U_i=\operatorname{Sym}^i\mathbb C^2$ as an $\mathrm{SL}_2$ character, evaluated at $\operatorname{diag}(z,z^{-1})$. For fixed $m,n$ use
$$
           D(z)=\sum_{A,B} c_\lambda U_{A-B},\qquad
           D_0=ab-w-2B_0,\qquad F(q)=z^{-D_0}D(z),\quad q=z^{-2}.
$$
In S (4), the summand for $1\le k\le n$, $0\le j<\min(k,d)$, $m-k+2\le i\le p$ is
$$
 \begin{gathered}
    z^C\,\mathbf S_{(r-i-1,p-i)} U_i\
      \operatorname{Sym}^k U_{i-2}\ \mathbf S_{(2^{n-k},1^{m-n})} U_{i-3},\\
    p=a-k+j+1,\qquad r=b-j,\qquad C=2pr-ab-i(a+b-w).
 \end{gathered}                                                                 \tag{5}
$$
Use $U_{-1}=0$ and the trivial character for the empty shape. Each term has nonnegative weight coefficients. If $v=i-m+k-2$, its first exponent in $F$ is
$$
   (k-1)(b-m+k-2)-j(d+k-2-j)+v(m-n+3-k+v).                                    \tag{6}
$$
Indeed the three unshifted maximum weights are $i(r-i-1)+(i-2)(p-i)$, $(i-2)k$, and $(m-k)(i-2-m+k)+(n-k)(i-2-n+k)$, each of multiplicity one by taking the highest letters in every column. Subtract these and $C$ from $D_0$ and divide by two.

The $j$ product is at most $(k-1)(d-1)$ since $(k-1-j)(d-1-j)\ge0$. This leaves at least $(k-1)(x+k)$ before the $v$ term, which is at least $-(k-1)^2/4$. At $k=1$ the last term vanishes only at $v=0$. Thus $F$ is a polynomial of constant term one, symmetric about $D_0/2$, with nonnegative coefficients. Binary weight extraction gives
$$
                   c_\lambda=[q^K](1-q)F(q).                                  \tag{7}
$$
In particular $B_0$ is legal and the first assertion of Theorem 2 follows.

For $K\le L$ we have $s+1\ge\max C$ by S (3). In every shifted character the weight at $s$ is then at least the weight at $s+2$, by reflection and monotonicity on each parity. To prove strictness it suffices to find a positive difference at the single index $(1,0,m+1)$. Its unshifted character is
$$
   U_{m-1}\otimes V,\qquad
   V=\mathbf S_{(x+d-1,x)}U_{m+1}\otimes\bigwedge^{n-1} U_{m-2}.
$$
Here the full first column in the last Schur functor in (5) is a determinant, trivial on $\mathrm{SL}_2$. The top weight of $V$ is $H$.

We claim $V$ contains $U_{H-2r}$ for every even $0\le r\le P$. In the first factor use $x$ columns of height two, then $\lfloor(d-1)/2\rfloor$ pairs of single columns and possibly a single column. The alternating square of $U_{m+1}$ has highest weights $2m-4l$ for $0\le l\le\lfloor m/2\rfloor$. The symmetric square has highest weights $2m+2-4l$ for $0\le l\le\lfloor(m+1)/2\rfloor$. These are the two parities of the Clebsch–Gordan decomposition. Highest weights add under the Cartan product for the Schur shapes. Indeed realize the sum of Schur modules in the coordinate ring of a matrix by taking highest vectors for the right action. The left space of a fixed right highest weight is the corresponding Schur module by Cauchy. The product of chosen nonzero binary highest vectors is a nonzero highest vector because that ring is a domain.

The last factor is isomorphic to $\operatorname{Sym}^{n-1}U_{m-n}$ by comparing Gaussian characters. Use pairs of symmetric letters and possibly one remaining letter in its polynomial ring. The allowed choices of $l$ now sum to every integer through $P/2$. This proves the claim.

Tensoring each such constituent with $U_{m-1}$ gives all losses in steps of two in weight, hence every index from $r$ to $r+\min(m-1,H-2r)$ in (7). For $r<P$ the latter minimum is at least one. These intervals therefore cover the integers from zero to their largest endpoint. Intersecting with $K\le L$ proves Theorem 2.

## 3. Reduction to two long columns

We prove Theorem 1 by sequences. Take $a\to\infty$ and pass to subsequences as needed. For $b>3a$ and $m\le a-2$ one has $w\le2a-4<b-a$, so [Peng, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3) gives comparison. We now have $a<b\le3a$, $1\le n\le m\le a-2$ and may assume $K\ge0$. We seek strict positivity with the exceptions in (2).

**Short columns.** If $m=o(a)$ and $m\ge2$, (3) gives $L\ge mx$ and $I\ge 2x\lfloor m/2\rfloor$. For the latter use $2x\lfloor m/2\rfloor\le P$ and $2P\le H$. Outside (4) this forces $B>3a/2$ and $B\gtrsim am$, hence $w=o(\min(a,\sqrt B))$. The strict assertion in [the logarithmic comparison](../binary-asymptotics/Connected.md) applies. For $m=1$ the same assertion covers $B>3a/2$. At $B\le3a/2$, we have $K\le a/2$. By [the hook identity, (1)](../binary-asymptotics/Hooks.md) the difference through this range is
$$
                    [q^K]\frac{\sum_{j=0}^{d-1} q^j}{\prod_{i=2}^{a-2}(1-q^i)} .
$$
Indeed all omitted numerator factors start above the range for large $a$. Parts two and three fill every integer from two onwards. This gives exactly the first exception in (2).

**A short second column.** If $m\gtrsim a$ and $n=o(a)$, apply [the first column criterion, Theorem 1](../column-fraction/Column.md#1-statement). Its tail height is $m$, its number of extra boxes is $n$, and its extra shape is a column of length $n$. Thus its condition $J\ge L+1$ reads $K\ge0$ here, and its exceptional equality is the second one in (2). This is the only use of that theorem.

**Separation from the boundary.** Suppose $n\gtrsim a$ and $y\gtrsim a$. Then $P\gtrsim a^2$ by either the $x$ or the $d-1$ term in (3). Also $L\gtrsim a^2$. Indeed $2mx$ suffices when $x\gtrsim a$, and for $d\gtrsim a$ use
$$
     (m+1)d-(n-1)(d-w)_+\ \ge\ (m+1)\min(d,w).
$$
Consequently $I\gtrsim a^2$. After (4), $K\gtrsim a^2$. Apply [the proportional argument, Sections 4 to 6](../binary-asymptotics/Proportional.md#4-the-mean-and-the-saddle). To be explicit about strictness, the last paragraph of its Section 4 uses the shift bound only to separate $B/a^2$ above $(m-n)^2/(2a^2)$. Here that separation follows directly from $K\gtrsim a^2$. The maximizer in that argument is interior for $n/a$ and $(b-m)/a$ bounded below and $b/a$ bounded above. Its estimates (7) and (8) then give the strictly positive main terms of Section 6, also for $A=B$.

**The remaining range.** It remains to prove strict positivity on sequences satisfying
$$
        \frac na\longrightarrow\beta\in(0,1],\qquad y=o(a),\qquad K>I .        \tag{8}
$$
Here $m\sim a$, $b\sim a$ and $d<w$ eventually. We have
$$
                       K\gtrsim a(y+\alpha) .                                 \tag{9}
$$
Indeed $L\ge H/2\ge P$ since $2P\le H$, and $I\ge P$. The first term of $P$ gives a constant times $ax$, the second adds order $ad$ if $d\ge3$, and the third adds order $a\alpha$ if $\alpha\ge3$. The exceptions are absorbed by $x\ge1$. The implied constants may depend on the limiting $\beta$. In particular the finite theorem keeps the coefficients to be analyzed a controlled distance from the first weight.

## 4. A single choice of radius

At $q=e^{-t}$, $t\ge0$, set
$$
 \mu_t=-\frac{d}{dt}\log F(e^{-t}),\qquad
 V_t=\frac{d^2}{dt^2}\log F(e^{-t}),\qquad M=\min(a,1/t)
$$
with $M=a$ at zero. Here $\mu_t,V_t$ are the mean and variance of the exponent under the weights of $F$ at $q$. By symmetry $\mu_0=D_0/2$. Since $F(0)=1$ and $D_0>0$, $\mu_t$ decreases strictly to zero. In (8) we will use $t=0$, a very small positive displacement, or the solution of $\mu_t=K$.

We record the exact expression to be used. Write $[i]=(1-q^i)/(1-q)$ with its value at one, and $g(i,j)=[i+j]!/([i]![j]!)$. Invert $z$ in the full symmetric character before applying C (2) and (3). With $2\le k\le n$, $0\le j<\min(k,d)$ and $0\le h\le\min(k-2,x+j)$ set
$$
 \begin{gathered}
  l=n-k,\quad c=x+j,\quad u=c-h,\quad v=y+k-j-1-h,\quad \omega=\alpha+1+h,\\
  r=b-j,\quad \Delta=d+k-1-2j,\qquad
  Z=j+h(\alpha+1+h)+l(\alpha+1+h+l).
 \end{gathered}
$$
The corresponding term of $F$ is
$$
 \begin{aligned}
 W_{ljh}(q)={}&q^Z\frac{[\Delta][\alpha]}{[k][k-1]}
     g(r-1-l,u)\,g(\alpha+l+h,v)\\
 &{}\cdot g(\alpha+c,l)\,g(\alpha+l,h)\,g(\omega+l,k-2-h).
 \end{aligned}                                                                 \tag{10}
$$
At $k=1$ the terms for $0\le h\le\min(x,n-1)$ are
$$
 q^{(m+1)(n-1)+h(\alpha+h)}
 \frac{[d][\alpha]}{[a]}\,
 g(b,x-h)g(m,y-h)g(\alpha+h,n-1-h)g(b-1-h,h).                                  \tag{11}
$$
The powers in (10) and (11) are obtained by subtracting the sum of the rectangle areas and the signed string degrees from $D_0$, adding the shift of C, then halving. These formulas are rational identities. Every term is positive for $0<q\le1$, but individual terms can have poles elsewhere on the unit circle.

**Scale of the solution.** At a solution of $\mu_t=K$ with $t>0$, integrate the decreasing mean from $t/2$ to $t$. This gives
$$
        K\le (2/t)\log F(e^{-t/2})\ \lesssim\ (\log a)/t+1/t^2.                \tag{12}
$$
Indeed $F\ge1$, there are at most polynomially many terms, and each string or inverse at this radius is bounded by $O(a)$. A Gaussian is bounded by the unrestricted partition product, whose log at $e^{-t/2}$ is $\sum_{p\ge1}1/(p(e^{pt/2}-1))\le (2/t)\sum_{p\ge1}p^{-2}$. Since $\sqrt K\gg\log a$ by (9), we obtain $1/t\gtrsim\sqrt K$. Thus every radius needed below satisfies
$$
 M\to\infty,\qquad a=O(M^2),\quad y=o(M),\quad
 \alpha=O(M),\qquad \alpha=o(M)\ \text{if }a/M\to\infty .                       \tag{13}
$$
In fact if $M<a$, (9) gives $M^2\gtrsim a(y+\alpha)$, and $y=o(a)$ gives $y=o(M)$. This is the reason to establish a quantitative interval first.

## 5. Ratios of neighboring summands

Assume (8) and (13) throughout the local estimates, including at $t=0$. Normalize the summands in (10) and (11) at $q=e^{-t}$ by their sum to obtain probabilities on the indices. Pass to limits
$$
    tM\to\gamma,\qquad n/M\to\nu\in(0,\infty],\qquad
    \alpha/M\to\eta\in[0,\infty).
$$
If $\nu=\infty$, then $\gamma=1$ and $\eta=0$. Let $f_\gamma(v)=(1-e^{-\gamma v})/\gamma$ with $f_0(v)=v$ and $f_1(\infty)=1$.

Write $R_l,R_j,R_h$ for the ratios of the new term to the old one on increasing the indicated index by one. The other two indices stay fixed. When the step is allowed, cancellation in (10) gives
$$
 \begin{aligned}
 R_l&=q^{\omega+2l+1}\frac{[\Delta-1]}{[\Delta]}
     \frac{[k]}{[k-2]}\frac{[r-1-l]}{[r-1-l+u]}
     \frac{[v][k-2-h][\alpha+c+l+1]}
          {[l+1][\alpha+l+1][\omega+l+1]},\\
 R_j&=q\frac{[\Delta-2]}{[\Delta]}
      \frac{[\alpha+c+l+1]}{[\alpha+c+1]}
      \frac{[r-1-l]}{[r-1]}\frac{[v]}{[u+1]},\\
 R_h&=q^{\alpha+2+2h+l}
       \frac{[u][v][k-2-h]}{[h+1][\omega+l+1][r-1-l+u]} .
 \end{aligned}                                                                 \tag{14}
$$
For instance the product of the factorials from (10), apart from $q^Z[\Delta][\alpha]/([k][k-1])$, is
$$
 \frac{[r-1-l+u]!\,[r-1]!\,[\alpha+c+l]!\,[m]!}
 {[r-1-l]!\,[u]!\,[v]!\,[\alpha+c]!\,[l]!\,[\alpha+l]!\,[h]!\,
      [\omega+l]!\,[k-2-h]!}.
$$

**Localization in $l$.** The first ratio is strictly decreasing in $l$ throughout the allowed interval for fixed $j,h$. Indeed $[z+s]/[z]$ decreases for $s\ge0$ and $[z-s]/[z]$ increases wherever positive. In particular group $[k-2-h]$ with the denominator $[k-2]$, leaving $[k]$ decreasing. This verifies each factor after grouping. For $\lambda=l/M$ in a compact subinterval of $(0,\nu)$, the ratio tends to
$$
 \mathcal R(\lambda)=
     e^{-\gamma(\eta+2\lambda)}
     \frac{f_\gamma(\nu-\lambda)^2}
          {f_\gamma(\lambda) f_\gamma(\eta+\lambda)} .                         \tag{15}
$$
The convergence includes the first derivative in $\lambda$, uniformly for all $j,h$. Extend the bracket arguments to positive reals. After division by $M$, each bracket with argument $z$ tends to $f_\gamma(\lim z/M)$ by $[z]/M=f_{tM}(z/M)\,t/(1-e^{-t})$, with limits at zero. All arguments in $R_l$ on these intervals are bounded below by a constant times $M$. If $z/M$ tends to infinity, the exponentially small term and its derivative vanish. Finally $j,h,x,d=o(M)$.

The function in (15) decreases from infinity to zero with strictly negative log derivative. Write $\lambda_0$ for the unique point with $\mathcal R(\lambda_0)=1$ and $D_1=-(\log\mathcal R)'(\lambda_0)>0$. In particular $\lambda_0=\log 2$ when $\nu=\infty$. At $t=0$ one has $\lambda_0=\beta^2/(1+\beta)$. Fix a closed interval $J$ strictly inside $(0,\nu)$ with $\lambda_0$ in its interior. For every $j,h$ the allowable $l$ run from zero to $n-\max(j+1,h+2)$. They include the scaled interval $M J$ for large parameters. Outside it the total probability in (10) is $O(e^{-c_1M})$. Indeed on the way out of a smaller interval each outward step costs a fixed factor less than one, by monotonicity and (15).

The total probability of (11) is exponentially small as well. Compare first to the term $k=2$, $j=h=0$ in (10). Its power is $m(n-2)$, no larger than the powers in (11). It contains $g(\alpha,n-2)$. Replacing this by $g(\alpha+h,n-1-h)$ costs at most $(a+b)^{O(1)}\exp(o(a))$ uniformly. To see this, first shorten the second side to $\min(n-2,n-1-h)$, then increase the first side by $h$. The increase is bounded by $\prod_{i=1}^h (3a/i)$, since $[v]/[u]\le v/u$ for $v\ge u>0$. The second side needs at most one further increment. Each other rectangle in (11) has a side $o(a)$ and has dimension $\exp(o(a))$ or smaller by the same binomial bound. Strings cost polynomial factors. The $k=2$ term itself loses $\exp(-c_2 a)$ relative to its mode, since $n-2$ is order $a$ steps to the right of that mode, with the outward ratio bounded below one past a fixed scaled point. This absorbs all the losses.

## 6. The joint distribution

Let $j_0=d-1$. On $l/M\in J$ every step toward $j_0$ is allowed with $h$ fixed. There $R_j\ge c_3 M/y$ by (14). In fact $[v]$ and $[r-1-l]$ are comparable to $M$, the ratio involving $\alpha+c+1$ is at least one, and $[u+1]\le y+1$. Thus the mass with $j<j_0$ is $O(y/M)=o(1)$ relative to $j=j_0$. More precisely at fixed $l,h$ the cost of $p$ backward steps is at most $(C_1y/M)^p$. This bound also controls moments.

Take a maximizer $(l_0,h_0)$ at $j=j_0$. We will prove, for the full mass,
$$
      (l-l_0)/\sqrt M\ \Longrightarrow\ \mathcal N(0,D_1^{-1}),
      \qquad
      \mathbb E\big((h-h_0)^2+(j-j_0)^2\big)=o(M).                               \tag{16}
$$
The first convergence includes moments through order two. In (11) assign $l=n-1$, $j=0$.

At $j_0$ the upper endpoint of $h$ in the interval is $c=x+j_0=y-1$. From (14),
$$
             R_h=\frac{c-h}{h+1}\,Q(l,h).
$$
The factor $Q$ is bounded above and below by positive constants and its log has partial derivatives $O(1/M)$ in $l,h$. Indeed $[u]/u$ and $[h+1]/(h+1)$ are smooth at zero after scaling, all remaining lengths are at least a fixed multiple of $M$, and $t\le1/M$. Likewise $\partial_h\log R_l=O(1/M)$. These bounds hold on the entire indicated rectangle, with the removable endpoint limits for $Q$.

In particular $l_0/M\to\lambda_0$ by the first ratio, and if $y\to\infty$ then both $h_0$ and $c-h_0$ are at least a constant times $y$. For fixed $l_0$ the continuous derivative of $\log R_h$ in $h$ is at most $-c_4/y$ since $y=o(M)$. Near $h_0$ its magnitude is $O(1/y)$ when $y\to\infty$. For fixed $h_0$ the derivative of $\log R_l$ in $l$ is at most $-c_5/M$ on the scaled interval and has magnitude $O(1/M)$ there.

With $p=l-l_0$, $v'=h-h_0$, sum log ratios along the two coordinate directions. At a mode the neighboring ratios bracket one. Hence on $l/M\in J$,
$$
 \log\frac{W_{l,j_0,h}}{W_{l_0,j_0,h_0}}
 \le C_2-c_6(p^2/M+(v')^2/y)+C_3 |pv'|/M
 \le C_2-c_7(p^2/M+(v')^2/y).                                                   \tag{17}
$$
For the mixed term, changing $h$ by $v'$ alters each of $|p|$ log ratios by at most $C_3|v'|/M$. The second bound uses $y=o(M)$. In a window of radii $c_8\sqrt M,c_8\sqrt y$ the ratio of masses is also bounded below by a positive constant by the upper bounds on the magnitudes of the derivatives. For bounded $y$ just keep $h=h_0$ for this lower bound. Thus the normalizing sum is at least a constant times $\sqrt{My}$ times the maximum. This proves the moment bound and Gaussian tail control in the scaled coordinates, using (13) for exponentially small exceptional masses.

For bounded $p/\sqrt M$ and $v'/\sqrt y$, the mixed error is $o(1)$. At fixed $h_0$ the log of the $l$ ratio at the mode is $O(1/M)$ and its derivative there and throughout this window is $(-D_1+o(1))/M$. Consequently
$$
               \log(W_{l,j_0,h}/W_{l_0,j_0,h})
                         =-D_1p^2/(2M)+o(1).
$$
Sum over $h$ in the window and take the Riemann sum in $p/\sqrt M$. Bound (17) permits increasing the two cutoffs and inserting any fixed power of $|p|/\sqrt M$. The geometric bound in $j$ preserves the limits. This proves (16).

## 7. A local limit for the complete polynomial

Write $W$ for an individual rational term in (10) or (11). For $q=e^{-t}$ define
$$
                  m_W=-\partial_t\log W(q),\qquad v_W=\partial_t^2\log W(q).
$$
These are logarithmic derivatives. Their use does not presume that the coefficients of $W$ are probabilities. Differentiating the sum twice gives the exact identities
$$
             \mu_t=\mathbb E m_W,\qquad V_t=\mathbb E v_W+
                                               \operatorname{Var}(m_W).       \tag{18}
$$
We will show that $\sigma_t=\sqrt{V_t}\asymp M^{3/2}$ and on bounded real $z$,
$$
 e^{-\mathrm i\mu_t z/\sigma_t}
     \frac{F(e^{-t+\mathrm i z/\sigma_t})}{F(e^{-t})}
                       =e^{-z^2/2}+o(1).                                      \tag{19}
$$

For each string of length $O(a)$, log derivatives of orders $p=1,2,3$ have magnitude $O(M^p)$ also on $|\theta|\le c_9/M$ at $e^{-t+\mathrm i\theta}$, for a small fixed $c_9$. For a Gaussian the bounds are $O(M^{p+1})$. If $M=a$, expand the logs of $(1-e^{-z})/z$ on a fixed neighborhood of the real segment used in the products. The logarithms of the common variable cancel. If $M<a$ use $t=1/M$. For a factor $1-e^{-jt+\mathrm i j\theta}$ the bound is $C j^p e^{-jt}/(1-e^{-jt})^p$, at most $C M^p$ and summable in $j$ with sum $O(M^{p+1})$. In a Gaussian use the two lists of such factors directly. The power of $q$ has only a first log derivative and its magnitude is $O(a^2)$. Thus uniformly in all terms,
$$
 \frac{W(q e^{\mathrm i\theta})}{W(q)}
     =\exp\big(\mathrm i m_W\theta-v_W\theta^2/2+O(M^4|\theta|^3)\big),
               \qquad |\theta|\le c_9/M.                                       \tag{20}
$$
In particular $|v_W|\lesssim M^3$. For $l/M\in J$ the second Gaussian in (10) has both sides at least $c_{10}M$. Its log second derivative is at least a positive constant times $M^3$ by [the rectangle bounds, Section 5](../binary-asymptotics/Growing-tails.md#5-bounds-for-the-gaussian-polynomial). Both truncated lengths there are comparable to $M$, even when $a/M$ is unbounded. Other Gaussians have nonnegative variance and the string correction is only $O(M^2)$. Hence $v_W\gtrsim M^3$ throughout this interval.

**Movement of the means.** Let $W_0=W_{l_0,j_0,h_0}$. Within the interval a single step changes $m_W$ by $O(M)$ and $v_W$ by $O(M^2)$. Apply the preceding string estimates directly to (14), noting that the explicit powers of $q$ in the ratios have exponents $O(M)$. On a shrinking scaled neighborhood of $l_0/M$, the change in $m_W$ per forward $l$ step, divided by $M$, tends to a constant $b_1$. In fact it is $-M^{-1}\partial_t\log R_l$, obtained by differentiating (15) in $\gamma$ with a minus sign at $\lambda_0$, keeping all scaled lengths fixed. For this differentiation keep $M$ fixed at its value at the evaluation point. The bracket formula in Section 5 converges with this derivative as well, since $f_\gamma$ is smooth at $\gamma=0$ for finite lengths and $\gamma=1$ for an infinite limiting length.

Move first in $j$ up to $j_0$, then in $h$ to $h_0$, then in $l$ to $l_0$. All these steps are legal on the interval. Equations (16) and (17) and the step bounds give
$$
 \frac{m_W-m_{W_0}}{M^{3/2}}
       =b_1\frac{l-l_0}{\sqrt M}+o_{L^2}(1),\qquad
 \frac{v_W-v_{W_0}}{M^3}=o_{L^1}(1).                                           \tag{21}
$$
Here the errors tend to zero in mean square and mean absolute value respectively. To justify the first one, restrict initially to $|l-l_0|\le R\sqrt M$ and sum the convergent scaled step derivatives. The squared error on the remaining part of $J$ is bounded using the $O(M)$ step estimate and (17), then let $R$ grow. Outside $J$ the exponential loss beats the polynomial bounds in (13) and (20).

Take a further subsequence with $v_{W_0}/M^3\to b_2>0$. By (16), (18) and (21),
$$
          \frac{V_t}{M^3}\longrightarrow b_2+\frac{b_1^2}{D_1}.
$$
In (20) set $\theta=z/M^{3/2}$ and remove the phase of the true mean. The error in the exponent is $O(M^{-1/2})$ on compact sets. The expectation of the remaining phase tends to $\exp(-b_1^2 z^2/(2D_1))$ by (16) and (21). The real factor tends in mean to $\exp(-b_2z^2/2)$ since its exponent is bounded. This proves (19), with the actual standard deviation, on every subsequence. In particular the movement of the means contributes to the limiting variance.

## 8. Bounds on the rest of the circle

For $t>0$ satisfying (13) with $1/t$ at most a fixed power of $a$, we have, for any fixed $p\ge0$,
$$
 \lim_{R\to\infty}\limsup_{a\to\infty}
  \int_{R<\sigma_t|\theta|\le\pi\sigma_t}
       (1+\sigma_t|\theta|)^p
       \frac{|F(e^{-t+\mathrm i\theta})|}{F(e^{-t})}\,\sigma_t\,d\theta=0 .       \tag{22}
$$
For a single inverse string, the modulus relative to its real value is at most $|1-e^{-t+\mathrm i\theta}|/(1-e^{-t})$ by the reverse triangle inequality. This costs at most a polynomial, and there are at most two such factors per term. Numerator strings and Gaussians have normalized modulus at most one. Thus (11) and the part of (10) outside $J$ give negligible integrals by Section 5.

Within $J$ keep the second Gaussian. By [the rectangle bounds (14) and (15)](../binary-asymptotics/Growing-tails.md#5-bounds-for-the-gaussian-polynomial) its normalized modulus is bounded by $\exp(-c_{11}M^3\theta^2)$ for $|\theta|\le c_{12}/M$, and by $O(a)\exp(-c_{13}M)$ beyond. On the short arc the string ratios are bounded by a constant, by integrating the first log derivative bound of Section 7. These estimates imply (22) by (13). The argument uses the rational expressions only inside the unit circle.

## 9. Taking the difference of two weights

Write $X=s/2=D_0/2-K$. First suppose $X>a^{3/2}$. Use the unique $t>0$ with $\mu_t=K$, which satisfies (13) by Section 4. We have $t\sigma_t\gtrsim1$. In fact if $t\ge1/a$ this follows from $\sigma_t\asymp M^{3/2}$. For $t<1/a$ integrate $V_v\lesssim a^3$ on $0\le v\le t$, using Section 7, to obtain $X\lesssim ta^3$. Hence $1/t$ is polynomially bounded in either case.

Set $q=e^{-t}$ and extract the coefficient in (7) on the circle of radius $q$. At $\theta=z/\sigma_t$ the extra factor in the integral is
$$
           \frac{1-q e^{\mathrm i\theta}}{1-q}
                 =1-\frac{\mathrm i q z}{(1-q)\sigma_t}+o(1)
$$
on compact sets, and its modulus is $O(1+|z|)$ everywhere. The odd term integrates to zero against the limiting Gaussian, with bounded multiplier. Equations (19) and (22) give
$$
         c_\lambda=\frac{e^{tK}F(e^{-t})(1-e^{-t})}
                           {\sqrt{2\pi}\,\sigma_t}(1+o(1))>0 .                  \tag{23}
$$

**Equal and nearly equal top rows.** Suppose $0\le X\le a^{3/2}$. Individual terms on the unit circle can have poles. Instead take $t=a^{-6}$, put $\xi=t-\mathrm i\theta$, $U=X+1/2$, and set
$$
                   G(\xi)=e^{D_0\xi/2}F(e^{-\xi}).
$$
By symmetry $G$ is even. Extract (7) and average its integral with that for the equal difference of the coefficients at $D_0-K$ and $D_0-K+1$. The multipliers before averaging are $2e^{-U\xi}\sinh(\xi/2)$ and $-2e^{U\xi}\sinh(\xi/2)$. This gives
$$
            c_\lambda=-2\int_{-\pi}^\pi G(\xi)\,\sinh(U\xi)\sinh(\xi/2)
                                             \,\frac{d\theta}{2\pi}.           \tag{24}
$$
Write $\sigma=\sigma_0\asymp a^{3/2}$. At $\theta=z/\sigma$ with bounded $z$,
$$
                      G(\xi)/F(1)=e^{-z^2/2}+o(1)
$$
by (19) at zero. The displacement changes the ratio by $O(a^2 t)$ uniformly, since the coefficients are nonnegative and the degree is $O(a^2)$. For tails of the integral use (22) at the displaced radius with $\sigma_t\asymp\sigma$ and $G(t)/F(1)\to1$.

Divide the hyperbolic factor by $U/\sigma^2$. It is bounded by $C(1+|z|)^2$ since $|\sinh v|\le |v|\cosh(\Re v)$. Along a subsequence with $U/\sigma\to v_0$ it tends to $z\sin(v_0 z)/v_0$, with value $z^2$ at $v_0=0$. Differentiating the Gaussian Fourier integral yields
$$
            c_\lambda=\frac{F(1)U}{\sqrt{2\pi}\,\sigma^3}
                         \left(e^{-U^2/(2\sigma^2)}+o(1)\right)>0 .             \tag{25}
$$
The exponential stays bounded below. This proves strictness throughout (8), completing the proof of Theorem 1.

## 10. The limiting variance at the center

**Corollary 3.** Suppose $a\to\infty$, $a<b$, $1\le n\le m\le a-2$, $n/a\to\beta>0$ and $b-m=o(a)$. Put $R^2=a^2n/6$. Then $V_0\sim R^2$. For $s=O(a^{3/2})$ we obtain
$$
     \boxed{\quad c_\lambda\sim
      \frac{F(1)(s+1)}{2\sqrt{2\pi}\,R^3}
          \exp\!\left(-\frac{(s+1)^2}{8R^2}\right) .\quad}                      \tag{26}
$$
Here $F(1)$ is the sum of ordinary dimensions with the string factors in (10) and (11) evaluated at one. The equivalent applies also at $s=0$ in the allowed parity.

**Proof.** At zero the estimates in Sections 5 to 8 use only the limits of the parameters and (13). They do not require $K>I$, which was used to establish (13) at a positive solution of the mean equation. At $\gamma=0$ formula (15) becomes
$$
                \mathcal R(\lambda)=\frac{(\beta-\lambda)^2}
                                    {\lambda(1-\beta+\lambda)} .
$$
Thus $\lambda_0=\beta^2/(1+\beta)$ and $D_1=(1+\beta)^3/\beta^2$. In (10) the mean at zero equals $(D_0+C')/2$ with $C'=pr-ab+(n-1)(m-k+2+h)$, $p=a-k+j+1$, from the shift in C (3). A forward $l$ step adds $(r+n-1)/2$, so $b_1=(1+\beta)/2$.

A Gaussian of sides $i,j$ has variance $ij(i+j+1)/12$ at one by summing string variances. At the mode, the second and fifth rectangles in (10) have limiting sides after division by $a$ equal to $1/(1+\beta)$ and $\beta/(1+\beta)$. The third has sides $1-\beta$ and $\beta^2/(1+\beta)$. The others and the strings give $o(a^3)$. Consequently
$$
    b_2=\frac{2\beta+\beta^2-\beta^3}{12(1+\beta)^2},
    \qquad \frac{b_1^2}{D_1}=\frac{\beta^2}{4(1+\beta)},
    \qquad b_2+\frac{b_1^2}{D_1}=\frac{\beta}{6}.
$$
Now apply (25), whose proof works for every fixed bound on $X/a^{3/2}$. The [central calculation](center.txt) records both the total variance and the contribution from movement of the means for $a=t^2$, $d=t$, $x=t+1$ and two choices of $n$.

**Verification.** The [finite comparisons](small.py) include independent calculations of ordinary multiplicities. The [ratio check](ratios.py) tests (14) exactly. The [moment check](moments.py) compares (18) to the moments of the actual polynomial and checks the sign of (24) by constant terms. The [larger examples](rows.py) use both (5) and the reflected summands (10) and (11). See the [review record](REVIEW.md) for dependencies, the sign correction to the earlier draft, and limitations of the tests.
