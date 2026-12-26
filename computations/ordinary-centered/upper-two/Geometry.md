# Regularity on the full row group for larger alternating forms

Use the notation of [the proof](Proof.md#3-a-single-alternating-form-at-even-width). Here $f=4,n\ge3$, or $f=3,n\ge4$, or $f=n=3$ with nonconstant $\tau$. Put $k=2n$, $l=k-2$, $d=k-3$, and write $D=\det U$, $B=\bigwedge^{k-2}U$. The pure commuting target representation before twisting is
$$
                     (F\otimes B)\oplus(\operatorname{Sym}^3F\otimes D).
$$
Use the [determinant twist](../two-sided-window/Proof.md#3-recording-the-site-count) of exponent $d+1$ on the core at each site. Put $c_0=f(d+1)-d$. Thus at count $N$ and initial row degree $x$, the twisted core degree $e'$ satisfies $e'-x=c_0N+H-E$. The prescribed labels are $(\mu_f+(((d+1)b)^f),\gamma)$.

## 1. The stabilizer

As in the [source moment argument](../consecutive-window/Geometry.md#1-a-regular-preimage), positivity gives a unit vector with diagonal limiting core and row moments on
$$
                       B\oplus(\operatorname{Sym}^2T_0\otimes D).
$$
The two summands have masses $1-C,C>0$ by [the limiting counts](Proof.md#3-a-single-alternating-form-at-even-width). The second alone carries the full positive definite old core moment. Realize its padded core moment by a sum of pure cubes using the old diagonal moment and the added entry $C$, dividing these entries by three for the squared coefficients. The row factor remains the determinant. Put the first vector on the added variable alone. This gives the desired limiting core and row moments before twisting. Tensoring with a unit determinant vector gives the twisted moments.

The connected compact stabilizer has scalar core action, because a unitary infinitesimal core change preserving the cubic line is scalar by comparison of mixed terms and pure powers. In the first summand the alternating two-form under $B=D\otimes\bigwedge^2 U^*$ after fixing a volume must have full rank. Indeed a kernel direction would have row moment one in the two sectors together, contradicting $\tau_1<1$. In a unitary torus eigenbasis on $U$, let a Hermitian stabilizer direction have core value $z$ and row values $y_i$. Put $s_i=y_i+z$. The two types of weights are
$$
      c_0z+\sum_i s_i,\qquad c_0z+\sum_i s_i-s_j-s_m\quad(j<m).
$$
The first is zero by the cubic. All nonzero skew entries require $s_j+s_m=0$. Nonsingularity pairs opposite weight spaces perfectly, so $\sum_i s_i=0$, then $z=0$. Thus the stabilizer Lie algebra embeds in the symplectic algebra of the row form.

Choose a maximal torus and diagonalize the row moment in its weight spaces. The moment commutes with the stabilizer. In a basis of the row space, the deficit of the row moment from the identity is the one-particle density of the two-form, with the mass of the first summand included. This follows by dualizing the second exterior power and adding the determinant weight of both sectors. Equivalently for a skew coefficient matrix $A$ the deficit is $A^*A$ up to transposition according to the coordinate convention, as is seen by contracting each basis vector into the form. In particular, on the diagonal basis paired positions can be chosen to have the same row moment eigenvalue. To see this directly, the skew form pairs opposite torus characters. In each such pair of spaces use singular bases for the pairing matrix, since the two density blocks have the same nonzero singular squares. The zero-character space has even dimension.

## 2. The transverse count

For a nonzero Hermitian stabilizer direction write the $k$ row values as $\pm x_1,\ldots,\pm x_n$ with $x_i\ge0$. Let $p_+$ be the number of positive $x_i$ and let $J$ count unordered pairs of distinct positions whose values have positive sum. Then
$$
                      J\ge\binom{p_+}2+2p_+(n-p_+)>0 .
$$
There are $J$ negative weights in the exterior factor of the first summand. Per such weight the core complement to the occupied line supplies $f-1$ negative directions orthogonal to the complex infinitesimal orbit. Indeed row derivatives use only the occupied core line and core derivatives have weight zero for the stabilizer torus. The negative root count is at most $J+p_+$, since the symplectic Lie algebra identifies with a symmetric square by the skew pairing. The off-diagonal negative weights number $J$ by sign symmetry, and the diagonal ones $p_+$.

We need $(f-2)J>p_+$ for the strict [transverse criterion](../moment-padding/Padding.md#2-a-criterion-at-a-vector-with-symmetries), unless the root estimate can be improved. When $p_+<n$ the displayed bound already suffices. When $p_+=n$ it suffices at $f=4,n\ge3$ and at $f=3,n\ge4$. At $f=n=3$ equality requires $p_+=3$ and all $x_i$ equal, since unequal positive values give an additional positive sum of opposite signs. In that case the positive and negative row spaces each have dimension three. By Section 1 there are pairs of opposite values with matching row eigenvalues. Since $\tau$ is nonconstant, two such matched pairs have different row eigenvalues. The negative symmetric-square direction mixing these pairs takes positive positions to negative ones of a different moment eigenvalue. It does not commute with the row moment. Thus the stabilizer has strictly smaller negative dimension than $J+p_+$, which suffices.

The kernel of the twisted group is finite. A trivial action requires both factors scalar by the positive symmetric degrees and the intermediate exterior degree. Writing the scalars as $v,w$ on $F,U$, the conditions are $(vw)^2=1$, $v^{c_0}(vw)^k=1$. The transverse criterion now gives regularity at the desired pair.

## 3. Finite-order avoidance

For a finite-order core transformation with class dimension $D_F$, any one cubic eigenspace misses at least $D_F$ dimensions for $f=3,4$. Indeed when the largest eigenvalue multiplicity is $f-e$, the class has dimension at most $e(2f-e-1)$ and the [two cubic counts](../adjacent-window/Geometry.md#3-finite-symmetries-in-small-dimension) give loss at least
$$
                \max\left\{\binom{f-1}2+f,\
                         \left\lceil e f(f+3)/6\right\rceil\right\}
$$
for nonscalar core. Substitution gives the claim. A nonscalar core and scalar row action also lose at least one further coordinate in the linear sector.

For a nonscalar row action let $R$ count unequal unordered pairs of row eigenletters, so its class dimension is $2R$. The row exterior factor has the same eigenvalue multiplicities as the second exterior power, by duality up to scalar. Its loss $L_0$ outside any eigenspace obeys
$$
                              L_0\ge R-k/2.
$$
Indeed the number of ordered pairs, allowing equal indices, with a prescribed product is at most the sum of squared eigenvalue multiplicities by Cauchy–Schwarz. Divide by two for distinct unordered indices. Subtract from $\binom k2$ to get the bound.

We seek $fL_0>2R$. It is enough that $R>k$ at $f=4$ or $R>3k/2$ at $f=3$. When the largest multiplicity is $k-1$, $R=k-1$ and $L_0\ge k-2$, sufficient for both. Otherwise $R\ge2(k-2)$ by maximizing squared multiplicities under the cap $k-2$. This exceeds $k$ at $k\ge6$, enough for $f=4$, and exceeds $3k/2$ at $k>8$. At $k=8,R=12$ the multiplicities are six and two. The two mixed and unmixed groups give twelve mixed pairs and sixteen unmixed pairs, with no mixed pair sharing the eigenvalue of an unmixed one. Hence $L_0\ge12$ as required. For $f=3,k=6$ this leaves $R=8,9$ with multiplicities $(4,2),(4,1,1),(3,3)$. In the first case at most eight pairs have the same product. In the second at most seven do, since the six pairs within the large group can coincide in product only with the singleton pair. This suffices. In the last case the only way to lose just six coordinates is to keep exactly the nine cross pairs.

Each core eigenletter tests one row eigenspace. Thus outside the last exception, and also there if any core eigenletter loses more than six, the total codimension exceeds the dimension of the conjugacy class. For scalar pairs require both sectors nonzero. Countable avoidance of all these classes follows as in [the interpolation argument](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials).

In the exceptional equality case we need only exclude **unitary** stabilizers at the final regular dual point. Indeed the closed-orbit and norm argument of that proof forces any stabilizer of the pair, or any element fixing the first point and scaling the highest vector, to be unitary and of finite order. For a unitary exceptional element the two three-dimensional eigenspaces are orthogonal, and every surviving skew coordinate pairs these two spaces. Acting by opposite unit complex phases on them with core identity fixes all cross pairs and the top determinant. This gives a nontrivial continuous unitary stabilizer of the dual point itself, impossible by regularity. Thus one can perturb off the strict-codimension classes and restore the moment as there. The exceptional classes cause no extra stabilizer after restoration.

## 4. Comparing dimensions

For fixed residual count $s$ and initial degree $y$ as in [the equation construction](Lift.md#1-the-residual-space-and-the-list), let $N$ be the maximum free dimension at the prescribed later types excluding all pure sectors, with no initial or core constraint. The maximum ranges over the admissible $s,y$. In the source, fix these two numbers and the bounded exterior count, so the two pure commuting counts are determined. The size-$k$ sector contributes at most $O(a^{\binom f2-1})$. The size-$(k-2)$ sector contributes no further power when we impose the row highest label. Indeed regard a highest vector as a polynomial in one skew matrix with values in the other factors. It is a triangular eigenvector, hence determined by its value at one point on the [open triangular orbit](Alternating.md#1-the-source). Even after forgetting the core conditions the value has dimension at most $O(N a^{\binom f2-1})$. There are at most $O(a^2)$ pairs $s,y$. Thus
$$
                            S\le C_1 N a^{\binom f2+1}.
$$

Use the [fixed basis lift](Lift.md) on a maximizing residual without any additional pure old exterior inputs. For the kernel parity reserve all size-$(k-3)$ entries or omit one of them. The preliminary systems need only size-$(k-1)$ square entries in the reserved ideal. The final square minor is unchanged. The two choices change initial degree by the odd number $k-3$, and the scalar kernel has $v^{c_0}=1$ and $(vw)^2=1$, so the required parity is sufficient by the site equation. In this use of the lift we need no equivariance of the individual inputs under the row group. Take the whole group span in the projected module of the chosen order. Its degrees are $o(a)$, with $N$ vectors independent over the full pure commuting field by extraction on the free chart. The span has equivariant lifts since the degree and order conditions are group stable.

The regularity and finite-order conclusions above now give [the full interpolation bound](../two-sided-window/Proof.md#4-comparison-in-the-strict-case), using the true site equation with $c_0>0$ and products on the two pure sectors. It gives
$$
                       T\ge c_1 N a^{f\binom k2+\binom{f+2}3-2-f^2-k^2}.
$$
For $f=3,k=6$ the exponent is eight against four on the source. At $f=4,k=6$ it is twenty-six against seven. The target exponent increases in $k$ by $(f-2)k-1>0$. This proves the comparison. $\square$
