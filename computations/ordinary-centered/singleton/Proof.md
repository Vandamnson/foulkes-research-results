# One below the rectangle with any fixed upper offset

Research draft of 26 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification of this argument and its project inputs are pending. Work in characteristic zero.

## 1. Result

For $1\le a\le b$ and $\lambda\vdash ab$ write
$$
          S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Pad with zeros through row $a$. More than $a$ positive parts gives $S=0$ by Pieri.

**Theorem 1.** Fix nonnegative integers $r,K$. There are $\eta>0$ and $a_0$ depending only on $r,K$ such that
$$
     \boxed{\quad a\ge a_0,\qquad
       \sum_{i\le a-r}\operatorname{dist}(\lambda_i,[b-1,b+K])
                           \le\eta a\quad\Longrightarrow\quad S\le T .\quad}
$$
There is no restriction on the parity, gap or lengths of the last $r$ rows. The constants are nonexplicit. This covers all fixed upper offsets at the lower endpoint $b-1$. The unrestricted comparison remains open here.

The [four-position argument](../four-pairing/Proof.md) gives this through $K=3$. At every higher dimension, isolating the line of a single vector in exterior degree one gives a [strict root count](Roots.md). The argument applies to one short row at even consecutive powers, the case left by the [two-short-row theorem](../two-short/Proof.md).

## 2. The reduction

If Theorem 1 fails, take failures with $a\to\infty$ and cost $o(a)$. The [two-short-row reduction](../two-short/Proof.md#1-result) allows us to take $b=a+1$ even, $\delta=\lambda_a\le2$, with the cost still $o(a)$ through row $a-1$.

Take $p=b-1=a$, and let $\alpha,\beta$ be the sorted excess and deficit of the first $a-1$ rows from $p$. Pass to a subsequence on which the first $K+1$ columns of $\alpha$ have limiting proportions. Split $\alpha'=(\gamma,\sigma)$ at the last column of positive limiting proportion. Then
$$
        \ell(\gamma)=k,\qquad \gamma/a\to\tau,\qquad
        H=|\sigma|=o(a),\quad E=|\beta|=o(a),\qquad
                    |\gamma|+H-E=2a-\delta .                            \tag{1}
$$
If $\tau_1=1$, the deficit through row $a-1$ from $b$ is sublinear, so use the [interval starting at the rectangle](../adjacent-window/Proof.md). If $k\le4$, the cost for the interval through $b+3$ is sublinear, already settled by the four-position argument. Thus
$$
                   5\le k\le K+1,\qquad 1>\tau_1\ge\tau_k>0,\qquad
                                   \sum_j\tau_j=2 .
$$

Use the [signed model](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities) with $U=\mathbb C^k$, later alphabets $V,W$ of dimensions $\ell(\sigma),\ell(\beta)$ and $F=\mathbb C^2$. The sites are
$$
          \operatorname{Sym}^{i-u-d}G\otimes
             \bigwedge^i(U\oplus V)\otimes\operatorname{Sym}^u W ,
          \qquad (G,d)=(\mathbb C,1),\ (F,0),\qquad
                         \text{parity }1+i\bmod 2
$$
on $a,b$ sites respectively. Omit negative symmetric degrees. The core labels are $a-\delta$ and $\mu=(a,a-\delta)$, with row and later labels $\gamma,\sigma,\beta$. The length test follows from $\delta<p$ eventually and $\ell(\alpha)+\ell(\beta)\le a-1$.

Pure sites have no later letters. The pure commuting sizes are $\mathcal I=\{1,3,5,\ldots\}\cap[1,k]$ on both sides. Pure exterior sites have bounded count. The nonpure sites have total cost $o(a)$ in both sites and letters. Twist every target site by $\det F$. At site count $n$ and initial row degree $x$, the twisted core degree is
$$
                         e=x+2n+H-E .                                    \tag{2}
$$
Thus the labels $(\mu+(b,b),\gamma)$ force $n=b$ by (1). The pure commuting representation is
$$
                \mathcal R=\bigoplus_{i\in\mathcal I}
                \det F\otimes\operatorname{Sym}^i F\otimes\bigwedge^i U .
$$

## 3. Regularity with a binary core

Positive source and the [containment and moment argument](../sliding-window/Fixed.md#1-the-source-moment) give a unit vector $v=\bigoplus v_i$ on $\bigoplus_{i\in\mathcal I}\bigwedge^i U$ with row moment $\operatorname{diag}(\tau)$. Indeed each source core power is one-dimensional. Since the mean size is two, $v_1\ne0$ and some higher term is nonzero.

Choose orthonormal core letters $X,Y$. Place $v_1$ on $Y$. For $i\ge3$ place $v_i$ on the unit vector
$$
                    \sqrt{(i-1)/i}\,X^i+\sqrt{1/i}\,Y^i
$$
in unit monomials. These give diagonal core contributions $(i-1,1)$ per unit squared norm, also true at one. Cross terms of the two pure powers do not contribute to a one-letter replacement. Before twisting the total is $(1,1)$, after twisting $(2,2)$, as required by the limiting labels. The row moment has stayed fixed.

Any unitary infinitesimal stabilizer has scalar core. In an occupied higher size the core line must be preserved, the two distinct mixed monomials force zero off-diagonal entries, and the two pure coefficients force equal diagonal entries. A core scalar alone cannot kill the point, so the Lie algebra projects injectively onto its image in the row algebra.

For a nonzero Hermitian stabilizing direction with core scalar value $z$, diagonalize the row part as in [the singleton lemma](Roots.md#1-the-line-and-its-complement). With eigenvalues $y_j$ the values on odd subsets are
$$
                    w(A)=2z+\sum_{j\in A}x_j,\qquad x_j=y_j+z .
$$
Some odd subset has negative value. To see this, suppose every supported subset minimizes over the odd subsets. In this basis every membership varies by the strict matrix inequalities for the row moment. If some $x_j=0$, all nonzero coefficients would have forced optimizing memberships since a zero can adjust parity. Hence all $x_j$ vanish, then $z=0$ by the supported values, a contradiction. Otherwise the unrestricted minimizer is unique. If it is odd, variation fails. If it is even, all supported subsets differ from it in just one position, since the cost to flip any position is strictly positive. The supported singleton forces this even set to be empty or a pair. The empty case precludes the mean two. For a pair, all triples use the pair and only singletons and triples are possible. The three-vector is decomposable and the row moment has rank at most four, impossible.

Apply [the singleton lemma](Roots.md). The transverse negative dimension is at least
$$
                 \sum_{\substack{A\text{ odd}\\w(A)<0}} |A|
                           \ \ge\ D_1+3D_+>n ,
$$
where $n$ counts negative stabilizer roots. Indeed the orthogonal complement of the chosen core line in each size supplies $i$ copies. Row derivatives use only that line. Core derivatives have stabilizer weight zero because the core action of the stabilizer is scalar. The [transverse criterion](../moment-padding/Padding.md#2-a-criterion-at-a-vector-with-symmetries) gives a regular preimage of the required pair.

## 4. The ordinary multiplicities

For a nonscalar finite-order core element a prescribed eigenspace misses at least one linear and two cubic monomials, by disjoint consecutive pairs in the two eigenletters. Thus the total loss is at least
$$
                      k+2\binom k3>k(k-1)+2\qquad(k\ge5),
$$
exceeding the sum of class dimensions. For scalar core and nonscalar row part let $J$ count unequal unordered pairs of row eigenletters. The [exchange graph](../two-sided-window/Moments.md#3-avoiding-finite-symmetries) loses at least $J\binom k3/(k(k-1))\ge J/2$ exterior entries in size three per core copy. The four copies and a positive loss in size one give more than $2J$. Require all projections nonzero for scalar pairs. The scalar kernel consists of $(z,w)$ with $(zw)^2=1$ and $z^2(zw)=1$, by sizes one and three. These checks give finite-order avoidance for the [evaluation argument](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials).

Let $N_*$ be the maximum free source dimension on nonpure sites at fixed site count and initial degree and prescribed later highest types. As in the [twisted comparison](../two-sided-window/Proof.md#4-comparison-in-the-strict-case), put
$$
             R_0=\sum_{i\in\mathcal I}\binom ki=2^{k-1},\qquad
             R=\dim\mathcal R=R_0+k2^{k-2}.
$$
We obtain
$$
             S\le c_1 N_* a^{R_0},\qquad
             T\ge c_2 N_* a^{R-|\mathcal I|-4-k^2}                         \tag{3}
$$
with positive constants along the subsequence. Here are details of the inputs in this dimension.

* For the first bound count the pure commuting monomials and bounded exterior choices. They determine the two residual degrees after imposing the source count and core degree.
* Use the [intermediate equation construction](../consecutive-window/Lift.md#1-the-order-and-the-intermediate-sectors) at $h=3\le k-2$, core degree three, $f=2$. The two alternating forms give injective joint contraction and wedge by the [incidence count](../two-sided-window/Lift.md#2-a-common-choice-of-coordinates). The preliminary systems have ranks $k,2,2,k,1$ per later choice in degrees $3,4,2,3,3$. The increase over the one-dimensional source in degree $q$ is $q$ per subset. In the two systems of rank $k$ there are $\binom k2,\binom k4\ge k$ subsets respectively. The final $2k$ contractions permit the indicated optional omission since $5\binom k4>2k$.
* This gives $N_*$ independent vectors over the pure commuting field in the torsion-free projected module with equivariant lifts, in combined degree $o(a)$. At count $n$ and degree $x$ the kernel character agrees with the target precisely for $|\gamma|-x\equiv b-n\bmod 2$ by (2). The optional list entry achieves this parity. Restoring the determinant twist preserves the equations.
* Take products by all polynomials of small fixed positive linear degrees in each sector. The dimension is at least a constant times $N_*a^{R-|\mathcal I|}$ by field independence. The [regular moment interpolation proof](../odd-support/Interpolation.md) applies with the regularity and avoidance just verified. The norm squared is the trace difference divided by two on $\mathcal R$. The two matrix degrees cost the exponent $4+k^2$. Lifting the projection and combining the initial and later row labels by the addition equations gives the second bound.

Finally,
$$
             A_k=k2^{k-2}-\lceil k/2\rceil-4-k^2>0
$$
starts at $A_5=8$ and increases, since the forward difference is at least $(k+2)2^{k-2}-2k-2$. Thus (3) excludes failures and proves Theorem 1. $\square$

## 5. Positive sources at every new upper endpoint

Fix $k=K+1\ge5$. The following families have zero cost at $r=1$, with a positive limiting fraction at each endpoint, and satisfy $T/S\ge c_*a^{A_k}$ for all sufficiently large members. Let $v$ be a positive integer, and put
$$
         c=2^{k-1}-1,\qquad d=2^{k-2}-1,\qquad \delta=k\bmod 2 .
$$
Use these parameters.

| $k$ | $L$ | $M$ | $N$ |
| --- | --- | --- | --- |
| even | $k$ | $0$ | $(k-4)v+kd-2c$ |
| odd | $4$ | $v$ | $(k-2)v+kd-2c+1$ |

Take
$$
             a=c+N+2v+M,\quad b=a+1,\qquad
             \gamma_j=d+M+v\,{\bf1}_{j\le L}+N\,{\bf1}_{j=1}
                              \quad(1\le j\le k).
$$
Let $\lambda$ consist of $a-1$ rows of length $a$ with the conjugate partition $\gamma'$ added, followed by $\delta$. In fact $a$ is odd and $|\gamma|=2a-\delta$. The upper endpoint $a+k=b+K$ occurs $\gamma_k=d+v$ times, the lower endpoint $a=b-1$ occurs $a-1-\gamma_1=c-1-d+v$ times. Both have positive limiting proportion. All $k$ proportions thus lie strictly between zero and one in the limit.

To see $S>0$, use the source of Section 2 with no later letters. Take the product of all $c$ pure exterior generators, indexed by nonempty even subsets. This gives the row determinant to power $d+1$, since each index occurs $2^{k-2}$ times. Multiply by a highest polynomial on the commuting generators using the following factors.

* Take $N$ copies of a highest singleton.
* Take $v$ copies of a highest vector of $\bigwedge^L U$ embedded by the alternating sum in $U\otimes\bigwedge^{L-1}U$. Both sizes are odd and distinct.
* For odd $k$ take $M$ copies of the top commuting generator.

The commuting product is nonzero in a polynomial algebra. Apply the product of the $k$ odd contractions of the core letter against $U$. As in the [four-position construction](../four-pairing/Proof.md#6-a-family-using-both-endpoints), this gives a solution and subtracts one row determinant. Indeed the contractions anticommute, and no other equations remain. The component of exterior order $c-k$ is nonzero. There all contractions must remove exterior factors. Their matrix has rank $k$ over the commuting field, since the two components on exterior sizes two and four already give the dual map
$$
                    u\longmapsto(u\wedge A,\ u\wedge B)
$$
up to nonzero factors, with independent generic forms $A\in U^*$ and $B\in\bigwedge^3 U^*$. The first kernel is the line of $A$ and $A\wedge B\ne0$ generically. Any nonzero minor gives a nonzero coefficient on the complementary exterior product.

The output therefore has highest weight $\gamma$, site count $a$, and core degree $|\gamma|-a=a-\delta$. This proves positivity. Formula (3) applies directly along this family, with $N_*=1$, giving the claimed ratio. For example $k=5$ gives $a=6v+21$, $\gamma=(5v+13,2v+7,2v+7,2v+7,v+7)$ and $\delta=1$.
