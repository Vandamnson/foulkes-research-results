# Varying the intermediate map in the ordinary Foulkes problem

Research note in characteristic zero. This note proves a rank formula and two bounds for it. The inequalities required for a uniform proof of ordinary Foulkes remain open. There is no bound on the number of boxes below the first row in the reduction.

The linear algebra belongs to the established theory of matrix spaces spanned by rank-one matrices. See Ivanyos, Karpinski, Qiao and Santha, [Generalized Wong sequences and their applications to Edmonds’ problems, Theorem 1](https://arxiv.org/pdf/1307.6429#page=3), for a general algorithm and singularity witnesses. Here Pieri multiplicity one supplies the rank-one choices explicitly. We give self-contained proofs to identify precisely which subspaces occur in the Foulkes comparison. No priority claim is made.

## 1. A map with a free choice at each preceding shape

Fix $1\le a<b$, work over $\mathbb C$ and take a letter space $V$ large enough for all partitions considered. Write $V_j=\operatorname{Sym}^j V$, $W=V_a$ and
\[
 B_j=\operatorname{Sym}^a V_j,\qquad S_j=\operatorname{Sym}^j W .
\]
Ordinary Foulkes asks for an equivariant injection $B_b\to S_b$. Consider the maps
\[
 B_b \ \xrightarrow{\delta}\ B_{b-1}\otimes W
       \ \xrightarrow{A\otimes 1}\ S_{b-1}\otimes W
       \ \xrightarrow{m}\ S_b .                                      \tag{1}
\]
Here $\delta$ extracts one letter from each of the $a$ donors, symmetrizes the extracted letters and leaves the remaining donors symmetric. The last arrow is multiplication. The middle linear map $A$ is any equivariant map $B_{b-1}\to S_{b-1}$. We impose no rank hypothesis on $A$.

The first arrow is injective. In donor coordinates $x_i$ and a new coordinate $u$, it is the product of the commuting operators $u\cdot\partial_{x_i}$. Process each donor once. In the Hermitian product with monomials orthogonal and squared norms equal to the exponent factorials, the adjoint is $x_i\cdot\partial_u$. Subtracting their squared norms on a fixed multidegree gives $(\deg_{x_i}-\deg_u)\|F\|^2$. At the indicated step the donor has degree $b$, the recipient at most $a-1$. Thus each factor is injective. The total construction is invariant under simultaneous permutation of the donors.

For any representation $H$ denote its Schur multiplicity space by $H[\lambda]=\operatorname{Hom}_{\mathrm{GL}(V)}(\mathbf S_\lambda V,H)$. Set $X=B_b[\lambda]$, $Y=S_b[\lambda]$ for $\lambda\vdash ab$. Let $\mathcal P$ consist of all $\nu$ such that $\lambda/\nu$ is a horizontal strip of size $a$. By Pieri there is exactly one transition from each such shape. Choosing a normalization on each transition gives
\[
 d_\nu:X\to B_{b-1}[\nu],\qquad
 m_\nu:S_{b-1}[\nu]\to Y .
\]
They are the components of $\delta,m$. By complete reducibility, (1) on the indicated multiplicity space ranges over
\[
                  F(A)=\sum_{\nu\in\mathcal P} m_\nu A_\nu d_\nu ,
                                                                    \tag{2}
\]
where $A_\nu$ are arbitrary independent rectangular matrices, including empty matrices when necessary.

For $J\subseteq\mathcal P$ put
\[
 X_J=\bigcap_{\nu\notin J}\ker d_\nu,\qquad
 Y_J=\sum_{\nu\in J}\operatorname{im}m_\nu .
\]
Thus $X_J$ is the part of the source supported entirely on $J$. The sum for $Y_J$ takes place inside a single target. In particular overlapping images count just once.

**Rank formula.** The best possible rank in (2) is
\[
        \dim X-\max_{J\subseteq\mathcal P}(\dim X_J-\dim Y_J).         \tag{3}
\]
A single $A$ realizes these maximum ranks for all $\lambda$ simultaneously. Consequently it would suffice for the unrestricted conjecture to show
\[
                    \dim X_J\le\dim Y_J\qquad(J\subseteq\mathcal P).   \tag{4}
\]

The full subset tests the original inequality because $m$ is onto. A violation at a proper subset could rule out (1) even when the ordinary inequality holds. Formula (3) is useful only together with a way to control the subsets. Section 4 gives bounds using the shapes and earlier multiplicities. Section 3 gives a version in which only canonical kernels are tested.

## 2. Proof of the rank formula

The upper bound follows by restricting $F$ to $X_J$. For equality work over the rational function field in all entries of all the matrices $A_\nu$. The dimensions of the constant spaces and their sums and intersections are unchanged. Write $F$ for the resulting generic matrix. Define
\[
       J=\{\nu:\operatorname{im}m_\nu\subseteq\operatorname{im}F\}.
\]
Then $Y_J\subseteq\operatorname{im}F$. We claim that
\[
                         F^{-1}(Y_J)=X_J .
\]
The inclusion from right to left is immediate. For the other one, take $x$ with rational function coordinates such that $Fx\in Y_J$. Differentiate this inclusion with respect to a single matrix entry in $A_\nu$. The derivative of $Fx$ lies in $Y_J$ because it is defined by constant linear equations. The term $F(\partial x)$ lies in the image of $F$. Hence
\[
                  m_\nu E\,d_\nu x\in\operatorname{im}F
\]
for every matrix unit $E$ in that block. If $d_\nu x\ne0$ these vectors span $\operatorname{im}m_\nu$, so $\nu\in J$. This proves the claim including the case $\operatorname{im}m_\nu=0$.

The preimage has dimension $\dim\ker F+\dim Y_J$, so this $J$ attains the upper bound. A nonzero minor for each generic rank is a nonzero polynomial in the same parameters, even when several $\lambda$ use the same $A_\nu$. Their finite product is nonzero. Over the infinite base field there is a simultaneous specialization avoiding its zero locus. This proves (3).

A useful variant follows from the same argument. The function $J\mapsto \dim X_J-\dim Y_J$ is supermodular. Indeed $X_J\cap X_H=X_{J\cap H}$ and $X_J+X_H\subseteq X_{J\cup H}$, while $Y_J+Y_H=Y_{J\cup H}$ and $Y_{J\cap H}\subseteq Y_J\cap Y_H$. In particular the maximizing sets are closed under union and intersection.

## 3. Restriction to the canonical defects

Let $C_j:B_j\to S_j$ denote the canonical transversal map with tensor averages. Set
\[
               K_j=\ker C_j,\qquad I_j=\ker C_j^* .
\]
The latter is the subspace of degree-$j$ equations vanishing on products of $a$ linear forms, since the adjoint evaluates on those products. Hence $m(I_{b-1}\otimes W)\subseteq I_b$. Use the natural tensor products, so $m^*$ is the inclusion separating the last symmetric factor. Regrouping the last transversal first gives
\[
             (C_{b-1}\otimes 1)\delta=m^*C_b
\]
with normalized $\delta$. Indeed the separated output factor contains one letter of each donor. The remaining $b-1$ transversal groups give exactly $C_{b-1}$. This is the one-column version of the extraction in the project note *Two maps for Foulkes and the equations that can defeat both*. It follows that $\delta(K_b)\subseteq K_{b-1}\otimes W$. No injectivity of the canonical map has been assumed.

Use $X=K_b[\lambda]$ and $Y=I_b[\lambda]$ instead in (2), with predecessor spaces $K_{b-1}[\nu]$ and $I_{b-1}[\nu]$. Restrict the two outer arrows correspondingly. The rank formula applies verbatim. Extend the chosen maps by zero on $K_{b-1}^\perp$ and apply the new term to the projection onto $K_b$ only. Adding this term to $C_b$ puts the two images in orthogonal summands, so the residual nullity is exactly the maximum in (3).

In this version the full set asks whether $I_{b-1} W$ alone provides enough copies. New generators of $I_b$ are not used. At the adjacent step $b=a+1$, $K_a=I_a$ since the square canonical map is self-adjoint. Write $E_\nu=K_a[\nu]$ and $E_J=\bigoplus_{\nu\in J} E_\nu$. Within $\bigoplus_\nu E_\nu$ write $D$ for the lifted image of $K_b[\lambda]$ and $U$ for the kernel of multiplication. Condition (4) now reads
\[
            \dim(D\cap E_J)+\dim(U\cap E_J)\le\dim E_J
                                \quad\text{for every }J.             \tag{5}
\]
The fixed identity choice would require $D\cap U=0$. Condition (5) permits an intersection. For example, with two one-dimensional blocks and $D=U=\langle(1,1)\rangle$, (5) holds and changing the sign on one block separates the lines. This is a linear algebra illustration. No common kernel for the two original Foulkes maps is inferred.

## 4. Bounds on the two sides of a subset

The following bounds apply to both versions. Write $k_\nu,i_\nu$ for the two predecessor multiplicities being used. Define the content sum $c(\eta)=\sum_{(r,s)\in\eta}(s-r)$ and
\[
              g_\nu=a^2(b-1)-c(\lambda)+c(\nu)+\binom a2 .
\]
These numbers are nonnegative for all contributing predecessors. They measure the action of the sum of $1-\tau$ over transpositions exchanging a letter of the final $W$ with an earlier one. Call this positive operator $G$.

Here is the scalar calculation. On $d$ tensor positions the sum of all transpositions is the action of $(\sum E_{ij}E_{ji}-d\dim V)/2$, with $E_{ij}$ the total letter operators. Expanding gives one transposition for each ordered pair of distinct positions before division by two, and the diagonal terms give $d\dim V$. On a highest vector of shape $\eta$, commuting each raising operator to the right gives eigenvalue $\sum_i \eta_i(\eta_i+1-2i)/2=c(\eta)$ for the transposition sum. Subtract the contributions within the two tensor groups to obtain the displayed value of $G$.

**Source bound.** Put $M=a(a-1)(b+1)$. Every $x\in X_J$ satisfies
\[
           \sum_{\nu\in J}(g_\nu-M)\|d_\nu x\|^2\le0                 \tag{6}
\]
with isometric Pieri identifications. Indeed, in the lift one may process any chosen donor last. Immediately before that transfer the two degrees are $b,a-1$. Immediately after it they are $b-1,a$. By Pieri their two-row index $j$ after transfer is at most $a-1$. On the two-row shape $(a+b-1-j,j)$ the corresponding pair contribution to $G$ is $j(a+b-j)$, at most $(a-1)(b+1)$. Sum the estimates for the $a$ donors. This proves (6). In particular projection to the blocks with $g_\nu\le M$ is injective on the lifted image. It gives
\[
                     \dim X_J\le\sum_{\nu\in J,\ g_\nu\le M} k_\nu. \tag{7}
\]

**Target bound.** In $S_{b-1}\otimes W$ put $Q=m^*m$, the orthogonal projection to full symmetry. Then
\[
                     Q\ \ge\ 1-G/(ab)                              \tag{8}
\]
as Hermitian forms. To see it, interchange one previous group of $a$ letters with the last group. On type $(2a-j,j)$ this interchange has eigenvalue $(-1)^j$, as seen on a highest vector with $j$ bracket factors. The corresponding contribution to $G$ is $j(2a+1-j)$. It is at least $2a$ for every odd $j$. Thus one minus the interchange is bounded by this contribution divided by $a$. The sum of one minus the interchanges, compressed to symmetry in the first $b-1$ groups, is $b(1-Q)$ by averaging over the possible positions of the last group. This proves (8).

The multiplication map is injective on the blocks with $g_\nu<ab$. In particular
\[
                     \dim Y_J\ge\sum_{\nu\in J,\ g_\nu<ab} i_\nu .  \tag{9}
\]
There is one further elementary bound. If $\nu_0=(\lambda_1-a,\lambda_2,\ldots)$ is a partition and belongs to $J$, then $\dim Y_J\ge i_{\nu_0}$. Indeed this transition multiplies a highest vector by the pure first-letter generator in a polynomial ring. The images from (9) and this last argument may overlap, so the two bounds should be combined by a maximum.

For instance, if every source predecessor with $g_\nu\le M$ has $g_\nu<ab$ and $k_\nu\le i_\nu$, both inequalities being required only for $k_\nu>0$, then (4) follows for every subset. In general (7) leaves a range of costs above the cutoff in (9). Controlling the dimensions there is an open step. The bounds impose no condition on the first row, but they do not presently yield a uniform comparison.

## 5. A test on actual multiplicity spaces

The [worked calculation](example.py) uses $a=4,b=5,\lambda=(12,6,2)$ in the full version of (1). The three multiplicity spaces have dimensions $3,14,4$. The middle space is the same on the two sides of $A$ since $b-1=a$. Its ten predecessor types include four of multiplicity two. The [transcript](example.txt) reports all 1,024 subsets grouped by size. For this example no set of six or fewer predecessors supports a nonzero source vector. Every nonempty subset has positive slack. Here the identity choice also has rank three, so this example checks the formulation without demonstrating any improvement over that choice.

The program uses commutative monomials in symmetric generators. It takes the joint kernel of the two simple raising operators on the requested weight. The predecessor spaces are separated by the cross-transposition eigenvalue $a^2(b-1)-g_\nu$, which distinguishes all candidate shapes in this example. Eigenvalue collisions would require additional operators in general. The support dimension is computed by intersecting two column spaces. The target dimension uses the actual multiplication columns. All ranks are over the rationals by integer row operations.

## 6. Finding the best rank without listing the subsets

There is a constructive second proof of (3). It also identifies a necessary condition on any obstruction to (1). Expand (2) into independent rank-one choices $u_i f_i$, where $u_i$ is a column of $m_\nu$ and $f_i$ a row of $d_\nu$. Use every pairing of a row and a column in the same block. If a block has rows but no columns include a dummy zero column to record those rows.

Start with any current map $F$ in the family. Use one vertex for each rank-one choice.

* Start at every vertex whose row is nonzero on $\ker F$.
* Stop successfully at a vertex with $u_i\notin\operatorname{im}F$.
* Otherwise choose $x_i$ with $F x_i=u_i$. Draw arrows to all vertices $j$ with $f_j(x_i)\ne0$.

Use a shortest path from any start to any successful stop if one exists. An arbitrary preimage is sufficient. Two choices differ by an element of $\ker F$, so only arrows to starts could be changed.

**No path.** Take $J$ to consist of the blocks of all reached vertices. If one vertex of a block is reached, every column in that block occurs at a reached vertex by the availability of all pairings with the same row. Thus $Y_J\subseteq\operatorname{im} F$. Moreover $F^{-1}Y_J$ is spanned by $\ker F$ and the chosen preimages at reached vertices. All rows outside $J$ vanish on these vectors. Therefore $F^{-1}Y_J\subseteq X_J$. The reverse inclusion follows from (2). The equality $\dim X_J-\dim Y_J=\dim\ker F$ certifies optimality, and identifies a failing subset if the kernel is nonzero.

**A path.** Number its vertices $1,\ldots,h$ in order. Choose a linear section $H$ of $F$ on its image and put $A=\sum_{i=1}^h u_i f_i$. The first $h-1$ columns belong to the image, and $f_{i+1}(H u_i)\ne0$. By minimality $f_j$ vanishes on $\ker F$ for $j>1$, and $f_j(H u_i)=0$ for $j>i+1$.

We show $F+tA$ has larger rank for generic $t$. Split the domain as $\operatorname{im} H\oplus\ker F$ and the target as $\operatorname{im} F$ and a complement. Extend $H$ by zero on the complement and let $\pi$ be projection to the cokernel. Over formal power series the first block of $F+tA$ remains invertible. Eliminating it gives on $\ker F$ the Schur complement
\[
            \sum_{l\ge1}(-1)^{l-1}t^l\,
                         \pi A(HA)^{l-1}\big|_{\ker F}.
\]
Indeed the correction into $\operatorname{im}H$ to cancel the image component at a vector $v\in\ker F$ is $\sum_{i\ge1}(-tHA)^i v$. To contribute to the cokernel a word must begin at 1 and reach $h$. It can increase its index by at most one per step. The coefficient in degree $h$ is therefore
\[
         (-1)^{h-1}\pi u_h
             \bigg(\prod_{i=1}^{h-1}f_{i+1}(H u_i)\bigg)
                         f_1\big|_{\ker F},
\]
which is nonzero. This proves the augmentation. For $s=\operatorname{rank}F$ at least one minor of size $s+1$ is a nonzero polynomial of degree at most $s+1$. Testing $t=1,\ldots,s+2$ suffices.

Starting with zero, at most $\dim X$ increases are needed. This gives an algorithm polynomial in the dimensions of the supplied matrices in the arithmetic operation model. It says nothing about polynomial complexity in $a,b$ or the cost of constructing those matrices. When run separately on labels, its successful choices can differ. The simultaneous specialization argument of Section 2 still applies.

The [path implementation](augment.py) reaches the same rank three in the Pieri example without enumerating the subsets. It also [checks a path of length three and a failing subset](augment.txt) in two elementary matrix examples. For the latter the demand is two and the supply is one, even though the union of all images spans a three-dimensional target.

The open task is to use the representation theory of the two outer arrows to rule out a deficient reached set or find an independent source of copies for it. The numerical example does not do this. In fact all its costs $g_\nu$ are at least $32$ while $ab=20$, so (9) by itself would give nothing there.
