# Any fixed number of leading rows above an interval of lengths

Research draft, 23 December 2026. Work in characteristic zero. The arguments here and the earlier project results used in the reduction await independent mathematical review.

## 1. Statement

Write $\lambda\vdash ab$ with zeros appended, $B=\lambda_2$, $q=\lambda_3$, and
$$
                 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Fix integers $k\ge3$, $d\ge0$. Use natural logarithms and put
$$
 \begin{aligned}
 L_k&=\max_{2\le j\le k}(\lambda_2\cdots\lambda_j)^{1/j},\\
 U_k&=\min\{a,\max(L_k,a/(\log a)^{2/3})\},\\
 D_{k,d}&=\min_{r\ge0}\sum_{i=k+1}^a
                   \big((r-\lambda_i)_++(\lambda_i-r-d)_+\big).
 \end{aligned}
$$
The minimum runs over integers, and $x_+=\max(x,0)$.

**Theorem 1.** For some $\epsilon_{k,d}>0$ and every sufficiently large $a$ depending only on $k,d$, for all $b\ge a$,
$$
                    \boxed{\quad D_{k,d}\le\epsilon_{k,d} U_k
                                      \quad\Longrightarrow\quad S\le T.\quad}       \tag{1}
$$

In particular any fixed bound on $\lambda_{k+1}$ suffices, including when the height is $a$. For any fixed $k$ and any fixed $d$ one may even allow
$$
                        \sum_{i>k}(\lambda_i-d)_+
                                   \le\epsilon_{k,d}a/(\log a)^{2/3}.
$$
Indeed use $r=0$. The interval in (1) can also move to arbitrarily large lengths, subject to the partition condition. The constants are not evaluated. This does not resolve the unrestricted comparison.

The [previous interval draft](../ternary-interval/Interval.md), denoted I, has three leading rows. Its argument at the exterior boundary uses an earlier estimate specific to two scalar exponents. The [earlier leading-block estimate](../arbitrary-leading-rows/Scale.md) permits a growing tail of small **total** size. Here the distance from an interval replaces total size. We use the exact character and regular estimates of I and the completion strategy of [the three-row boundary argument](../ternary-completion/Completion.md), denoted C.

### 1.1. Why the boundary matters

After removing an odd width, the unused sites must be distinct monomials. There is a finite optimization problem for how many such sites the leading rows can supply. The same optimization controls divergence of the coefficient radii. A failure after the regular argument would have to be asymptotically tight at one odd width. To rule this out we return to that width, keep the leading rows after the second as representations, and replace signed correction terms by positive terms with extra marked sites. The measure used for this replacement is trace on an isotypic subspace divided by representation dimension. It allows ties between the leading rows.

The proof has three parts. [Section 2](#2-reductions) and [Section 3](#3-the-regular-comparison) below reduce the problem to the tight exterior boundary. [The exterior estimate](Exterior.md) proves a coefficient comparison there, including its behavior at tied rows. [The insertion argument](Insertion.md) applies it to both kinds of odd width and completes the proof.

## 2. Reductions

Assume a sequence of failures $S>T$ with $a\to\infty$ and $D_{k,d}=o(U_k)$. We will pass to subsequences freely. All estimates are along arbitrary sequences under consideration. Symbols $\lesssim,\asymp$ indicate bounds by constants in one or both directions. We have $b>a$ and $\ell(\lambda)\le a$ by the diagonal equality and Pieri.

Fix a minimizing $r$. As in [I Section 2](../ternary-interval/Interval.md#2-reductions-on-a-sequence-of-failures), on this sequence
$$
 \begin{gathered}
 g=b-a=o(a),\qquad B=o(a^2),\qquad q\gtrsim a,\qquad
     B\gtrsim a^2/(\log a)^2,\qquad q=o(B),\\
              r=O(a^{4/5}(\log a)^5),\qquad \lambda_1\sim a^2 .                 \tag{2}
 \end{gathered}
$$
Here are the changes to that reduction. The relative gap, quadratic second-row and complete-column results used there still give $g=o(a)$, $B=o(a^2)$ and $r\le\lambda_a+D_{k,d}<6g+D_{k,d}=o(a)$. If $q=o(a)$ on a subsequence the height bound there gives $\ell(\lambda)=o(a)$, so $r=0$ eventually. The area below row two is then at most $(k-2)q+d\ell(\lambda)+D_{k,d}=o(a)$, excluded by the two-box comparison. In general the same area lies between $(a-k)r-D_{k,d}$ and $(k-2)q+a(r+d)+D_{k,d}=o(a^2)$. This gives the first-row asymptotic. The first-row estimate and redistribution in I now imply (2).

Put $N=\min(a,L_k)\asymp U_k$ by (2). Pass to limits of all ratios $\lambda_i/N$ for $3\le i\le k$ in $[0,\infty]$. Keep rows through $t$ for the positive limits including infinity. Thus $3\le t\le k$ and the dropped lengths total $o(N)$. They may be treated as further deviations from the same interval, at extra cost at most $o(N)+(k-t)r=o(N)$. Put
$$
 X=B/N,\qquad X_i=\lambda_i/N\quad(3\le i\le t),\qquad X_2=X,\qquad
 \rho=N/\prod_{i=2}^t\max(1,X_i).
$$
Since the maximum of the prefix products $\prod_{i=2}^j(\lambda_i/N)$, including the empty one, equals $\prod_{i=2}^t\max(1,X_i)$, we have $\rho\le1$ with equality for $N<a$. We use the following bounds.
$$
 \begin{gathered}
        X_i\gtrsim1,\qquad X_3=o(X),\qquad X\gtrsim N/(\log N)^2,\qquad
        N/X\to\infty,\qquad
        a/X=O((\log N)^2)=O((\log a)^2),\\
            a/X=O((N/X)^2),\qquad
            \rho\prod_{i=2}^t X_i\asymp N .                                    \tag{3}
 \end{gathered}
$$
Indeed $N\ge\min(a,(Bq)^{1/3})$ gives $N^2/B\to\infty$ by (2). For $N<a$ we have $a/N\lesssim X_3\lesssim N/X$. For $N=a$ the ratio $a/N$ is one. If $\rho$ is bounded below then every $X_i$ for $i\ge3$ is at most a power of $\log N$. All scales and reciprocals are polynomially bounded. In particular $X\gg\sqrt N$ in the sense $X/\sqrt N\to\infty$.

### 2.1. A bound for distinct sites

For a vector $p=(p_2,\ldots,p_t)>0$ set
$$
 \mathcal L(p)=\sum_{\alpha\in\mathbb Z_{\ge0}^{t-1}}(1-p\cdot\alpha)_+,\qquad
 \mathcal C=\min_{p>0}\left(\sum_{i=2}^t p_i\lambda_i+\mathcal L(p)\right).
                                                                            \tag{4}
$$
For any set of distinct exponent vectors, its cardinality is at most $\mathcal L(p)$ plus $p$ times its vector sum, by summing the individual inequalities. For an odd integer $j\ge1$ write
$$
                d_j=\sum_{i=t+1}^a|\lambda_i-j|,\qquad R_j=a-d_j.
$$
If $j\le\lambda_t$ and $j\le b$, then
$$
                           S>0\quad\Longrightarrow\quad R_j\le\mathcal C .    \tag{5}
$$
Indeed use the mixed character identity at base $j$, as in [the support estimate](../ternary-exterior/Exterior.md#2-the-discrete-minimum). The contraction polynomial times the exterior character is Schur positive in the two alphabets by rational Cauchy, provided their lengths sum to at most $a$, as they do for the required labels. Thus its highest monomial occurs. The contraction polynomial has nonnegative exponents, so some exterior term has exponent sums at most $\lambda_i-j$ for $2\le i\le t$ and uses at most $d_j$ other letters. At least $R_j$ sites omit the other letters. Their exponent vectors are distinct since the common degree determines the first exponent. Apply (4).

We describe the scale of (4). At a trial $p_i=s_i/X_i$ the linear term is $N\sum s_i$. Since the summands decrease in each coordinate,
$$
       \mathcal L(p)\ \ge\ \int_{v\ge0}(1-p\cdot v)_+\,dv
                              =\frac{\prod X_i}{t!\prod s_i}.                 \tag{6}
$$
If $\rho\to0$, this gives $\mathcal C/N\to\infty$. If $\rho$ is bounded below, taking $s_i=1$ gives $\mathcal C=O(N)$ by counting a box. Formula (6) confines every minimizing $s$ to a fixed compact subset of the positive orthant and gives $\mathcal C\asymp N$. We also have
$$
                \mathcal C\ \ge\ \max_{2\le j\le t}
                       \frac{j}{(j!)^{1/j}}(\lambda_2\cdots\lambda_j)^{1/j}.   \tag{7}
$$
Use the sublattice through coordinate $j$ and optimize (6) in that dimension. In particular $\mathcal C\ge\sqrt{2}\,N$ for $N=a$, since a maximizing prefix for $L_k\ge a$ need not use any dropped coordinate. Here $j/(j!)^{1/j}\ge\sqrt2$ for $j\ge2$, for example by induction using $(1+1/j)^j\ge2$. At most one odd $j$ can have $R_j$ of positive order $N$, since $d_j+d_{j'}\ge2(a-t)$ for two distinct odd integers.

### 2.2. The alternatives

Take the columns at positions $r+1,\ldots,r+d$ below row $t$. As in I, pass to limits of their heights and missing counts from $a-t$ divided by $N$. Include the initial columns with $o(N)$ missing in the base, now $c$, and omit the final columns of height $o(N)$. There remain $m\le d$ columns with heights $h_1\ge\cdots\ge h_m$, each with $\min(h_i,a-t-h_i)\gtrsim N$. Fix the parity of $c$ and whether it vanishes on a further subsequence. After subtracting $c$ and removing these $m$ columns from the excess, the combined size of the remaining excess and deficit diagrams is $o(N)$. We have $c=o(N)$. Allow $m=0$.

For each odd $j=c+l$, $0\le l\le m$, (5) applies eventually. Either there is a fixed $\eta>0$ with
$$
                          R_j\le\mathcal C-\eta N                              \tag{8}
$$
for all these odd $j$, or along a subsequence there is one such odd $j$ with $R_j=\mathcal C+o(N)$. In the second case $N<a$, $\rho=1$ and $R_j\asymp N$, by (6)–(7). We refer to this as the tight case. The argument below treats (8). The [insertion argument](Insertion.md) treats the tight case.

## 3. The regular comparison

We verify the changes needed in [I Sections 3–7](../ternary-interval/Interval.md#3-the-exact-coefficient) for (8). In particular there will now be two sets of alternating variables.

### 3.1. Steps and exact identity

For a base $c=o(N)$ divide $g$ as evenly as possible into $\lceil gN/(a(c+1))\rceil$ positive integers $e$, and take steps
$$
     (n-1,f+e)\longrightarrow(n,f),\qquad
        e=O((c+1)a/N),\quad (n-a)(c+1)=o(N),\quad f\ge a .                     \tag{9}
$$
Adjust the first part to the new total. It stays legal by (2). On reaching inner degree $a$ increase the outer degree to $b$ by multiplication by pure highest vectors, which is injective in the symmetric algebra. Some step must strictly decrease the multiplicity. Fix such steps.

Use the excess $\gamma$ and reversed deficits $\eta$ of Section 2.2, now through row $n$, so $\eta=(c,\eta_-)$ with $\eta_-$ for $n-1$ and $D=|\gamma|+|\eta|=o(N)$. Zeros are omitted. Put $F=f-c$, $M_i=\lambda_i-c$. Use the leading letters $x_1=1,x_2=x,x_3,\ldots,x_t$. In [I (7)–(8)](../ternary-interval/Interval.md#3-the-exact-coefficient) replace the three leading letters by this list, the leading denominator by $\Delta=\prod_{i<j\le t}(1-x_j/x_i)$, and the capped scalar alphabet by
$$
                    \mathcal H_L=\{x_2^{v_2}\cdots x_t^{v_t}:v_i\ge0,\
                                                       \sum v_i\le L\}.
$$
The multiplicity is
$$
            [x_2^{M_2}\cdots x_t^{M_t} z^n s_h(y)]
                                  \Delta C(y)P_F B_F .                        \tag{10}
$$
Here $C(y)=\prod_{j=1}^m\prod_{i=1}^t(1+y_j/x_i)^{-1}$, $P_F$ is the product over column subsets $I'$ at fugacity $z y_{I'}$, and $B_F$ is the small Schur coefficient of I (7). A subset uses the symmetric product if $c+|I'|$ is even and the exterior product otherwise. Formula (10) follows by the same column insertions. For each crossing $y_j=-x_i$ the cancellation pairs all monomials using $x_i$ with the monomials at cap one smaller. The other leading letters give $t-1$ denominators canceled by $\Delta$ up to a Laurent monomial of bounded degree. Thus the residue has exponent at most $-h_j+O_{k,d}(1)$ in the restored leading variable, as in I. All required exponents are positive. Use generic radii, or continuity of the site coefficient integral at equal leading radii away from the crossings.

### 3.2. Coordinates and compactness

Pass to limits of ratios between all the $X_i$. Group $3,\ldots,t$ in consecutive blocks of comparable scales, using one scale $Y_i$ throughout each block, for instance the largest $X_i$ there. Set $Y_2=X$. Write
$$
              x_i=e^{-s_i/Y_i},\qquad z=\rho e^w,\qquad y_j=e^{v_j}.
$$
Only fixed compact boxes in positive $s_i$ and bounded $w,v$ are needed. Within a block $G$ put $\partial^G=(|G|-1,\ldots,0)$ and $\mathcal V_G=\prod_{i<j\in G}(x_i-x_j)$. Write $\Delta$ as its factors $\Delta_0$ between different blocks, including 1 and $x$ as individual blocks, times $\prod_G x_G^{-\partial^G}\mathcal V_G$. Shift the leading targets to $M_i'=M_i+\partial^G_i$ in these blocks. Use $M_2'=M_2$.

The estimates I (10)–(11) for $B_F$ hold in these coordinates, with $s=s_2$. The singleton scale is $\rho\prod Y_i\asymp N$ by (3), since $1-e^{-s_i/Y_i}\asymp1/Y_i$ and $F/X\to\infty$. A powered sum over $e$ new diagonals at caps at least $F-D-m$ costs at most
$$
             C e\left(\prod_{i=3}^t Y_i\right)e^{-s_2(F-D-m)/X}.
$$
Indeed $x_i/x\le\exp(-c_1/Y_i)$ for $i>2$. The roots involving any leading letter or its inverse have uniformly bounded bases. These are exactly the block and interpolation bounds required in I Section 3.1.

Minimize the log of
$$
                     H_*=x^{-M'}z^{-n} y^{-h}P_F B_F                          \tag{11}
$$
over the box subject to $zy_{I'}<1$ for symmetric subsets. Here $x^{-M'}$ denotes the leading monomial in all $t-1$ variables. Up to a constant, the log divided by $N$ is
$$
       \sum_{i=2}^t\frac{\lambda_i}{NY_i}s_i
                    -\frac nN w-\sum_j\frac{h_j}{N}v_j+\frac{\log P_F}{N}+o(1).
$$
The trial $s_i=1,w=-N/a,v=0$ has bounded cost, by expanding each symmetric log with the unit omitted. In each nonempty set of positive coordinates the geometric sums cost at most a constant times the product of the corresponding $Y_i$, with a factor $1/l$ for each such coordinate at power $l$. If $\rho\to0$ retain a factor $\rho$ in the bound. Unit logs cost $O(\log a)$.

For clarity we give the compactness argument. Let $P=w+\sum v_j^+$ and $I_0=\{j:v_j>0\}$. The linear count terms are $-(n/N)P+\sum \xi_j|v_j|$ with $\xi_j=(n-h_j)/N$ on $I_0$ and $h_j/N$ elsewhere, uniformly bounded below by a positive constant. For fixed cardinality $l$, $n-N\sum\xi_j$ is largest for an initial segment and is then $R_{c+l}+o(N)$ by counting columns as in I (6), with $t$ in place of three. If $P\le0$ these linear terms control the count coordinates. If $\rho\to0$, then $n/N\to1$, and for fixed boxes the exterior log for the maximizing subset, divided by $N$, is bounded below by $c_2 e^P/\prod s_i$ in the limit. For this use geometric sums extended to the quadrant and $1/(1-e^{-u})\ge1/u$. The geometric tails are negligible on fixed boxes. This gives compactness by the arithmetic-geometric mean inequality.

Suppose $\rho$ stays bounded below. When $P>0$ and the maximizing subset is symmetric, $P<-\log\rho$ and $n/N\to1$. When it is exterior, $|v_j|\ge P+\log\rho$ by its symmetric neighbors. By (8) the linear count terms are at least
$$
           -(\mathcal C/N-\eta)P+c_3\sum_j(|v_j|-P)_+-O(1).
$$
The loss from $\log\rho$ occurs only for $\rho<1$, when $n/N$ is bounded. For $P+\log\rho>0$ put $p_i=s_i/(Y_i(P+\log\rho))$. Then
$$
         \sum_{i=2}^t \lambda_i s_i/Y_i+\log P_F
                             \ \ge\ (P+\log\rho)\mathcal C .                   \tag{12}
$$
Indeed bound the maximizing log by its positive part site by site. All positive parts lie in the cap for large $N$ on each fixed box, since $X=o(a)$. This gives (12) by (4). Therefore $P$ is bounded above at bounded objective, as $\mathcal C=O(N)$ in this case. Once $P$ is confined, the linear terms control $v,w$ and the upper bounds on $s_i$. A lower bound of the form $c_4/\prod s_i$ for the normalized log of the maximizing product keeps the $s_i$ away from zero. Use again the geometric sum and the exterior log as a lower bound. As in I, choose the fixed box from these bounds with a strict margin relative to the trial cost, then apply the estimates on its faces. Take symmetric ranges within each scale block. The log diverges at the remaining symmetric poles, giving an interior stationary point $p_*$. Sort the $v$ in decreasing order and the $s$ within blocks in increasing order, by symmetry of the product and the order of the targets.

### 3.3. Separating the remaining factors

The ground sites are precisely the symmetric sites with $v_i=0$ for $i\ge3$ in the exponent vector. Their product is the same one-variable product in $x$ as in I Section 4. Write $T_F$ for the rest of $P_F$. We check the hypotheses of the proof from I Section 4.1 onward.

* For $\rho$ bounded below, all $Y_i$ for $i\ge3$ are at most a power of $\Lambda=\log N$. Hence remaining symmetric poles have gap at least an inverse power of $\Lambda$. For $\rho\to0$ the real fugacities are small. On an analytic neighborhood of radius $\Lambda^{-C}$ the thermal log and its derivatives of any fixed orders are $O(N\Lambda^C)$, by geometric sums. Use for each subset a box of exponents with $A_0 Y_i\le v_i\le 2A_0 Y_i$ for every $i\ge2$, with $A_0$ fixed large enough to include at least two consecutive integers on each axis. All boxes fit by (3). Their variances are comparable to $\rho$ and their scaled vectors span with average Gram matrix bounded below. On unbounded axes use the geometric progression bound for large scaled angles and Riemann sums for bounded ones. On bounded axes use the two consecutive integers, passing to constant endpoints. The empty and singleton subsets fix the remaining count phases. This proves the Hessian and phase bounds I (14), including the factor $B_F$ as there.
* The cap change in $\log T_F$ is $O((N/X)e\exp(-s_2(F-m)/X))$ by the same diagonal bound as above. The corner and step estimates I (16)–(17) are unchanged. The polynomial replacement $C_J$ with $J=\lceil\Lambda^6\rceil$ applies to all $mt$ inverse factors. The pole avoidance perturbation of $v$ costs the same since the ground means sum to $O(a)$ by the $w$ equation. The extra alternants and $\Delta_0$ cost at most a constant in the absolute bound. Thus the replacement error is $O(H_* e^{-c_5 J})$.
* Use exactly the ground Schur expansion, lists $\mathcal L$, old pairing and multiplier $W$ of I Sections 5.1–5.2, replacing the leading targets by $M'$. The bound I (21) uses only the column characters. A list outside the gradient threshold $N^{11/20}$ costs in total $O(H_* e^{-N^{7/100}})$ as in I (26). Each close list has its own stationary point within $O(N^{-9/20})$ of $p_*$. As in I (28), the real difference multiplier is positive and at least $\exp(-O(\Lambda^2))$, with the stated relative derivative bounds. Here the rectangle estimate gives $n-l\gtrsim N$ for total ground count $l$, so $F-r_0\gtrsim N$ when $c=0$ and $r_0$ is the empty-subset count.
* At the new stationary point the $v$ gaps satisfy I (27). Within each block the $s_i$ are strictly increasing, with gaps at least $1/(NY_i\Lambda^C)$ by the same Hessian argument on a transposition segment. Indeed the products other than the target monomial are invariant under the transposition, and the shifted target differences in $s$ coordinates are at least $1/Y_i$. The gaps in $x_i$ are bounded below by a reciprocal polynomial in $N$. The segment remains admissible for $T_F$ since the count radii do not change. The factors of $\Delta_0$ are positive, bounded below by a reciprocal polynomial, with bounded log derivatives locally, by separation of successive scale blocks.

For the relative estimate I (29) replace the dimension by $t+m$, the Jacobian denominator by $\prod Y_i$ and the factor $\Delta\mathcal V(y)$ by $\Delta_0\mathcal V(y)\prod_G\mathcal V_G$. Here is the detail needed for large $Y_i$. Normalize each within-block alternant by multiplying it by $Y_i^{\binom{|G|}{2}}$ with the common scale of the block. Its factors $Y_i(x_i-x_j)$ and their derivatives are bounded on the box and are comparable in absolute value to $|s_i-s_j|$ at real points. The centered integral I (30) now alternates also within each scale block, because the coordinates have equal scales there, the linear term varies with the point, and all other factors are symmetric. Its absolute analytic error with the normalized alternants is $O(N^{-1/8})$ on a neighborhood of radius $\Lambda^{-C}$ by the same Taylor and Gaussian bounds. Divide simultaneously by the small linear gaps in each block and in $v$ by the nested-circle argument of I (31). All other gaps cost only powers of $\Lambda$. This gives relative $o(1)$ at the real point, and the off-cube estimate absorbs all polynomial costs. Thus each close difference is positive.

Finally the rounded list of I Section 7 has the same mass lower bound $H_*\exp(-O(\Lambda^2))$. The estimates (32)–(35) there use only the single scalar alphabet, ground counts and column characters. All derivatives in $s_i$ for $i\ge3$ are unchanged by passage to that list. Its Gaussian and alternant factors cost at most a polynomial. Thus the close terms dominate both errors, excluding a decreasing step in (9). This proves the regular comparison.

## 4. Finishing the reduction

In the tight case use the odd $j$ of Section 2.2 as the new base and use (9) with $c=j$. In particular $e=O((j+1)a/N)$ even if the base grows, and $(n-a)(j+1)=o(N)$. The [boundary comparison](Insertion.md#1-the-comparison) excludes a strict decrease at the selected step. This exhausts the alternatives. A failure of (1) for every choice of constants would supply the sequence assumed in Section 2 by taking $\epsilon_{k,d}=1/l$ and $a\ge l$ for successive $l$. This proves Theorem 1, subject to the two supporting arguments. $\square$

## 5. A separate criterion at an odd width

There is a consequence for arbitrary lower lists, with no interval hypothesis. For fixed $k\ge3$ write
$$
  \mathcal C_k=\min_{p_2,\ldots,p_k>0}\left(
            \sum_{i=2}^k p_i\lambda_i+
                 \sum_{v\in\mathbb Z_{\ge0}^{k-1}}(1-p\cdot v)_+\right),
       \qquad d_{j,k}=\sum_{i=k+1}^a|\lambda_i-j|.
$$
The minimum exists also for zero parts. Set the corresponding prices to one and ignore their axes. Prices above one may always be reduced to one. On the remaining axes the objective diverges at zero and is bounded at ones, so only finitely many summands on a compact box are needed. For example, a price $p_i<1/(4(1+\sum\lambda_i))$ already costs more than the trial value at ones by summing just on its axis.

**Theorem 2.** There is $\epsilon>0$ depending only on $k$ such that for sufficiently large $a$ and every $b\ge a$, if some positive odd $j$ satisfies
$$
 \boxed{\quad a-d_{j,k}>0,\qquad
                \mathcal C_k\le(1+\epsilon)(a-d_{j,k}),\quad}                   \tag{13}
$$
then $S\le T$. In particular the criterion includes a relative neighborhood on the feasible side of the distinct-site bound.

We first record a useful restriction on high widths, which also applies at even widths.

**Lemma 3.** Fix $\delta>0$. On a sequence of failures with $a\to\infty$, $j\ge\delta a$ and $R=a-d_{j,k}>0$, we have
$$
      j\sim a,\qquad q\ge(1-o(1))a,\qquad
                        \limsup\frac{R^2}{B}\le 136(k-1).                     \tag{14}
$$

**Proof.** We have $g=o(a), B=o(a^2)$ and $\lambda_a<6g$ as in Section 2. Thus $j\le d_{j,k}+\lambda_a\le a+o(a)$. The area below row two is $aj+o(a^2)$ by the deviation bound. If $j/a$ has a limit below one along a subsequence then the first row and the area below row two are both bounded below by positive multiples of $a^2$, contradicting [the first-row bound](../binary-minors/Minors.md#1-the-first-row). Hence $j\sim a$. The last row alone costs $j-\lambda_a\sim a$ in $d_{j,k}$, so $\lambda_{a-1}\sim a$ and $q\ge(1-o(1))a$.

The first $b$ columns now contain $(1+o(1))a^2$ boxes. By [the interpolation estimate, Theorem A](../slot-interpolation/main.tex), a failure has $g=O(\exp(C\sqrt{\log b}))=a^{o(1)}$. Consequently $\lambda_a=o(\sqrt B)$. If (14) fails, pass to a subsequence on which $R^2/B\ge136(k-1)+\xi$ for a fixed $\xi>0$. We have
$$
        u=a-j\ge R-\lambda_a,\qquad u^2\ge (136(k-1)+\xi/2)B
$$
eventually, with $u\to\infty$ and $u=o(a)$.

Apply [the recursive transfer, Theorem 1](../nested-receivers/Nested.md#1-the-result) with $L=2$ and cut $t=j$. Its constants are $C=6,N_2=6+2(6+12+10)=62,D=68$, and $I=u-7$, $d'=b-j\sim u$. Its size inequalities hold since $g=o(a)$. In the last $l$ rows, for $3\le l\le 2+g$, the cut has total at least $(l-1)\min(j,\lambda_{a-1})>l^2$, uniformly since $2+g=o(a)$. For every prefix below row one the area to the right of the cut is bounded by
$$
             (k-1)(B-j)_+ + d_{j,k}\le(k-1+o(1))B .
$$
Here $B\ge(1-o(1))a$ and $j\sim a$. In the two prefix tests take lengths $I$ and $\lfloor d'/68\rfloor$, respectively, both in the required ranges. The right sides are asymptotic to $u^2/2$ and $u^2/136$. They strictly exceed the area bound by the fixed slack in $u^2/B$. This proves the lemma. $\square$

**Proof of Theorem 2.** Suppose otherwise and take failures with $\epsilon\to0$. We have $g=o(a),B=o(a^2)$ and $\lambda_a<6g$. For $j\gtrsim a$ on any subsequence, (7) with the first two axes gives
$$
   \frac{a-d_{j,k}}{\sqrt B}\ \gtrsim\
          \frac{(Bq)^{1/3}}{\sqrt B}=(q^2/B)^{1/6}\to\infty
$$
by Lemma 3, contradicting (14). Hence $j=o(a)$. The upper bound $(k-2)q+aj+d_{j,k}$ for the area below row two gives $\lambda_1\sim a^2$. If $q=o(a)$ on a subsequence the height is $o(a)$, so only $j=1$ is possible since $d_{j,k}<a$. At $j=1$ the missing rows cost at least $a-\max(k,\ell(\lambda))$, leaving only $o(a)$ other deviations. The area below row two is then $o(a)$, impossible. The first-row and redistribution arguments now give (2) with $j$ in place of $r$, using $(a-k)j-d_{j,k}$ as the lower area bound.

Define $N,t$ as in Section 2. We have $\mathcal C_k\ge\sqrt2 L_k$ by (7) on all axes, so $N=L_k<a$ eventually. We have $\mathcal C\le\mathcal C_k\le\mathcal C+\sum_{i=t+1}^k\lambda_i=\mathcal C+o(N)$ by setting the dropped prices to one. Also $d_j=d_{j,k}+o(N)$ since $j=o(N)$. The support bound (5) applies at $j$ since $\lambda_t\gtrsim N$. Hence $a-d_j=\mathcal C+o(N)$, using $\mathcal C\asymp N$ by (6) and its upper box bound. The tight proof uses only this relation, (2)–(3) and the selected step. Apply [the insertion comparison](Insertion.md) with this $j$ to obtain the contradiction. $\square$

### 5.1. An allowance proportional to the degree

For each fixed $k$ there is some $\epsilon_k>0$ such that $d_{j,k}\le\epsilon_k a$ at **any positive odd** $j$ implies the comparison eventually. Indeed if $d_{j,k}=o(a)$ on failures then $j=o(a)$ by the last-row estimate, so $j\le\lambda_k$ eventually (otherwise $d_{j,k}\ge a-k$). By (5) with all $k$ rows, $a-d_{j,k}\le\mathcal C_k$. For $L_k\ge1$, taking $p_i=1/\max(1,\lambda_i/L_k)$ costs at most $C_k L_k$ by the box bound and the prefix product identity. If $L_k<1$ all the budgets are zero and $\mathcal C_k=1$. Thus $U_k\gtrsim a$. Theorem 1 at $d=0$ excludes this sequence. The same reasoning for $j=1$ gives an allowance proportional to height for $\sum_{i>k}(\lambda_i-1)_+$, under $\ell(\lambda)\le a$. Indeed if the height exceeds $k$, then $a-d_{1,k}=\ell(\lambda)-\sum_{i>k}(\lambda_i-1)_+$. Theorem 1 at $d=1$ applies since this identity and support bound the height by $O(U_k)$ when the extra area is $o(\ell(\lambda))$. For height at most $k$ use Theorem 1 directly.

### 5.2. A product test without optimization

**Corollary 4.** For each fixed $k\ge3$ there is $\eta_k>0$ such that for all sufficiently large $a$ and all $b\ge a$, we have $S\le T$ if some positive odd $j$ satisfies
$$
       \boxed{\quad R=a-d_{j,k}>0,\qquad
                  Bq\prod_{i=4}^k(\lambda_i+R/2)
                            \le (k!/k^k+\eta_k)R^k .\quad}                     \tag{15}
$$
For $k=3$ this gives $Bq\le (2/9+\eta_3)R^3$ at every odd $j$. It removes the restriction on $\min(j,d_{j,3})$ in [the three-row product test](../ternary-completion/Steps.md#1-results).

**Proof.** First we give a finite bound. By convexity, the summand at a lattice point in $\mathcal L$ is bounded by the integral over its centered unit cube. Integrating over the shifted orthant gives
$$
                \mathcal L(p)\le \frac{(1+\sum p_i/2)^k}{k!\prod p_i}
$$
in $k-1$ variables. Take $u_i=R/(k(\lambda_i+R/2))$, $v=1-\sum u_i/2\ge 1/k$ and $p_i=u_i/v$. Then
$$
 \mathcal C_k-R
     \le \frac1v\left(\sum_i u_i(\lambda_i+R/2)+\frac1{k!\prod u_i}-R\right)
     =\frac R{kv}\left(\frac{k^k\prod_{i=2}^k(\lambda_i+R/2)}{k!R^k}-1\right).
                                                                            \tag{16}
$$
Suppose there are failures satisfying (15) with $\eta_k\to0$. As in the proof of Theorem 2, $q\gtrsim a$ follows from $d_{j,k}<a$, the height bound and the two-box comparison. If $R=o(q)$, shifting $B,q$ too in (15) only changes its left side by a factor $1+o(1)$. Otherwise pass to a subsequence where $R\gtrsim q$. Then $R\asymp q\asymp a$ and the product with all shifts is $o(R^k)$ since $B=o(a^2)$ and every factor after the first is $O(a)$. In both cases (16) gives $\mathcal C_k\le(1+o(1))R$, contradicting Theorem 2. $\square$

## 6. Examples and scope

For any fixed $k\ge4$ and even $d\ge2$ take $b=a+\lfloor a^{3/4}\rfloor$, $B=\lfloor a^2/(\log a)^2\rfloor$, rows three through $k$ all of length $\lfloor a\log a\rfloor$, then $\lfloor(a-k)/2\rfloor$ copies of $r+d$ and the remaining rows through $a$ of length $r$. Take $r=0$ or $r=2\lfloor a^{1/3}\rfloor$ and adjust the first part. These are partitions eventually. The distance in (1) is zero. For $r=0$ rows four through $k$ already cost more than $a$ beyond any fixed width starting at zero. In both families, measuring distance from a fixed-width interval starting below row three instead of below row $k$ costs more than a constant times $a\log a$, since it must accommodate both the fourth and the last row. The ordinary tail area below $k$ grows like $da/2$ at $r=0$ and like $2a^{4/3}$ in the other family.

A bound on height alone leaves a difficulty. For instance in the first family one may replace $d$ by $2\lfloor\log a\rfloor$. The distance from every fixed-width interval below each fixed number of leading rows then grows at least as a constant times $a\log a$. Both the number of leading rows and the number of extracted columns were held fixed in the proof. The unrestricted ordinary conjecture remains open.

### 6.1. A family near the distinct-site bound

Take $k=4$, $j=1$ and integers $s\to\infty$, $H=s2^s$. Select all nonnegative integer triples $(v,i,l)$ satisfying
$$
                           v/H+(i+l)/s<1 .
$$
Let $n$ be their number and $B_0,q,q$ their three coordinate sums. At $i+l=u<s$ there are $u+1$ pairs and exactly $H(s-u)/s$ choices of $v$ for each pair. Summing gives
$$
        n\sim Hs^2/6,\qquad B_0\sim H^2s^2/24,\qquad q\sim Hs^3/24 .
$$
Put $a=4n$, $b=a+1$, $B=B_0+a$ and $\lambda_3=\lambda_4=q$. Take rows five through $3n$ of length one and add $2n$ boxes to them, filling the first such rows with $w=\lfloor\sqrt n\rfloor$ extra boxes each, then using one partial row if needed. Fill the first part to the prescribed total. These are partitions for large $s$, since $B=o(a^2)$, $q=o(B)$ and $w=o(q)$.

The $n$ zero rows and $2n$ extra boxes give $d_{1,4}=3n$. The selected sites and the prices $(1/H,1/s,1/s)$ give
$$
                       n=a-d_{1,4}\le \mathcal C_4\le n+a/H .
$$
Indeed the original budgets without the addition of $a$ have optimum $n$, as each selected site contributes exactly one to the sum of its price and its positive part. Theorem 2 applies eventually, since the relative excess is at most $4/H$.

For every fixed interval width $d$, a minimizing left endpoint for $D_{4,d}$ is at most five, by comparing the cost on the zero rows alone with the trial endpoint zero. The rows with extra boxes therefore cost at least $2n-O_d(\sqrt n)$. Their distance is a positive fraction of $a$ even though the relative excess in (13) tends to zero. The [finite check](capacity.py) constructs these budgets by exact integer sums.
