# Two below the rectangle and a five-column boundary

Research draft of 26 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification of this argument and its project inputs are pending. Work in characteristic zero.

## 1. The reduction

For $\lambda\vdash ab$, $1\le a\le b$, put
$$
           S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Pad with zeros through row $a$. More than $a$ positive parts gives $S=0$ by Pieri. For a fixed nonnegative integer $r$ write
$$
   C_{r,K}=\sum_{i\le a-r}\operatorname{dist}(\lambda_i,[b-2,b+K]),
   \qquad
   g_j=\#\{i\le a-1:\lambda_i\ge b-2+j\}\quad(j\ge1).
$$

**Theorem 1.** Fix nonnegative integers $r,K$. In any sequence with $a\to\infty$, $C_{r,K}=o(a)$ and $S>T$, eventually $b=a+1$ is even, $\lambda_a\le2$ and the cost through $a-1$ is sublinear. We must have $K\ge3$. Every subsequential limit $\tau_j=\lim g_j/a$ satisfies
$$
 \boxed{\quad 1>\tau_1\ge\cdots\ge\tau_5>0=\tau_6,\qquad
       \sum_{j=1}^5\tau_j=3,\qquad
       \tau_1+\tau_3=3/2,\qquad
       (\tau_1-\tau_2)(\tau_3-\tau_4)=0 .\quad}                   \tag{1}
$$

In particular **the interval problem with lower edge $b-2$ reduces to upper edge $b+3$**, with the extra spectral restrictions in (1). Indeed the cost above $b+3$ through row $a-1$ is then $o(a)$ by $\tau_6=0$ and fixed $K$. For any fixed $\rho>0$, there are $\eta>0$ and $a_0$ depending only on $r,K,\rho$ such that $C_{r,K}\le\eta a$ and $a\ge a_0$ give $S\le T$ if, for example, $g_6\ge\rho a$ or both $g_1-g_2$ and $g_3-g_4$ are at least $\rho a$. This follows by negating the claim and taking a subsequence.

The five-column boundary remains unresolved here, as does the unrestricted conjecture. Section 6 gives a positive source both in the comparison range and on the remaining boundary.

## 2. The sites

The [two-short-row comparison](../two-short/Proof.md#1-result) reduces failures to the first assertions, including the cost through row $a-1$. Work along a convergent subsequence, with $p=b-2=a-1$ and $\delta=\lambda_a$. If $\tau_1=1$, the first $a-1$ rows have sublinear cost at lower edge $b-1$, so use the [singleton argument](../singleton/Proof.md). If $\tau_5=0$ use the [upper edge two](../upper-two/Proof.md) since the excess above $b+2$ is sublinear. Thus the number $k$ of positive proportions satisfies $5\le k\le K+2$.

Let $\alpha,\beta$ be the counted excess and deficit partitions from $p$ and write $\alpha'=(\gamma,\sigma)$ with $\gamma=(g_1,\ldots,g_k)$. Then
$$
             H=|\sigma|=o(a),\qquad E=|\beta|=o(a),\qquad
                        |\gamma|+H-E=3a-1-\delta .                        \tag{2}
$$
Use the [signed model](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities) on $a,b$ sites. Put $U=\mathbb C^k$, $F=\mathbb C^2$ and take later alphabets $V,W$ of lengths $\ell(\sigma),\ell(\beta)$. Generators on one site have the form
$$
         \operatorname{Sym}^{i-u-d}G\otimes\bigwedge^i(U\oplus V)
                     \otimes\operatorname{Sym}^u W,\qquad
              (G,d)=(\mathbb C,2),\ (F,1),\qquad\text{parity }i\bmod 2 .
$$
Omit negative symmetric degrees. The core labels are $p-\delta$, $\mu=(p,p-\delta)$ with row and later labels $\gamma,\sigma,\beta$. The length test follows from $\delta<p$ eventually and $\ell(\alpha)+\ell(\beta)\le a-1$. The pure commuting sizes, using no later letters, are $\mathcal I=\{2,4,6,\ldots\}\cap[2,k]$ in both representations. Pure exterior factors have bounded count. All nonpure sites together use $o(a)$ sites and letters.

Twist each target site by $(\det F)^2$. The pure commuting space is
$$
                    \mathcal R=\bigoplus_{i\in\mathcal I}(\det F)^2\otimes
                                \operatorname{Sym}^{i-1}F\otimes\bigwedge^i U .
$$
At site count $n$ with initial degree $x$ the twisted core degree is $e=x+3n+H-E$. By (2) the labels $(\mu+(2b,2b),\gamma)$ force $n=b$.

## 3. The limiting moment

By positivity of the source and the [moment argument](../sliding-window/Fixed.md#1-the-source-moment) obtain a unit vector $v=\bigoplus_{i\in\mathcal I}v_i$ on the direct sum of the exterior powers of $U$ with row moment $\operatorname{diag}(\tau)$. Its mean size is three, so $v_2\ne0$ and higher terms occur. At $k=5$ the masses are both $1/2$ and
$$
                   2\operatorname{diag}(\tau)-I=S_2-qq^*
$$
where $q$ is a unit normal to the four-plane and $S_2$ is the normalized two-vector moment. The latter has eigenvalues $u,u,v',v',0$ with $u\ge v'>0$ and $u+v'=1$, by skew blocks. Rank two would force a common line with the four-plane and a unit row eigenvalue. Rank-one interlacing therefore gives $2\tau_1-1=u$, $2\tau_3-1=v'$, proving the sum in (1).

In the target put $v_2$ on $Y$ and the higher $v_i$ on the binary core line generated in unit monomials by
$$
                   \sqrt{(i-2)/(i-1)}\,X^{i-1}+\sqrt{1/(i-1)}\,Y^{i-1}.
$$
This leaves the row moment fixed. Core contributions before twisting are $(i-2,1)$ per unit squared norm, giving $(1,1)$ in total. Twisting gives the desired $(3,3)$. In a nonzero high term the two distinct mixed derivatives and comparison of pure coefficients force an infinitesimal unitary stabilizer to have scalar core. Its Lie algebra projects injectively into the row algebra.

In a nonzero Hermitian stabilizing direction the subset values are
$$
                         3z+\sum_{j\in A}(y_j+z)
$$
for scalar core value $z$ and row values $y_j$. There is a negative allowed subset. Otherwise any supported high set minimizes over the entire even parity class by decomposing any even number of flips in pairs, since every two-position flip stays allowed. Thus all supported subsets minimize. If any $y_j+z$ vanishes, all nonzero coefficients would have constant optimal membership, impossible since every membership varies. If they all vanish then $z=0$, impossible too. With no zeros, the unrestricted minimizer is unique and must have odd size. All supports then differ from it by one position. The supported size two and a higher size force it to be a triple. Every four-vector then contains this triple as factors, and the low two-vector lies in its span in exterior degree two. There is a common factor, giving a forbidden eigenvalue one.

At $k\ge6$, or at five with $\tau_1>\tau_2>\tau_3>\tau_4$, the [root inequality](Roots.md), including the [invariant subspace cases](Planes.md), now applies. Each negative subset of size $i$ gives $i-1$ copies transverse to the complex infinitesimal orbit by taking the complement of the occupied core line. Row derivatives remain on the line, and core derivatives have weight zero since the stabilizer has scalar core. Thus the [transverse criterion](../moment-padding/Padding.md#2-a-criterion-at-a-vector-with-symmetries) gives a regular preimage.

### A second realization when the middle two coincide

Let $k=5$ and $\tau_1>\tau_2=\tau_3>\tau_4$. By the interlacing above,
$$
                    2\tau-\mathbf1=(u,v,v,t,-v-t),
                     \qquad u+v=1,\qquad 0\le t<v<1/2 .
$$
Here $v$ denotes a number. Put $h=1/2-v$. Choose $\epsilon>0$ small enough that the masses below are positive and neither $h+\epsilon$ nor $h-\epsilon$ equals $v-t$ or $v+t$. Write $ij=e_i\wedge e_j$ and $\widehat j$ for the four-vector omitting position $j$ in the orthonormal row basis.

Use the following unit row and core factors with the indicated **twice squared coefficients**, taking positive square roots after dividing the entries by two. All monomials on the core are unit vectors.

| Row | Core | Twice squared coefficient |
| --- | --- | --- |
| $12$ | $X$ | $(u+t+\epsilon)/2$ |
| $34$ | $X$ | $(v+t-\epsilon)/2$ |
| $13$ | $Y$ | $(u-t-\epsilon)/2$ |
| $24$ | $Y$ | $(v-t+\epsilon)/2$ |
| $\widehat 2$ | $(X^3+Y^3)/\sqrt2$ | $h+\epsilon$ |
| $\widehat 3$ | $(X^3-Y^3)/\sqrt2$ | $h-\epsilon$ |
| $\widehat 4$ | $X^2Y$ | $v-t$ |
| $\widehat 5$ | $XY^2$ | $v+t$ |

Each size has mass $1/2$. In the doubled normalization the low row contributions are $(u,1/2+\epsilon,1/2-\epsilon,v,0)$, and the missing high contributions are $(0,h+\epsilon,h-\epsilon,v-t,v+t)$. There are no off-diagonal row terms by orthogonality of the high core vectors and disjointness within each low core letter. On the core, the doubled differences of diagonal entries are $2t$ and $-2t$ respectively, with zero off-diagonal entries. This gives precisely the required moments after twisting.

A unitary stabilizer preserves the partial density on the high core. The two lines of the sum and difference of pure cubes have simple eigenvalues by choice of $\epsilon$. Preserving even the first of those lines infinitesimally forces scalar core by comparing monomials. Thus the four distinct row omission lines are each preserved by comparing the four orthogonal core coefficients. The row direction is diagonal. All supported subsets have the same sum of $x_j=y_j+z$. The four omissions give $x_2=x_3=x_4=x_5$, and the low pairs then give $x_1=x_4$. The two different sizes force this common value to vanish, and hence $z=0$. The infinitesimal stabilizer is zero, giving regularity directly. This covers the middle tie with both outer drops strict.

## 4. Finite order and equations

Let $J$ count unequal unordered pairs of row eigenletters. The row conjugacy class dimension is $2J$. A nonscalar finite-order core loses at least one linear and two cubic monomials from any given eigenspace, by disjoint consecutive pairs in the two letters. At $k\ge6$ the loss is therefore at least
$$
                      \binom k2+2\binom k4>k(k-1)+2 .
$$
For scalar core and nonscalar row, the [exchange graph](../two-sided-window/Moments.md#3-avoiding-finite-symmetries) loses at least $J/2$ per cubic copy since $4\le k-2$. The four copies and a positive loss in size two suffice.

At $k=5$ let $e_0$ be the codimension of a largest row eigenspace. The four copies of the fourth exterior power lose at least $4e_0$ since that power is projectively dual to the defining representation. With nonscalar core the total loss is at least $10+\max(10,4e_0)$. This beats $2J+2$ for $J\le8$, and also for $J=9,10$ where $e_0=3,4$. With scalar core and nonscalar row the two copies of the second exterior power lose at least $J$ together. We have $J\le4e_0-\binom{e_0}2$, so the total beats $2J$ unless $e_0=1$. There each second exterior power misses at least four of the ten pairs, again sufficient.

Require all projections nonzero for scalar pairs. The kernel on $\mathcal R$ comprises the scalar pairs $(z,w)$ with $z^3=1$ and $(zw)^2=1$ by sizes two and four. These estimates give finite-order avoidance in the [evaluation argument](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials).

For the equations use the [intermediate construction](../consecutive-window/Lift.md#1-the-order-and-the-intermediate-sectors) at $k\ge6$, $h=4$, $f=2$, with core degree three. The five preliminary ranks per later choice are $k,2,2,k,1$ in degrees $3,4,2,3,3$. The copy gains per subset equal these degrees, and $\binom k3,\binom k5\ge k$. The [common contraction and wedge test](../two-sided-window/Lift.md#2-a-common-choice-of-coordinates) uses just two alternating forms. Omitting one size-five exterior entry outside the last minor is allowed since $5\binom k5>2k$.

At $k=5$ use the [joint construction](../consecutive-window/Lift.md#2-the-two-upper-endpoints). For the rank of the last product take each linear coefficient to be a rank-four two-form. Wedging into it on covectors is injective, so the square core terms alone give the full $2k$ rank. The cubic coefficients can have joint contraction injective on $U$ by two independent four-forms, and injective directional differentiation on $F$ by pure cubes. The five ranks above are now in degrees $3,4,2,1,3$, with $\binom53=10$ subsets in the two systems requiring $k$ pivots. The optional omission is at size one. Thus the [normalization and coefficient test](../consecutive-window/Lift.md#3-solving-and-restoring-the-equations) applies at both ranges. The kernel character needed at count $n$ and row degree $x$ is achieved by $|\gamma|-x$ even, since the core degree differs from $x$ by $3n+H-E$. The optional omission changes this parity.

## 5. Comparison

Let $N_*$ be the maximum dimension of the free residual on nonpure source sites at fixed site count and initial degree with the given later highest types. Put
$$
         R_0=2^{k-1}-1,\qquad R=\dim\mathcal R=k2^{k-2}.
$$
The [twisted comparison](../two-sided-window/Proof.md#4-comparison-in-the-strict-case) gives
$$
                    S\le c_1 N_*a^{R_0},\qquad
                    T\ge c_2 N_*a^{R-|\mathcal I|-4-k^2}                 \tag{3}
$$
along the subsequence with positive constants. Indeed monomials on pure commuting generators with bounded exterior choices determine the residual count and degree. For the lower bound Section 4 gives $N_*$ vectors independent over the pure commuting field in a torsion-free projected module of solutions with equivariant lifts. Their combined degree is $o(a)$. Multiply by all polynomials of small fixed positive linear degree on each commuting sector and apply [regular moment interpolation](../odd-support/Interpolation.md) using Sections 3 and 4. Here the norm squared uses the trace difference divided by three. The degree loss in interpolation is $4+k^2$, the site count is forced by the labels and the two row blocks combine by the addition equations.

At $k\ge6$ the excess of the target exponent over the source exponent is
$$
               (k-2)2^{k-2}-\lfloor k/2\rfloor-3-k^2>0 .
$$
It starts at $22$ and increases by at least $k2^{k-2}-2k-2$.

At $k=5$ the target exponent is nine. We sharpen the source estimate to $S\le c_3N_*a^5$. There are at most $O(a^2)$ residual count and degree choices, and boundedly many exterior choices, which we take as representations of bounded dimension. For each such specification, counts $L,M$ on the commuting sizes two and four are forced. The pure commuting space is
$$
          \operatorname{Sym}^L(\bigwedge^2 U)\otimes
             (\det U)^M\otimes\operatorname{Sym}^M(U^*).
$$
The first factor has single copies of highest weights $(d,d,e,e,0)$ for $d\ge e\ge0$, $d+e=L$, by the skew Pfaffian decomposition. The [triangular proof](../upper-two/Alternating.md#1-the-source) works in dimension five by clearing two two-dimensional blocks with a final zero alternating block. By dual Pieri before restoring the determinant the weights are
$$
                         (d,s,e,t,u),\qquad
                         d\ge s\ge e\ge t\ge0\ge u
$$
with total $2L-M$, each once. Thus $O(a^3)$ summands suffice by choosing $d,s,t$. Tensoring any one irreducible with a representation $B$ contributes at most $\dim B$ to a given multiplicity. Indeed a highest vector projects injectively onto the first factor's highest line tensored with $B$. Otherwise take a maximal first-factor weight present in a nonzero vector in the kernel. All raising operators on its first factor must vanish, since a higher first weight could not contribute to cancel them. This forces that highest line after all. Taking $B$ to be the residual and exterior factors gives the claimed bound.

This excludes failures outside (1), proving Theorem 1. $\square$

## 6. Families

**Six columns.** For $v\ge2$ put $b=4v$, $a=b-1$ and
$$
                    \lambda=((b+4)^{2v-1},(b-2)^{2v-1},2).
$$
There are $a$ rows of total area $ab$ and all parts are even. Thus $S>0$ by the [squared flag minors](../sliding-window/Proof.md#5-positive-source-at-the-lower-endpoint). The six limiting proportions are all $1/2$. The proof applies directly and (3) gives $T/S\ge c_* a^{22}$ eventually.

**Five columns on the remaining boundary.** Let $v\ge1$, $a=8v+9$, $b=a+1$, $p=a-1$ and
$$
                \gamma=(6v+5,6v+5,6v+5,5v+5,v+6).
$$
Take $\lambda$ to be the sum of the rectangle $p^{a-1}$ and $\gamma'$, with last row zero. The area follows from $|\gamma|=3a-1$. The limiting list $(3/4,3/4,3/4,5/8,1/8)$ satisfies (1).

Here too $S>0$. Take all eleven pure exterior entries of sizes three and five on the source. Use $L=4v-2$ and $M=4v$ commuting factors. In the decomposition in Section 5 take
$$
                  d=e=s=2v-1,\qquad t=v-1,\qquad u=-3v .
$$
The exterior product contributes seven row determinants. Apply the five final odd contractions, which subtract one determinant, giving precisely $\gamma$ after the twist by $M$ in Section 5. The site count is $11+L+M=a$ and the core degree drops from $10+3+2M$ to $8+2M=p$. As in the [singleton source construction](../singleton/Proof.md#5-positive-sources-at-every-new-upper-endpoint), projection onto exterior order six is injective on the commuting inputs. The contractions on exterior size three alone have rank five over the commuting field by wedging a covector with a rank-four two-form. Thus the product gives nonzero solutions. This positivity calculation leaves the target comparison on the boundary open.

## 7. Two actual moment inequalities at five columns

At a target point of the pure commuting representation with the required traces, the norm is one by the trace difference and the two masses are $1/2$ by the row trace. Write its row moment as $N$ with decreasing spectrum $\tau$. We have
$$
                            2N-I=A-B
$$
where $B$ is positive semidefinite and $A$ is the sum of row moments of two alternating two-vectors with total squared norm one. Indeed split the low term into its two orthogonal core coordinates and scale by $\sqrt 2$. On the high term each of the four core coordinates gives a four-vector, hence contributes its mass times the identity minus a positive rank-one correction when nonzero.

If the exterior square of a two-plane is orthogonal to both low two-vectors, the trace of $A$ on that plane is at most one. In adapted coordinates the pair inside the plane has zero coefficient, so each remaining pair contributes at most once. There is such a plane in the top three eigendirections of $N$ since their exterior square has dimension three and every nonzero two-vector there is decomposable. There is also one containing the first eigendirection and a line in the next three by two linear orthogonality conditions. Taking traces of $2N-I$ on these planes gives respectively
$$
                          \tau_2+\tau_3\le3/2,\qquad
                          \tau_1+\tau_4\le3/2 .
$$
In conjunction with (1), either $\tau_1=\tau_2$ or $\tau_3=\tau_4$ forces equality in one of these bounds. A regular preimage cannot exist there. A submersion would allow increasing the first four eigenvalues together by a small amount and decreasing the fifth to keep the trace fixed while preserving the core moment. The second realization in Section 3 handles the middle tie when both bounds are strict.

For a concrete equality in the root estimate take the supported sets $\{1,5\},\{2,4\},\{1,2,3,4\}$ with masses $1/6,1/3,1/2$. The values $x=(-1,-1,1,1,1)$ and $p_*=0$ leave just one negative pair and no negative high set. The special unitary group on positions two and four supplies a negative root. The [matrix check](planes.py) gives exactly one. Thus the strict inequality for the chosen count really can fail. The ordinary inequality remains a separate question.
