# Fixed intervals at odd upper powers

Research draft of 26 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification of this argument and the earlier project inputs are pending. Work in characteristic zero.

## 1. Result

For $\lambda\vdash ab$ use the ordinary multiplicities
$$
                     S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Pad by zeros through row $a$. Longer partitions have $S=0$ by Pieri.

**Theorem 1.** Fix nonnegative integers $r,L,K$. There are $\eta>0$ and $a_0$ depending only on $r,L,K$ such that
$$
       \boxed{\quad a_0\le a\le b,\quad b\text{ odd},\qquad
       \sum_{i\le a-r}\operatorname{dist}(\lambda_i,[b-L,b+K])
                           \le\eta a\qquad\Longrightarrow\qquad S\le T .\quad}
$$
Neither constant is effective here. This removes the short-row assumption at odd $b$ from the [consecutive result](../consecutive-window/Proof.md). The comparison remains open without restrictions on the shape.

In particular, suppose a sequence of failures with $b\ge a$ and $a\to\infty$ has cost $o(a)$ for some fixed $r,L,K$. Eventually $b=a+1$ is even, by the theorem and the [gap of at least two](../two-sided-window/Proof.md). The [consecutive result](../consecutive-window/Proof.md) then gives $\lambda_{a-3}/a\to1$. By the [upper offset two](../upper-two/Proof.md) the excess above $b+2$ on the counted rows must be at least a fixed positive multiple of $a$. The excess above $b+K$ is $o(a)$, so $K\ge3$ and a positive proportion of rows have length at least $b+3$.

The new step uses a single alternating $h$-form in the source. Its product with a binary quadratic has the correct moments, but the stabilizer includes opposite rotations of the core letters. A [count of incidence vectors](Geometry.md#4-opposite-rotations) handles these rotations. At four row positions the full moment argument can be singular. We [polarize the row representation](Four.md) so its binary degree after a determinant twist is at most two, irrespective of the size of that representation.

## 2. Reduction to one exterior power

Suppose there are failures with $a\to\infty$ and cost $o(a)$, as given by negating the theorem. Use $b=a+1$ by equality and the gap result. By [disjoint transfer](../disjoint-transfer/Surplus.md), $\delta=\lambda_a\le2$. Thus $r\ge1$. By the consecutive result $\lambda_{a-1}/a\to1$ (the upper bound follows by ordering and the cost). We may count all rows through $a-1$ at cost $o(a)$, since all newly counted lengths have limiting ratio one.

Raise the reference from $b-L$ through columns missing only $o(a)$ counted positions, passing to subsequences for the finitely many limits. Reaching $b$ gives the [interval starting at the rectangle](../adjacent-window/Proof.md). Otherwise use
$$
                   p=b-l=a-d,\qquad 1\le l\le L,\qquad h=l+1=d+2 .
$$
Let $\alpha,\beta$ be the counted excess and deficit partitions at $p$, and write $\alpha'=(\gamma,\sigma)$ with $\gamma/a\to\tau$ the block of $k$ strictly positive limits. They are all less than one by the stopping rule. Indeed only the first $l+K$ columns above $p$ can have positive limits. Fix the discrete choices on the subsequence. Then
$$
 H=|\sigma|=o(a),\qquad E=|\beta|=o(a),\qquad
 -la+|\gamma|+H-E+\delta=p,\qquad -db+|\gamma|+H-E+\delta=2p ,
 \qquad |\tau|=h .                                                        \tag{1}
$$
We have $h\ge2$ and $k\ge h+2$. Otherwise the excess above $b+2$ is $o(a)$ and the [upper offset two](../upper-two/Proof.md) applies.

Use the [signed site model](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities) with $U=\mathbb C^k$ for the initial positions, later alphabets $V,W$ of dimensions $\ell(\sigma),\ell(\beta)$ and core $G$. The generator spaces and parities are
$$
 \operatorname{Sym}^{i-u-s}G\otimes\bigwedge^i(U\oplus V)
                    \otimes\operatorname{Sym}^u W,\qquad p+i\bmod2 ,
 \qquad (G,s)=(\mathbb C,l),\ (F,d),\quad F=\mathbb C^2 .
$$
Omit negative symmetric degrees. Use $a,b$ sites with the corresponding core labels $p-\delta$ and $\mu=(p,p-\delta)$, together with the three labels $\gamma,\sigma,\beta$ on $U,V,W$. The length condition holds since $\delta<p$ eventually and the counted excess and deficit use at most $a-1$ rows together.

Call sites with no later letters pure. Pure exterior sites have bounded count, and all nonpure sites cost $o(a)$ in total sites and letters by $H+E=o(a)$. The pure commuting source sizes are $h,h+2,\ldots$ through $k$, since $b$ is odd. By (1) all but $o(a)$ sites have size $h$. Hence $S>0$ supplies a unit vector
$$
                        v\in\bigwedge^h U
$$
of row moment $\operatorname{diag}(\tau)$. Indeed by [containment and the moment correspondence](../sliding-window/Fixed.md#1-the-source-moment) the symmetric power on these sites alone must supply a row label differing by $o(a)$ boxes. Take a limit of the unit vectors for these labels. Every opposite-parity incidence vector has distance strictly greater than one from $\tau$ in the sum norm. In fact the distance to size $j$ is at least $|h-j|$, with strict inequality at $j=h-1$ because no position is full and at $j=h+1$ because no position is empty outside that set.

When $h=2$ or $k-h=2$, the skew form obtained directly or by volume duality has full rank. A kernel would give a moment eigenvalue zero or one respectively. Thus $k$ is even at these endpoints. In particular $k=5$ is impossible. For $k=4$ use the [separate comparison](Four.md), which also gives a quantitative estimate. We take $k\ge6$ for the next section.

## 3. At least six positions

Put $\mathcal I=\{h-2,h,h+2,\ldots\}\cap[0,k]$. Twist each target site by $(\det F)^{d+1}$ as in the [site-count construction](../two-sided-window/Proof.md#3-recording-the-site-count). The pure commuting generators become
$$
       \mathcal R=\bigoplus_{i\in\mathcal I}
        (\det F)^{d+1}\otimes\operatorname{Sym}^{i-d}F\otimes\bigwedge^i U .
$$
For $n$ sites, core and initial degrees $e,x$ satisfy $e-x=hn+H-E$. The desired pair of labels is
$$
                  \Lambda_a=(\mu+((d+1)b,(d+1)b),\,\gamma).
$$
Thus the two degrees force $n=b$. The finite kernel consists of scalar pairs $(z,w)$ with $(zw)^2=1$, $z^h(zw)^h=1$, using the symmetric and intermediate exterior powers at $h$ and the neighboring size. The required kernel character is equivalent to $|\gamma|-x\equiv h(b-n)\pmod2$.

Let $N$ be the maximum dimension of a free residual space on the nonpure sites at fixed site count and initial degree, with the given later highest types. All these sites together still use $o(a)$ letters. Write $R=\dim\mathcal R$ and $R_0=\sum_{i\in\mathcal I,\ i\ge h}\binom ki$. Counting source monomials in the pure commuting variables with bounded choices of pure exterior variables, and using the core label before dropping the equations, gives
$$
                               S\le C N a^{R_0}.
$$

Use the [construction from one exterior power](../two-sided-window/Lift.md) at size $h$, degree two, with the [consecutive copy budget](../consecutive-window/Lift.md#1-the-order-and-the-intermediate-sectors). To detail its applicability at $f=2$, two alternating forms suffice for the joint wedge and contraction ranks since $2\binom{k-1}h,2\binom{k-1}{h-1}>k-1$. With the two square monomials the four products by a core letter are distinct, giving the $2k$ final contraction pivots. The size-$(h+1)$ exterior list has at least $4k$ entries so can be shortened by one outside that minor to fit the kernel character. All size-$(h-1)$ entries are reserved. At target degrees one, two and three the dimensions left after accounting for the old copy are one, two and three per initial subset. For deficit replacement we therefore have $\binom kh\ge2$ positions, for the two systems needing $k$ positions we have at least $k$ subsets of each adjacent size, and for later core contraction we have at least two positions per subset. The one mixed pivot fits as well. These are exactly the ranks, orders and parity choices needed in that construction. We obtain $N$ independent elements over the pure commuting field in the projected module, in a homogeneous group span of degree $o(a)$ with the required character and equivariant lifts.

By [regularity and the finite-order estimates](Geometry.md), the limit of $\Lambda_a/a$ is a regular moment and there is finite-order avoidance for this representation. The norm identity for its moment is the trace difference divided by $h$. Apply [regular moment interpolation](../odd-support/Interpolation.md) with these inputs as in [the strict comparison](../two-sided-window/Proof.md#4-comparison-in-the-strict-case). Namely take products of degree $\lfloor\epsilon a\rfloor$ in each pure commuting sector for sufficiently small fixed $\epsilon>0$, retaining the field-independent inputs. This gives
$$
                      T\ge c N a^{R-|\mathcal I|-4-k^2},\qquad c>0.
$$
The interpolation loss uses only the two group dimensions, and the site equation and addition equations restore the count and full row type.

The exponent gain is strictly positive. We have
$$
        R-R_0\ \ge\ \binom k{h-2}+2\binom kh+4\binom k{h+2}.
$$
If $h\le k-3$ this is at least $1+k(k-1)+4k>4+k^2+k$. For $h=k-2$ it is $\binom k4+k(k-1)+4$ on the right, which exceeds $4+k^2+k$ since $\binom k4>2k$ at $k\ge6$. As $|\mathcal I|\le k$, this contradicts failure and proves Theorem 1 together with the four-position comparison. $\square$

## 4. A family of multiplicity four

For even $a$ and $5\le v<a/2$, let $b=a+1$ and take
$$
                        \lambda=((a+4)^v,(a+2)^{a-2v},a^{v-1},0).
$$
These $a$ rows have area $ab$. The cost is zero at $r=L=1,K=3$. For every fixed $0<\rho<1/2$, the bounds are
$$
                S=4,\qquad T\ge c_\rho a^6\quad\text{if }v\ge\rho a
$$
with $c_\rho>0$ for all sufficiently large $a$. The equality for $S$ holds for every indicated $a,v$.

Use $p=a$, $k=4$, $\gamma=(a-v,a-v,v,v)$ with no later letters. The pure source has commuting generators $B=\bigwedge^2 U$ and $C=\det U$, and exterior generators $Y=U$ and $Z=\bigwedge^3 U$. Their core degrees are respectively $1,3,0,2$. Only the four odd core contractions are required. Use the number of $Z$ factors as order. The order-lowering part of the contractions takes $Z$ to $B$ and is invertible as a matrix of exterior partial derivatives over the commuting field, since it is a generic skew matrix up to volume duality. Hence a simultaneous solution is determined by its order-zero component. Otherwise at its positive least order all exterior partial derivatives in $Z$ would vanish, impossible.

At order zero write $e$ for the number of $Y$ factors. The site count and core degree $a$ force $e=0,2,4$ and counts $e/2,a-3e/2$ for $C,B$ respectively. The multiplicity at $\gamma$ in
$$
       \bigwedge^e U\otimes(\det U)^{e/2}\otimes
                          \operatorname{Sym}^{a-3e/2} B
$$
is $1,2,1$ respectively. Indeed the symmetric powers of $B$ have [one copy of each paired label](../upper-two/Alternating.md#1-the-source) of the appropriate size. For $e=2$, remove one determinant from $\gamma$ and a vertical strip of two. Either whole pair can be reduced by one, giving the two possibilities, since $a-v>v$.

For the reverse bound insert the top product of the four $Z$ generators, still using $e$ copies of $Y$ and $e/2$ copies of $C$, and reduce the $B$ count by four. Apply the ordered product of the four contractions. The site count remains $a$, the core degree drops from $a+4$ to $a$, and the combined effect of the top product and contractions on row characters is $(\det U)^2$. Projection to order zero recovers the input times the determinant of the same invertible skew matrix. All four inputs exist by the preceding paired-label argument with two additional determinant powers removed from $\gamma$, since $v\ge5$. The images are independent, including across $e$, by their projected components. Anticommutation gives actual solutions. This proves $S=4$.

In the [four-position estimate](Four.md#4-interpolation) there is only one choice of nonpure degrees, and the number of contributing paired labels stays bounded by the above argument or by the bounded pure exterior degrees. We need only one nonzero residual multiplicity there. On any subsequence with $v/a$ converging in $[\rho,1/2]$, the estimate gives $T\ge c a^6$ directly. A subsequence with $T/a^6\to0$ would therefore be impossible. This proves the uniform assertion, including limits at $1/2$.

## 5. The endpoints of the family

The same family has the exact formula
$$
             S=\min(v,4)-{\bf1}_{\,2v=a,\ v\ge2}
                  \qquad (a\text{ even},\ 1\le v\le a/2).                   \tag{2}
$$
Thus the target estimate of Section 4 also applies at $v=a/2$. Here is a second calculation, independent of the projection of solutions.

Use the [mixed character identity](../mixed-center/Mixed.md) with one deficit of size $a$ and transpose the excess alphabet. The original length test is $a-v+1\le a$. In taking the transposition one can work in symmetric functions before evaluating in four letters, since only the coefficient of this one admissible Schur label is needed. The relation factor becomes $\sum_{r\ge0}(-1)^r\operatorname{Sym}^r U$ with core degree $r$. Indeed the relation factor before transposition on one core letter is the alternating sum of the exterior powers. The free sites are as in Section 4. Write $e,j,c$ for the counts of $Y,Z,C$. The number of $B$ sites is $a-e-j-c$, and the degree condition forces
$$
            r=e-j-2c\ge0,\qquad 0\le j\le e\le4.
$$
The exterior product on $j$ copies of $Z$ is $(\det U)^j\otimes\bigwedge^j U^*$. Thus for each triple do the following, starting at $\gamma$.

1. Subtract $j+c$ from each part and add one back at $j$ distinct positions, retaining partitions. This inverts the determinant and the dual exterior factor by Pieri.
2. Remove a vertical strip of size $e$, then a horizontal strip of size $r$, retaining partitions throughout.
3. Count one with sign $(-1)^r$ for each resulting paired partition. Its area is automatically $2(a-e-j-c)$, so impossible site counts give no contributions.

Here the first step is equivalently the dual exterior Pieri rule applied after the two determinant shifts. It allows temporarily negative parts after subtracting the shifts and checks nonnegativity after the additions. For the other steps, a vertical removal subtracts at most one per row and a horizontal removal takes $\nu$ to $\xi$ with $\nu_i\ge\xi_i\ge\nu_{i+1}$, using $\nu_5=0$.

Put $g=a-2v$. Every intermediate part after a step has decreased by between zero and $j+c+1+r=e+1-c\le5$ from its starting value. Therefore all comparisons, including the final equalities within pairs, are unchanged on replacing $v$ by $\min(v,5)$ and $g$ by $\min(g,6)$. In fact the two starting levels are $v+g,v$. At $v\ge5$ no part can become negative, and at $g\ge6$ comparisons between the levels are strict. The area identity in step 3 removes any separate site-count cutoff.

Here are the counts of positive and negative paths in the resulting calculation. The three columns for positive $g$ agree. The [strip enumeration](strips.py) uses the three steps literally.

| $v$ after truncation | $g=0$ | $g=2,4,6$ |
| --- | --- | --- |
| 1 | $2-1$ | $6-5$ |
| 2 | $5-4$ | $15-13$ |
| 3 | $9-7$ | $22-19$ |
| 4 | $11-8$ | $24-20$ |
| 5 | $11-8$ | $24-20$ |

This gives (2). At $v=a/2$ the positive value permits the same four-position argument with limiting proportions all $1/2$.
