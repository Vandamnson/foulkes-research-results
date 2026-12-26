# A direct transfer on the exact five-column interval

Research draft of 26 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification of this argument and its project inputs are pending. Work in characteristic zero.

## 1. Statement

For $\lambda\vdash ab$, $1\le a\le b$, pad with zeros through row $a$ and write
$$
               S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a] .
$$
Longer partitions have zero source by Pieri. Consider the exact condition
$$
                   b-2\le\lambda_i\le b+3\qquad(1\le i\le a-1).          \tag{1}
$$

**Theorem 1.** Suppose $b=a+1$ is even, $a\ge15$, $\delta=\lambda_a\le2$, and (1) holds. Put $g_1=\#\{i\le a-1:\lambda_i>b-2\}$. If
$$
                                    g_1\le a-6 ,                           \tag{2}
$$
then $S\le T$. There is a linear injection on the ordinary highest multiplicity spaces in the signed model.

**Corollary 2.** Uniformly over $b\ge a$, for all sufficiently large $a$ condition (1) suffices for $S\le T$, without (2), a parity condition or a last-row condition.

Indeed a sequence of failures would reduce by the [two-short-row theorem](../two-short/Proof.md#1-result) and its consequence to even $b=a+1$ and $\delta\le2$. If (2) fails then the cost for $[b-1,b+3]$ through row $a-1$ is bounded, so the [four-position theorem](../four-pairing/Proof.md) applies. The onset in the corollary is nonexplicit.

This covers both [singular moment boundaries](../alternating-pair/Proof.md#7-two-actual-moment-inequalities-at-five-columns) under (1), including the [positive-source boundary family](../alternating-pair/Proof.md#6-families). Condition (1) is exact. Sublinear tails beyond these five columns can introduce additional equations. The comparison with such tails and the unrestricted conjecture remain open here.

## 2. The signed spaces and the map

Use $p=b-2=a-1$ and let $\gamma$ be the transpose of $(\lambda_i-p)_{i\le a-1}$ with zeros omitted. Then $\ell(\gamma)\le5$, $\gamma_1=g_1$ and $|\gamma|=3a-1-\delta$. Use the [signed model](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities) with $U=\mathbb C^5$, $F=\langle X,Y\rangle$. There are no later alphabets. Extending the transposed alphabet to five positions preserves the indicated highest multiplicity by stability, padding the label by zeros. The original length test holds since all counted excess positions are among the first $a-1$ and $\delta<p$.

Take free supercommutative algebras on the following site spaces. Parity is $i\bmod 2$, so the odd sizes are exterior generators. A monomial in $X,Y$ here specifies a vector at a single site.

| Size $i$ | Source | Target |
| --- | --- | --- |
| 1 | zero | $U$ |
| 2 | $\bigwedge^2 U$ | $F\otimes\bigwedge^2 U$ |
| 3 | $X\otimes\bigwedge^3 U$ | $\operatorname{Sym}^2F\otimes\bigwedge^3 U$ |
| 4 | $X^2\otimes\bigwedge^4 U$ | $\operatorname{Sym}^3F\otimes\bigwedge^4 U$ |
| 5 | $X^3\otimes\bigwedge^5 U$ | $\operatorname{Sym}^4F\otimes\bigwedge^5 U$ |

In each row variable $j$ use the odd derivation $B^Z_j$ given on one site by $\partial_Z\otimes\iota_j$, with $\iota_j$ contraction by the dual basis vector. Use $Z=X$ in the source and both letters in the target. All these derivations anticommute by the ordinary derivative and exterior contraction rules. Take their joint kernels, row highest type $\gamma$, and $a$ or $b$ sites respectively. The source core degree is $p-\delta$, the target highest type is $(p,p-\delta)$ in the order $Y,X$. These are precisely the multiplicities $S,T$.

Let $\Phi$ on the free algebras multiply the core by $Y$ **at every individual site**. With a fixed volume $\Omega$ on the five row letters, take the following linear map on a source vector $f$,
$$
       f\longmapsto
       \Pi_{(p,p-\delta)} B^Y_1 B^Y_2 B^Y_3 B^Y_4 B^Y_5
                 \big((Y^4\otimes\Omega)\,\Phi(f)\big).                    \tag{3}
$$
Here $\Omega$ denotes a vector of $\bigwedge^5 U$. The projection is onto the core isotypic component. The weight already has $Y$-degree $a+4-5=p$ and $X$-degree $p-\delta$, so the projected vectors are highest for that order.

The $X$ derivations commute through $\Phi$ and kill the added generator. Anticommutation imposes all target equations before projection. Their joint kernel is invariant under core changes of basis, so the projection preserves it. The determinant from the added site cancels the inverse determinant from the five contractions. Thus (3) preserves row type, and the number of sites is $a+1$.

We prove injectivity by extracting just the components with four sites of size one and no sites of size five. Projection on these size counts commutes with core projection.

## 3. A nonzero component without a top site

Take $f\ne0$. Let $e$ be its least order in all pure exterior generators, here those of sizes three and five. The order-$e$ component is killed by the parts of the five source equations lowering exterior order. Over the fraction field of the commuting generators these are five independent exterior contractions on eleven generators. Already their restriction to the ten size-three generators has full rank. Its matrix is given by
$$
                         u\longmapsto u\wedge A,\qquad u\in U^*,
$$
with $A$ a generic alternating two-form in the commuting coefficients. For $A=e_1^*\wedge e_2^*+e_3^*\wedge e_4^*$ the first four directions give a basis of the third exterior power on those four positions and the fifth gives an independent output.

Consequently the joint kernel at order $e$ is the exterior power of a six-dimensional space. This follows by choosing coordinates for the five independent contractions. The projection of that space of generators onto the ten size-three positions is injective, since the remaining top generator has nonzero contraction into the size-four variables. Exterior powers preserve this injection. In particular
$$
                 e\le6,\qquad f_e\ne0 ,
$$
where $f_e$ denotes just the part with $e$ size-three sites and no size-five site. Passing to the field to prove nonvanishing is valid because the monomial algebra is free over the commuting ring.

Write $L,M$ for its counts at sizes two and four. We have
$$
              L+M+e=a,\qquad 2M+e=p-\delta,\qquad L=M+1+\delta .
$$
In particular $M\ge3$ since $a\ge15$, $e\le6$ and $\delta\le2$.

## 4. Extracting the skew derivatives

In the prescribed output with four singletons and no top site, four derivations must hit old size-two generators. A single hit removes their $Y$ and leaves a singleton. No old site can be hit twice since it has just one $Y$. The last available hit must remove the added top site by changing it into a size-four generator. Thus no old size-five site was present, and fixing $e$ size-three sites in the output selects exactly $f_e$. The added site now has core $Y^3$ and the other $M$ size-four generators have core $X^2Y$.

Let $a_{ij}$ for $i<j$ denote commuting generators of size two. Form the skew derivative matrix $\partial$ with entries $\partial/\partial a_{ij}$ above the diagonal. Put
$$
                      P_j=(-1)^{j-1}\operatorname{Pf}(\partial_{\widehat j}),
$$
where the hat deletes index $j$. For the singleton product omitting $i$ and the added four-vector omitting $j$, the row differential on $f_e$ is, up to a fixed nonzero scalar and basis signs,
$$
                              P_iP_j .                                    \tag{4}
$$
Indeed a contraction indexed by $s$ acting on an old size-two factor gives $\sum_t u_t\partial_{st}$ with $u_t$ the exterior singleton. Expanding the four such operators gives the minor with row $j$ and column $i$ deleted. The top hit contributes the scalar four and its signed four-vector. The adjugate of a skew matrix of size five is the outer product of its signed principal Pfaffians. This follows for rank four by the Pfaffian kernel identity and the diagonal cofactors, then by polynomial continuation. The operators commute as entries of the derivative matrix, so the identity applies.

These derivatives cannot all vanish on $f_e$. In $\operatorname{Sym}^L(\bigwedge^2 U)$ the skew decomposition has highest weights $(d,d,l,l,0)$ with $d+l=L$ and $d\ge l\ge0$. See the [five-row decomposition](../alternating-pair/Proof.md#5-comparison). Multiplication by the $M$ commuting four-vectors gives first part $d+M$ by dual Pieri. The $e$ size-three exterior factors increase it by at least $\max(0,e-4)$. Indeed each index occurs in at least that many triples in any choice of $e$ distinct triples on five letters. Thus the exterior factor is polynomial after dividing by this determinant power, and containment applies to the remaining factor. Since row isotypic projections on the low factor commute with the full row action, every used summand satisfies
$$
                     l\ge L+M+\max(0,e-4)-\gamma_1\ge a-4-g_1\ge2 .                     \tag{5}
$$
The ideal generated by all products of two principal four-position Pfaffians contains every such summand. It is invariant, since the Pfaffians transform as a fourth exterior power, and it contains the highest vector $a_{12}^{d-l}\operatorname{Pf}(a_{1234})^l$. With factorial pairings the common kernel of (4) is orthogonal to this ideal in degree $L$. The same holds with the other factors as coefficients. Hence the extracted tensor is nonzero when the $Y^3$ four-vector is kept in a distinguished slot.

## 5. The distinguished slot survives

We must allow symmetrization among the $M+1$ size-four sites and projection to the exact core type. Embed the symmetric powers into ordinary tensor powers by averaging, and exterior powers by signed averaging, in each size. The surviving component in Section 4 has the following core data, independent of the row coordinates.

* It has $L-4=M-3+\delta$ copies of $Y$ at size two.
* It has $e$ copies of $XY$ at size three.
* It has $M$ copies of $X^2Y$ and one distinguished copy of $Y^3$ at size four.

The singleton sites have constant core. The row factors in the first two blocks already have their prescribed symmetry, since in each block the core word is constant. In the size-four block the symmetrized tensor is the average over the $M+1$ possible placements of the distinguished slot, the other row factors already being symmetric among themselves.

Apply the [binary separation lemma](Binary.md) including the [finite range](Binary.md#3-the-short-range) when $M<e+5$. In the required core type a linear functional takes value one on the core word with distinguished slot last and zero on all other placements. Applied after symmetrization this recovers a nonzero constant times exactly the row tensor of (4), keeping the last slot distinguished. Thus the projected vector in (3) is nonzero for every $f\ne0$. This proves Theorem 1. $\square$

## 6. The boundary family and a character check

In the [five-column family](../alternating-pair/Proof.md#6-families) let $v\ge1$ and
$$
      a=8v+9,\quad b=a+1,\quad p=a-1,\quad \delta=0,\qquad
          \gamma=(6v+5,6v+5,6v+5,5v+5,v+6).
$$
Add $\gamma'$ to the first $a-1$ rows of length $p$, with a zero last row. Here $a-g_1=2v+4\ge6$, so Theorem 1 gives $1\le S\le T$ for **every** $v\ge1$, using the earlier source construction for positivity. The [character calculation](characters.py) gives
$$
                              (S,T)=(2,500299)
$$
at $v=1$. The [simultaneous weight computation](packed.py) gives $(S,T)=(2,89947061)$ at $v=2$. This calculation is separate from the injection.

For reproduction, use row letters $z_1,\ldots,z_5$ and core letters $x$ on the source, $x,y$ on the target. Set $s=2,1$ respectively. Let $G_n$ be the free character at count $n$, before the equations. Then $G_0=1$ and the product of the commuting and exterior series gives by logarithmic differentiation
$$
           n G_n=\sum_{j=1}^n G_{n-j}\sum_{i=s}^5
                      (-1)^{i(j-1)} e_i(z^j)\,h_{i-s}(\text{core}^j).
$$
The powers apply to each variable separately. To extract row Schur type $\gamma$, subtract $j$ from $i$ distinct entries of $\gamma+(4,3,2,1,0)$. Discard negative entries and repetitions, straighten with permutation sign and subtract the staircase to obtain the row argument at the previous count. This is the Weyl numerator rule. In the core, track the weight on $x$ and recover the other by total degree.

The [mixed-character identity](../mixed-center/Mixed.md) after row transposition multiplies by
$$
           \prod_{z_i,\ c\text{ a core letter}}(1+cz_i)^{-1} .
$$
Thus remove one horizontal strip per core letter with sign $(-1)$ to the total removed size, subtracting the corresponding weight in each core letter. For the target take the weight difference of coefficients at $(p,p-\delta)$ and $(p+1,p-\delta-1)$, by the two-letter Weyl numerator. This computes the ordinary coefficients with no use of (3).

The simultaneous version evaluates the target core variables at $x=B$, $y=1$ with integer $B$ larger than $\binom{80+26-1}{26}$. There are eighty site variables, and through count 26 the dimension of each free space is bounded by this number by allowing all exterior variables to commute. The free Schur multiplicities for one core weight are nonnegative and smaller than $B$, so the digits recover them exactly. The signed strip and Weyl operations are performed after extracting the digits.
