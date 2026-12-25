# Normalizing the two families at even width

Companion to the [half-height comparison](Proof.md). This is a proposed proof. Use (3) of that draft in dimension $d$, with $F=\mathbb C^d$, $Y=U\oplus V$, $U=\langle y\rangle\oplus Z$, $\dim Z=l$. The pure empty coordinates are $p$ and the pure pair coordinates on $y\wedge Z$ are $q=(q_i)_{1\le i\le l}$. They commute. Write
$$
                  R=\mathbb C[p,q].
$$
Keep a fixed count $u$ of pure linear variables with a letter in $U$, and denote these odd variables collectively by $\theta$. Work with the increasing powers of the ideal $(\theta)$, so a term of order at least $u$ uses at least $u$ distinct such variables.

## 1. The leading space

Use any number of sites. Impose the joint kernel of the three operator families from the main proof, together with invariance under adding $U$ rows to later rows. If $l\ge2$ also require invariance under adding $y$ to each row of $Z$. Require highest types $\sigma,\beta$ for $V,W$ and include the auxiliary tensor. For $l=1$ do not impose the internal row addition yet.

Take all such solutions in $(\theta)^u$ and keep their exact order-$u$ part. Denote this space of components by $I$. We use the subspace
$$
                          \mathcal H=\{f\in I:R f\subset I\}.
$$
This is a torsion-free $R$-module by the free monomial basis of the ambient algebra. It is stable under $\mathrm{GL}(F)$ and either $\mathrm{GL}(\langle y\rangle)\times\mathrm{GL}(Z)$ for $l\ge2$ or $\mathrm{GL}(U)$ for $l=1$. Indeed the ideal and the solution conditions are stable under the respective groups, and so is $R$. It is graded by site and row degrees for the corresponding scalar actions. In each fixed degree the leading map to $I$ admits an equivariant splitting by complete reducibility. We use this to return to genuine solutions. In particular the $\theta$ variables need not be killed by the contractions.

**Lemma.** Let $N,M,n_p,n_q$ be as in [Section 3 of the main proof](Proof.md#3-a-bound-on-the-source). At any $p^0$ with injective directional derivative and any independent tuple $q^0$ there are $N$ members of $\mathcal H$ independent when evaluated there, keeping all the other coordinates free. For some common nonnegative integers $L_p,L_q=O_{r,g}(M)$ these members have site count
$$
                  n'=a-n_p-n_q-z+L_p+lL_q .
$$
Here $z=J-H-h-n_q$ is the residual $Z$ degree for $l\ge2$, and we put $z=0$ for $l=1$. For $l\ge2$ they have $y$ weight
$$
        \chi+lL_q,\qquad
        \chi=(h-n_q)-(J-H-h-n_q)=2h-J+H ,
$$
and $\mathrm{GL}(Z)$ character $\det^{L_q}$. For $l=1$ they are highest on $U$ of type
$$
                       (h-n_q+L_q,\tau_2-n_q+L_q).
$$
The total core degree is $O_{r,g}(M)$. The construction also applies to a free input in the same dimension using only its normalized residual coordinates.

## 2. The contraction and replacement equations

We first normalize on the open set where $p$ has a chosen nonzero derivative minor at $p^0$. Points $p$ are forms of degree $d-1$ on the core. Use even replacements $A$ from $W$ to $F$, odd core contractions $B$ and odd deficit contractions $C$. With the parity in (3) all contractions act by the odd product rule. Their anticommutators vanish, and $[B,A]$ gives $C$, which is central. These identities follow on the generators. The families can be applied by ordered exponentials with odd exterior parameters for $B,C$ and even parameters for $A$. Products of the substitutions admit an ordered expression because interchanging $A,B$ produces just the central correction. This is the [ordered substitution argument](../linear-sites/Slice.md#3-solving-the-equations), here with the commuting empty coordinates fixed throughout.

Use the following pivots with the same choice for each index in a given alphabet.

1. A pure linear coordinate with core monomial $f$ of degree $d$ and row $v$ is translated by $B$ with matrix $p(\partial_\phi f)$ for a core covector $\phi$. This has rank $d$ per row, since its dual description is multiplication of the nonzero form $p$ by a linear form, using factorial pairings. Set $d$ such coordinates per row to zero.
2. Empty sites with one $W$ letter translate under $A$ by $p(x f)$ with $x\in F$ and $\deg f=d-2$. This has rank $d$ per deficit letter by the derivative hypothesis. Set $d$ such coordinates to zero.
3. Linear sites with one $W$ letter translate under $C$ by the entries of $p$, of rank one per deficit and row index. Set one such copy to zero using the actual values after the first two steps.

The later transformations leave the preceding pivots unchanged. Thus the parameters are uniquely determined on each orbit. The chosen matrices have entries depending only on $p$. Substituting the normalizing parameters gives rational functions killed by all three families, by uniqueness under composition with one additional substitution. This argument takes place with formal odd parameters. On the locus of zero pivots all remaining coordinates are independently assignable with their original parities. Normalization is equivariant for the whole row group and for $\mathrm{GL}(W)$ by the identical choices on every index.

More precisely, for a polynomial $D(p)$ homogeneous and nonzero at $p^0$, each parameter uses a bounded power of $D$ as denominator. Use the product of the three chosen minors. The $B,A$ parameters use one linear system each. The $C$ parameters use the preceding substitutions on a generator with just one row and one deficit letter and then another linear system. On a general generator there are at most $i$ contractions and $j$ replacements, so the exponent required per generator is $O(1+i+j)$. Every parameter has site degree zero, and the substitution preserves site degree and row and deficit weights. In particular rescaling all sites rescales each normalized coordinate once.

Two further features are essential. The normalized $U$ variables $\theta$ are linear combinations of $\theta$ over functions of $p$. Each normalized entry of $q$ equals its original entry plus terms with **two** factors from $\theta$ and denominators in $D(p)$. Indeed $A,C$ have no effect on pure sites, and on such a pair the first $B$ derivative gives a pure linear entry and the second a pure empty entry. The $B$ parameters on $U$ themselves are linear in $\theta$. Consequently, for any product in $q$ of arbitrary degree, the cost of its correction in powers of $D$ is bounded by a constant depending only on $d,l$. More than $(l+1)D_d$ factors from $\theta$ give zero. On order-$u$ components the normalized $q$ multiply exactly as $q$.

## 3. The row equations

Work now on the free coordinates of Section 2. We continue to denote the normalized entries by their original letters. The commuting $q_i$ give an $l$ by $B_d$ matrix. Choose $l$ pivot columns giving an invertible minor at $q^0$. Use the indicated row operations on **every** occurrence of a row letter via the exterior powers in (3).

For $l\ge2$ first make the pivot matrix the identity by changing basis in $Z$. Next kill $l$ entries among pure pairs on $\bigwedge^2 Z$ by adding $y$ to rows of $Z$. Indeed the translation on pairs in directions $s_i$ has entries
$$
                             s_i q_j-s_j q_i .
$$
The first two pivot columns already give rank $l$, using the pairs $(1,j)$ on the first column and $(1,2)$ on the second. None of these operations changes the now normalized $q$ matrix. A prior change by $\mathrm{GL}(Z)$ or by these additions has therefore been removed uniquely. Under scaling $y$ by $s$ the normalized rows transform by $y\mapsto sy$, $Z\mapsto s^{-1}Z$. To see this, making the pivot the identity first divides the $Z$ rows by $s$, and the zero conditions on pairs persist under this simultaneous scaling.

For each later row $v$, use additions from $Z$ to zero the $l$ pivot entries of the pairs $y\wedge v$. Adding $y$ to $v$ fixes these entries and can now zero one entry of a pair $z_i\wedge v$, since its translation uses $-q_i$. This removes all the later additions. The normalized later rows transform naturally among themselves, and are unchanged under the simultaneous scaling just described, by uniqueness of the zero conditions.

For $l=1$ retain the entire group on $U$ without changing basis. For each later row, zero the same pivot column of both pairs with $U$, by adding $U$ to that later row. This system has rank two since the pivot $q$ is nonzero there. Its zero conditions are equivariant under $\mathrm{GL}(U)$. There is no internal pair subtraction.

All unselected pair coordinates are free at fixed first pivot matrix, with the described zero conditions. For the case $l\ge2$ one can prescribe the original $q^0$ while assigning these coordinates in the normalized basis. Indeed one can first assign them with the pivot the identity and normalized $q$ the corresponding transform of $q^0$, then undo the first basis change. The pivot systems concern only pure pairs, and thus do not interfere with the zero coordinates of Section 2.

A product of residual generators with total site and row degrees $O(M)$ needs at most $O(M)$ powers of the determinant of the original $q$ pivot matrix. In fact the one basis inversion on $Z$ and the subsequent translations on pairs have bounded cost per pivot, and each row letter on a general generator uses one normalized row. For $l=1$ only inversion of the single pivot is used. For $l=1$ all row translation coefficients have site degree zero. For $l\ge2$ the inverse basis change changes site degree by minus one per $Z$ letter. To account for this cost we give the detailed grading below.

## 4. Embedding and returning to polynomial solutions

In the normalized residual variables the following copies have been removed, beyond the two set-aside families. Each removal is per indicated row or deficit letter.

| Coordinates | Removed |
|---|---:|
| Pure linear | $d$ per row |
| Empty with one deficit | $d$ per deficit |
| Linear with one deficit | one per row and deficit |
| Pure pair within $Z$, when $l\ge2$ | $l$ altogether |
| Pure pair of $U$ and a later letter | $l+1$ per later letter |

All source residual coordinates embed into the remaining ones with the same degrees in $y,Z,V,W$, keeping $\mathrm{GL}(V)\times\mathrm{GL}(W)$ equivariance. When $l=1$ we also keep $\mathrm{GL}(U)$ equivariance. Indeed
$$
 D_d-d\ge D_r,\qquad \binom{2d-3}{d-2}-d\ge {\bf1}_{r\ge3}\binom{2r-3}{r-2},
 \qquad G_d-1\ge G_r .
$$
These follow by increasing dimension and degree one step from $d-1$ to $d$ and using $d\ge3$. For the middle inequality the two dimensions at one step have ratio $4-2/(d-1)$ and the difference at $d=4$ is seven, increasing by more than one at every subsequent step. At $d=3$ there are no target coordinates left in that line. Here $r=2$ and the source restriction in the main proof has already removed the one old coordinate per deficit letter. For the pair subtractions use $B_d-B_r\ge l$ and $\binom l2(B_d-B_r)\ge l$ for $l\ge2$, since $B_d>2 B_{d-1}$ and $l\le B_{d-1}$. For $l=1$ the mixed pairs lose just one full copy of $U$ per later letter. All untouched types embed by multiplying each old core monomial by a fixed extra monomial of degree $g$. Including the auxiliary tensor is immediate. These linear injections induce injections on the free supercommutative algebras.

Under a common site rescaling by $t$, for $l\ge2$ the first inverse pivot change is followed relative to the old normalized rows by rescaling $Z$ by $t^{-1}$. This extra rescaling preserves all subsequent zero conditions. Uniqueness on the chart shows that a normalized expression of original site count $a-n_p-n_q$ and residual $Z$ degree $z$ has site degree $a-n_p-n_q-z$. The same argument with a row rescaling of $y$ gives the weight $\chi$ of Section 1. For $l=1$ the normalized map preserves the full row action and site degree.

Take the resulting residual expressions, clear a common power $L_q=O(M)$ of the pivot determinant, and then substitute the normalization of Section 2. Clearing in this order gives polynomial expressions in the normalized coordinates before introducing denominators in $p$. The determinant contributes site degree $lL_q$, $y$ degree $lL_q$ and character $\det_Z^{L_q}$, or full character $\det_U^{L_q}$ for $l=1$. Finally clear a common power of $D(p)$, of site degree $L_p=O(M)$, **allowing also** the bounded extra denominator cost for any further product of normalized $q$ entries on $U$. The uniform bound in Section 2 justifies this allowance. The resulting expressions are polynomial solutions with the degrees specified in the lemma. Their core degree is bounded by the site and row degree estimates since $d$ is fixed. In solving the row equations, the number of later indices affects the number of summands, while the denominator bound depends only on the number of letters in an input product.

The expressions lie in $(\theta)^u$. Indeed a pure linear entry on $U$ remains linear in $\theta$ under the first row changes and their pullback, with possible higher terms, and none of these changes uses later indices to alter it. To see independence in exact order $u$, set the pivots of Section 2 to zero, take $p^0,q^0$ and use the free normalized locus of Section 3. On that locus the displayed substitutions undo the chart changes. The row operations with the pure pairs held fixed preserve the pure linear count on $U$ except that later entries can produce extra such factors. For this test choose already zero row-addition pivots in the basis with first pivot matrix the identity and then undo just the basis change, so no later additions are used. The embedded residual products then have exactly $u$ factors, and all clearing factors are nonzero scalars. Thus the projections remain independent on specialization.

Finally any polynomial multiplier in $R$ can be used in the normalized $p,q$ variables on the Section 2 locus before pullback, after the row normalization formulas have been formed. For this assertion we need only invariance under the row **additions**, which fix these $p,q$. The reserve in the exponent of $D(p)$ clears the extra denominators. Modulo $(\theta)^{u+1}$ this is precisely ordinary multiplication of the projected expression by the original multiplier. This proves membership in $\mathcal H$ and the lemma. $\square$
