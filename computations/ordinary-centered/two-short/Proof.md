# Fixed intervals with two short rows at even upper powers

Research draft of 26 December 2026, developed with OpenAI Codex. This proof and earlier project inputs await independent mathematical review and formal verification. Work in characteristic zero.

## 1. Result

Let $\lambda\vdash ab$ with $a\le b$. Pad with zeros through row $a$. Longer partitions have zero source by Pieri. Use
$$
       S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
       C_{r,L,K}=\sum_{i\le a-r}\operatorname{dist}(\lambda_i,[b-L,b+K]).
$$

**Theorem 1.** Fix nonnegative integers $r,L,K$ and a real number $0<\rho<1$. There are $\eta>0$ and $a_0$ depending only on these parameters such that, for $a\ge a_0$ and $C_{r,L,K}\le\eta a$, we have $S\le T$ whenever
$$
            \boxed{\quad b\ne a+1\quad\text{or}\quad b\text{ odd}
                        \quad\text{or}\quad\lambda_{a-1}\le(1-\rho)a .\quad}
$$

The constants are nonexplicit. The new case is $b=a+1$ even with two or three short rows. The [earlier proof](../consecutive-window/Proof.md) needed at least four there. The full conjecture remains open.

**Consequence.** If there is a sequence of failures with $a\to\infty$ and $C_{r,L,K}=o(a)$ at any fixed $r,L,K$, then eventually $b=a+1$ is even, $\lambda_a\le2$ and $\lambda_{a-1}/a\to1$. Thus for this fixed-interval problem **it suffices to settle $r=1$ at even consecutive powers**. Indeed by ordering and the cost, the rows through $a-1$ newly included in the sum have limiting ratio one. Also a positive fraction must have length at least $b+3$ by the [upper offset two](../upper-two/Proof.md), since the excess beyond $b+K$ is sublinear.

## 2. One low size and several higher sizes

Take a failure sequence with $a\to\infty$ and cost $o(a)$ as obtained by negating the theorem. Use equality at $a=b$, the [gap result](../two-sided-window/Proof.md) and the [odd case](../odd-shift/Proof.md) to reduce to $b=a+1$ even. By [disjoint transfer](../disjoint-transfer/Surplus.md) we have $\lambda_a\le2$. Pass to limits and move any bottom rows of limiting ratio one into the counted part as in [the earlier reduction](../consecutive-window/Proof.md#2-the-reduction). There are $t\ge2$ remaining lengths $\delta$ with $\delta/a\to\bar\delta$, $\bar\delta_1<1$ and $\bar\delta_t=0$. If $t\ge4$, the earlier theorem applies by taking a sufficiently small positive short-row margin. Thus $t=2,3$.

Raise the reference through the columns missing $o(a)$ counted positions, stopping before $b$ by the [interval starting at the rectangle](../adjacent-window/Proof.md). We use
$$
            p=b-l=a-d,\quad 1\le l\le L,\quad d=l-1,\quad
            m=l,\quad h=m+2,\quad f=t+1\in\{3,4\}.
$$
For counted excess $\alpha$ and deficit $\beta$ from $p$ put $\alpha'=(\gamma,\sigma)$ where $\gamma/a\to\tau$ has $k$ positive entries all less than one. The later sizes are $H=|\sigma|=o(a), E=|\beta|=o(a)$. With $J=|\alpha|$ and $\Delta=|\delta|$ we have
$$
       -la+J-E+\Delta=tp,\qquad -db+J-E+\Delta=fp,\qquad
                         |\tau|=m+t-|\bar\delta|>m+1 .                       \tag{1}
$$
We have **$k\ge h+1$**. Otherwise the excess above $b+2$ is $o(a)$, already covered by the upper offset two. In particular the [obstruction at the full exterior power](../consecutive-window/Barrier.md) is outside the present argument.

Use the [signed model](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities) with row alphabet $U=\mathbb C^k$, later alphabets $V,W$ of lengths $\ell(\sigma),\ell(\beta)$, and core label $\mu_v$ equal to the reverse complement of the zero-padded $\delta$ in $p^v$. On $a$ or $b$ sites respectively the generators are
$$
       \operatorname{Sym}^{i-u-s}\mathbb C^v\otimes
             \bigwedge^i(U\oplus V)\otimes\operatorname{Sym}^u W,\qquad
        (v,s)=(t,l),\ (f,d),\qquad \text{parity }p+i\bmod2 .
$$
The remaining labels are $\gamma,\sigma,\beta$. Pure sites have no later letters. The pure commuting sizes are $\mathcal I=\{m,h,h+2,\ldots\}\cap[0,k]$ on both sides. The pure exterior sites have bounded count. Sites using later letters cost $o(a)$ in total sites and letters.

The opposite-parity distance inequalities therefore hold. Equality is treated by the [shifted two-matrix argument](../consecutive-window/Tight.md). Its smaller target degree $q=j-l$ for a tight initial segment of size $j$ is now odd, since $j$ has parity opposite $l$. Hence $q\ge3$. At $f=3$ even $q=3$ is impossible since $j=l+3\ge4$ but $j\le\dim\operatorname{Sym}^2\mathbb C^2=3$. Thus at $f=3$ we have $q\ge5$ and the degree-four estimate and final dimension inequality there apply. At $f=4$ the argument applies as written. We may assume all distances strict.

## 3. Regularity and a second realization

Twist every target site by $(\det F)^{d+1}$, $F=\mathbb C^f$. Use the [moment construction at consecutive powers](../consecutive-window/Geometry.md#1-a-regular-preimage). We recall its inputs to make explicit the dimension range. By containment and the [moment correspondence](../sliding-window/Fixed.md#1-the-source-moment), the old pure commuting sites supply a unit vector on the sum of the spaces
$$
            \operatorname{Sym}^{i-l}\mathbb C^t\otimes\bigwedge^i U
                      \qquad (i\in\mathcal I)
$$
with limiting core and row moments $\lim\mu_t/a,\operatorname{diag}(\tau)$. In the low size $m$ this is a single row vector with constant core. The high sizes $i\ge h$ have positive total mass by (1) and carry the positive definite core moment in old degrees at least two.

Use [padding from quadrics](../fixed-window/Quadratic.md#1-the-padding-lemma-for-old-degree-two) on the high sizes and keep their separate row support densities. In the low size put the old vector on the added core letter. This gives target core degrees $i-d$ before twisting and adds a unit entry to the moment. Tensoring by the determinant factor adds $(d+1)I_f$, giving precisely the desired limiting pair. The connected compact stabilizer acts by core scalars and its Lie algebra embeds in the row algebra as in the cited moment construction. All supported memberships vary. The low row coefficient space used is at most one-dimensional, and the rank of the row support in each high size is preserved.

For any nonzero Hermitian stabilizing direction, the weights have form $w(A)=c z+\sum_{i\in A}(y_i+z)$ with $z,y_i$ the core scalar and row eigenvalues, and $c=f(d+1)-d>0$. At least one allowed subset is negative by the [pair-flip argument](../consecutive-window/Geometry.md#1-a-regular-preimage), since a supported high set permits all two-position flips and the opposite-parity distances are strict. The [root lemma](Roots.md) therefore applies. With $D_0,D_+$ as there the transverse negative dimension is at least
$$
                       (f-1)D_0+\frac{f(f^2+5)}6 D_+ .
$$
Indeed only one core direction is occupied at the low size. In higher sizes use the complement to the actual core support, of dimension at least the difference of the new and old core dimensions. This difference is $f(f^2+5)/6$ at degree three and increases thereafter. Row derivatives stay in the occupied core support, and core derivatives have stabilizer weight zero since the stabilizer has scalar core. Thus the negative directions counted are orthogonal to the complex infinitesimal orbit.

The bound strictly exceeds the root count unless $f=3$, $D_+=0$ and $n=2D_0$. By the lemma this requires $k=4,m=1,h=3$, a single supported triple, and its complementary singleton. We now replace that particular moment realization.

Let $s$ be the mass on the triple and $r_0=1-s$ the mass on the singleton. Then $1/2<s<1$ by (1) and variation. The desired *old* row and core eigenvalues are
$$
                     (s,s,s,r_0),\qquad (1,2s-1)
$$
by (1) and $\bar\delta_2=0$. On the old row basis $1,2,3,4$ use the following unit monomials with the given squared coefficients. Use $X,Y$ as the two old core letters.

| Row subset | Core | Squared coefficient |
| --- | --- | --- |
| $\{1\}$ | $1$ | $r_0$ |
| $\{2,3,4\}$ | $X^2$ | $r_0$ |
| $\{1,2,3\}$ | $XY$ | $2s-1$ |

The row moment is diagonal since the two triples have orthogonal core monomials. The core moment is diagonal by the distinct row subsets. Directly they are the prescribed moments. The high row support now has rank two, still two after padding. No change of basis can make it a single supported triple.

There is also an explicit target point. Use $Z$ for the new letter and replace the three core monomials in order by
$$
                       Z,\qquad X^2Z,\qquad (X^3+Y^3+Z^3)/\sqrt3 ,
$$
again using unit monomials and the same masses. The row moment stays fixed. The new core moment before twisting is $\operatorname{diag}(1,2s-1,1)$ in the order $X,Y,Z$. A unitary infinitesimal stabilizer must preserve the line of $Z$ by the low term and the span of the two cubics by the high terms. Acting on the sum of pure cubes, any off-diagonal mixing of $X,Y$ gives forbidden mixed terms. Preservation of the span then forces all three diagonal values equal by comparing the pure cubes. This gives the scalar core condition directly. In either construction equality is excluded for all directions at the new point. This proves regularity by the [transverse criterion](../moment-padding/Padding.md#2-a-criterion-at-a-vector-with-symmetries).

## 4. Finite-order elements and equations

For $h\le k-2$ use the [finite-order estimates](../two-sided-window/Moments.md#3-avoiding-finite-symmetries) on sizes $h,h+2$ with $f\ge3$ and core degree three in size $h$. Use the [intermediate equation construction](../consecutive-window/Lift.md#1-the-order-and-the-intermediate-sectors) at this same degree. We check $h=k-1$ separately.

**Finite order.** Let $J_0$ count unequal unordered pairs of row eigenletters, so the row conjugacy class dimension is $2J_0$. The low size $m=k-3$ is dual up to a scalar to exterior degree three. For each core letter it loses at least $J_0(k-2)/6$ from any specified eigenspace by the same exchange graph count. For a nonscalar core the size-$(k-1)$ sector loses at least $k B_f$, where
$$
                      B_f=\binom{f-1}2+f=4,7\qquad(f=3,4)
$$
by the [two-letter cubic estimate](../fixed-window/Quadratic.md#4-finite-symmetries). Thus total loss is at least $fJ_0(k-2)/6+kB_f$, strictly greater than $2J_0+f^2-f$. For $k\ge6$ this follows from $f(k-2)\ge12$. For $k=4,5$ substitute $J_0\le\binom k2$.

With scalar core and nonscalar row, for $k\ge6$ the low sector already gives $2J_0$ or more, and the higher sector loses a positive amount. For $k=4,5$ let $e$ be the codimension of a largest row eigenspace. Since $J_0\le e(k-1)$ the higher sector alone loses at least $\binom{f+2}3 e>2J_0$. This proves finite-order avoidance by varying each conjugacy class and requiring nonzero projections for scalar pairs.

**Equations.** At $h=k-1$ use the [joint linear and cubic construction](../consecutive-window/Lift.md#2-the-two-upper-endpoints). Although that draft works at $f\ge5$ for this endpoint, the rank and copy tests use the following weaker conditions. For $k\ge5$ each linear coefficient can be chosen so wedging a covector into it is injective, using the rank-four form in dimension five or the incidence count for $k\ge6$. The square terms then suffice in the last product. At $k=4$ two independent linear coefficients suffice for the constant wedge map. The linear sector leaves only one common scalar in the kernel on covectors with linear coefficients, removed by a cubic whose wedge with the linear form is nonzero. The cubic coefficients can also give injective joint contraction on $U$ by two independent $(k-1)$-forms, and injective directional differentiation on $F$ by a sum of pure cubes. All are nonempty open conditions. The reserved exterior list can omit one entry at size $m-1$ for parity since the last minor needs only sizes $m+1,h+1$.

The preliminary ranks per later choice in that construction are $k,f,f,k,1$ at core degrees $3,4,2,1,3$. At one the gain is $f-1$ per subset, and at all the other degrees it is at least $f$ since already $(f^2-f+2)/2\ge f$ at two. The first and fourth systems have $\binom{k}{h-1}\ge k$ initial subsets. These bounds suffice for the [ordered normalization, clearing and coefficient test](../consecutive-window/Lift.md#3-solving-and-restoring-the-equations).

## 5. Comparison

Write $N$ for the maximum free residual dimension on nonpure sites at fixed site count and initial degree and with the prescribed later types. Put
$$
       R=\sum_{i\in\mathcal I}\binom ki\dim\operatorname{Sym}^{i-d}F,\qquad
       R_0=\sum_{i\in\mathcal I}\binom ki\dim\operatorname{Sym}^{i-l}\mathbb C^t.
$$
The [twisted comparison](../two-sided-window/Proof.md#4-comparison-in-the-strict-case) now gives
$$
                S\le c_1 N a^{R_0},\qquad
                T\ge c_2 N a^{R-|\mathcal I|-f^2-k^2},\qquad c_1,c_2>0.
$$
For clarity, counting old commuting monomials with bounded exterior choices gives the first bound. The equations give $N$ vectors independent over the pure commuting field with combined degree $o(a)$ in a torsion-free projected module with equivariant lifts. The scalar kernel consists of $(z,w)$ with $(zw)^2=1$, $z^c(zw)^h=1$, since the size $h$ representation forces both matrices scalar. At $n$ sites with initial degree $x$ the twisted core degree is $x+cn+H-E$, so the desired degrees force $n=b$ and the kernel character is prescribed by $|\gamma|-x\equiv h(b-n)\pmod2$. The optional list entry achieves this parity. Take products of small positive linear degrees in each commuting sector and apply [regular moment interpolation](../odd-support/Interpolation.md) using Sections 3 and 4. The norm at the limiting moment uses the trace difference divided by $c$. The projection lifts and the additions give the combined row type.

For $h\le k-2$ the gain from size $h$ alone is at least
$$
                  \binom k2 f(f^2+5)/6>f^2+k^2+k\qquad(k\ge5,\ f=3,4).
$$
For $h=k-1$ the gain is
$$
       (f-1)\binom k3+k f(f^2+5)/6>2+f^2+k^2\qquad(k\ge4,\ f=3,4).
$$
Both inequalities follow at the starting values and by positive forward differences in $k$. This excludes failure and proves Theorem 1. $\square$

## 6. A family with positive source

Take $b=8v$, $a=b-1$, $v\ge2$ and
$$
              \lambda=((b+4)^{2v-1},(b+2)^{4v},(b-2)^{2v-2},4v,0).
$$
There are $a$ rows including the zero and the area is $ab$. All lengths and $b$ are even, so $S\ge1$ by the [squared flag minor construction](../sliding-window/Proof.md#5-positive-source-at-the-lower-endpoint). At $r=L=2,K=4$ the cost vanishes. The total excess above $b+2$ is $4v-2$, and the total deficit from $b$ through the counted rows is $4v-4$.

Take $p=b-2$, so $k=6$, $t=2$, $f=3$, $m=2$ and $h=4$. The limiting proportions are $(3/4,3/4,3/4,3/4,1/4,1/4)$. The least opposite-parity distance is two. The strict comparison applies directly since the source is positive. Here
$$
                 R=45+150+21=216,\qquad R_0=15+45+5=65 .
$$
Consequently $T/S\ge c_* a^{103}$ eventually with $c_*>0$, subtracting $3+9+36$ from the difference of dimensions. This is an asymptotic lower bound with no effective onset.
