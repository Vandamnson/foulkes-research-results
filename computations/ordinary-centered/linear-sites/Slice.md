# Simultaneous normalization of the contraction and replacement equations

Companion to [the comparison](Proof.md). This is a proposed algebraic argument over $\mathbb C$. Independent review is pending.

## 1. Variables and the normalization lemma

Use (4) of [the main proof](Proof.md#2-the-transposed-model) in core dimension $t$ with $Y=U\oplus V$, $\dim U=k\ge2$. Denote the pure linear variables on the first $k$ rows by $u_1,\ldots,u_k$. At a point they are forms in $\operatorname{Sym}^t F^*$. Choose independent rows $u^0$ such that

* the map $(l_i)_{i=1}^k\mapsto (u^0_i l_j-u^0_j l_i)_{i<j}$ is injective for $l_i\in F^*$,
* there is no nonzero direction in which all the forms have zero derivative, meaning that $x\mapsto(\partial_x u_i^0)_i$ is injective on $F$.

Both requirements are open. The first holds if the first two forms are coprime and $t\ge2$. The second holds if the plane contains a Fermat form, and holds on a dense open set.

The pure degree zero variables form an exterior space of dimension $G_t$. Work first in the quotient setting them all to zero. All contractions and replacements preserve this ideal, and kill the pure linear entries in the quotient. At the end multiply by the full exterior product $\Theta$ of the omitted variables. This is an injection from the quotient as vector spaces into the original algebra, defined by taking any representative and multiplying by $\Theta$. It takes solutions to solutions since the operators kill each omitted variable. The line spanned by $\Theta$ is trivial on $\mathrm{SL}(F)$.

For each generator write $i$ for its total $Y$ degree, $j$ for its $W$ degree and $v$ for its $V$ degree, so its remaining $U$ degree is $i-v$. After the splitting of $\bigwedge^i Y$, its space is a number of copies of
$$
                     \bigwedge^v V\otimes\operatorname{Sym}^j W.
$$
The number of copies is
$$
          \binom{k}{i-v}\dim\operatorname{Sym}^{t-1+i-j}F .          \tag{S1}
$$
Keep the parity $i+1$ in the free algebra. Exclude $(i,j,v)=(0,0,0),(1,0,0)$. For the remaining spaces subtract the following numbers of copies, with no subtractions elsewhere.

| $i$ | $j$ | $v$ | Number removed | Equation or operation |
|---:|---:|---:|---:|---|
| 1 | 0 | 1 | $k$ | additions from $U$ to later rows |
| 1 | 1 | 0 | $t$ | replacements $W\to F$ |
| 2 | 0 | 0 | $kt$ | contractions in $F,U$ |
| 2 | 0 | 1 | $t$ | contractions in $F,V$ |
| 2 | 1 | 0 | $k$ | contractions in $W,U$ |
| 2 | 1 | 1 | $1$ | contractions in $W,V$ |

If $V$ or $W$ has dimension zero, the rows involving it are simply absent. Let $\mathcal L$ be the free supercommutative algebra on the remaining copies.

**Normalization lemma.** For products in $\mathcal L$ of total cost $\sum(1+i+j)\le m$, there is a linear lift to the quotient above, polynomial in all variables, with these properties.

1. It intertwines $\mathrm{GL}(V)\times\mathrm{GL}(W)$, preserves defect $\sum(i-1)$, and lands in the kernels of all contractions and replacements.
2. It is invariant under additions from the first rows to the later rows, of common character $\det_U^l$ under changes of the first $k$ rows, with $l\le C(m+1)$.
3. At $u=u^0$ the images are independent for independent inputs, as elements of the algebra in the other variables. This remains true with an arbitrary untouched auxiliary tensor.

Here $C$ depends on the fixed $t,k$ and chosen rows, independently of the sizes of $V,W$. We may choose the basis of the prescribed plane to normalize any fixed invertible pivot minor to the identity. A change of this basis has no effect on independence.

## 2. The row operations

View the pure linear variables on all rows as a matrix with $D_t$ columns. Choose $k$ pivot columns giving an invertible minor $P$ in the first $k$ rows at $u^0$. Normalize the first rows by $P^{-1}$. From each later row subtract its pivot entries times the normalized first rows. Make the same change in every occurrence of a $Y$ letter, taking exterior powers on the row indices. Work over the localization in $\det P$.

The resulting expressions are invariant under all changes of the first rows and additions of them to later ones. Indeed for a transformed first matrix $A u$, the pivot matrix is $A P$, giving the same normalized first rows. The subtractions on the later rows remove precisely the additions. The resulting later rows transform naturally among themselves. Their pure linear entries lose $k$ pivot coordinates per row, the first subtraction in the table. All other coordinates remain free on the chart with first pivot matrix the identity and later pivot entries zero.

The coefficients of this row transformation involve only pure linear variables, which are killed by all the operators in the quotient. Thus the contraction equations change by the same invertible row transformation as a system, with no derivatives of its coefficients, and the replacement equations commute with the transformation. It suffices to solve the equations in normalized rows.

## 3. Solving the equations

Write $A$ for the even replacements and $B,C$ for the odd contractions in $F,W$, respectively. Indices for the removed $Y$ letter are included in $B,C$. On generators the bracket of an $F$ contraction with a matching replacement gives the corresponding $W$ contraction. The latter is central. All brackets among the odd contractions are anticommutators and vanish, by anticommutation of interior products. Replacements commute with one another. These identities on generators imply the identities on the full algebra by the derivation rules.

We describe normalization by substitutions, allowing independent odd parameters in an exterior algebra. For clarity, if $B_i$ is an odd derivation and $\theta_i$ an odd parameter, $\theta_i B_i$ is even, acting trivially on the parameters. Use the exponential of the sum with these coefficients and similarly for $C$. Use ordinary commuting parameters for the $A$ group. The sums terminate on each polynomial since the derivations decrease $Y$ or $W$ degree. Over any supercommutative coefficient algebra the substitutions compose in the order of the three families, with an extra central term on changing the order of $A$ and $B$. To see this, commute the even exponentials using their central commutator, or differentiate the conjugate exponential in a scalar parameter. The inverse substitutions are of the same kind.

We now set selected coordinates to zero on each orbit. All rank choices below are made first at $u^0$, then retained on a neighborhood by using the same nonzero minors. Use a fixed basis of the core and first $k$ rows. Where there are later rows or $W$ letters the choices are identical on all copies, leaving their group actions intact.

**First solve for $B$.** On pure quadratic coordinates with both indices in $U$ the action of $B$ is translation by a linear function of its first-row parameters. The constants are the pure linear entries. With factorial pairings on symmetric powers, the values of the translations in specified directions are described by the products
$$
                          u_i l_j-u_j l_i .
$$
More explicitly, the linear combination of contraction directions specified by the $k$ linear forms $l_i$ gives those products, up to a common sign, as its values on the quadratic coordinates. The first hypothesis gives rank $kt$. Choose that many coordinates and set them to zero. On quadratic coordinates with one first and one later index, the already determined parameters give a known term using the later pure linear row. The remaining translations for each later row have rank $t$ since $l\mapsto(u_i l)_i$ is injective. Set $t$ mixed coordinates per later row to zero. This determines every $B$ parameter. Neither $A$ nor $C$ acts on the selected pure quadratic coordinates.

**Next solve for $A$.** On linear coordinates with one $W$ letter and index in $U$, each $W$ letter gives translations of rank $t$. The map on directions sends $x\in F$ to the entries $u_i(xh)$ for $h\in\operatorname{Sym}^{t-1}F$, which have rank $t$ by the second hypothesis. Here $u_i(xh)$ denotes evaluation on the symmetric product. The $B$ substitution already made can have added a degree zero coordinate involving $W$. Use the actual current values when solving for $A$. The translations for $A$ use only the fixed pure entries. The central family $C$ acts trivially here because the pure degree zero entries vanish. Set $t$ selected copies of $W$ to zero.

**Finally solve for $C$.** On quadratic coordinates with one $W$ letter, its translations use pure linear coordinates. On the first pairs the map of directions for each $W$ letter is
$$
                       (s_i)\longmapsto (u_i s_j-u_j s_i)_{i<j}
$$
with scalar $s_i$. This has rank $k$ by independence and $k\ge2$. After these equations the mixed pairs have one remaining parameter per later row and $W$ letter, with rank one since some $u_i$ is nonzero. Set the corresponding coordinates to zero. These are the last two subtractions in the table.

Each orbit has a unique normalized point in this chart. Indeed every composition has an ordered expression by the central bracket calculation, and the three successive systems determine its parameters uniquely if the listed coordinates are to vanish. The selected minors depend only on the first normalized pure rows, fixed by the substitutions. These statements hold with odd parameters as well, since the linear systems are solved using ordinary invertible even matrices. Substitution of the unique normalizing parameters therefore yields functions invariant under all three families. Comparing coefficients of one fresh even or odd parameter gives the kernel equations. This use of odd parameters is an identity in free exterior algebras and does not rely on testing odd variables at ordinary scalar points.

Pull back the free coordinates of the normalized locus. Equivariance for $V,W$ follows from uniqueness and the identical choices for each of their indices. At normalized rows with the selected coordinates already zero, all three substitutions are identities. The unselected generators on this locus are freely assignable, with the indicated parities. This proves independence before clearing denominators.

## 4. Cost and homogeneity

All inversions in Section 3 use a fixed finite set of minors in the normalized first rows. In particular the equations indexed by later rows and $W$ letters use the same inverses for every index. For a detailed degree bound, assign cost one per ordinary generator in a numerator. Allow as denominators a common polynomial $Q$ in the normalized first rows nonzero at $u^0$, and $\det P$ from the row change. The polynomial $Q$ can be taken as a product of all selected determinants.

The $B$ parameters on first pairs use one inversion, and the mixed ones one further inversion with a known term linear in the first parameters. The $A$ parameters use an inversion after a $B$ substitution on generators of index $i=1$. The $C$ parameters use two successive inversions after the preceding substitutions on generators with $i=2,j=1$. Thus the degree and powers of $Q$ needed for any one parameter are bounded by a fixed constant, irrespective of the number of indices being summed. Row changes on these selected generators use at most two row indices. In changing the rows of a general generator, each of its $i$ indices costs at most one inverse pivot matrix with coefficients of bounded degree. In the three exponentials each term makes at most $i$ contractions and $j$ replacements altogether. Consequently an input of cost $m$ needs powers of $Q$ and of $\det P$ at most $C'(m+1)$, including denominators when writing $Q$ in original coordinates. Clear a common power of $Q$ first. This is invariant under first-row changes and additions. Clear the remaining pivot denominators with a common power of $\det P$, giving precisely the asserted $\det_U^l$ character. These factors are killed by the operators and are nonzero at the chosen normalized first rows. Independence persists.

For the defect give a generator of degree $i$ weight $i-1$. The pure linear entries have weight zero. The parameters for $B$ have weight one, for $A$ weight zero and for $C$ weight one by the selected coordinates and the order of solution. Every transformed variable has its original defect, including after denominator clearing. This proves the normalization lemma. $\square$
