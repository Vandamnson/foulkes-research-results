# Review of the three-correction calculation

Internal review of 23 December 2026. The argument and its dependencies await independent mathematical review. Formal verification has not been attempted here.

## Structural checks

1. At an internal drop of size three the allowed $h$ are consecutive. The size test keeps a final interval of them. This explains why the earlier [two-correction theorem](../binary-incidence/Incidence.md#1-the-ordinary-comparison) handles every case in the statement with fewer than three retained entries.
2. The [restriction sequence](Triples.md#2-families-of-binary-representations) uses the *last* variable for contraction and the *first* for restriction. The resulting two operations agree in either order whenever both can be taken. For order one both composites are zero when they would require a second variable. At $J=c-K+1$ the source in (3) can still be nonzero, but its kernel is zero. At $J=0$ the first arrow is the identity. All nonzero line degrees are checked for $s>a$ as well as $s\le a$.
3. In [Lemma 3](Triples.md#3-restrictions-on-maps) contraction detects a nonzero output with at least one free argument. At the first possible target order there is no such argument, and binary equivariance fixes the space of possible maps. For the exceptional case in part 3 the witness is alternating and has the required degrees. After division its terms with exactly one second coordinate among $X,Y$ give the two summands $2(c-2)$ and $-(D_0-2)$ in (4). A possible matrix would have to kill the result on every input multiplicity vector. The [map checks](maps.txt) cover 357 witness coefficients and 20,349 full character identities for (3). They do not test a particular choice of shear multiplicity matrix.
4. The [outer complexes](Triples.md#4-the-filtered-outer-cohomology) are used on the entire retained shear row for all site counts, before imposing incidence. This makes all contraction orders available. For a representative with $J$ exterior variables the increment starts on exactly $m=s-J$ symmetric sites. Contracting a free exterior variable changes $s$ and $J$ together and preserves the increment. Coefficient multiplication and contraction are each natural separately. No argument requires identifying them with commuting operators.
5. The [second differential](Triples.md#5-the-second-differential) has only its two end entries available. Vanishing from the source subobject to the target quotient uses the strict comparison $3<5$. The snake map is needed even after these diagonal maps have been described. Splittings in (11) use complements in constant multiplicity spaces after the matrices are fixed. They do not presume that the short exact sequences in (9) split naturally. The sole remaining snake component uses order three and can yield order four in its kernel and cokernel. Neither source nor target of that component has used two orders. This proves $t\le2$.
6. In [the incidence step](Triples.md#6-incidence-after-the-outer-calculation), the higher vanishing for the families passes through filtrations by exact sequences on the required highest multiplicities. The two possible incidence columns cannot support a differential from page two on. The degree-one contribution from outer degree $-1$ enters (14) with positive sign. The incidence functor need not be exact on the outer cohomology.
7. The [last sum](Triples.md#7-the-comparison-for-each-family) requires the same copies at every $s$ for each family. This is why the contraction and coefficient conditions on the matrices matter. The initial sign is positive even in the borderline case $R=0$ where $v=1$ and $t=2$. In that case the subset series cancels all but the first $K$ exponents. For $R>0$ the marked-part comparison applies since $M\ge L\ge9>K-1$.

## Numerical rank bounds

For the second differential at $m$ let $S_0',T_0'$ denote the original endpoint multiplicities at $(0,m),(2,m+1)$. In [bounds.py](bounds.py) they are called S and T within the local calculation. Let $A,B'$ be the ranks of the first matrices out of $(0,m),(1,m)$ and let $f,g,h'$ be the ranks for the two induced matrices and the snake matrix. Writing $D_m,D_{m+1}$ for the two middle multiplicities, the program uses
$$
 \begin{gathered}
 0\le A\le\min(S_0',D_{m+1}),\qquad 0\le B'\le\min(D_m,T_0'),\\
 0\le f\le\min(S_0',T_0'-B'),\quad
 0\le g\le\min(S_0'-A,T_0'),\quad 0\le h'\le\min(f,g).
 \end{gathered}
$$
The middle copies at $m,m+1$ occur in different local sums through the kernel and cokernel of (9). They are counted once each. For a lower bound the program minimizes over these constraints. They allow choices that could fail other compatibility conditions.

For large dimensions the objective is linear in the five ranks. At fixed $h'$ the choices of $(A,g)$ and $(B',f)$ separate. For $A$ take either zero or $\min(D_{m+1},S_0'-g)$, and likewise for $B'$. Thus only endpoints and the breakpoints $S_0'-D_{m+1}$ and $T_0'-D_m$ within the permitted interval are needed for $g,f$. Between consecutive breakpoints and the two global endpoints, the optimum is attained for some endpoint value of $h'$ because every candidate objective there is affine in $h'$. All endpoints are integers. [bookkeeping.py](bookkeeping.py) checks this shortcut for 1,024 objectives and checks 88,939 signed identities at individual exterior orders.

The [interaction tests](bounds.txt) compare the minimum with the actual difference in 12 cases in which the separate expressions exceed that difference. The [larger tests](large.txt) use $\nu=(7^v,4^{15-v})$ and include $B>a$. These checks do not determine the actual differentials. They support the bookkeeping and the stated lower bounds.
