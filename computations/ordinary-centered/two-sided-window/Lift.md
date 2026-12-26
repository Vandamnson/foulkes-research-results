# Solving the equations from one higher exterior power

Use [the notation of the comparison](Proof.md#3-recording-the-site-count). All core and initial dimensions and degrees here are fixed. The number of later letters may grow. The commuting initial generators have exterior degrees in $\mathcal I$. Use the ordinary sign convention on the free supercommutative algebra as in [the transposed model](../fixed-window/Proof.md#3-the-parity-inequalities). The global determinant factors only change the action, and will be restored at the end.

## 1. The last contractions

Call a site pure initial if it has no $V$ or $W$ letter. All pure initial sites of parity one are exterior generators. Use the **total number of such factors in a monomial** as its order, including any pure exterior empty sites.

Use the preliminary operators $D_V$ replacing $V$ by $U$, $A_W$ replacing $W$ by core letters, $B_V$ contracting core letters against $V$, and $C_{W,U},C_{W,V}$ contracting $W$ against the respective rows. Leave all $kf$ odd core contractions $B_U$ until last. Each acts on one site at a time by the signed product rule. They anticommute, and commuting a preliminary operator through their ordered product introduces only contractions already imposed, which anticommute with the remaining factors. Thus the product gives solutions on the preliminary kernels.

For an integer $Q\ge kf$ take all such preliminary solutions of order at least $Q$, with the later highest types, apply the last product, and project to order exactly $Q-kf$. The product transforms by a character and the order projections are equivariant. The resulting space admits equivariant lifts in any fixed degree by complete reducibility. Every surviving derivative must remove a pure exterior factor. Indeed no single derivative removes more than one, and a derivative on any other factor cannot decrease this count. Multipliers from the commuting initial algebra are killed by the preliminary operators and can therefore pass through the last product on this component. This gives a module over that algebra. It is torsion-free since the ambient monomial space is free over it. We use all degrees in the module.

## 2. A common choice of coordinates

Use the sector $h$ of core degree $q=h-d=2$ or $3$, with $2\le h\le k-2$. We describe points in this sector by forms on the core with coefficients in alternating $h$-forms on $U$. Take
$$
                      u=\sum_{c=1}^f X_c^q A_c,
                        \qquad A_c\in\bigwedge^h U^* .
$$
Use nonzero $A_c$ such that both
$$
              z\longmapsto(\iota_z A_c)_c,\qquad
              a\longmapsto(a\wedge A_c)_c
$$
are injective, on $U$ and $U^*$ respectively. Such tuples exist. At fixed nonzero $z$ or $a$ vanishing costs $\binom{k-1}{h-1}$ or $\binom{k-1}h$ independent conditions per form in a basis adapted to the direction. Both numbers are at least $k-1$. Even two forms impose more than the $k-1$ parameters of a projective direction, so both bad sets are proper by the incidence dimension bound.

The last $kf$ translations evaluated on pure sites of size $h+1$ have rank $kf$. In factorial pairings their matrix on a row covector with linear coefficients $a(X)=\sum X_i a_i$ is the map
$$
                           a(X)\longmapsto a(X)\wedge u(X).
$$
Indeed differentiating the core and removing a row are dual to multiplication and wedging. The monomials $X_i X_c^q$ for ordered pairs $(i,c)$ are distinct because $q\ge2$. A kernel vector must therefore satisfy $a_i\wedge A_c=0$ for every $i,c$. This proves the rank. Choose a nonzero minor.

Reserve the list of **all** pure exterior coordinates, or omit one size-$h+1$ coordinate outside this minor. This is possible since
$$
                  \binom k{h+1}\binom{f+q} {q+1}
                            \ge k\binom{f+2}3>kf .
$$
Let $Q$ be the length of the chosen list. Both choices include all pure entries of size $h-1$. Every preliminary operator kills the reserved entries. Work modulo their ideal, and multiply by their exterior product after clearing denominators. This is the [reserved product construction](../odd-support/Lift.md#1-the-leading-space) with all exterior degrees treated together.

## 3. Normalization modulo the list

We give the pivots, naming a site by the noncore letters it contains. For example $WU^h$ denotes one deficit and $h$ distinct initial row letters. Each choice of positions is repeated on all copies of the later alphabets.

* First normalize $D_V$ by $VU^{h-1}$ of core degree $q$. The rank is $k$ per $V$ by joint contraction of the $A_c$. The $B_V$ images are pure entries of size $h-1$ and hence zero modulo the list. Subtract the resulting combinations of $U$ from the corresponding later letters throughout. The coefficients are killed by the other preliminary equations in the quotient. At constant coefficients the changes preserve their system, since both $C$ blocks are present and the later core contractions are unchanged.
* Use $VU^h$ of core degree $q+1$ for $B_V$. The rank is $f$ per $V$ by multiplication of $u$ by linear forms.
* Use $WU^h$ of core degree $q-1$ for $A_W$. The derivatives $qX_c^{q-1}A_c$ are independent, giving rank $f$ per $W$. The $C_{W,U}$ images have size $h-1$ and are zero in the quotient.
* Use $WU^{h+1}$ of core degree $q$ for $C_{W,U}$. The rank is $k$ per $W$ by the joint wedge condition. Finally use $WVU^h$ of core degree $q$ for $C_{W,V}$, of rank one per pair of indices since $u\ne0$.

All ranks hold simultaneously at $u$, with choices from the indicated full matrices. Use current entries in the last two systems. Earlier pivots stay zero under subsequent transformations. After the additions the only potentially nonzero bracket among the remaining families is between $B_V$ and $A_W$, giving a central $C_{W,V}$ term. Thus the [ordered exponentials argument](../linear-sites/Slice.md#3-solving-the-equations) gives a unique normalized point on the invertible minors, including for formal exterior parameters. Pullbacks of unselected coordinates solve the preliminary equations and preserve the later alphabet actions. On the locus of zero pivots they are the unselected coordinates themselves.

Here are the copy budgets. The core degrees $q+1,q,q-1$ at the pivots in the target correspond to degrees $q+1-g,q-g,q-1-g$ in the source. They are at most $q-1,q-2,q-3$ respectively, on at most $f-2$ letters. At $q=2$ subtract at most $f-2,1,0$ respectively from the target dimensions. At $q=3$ subtract at most $\binom{f-1}2,f-2,1$ respectively. In both cases the available differences per fixed choice of row and later indices for degrees $q+1,q,q-1$ are at least
$$
                  \binom{f+2}3-f,\qquad
                  \binom{f+1}2-1,\qquad f .
$$
Thus the $f$ pivots at either degree $q+1$ or $q-1$ fit. At degree $q$ the $k$ positions needed at either $VU^{h-1}$ or $WU^{h+1}$ fit since the numbers of initial subsets are at least $k$. The final mixed position fits as well. Embed old residuals into these unselected copies keeping all later actions and total initial degree. At other site types multiply inside the site by a fixed monomial of degree $g$.

## 4. Independence and parity

Pull back the embedded inputs and clear common homogeneous powers of the selected minors. Their entries are in the pure commuting size-$h$ variables. The cost in sites and letters is $O_{f,k,d}(M+1)$ for residual cost $M=o(a)$. Indeed the pivot systems have fixed sizes with boundedly many stages, and repeated indices use the same inverses. Row substitutions use one replacement per later row letter. The remaining operator expansions lower the number of noncore letters at each step. Thus only bounded denominator cost per original letter is required. The substitutions respect scalar degrees before clearing by uniqueness under scaling. All products used to clear are killed by the preliminary equations and are nonzero at $u$.

Multiply by the reserved product, apply the last contractions, and project as in Section 1. At the chosen commuting point extract exactly the list minus the $kf$ pivot entries of Section 2. Every last derivative must have hit the list. Any additional pure exterior variable would make the original order too large. The coefficient is the nonzero minor times the part of the preliminary pullback with no pure exterior entries. On the locus where all preliminary pivots vanish, the embedded residual is recovered times a common nonzero scalar. Indeed every original residual site has a later letter, so no initial variable was used by the embedding. This gives a nonzero coefficient minor over the full retained polynomial ring, proving field independence for $N$ vectors.

For initial degree $x$ and site count $n$, the relevant parity is $x-hn$. Substitutions preserve the two degrees and the clearing factors have $x-hn=0$. Every reserved factor changes this difference by an odd integer and every last contraction decreases it by one. Thus the change modulo two is $Q-kf$, which can take either parity. Use the choice giving (5) of [the comparison](Proof.md#3-recording-the-site-count). Site count, row degrees and core degree are $o(a)$ after all operations since the list lengths and final product size are fixed. The determinant twist adds a fixed number of core boxes per site. Taking the group span gives the homogeneous subrepresentation required there. $\square$
