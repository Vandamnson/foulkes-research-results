# Separating a distinguished cubic with extra letters

Companion to [the transfer](Proof.md). All inner products come from orthonormal letters. Factors are labeled throughout the test, including factors of equal degree. Write $Z=\langle X,W_1,W_2,\ldots\rangle$ with any finite number of $W$ letters, and $F=\mathbb C Y\oplus Z$ with $Y$ ordered first. In a symmetric power, the degree in $Y$ counts its exponent.

## 1. Statement

Take $p-3$ old positions with sizes $i\ge2$. The space at an old position is $\operatorname{Sym}^{i-2}Z$. Put
$$
   L=\#\{i=2\},\qquad M=\#\{i=4\},\qquad
   B=\sum_{i\ne2,4}(i-2),
$$
where the counts and the sum are over positions. Fix a highest type $\kappa=(p-\delta,\beta)$ on $Z$, $\delta\ge0$, $E=|\beta|$, so $2M+B=p-\delta+E$. Assume
$$
                         L\ge E+B,\qquad M\ge 4E+5 .                      \tag{T}
$$

The output positions are the old positions and one distinguished position of size four. Write $j_*$ for that position. At each position of size $i$ use $\operatorname{Sym}^{i-1}F$. The desired output has highest type $(p,\kappa)$.

The following are the placements to be tested.

1. Put $Y^3$ at any one size-four position and multiply each of the other factors by $Y$, starting from any tensor on their old spaces. Call these the cubic placements.
2. Choose a position of size $h\ge5$. Put $Y^{h-1}$ there. Of the other positions, exactly $h-4$ have no $Y$ and all the rest have one $Y$. Arbitrary coefficients of the indicated degrees are allowed.

**Lemma.** For each nonzero old highest tensor $v$ of type $\kappa$, there is a highest test vector of type $(p,\kappa)$ whose inner product with the cubic placement of $v$ at $j_*$ is nonzero. It is orthogonal to all cubic placements at other positions and to every placement in item 2.

## 2. Extending column determinants

Model symmetric powers by polynomials in separate copies of the letters at each position. In this model the old highest space is spanned by products of column determinants. A column of height $s$ in $\kappa$ uses the first $s$ letters of $Z$ on $s$ distinct positions, alternating the assignments. Each position must occur its prescribed number of times. To see the spanning claim, first take ordinary tensor powers with the same total degree. The highest vectors are spanned by permutations of a tensor of exterior columns by Schur–Weyl duality. Multiply within each position. This is an equivariant surjection, hence onto the highest space by complete reducibility. A column repeating a position gives zero. This also covers zero degree at some positions.

Choose one product $P$ having nonzero inner product with $v$. Select all columns of height at least two, and every column meeting a position of size three or at least five. There are at most $E+B$ selected columns, since each column of height at least two uses a box below the first row. Assign each selected column a different old size-two position. These positions initially have degree zero. Enlarge the determinant of the column by adding its assigned position and placing $Y$ first on the alphabet. Let $Q$ be the product of the enlarged determinants. Write $c$ for the number of selected columns.

The assigned positions have now used their entire output degree one. If the term of $Q$ being read has $Y$ on all of them, expansion in those positions recovers, up to sign, precisely the selected part of $P$ times those $Y$ factors. In every other term at least one assigned position carries a letter of $Z$.

For a placement in item 2, the size-$h$ position occurs in $h-2$ distinct selected columns. For its output to be pure $Y$, all $h-2$ enlarged determinants would need to put their $Y$ there. This would force $h-2$ distinct assigned positions to carry no $Y$, while only $h-4$ are available. **Every multiple of $Q$ of the prescribed multidegree is therefore orthogonal to item 2.**

## 3. The remaining binary factors

At each unassigned old position let $d$ be the number of remaining unselected boxes there. They are all single-letter columns $X$, so the remaining output degree is $1+d$. We have $d\le2$, since every position of size at least five has $d=0$. Write $m,e,l$ for the counts of $d=2,1,0$ respectively, among these positions. An old size-four position loses any of its two boxes to selection only by meeting a column of height at least two. All such columns together have at most $2E$ boxes. The size-three positions have $d=0$ by selection. Thus
$$
             m\ge M-2E,\qquad e\le2E,\qquad m\ge e+5 .
$$
No assigned position can meet any original column. The remaining number of old boxes is $2m+e=p-\delta-c$, since each selected column used exactly one box of the first row. The remaining $Y$ count in the desired placement, including $j_*$, is $l+e+m+3=p-c$. Hence
$$
                                  l=m-3+\delta .
$$

Use [the two cubic tests](../five-transfer/Binary.md#1-two-cubic-tests) and [the quadratic and linear factors](../five-transfer/Binary.md#2-restoring-the-quadratic-and-linear-factors) at parameters $m,e,\delta$. They give a binary highest test $R$ on the remaining positions in order $Y,X$, of weight $(p-c,p-\delta-c)$. Indeed one can take the representing vector of the separating functional in that lemma on the indicated weight space. The test sees $Y$ at each linear position, $XY$ at each quadratic position, $X^2Y$ at each ordinary cubic and $Y^3$ at $j_*$. It gives zero when the pure cube is moved to any of the other residual cubics.

The product $QR$ is highest for $F$. The enlarged columns use initial segments starting at $Y$, and the binary highest test uses only $Y,X$. Their total weight is $(p,p-\delta,\beta)$. In a cubic placement all assigned positions carry $Y$. Thus only the terms of $Q$ putting every $Y$ in its assigned position can contribute. A pure cube at an old position meeting any selected column is impossible in this part, since it already contains an old letter. All other possible pure-cube positions are exactly the residual cubics.

For clarity, take the component of $QR$ at the prescribed separate $Y$ degrees. Matching a cubic placement requires the remaining binary test to have its specified $Y$ exponent at each position, hence also the unique complementary $X$ exponent. For an unwanted placement its coefficient is zero. For the desired placement the component is a nonzero multiple of $P$ with $Y$ inserted at each old position and the pure cube added at $j_*$. Multiplication by these fixed $Y$ powers preserves inner products on the old multidegree up to a common positive factor, by the factorial monomial norms. The pairing with the placement of $v$ is therefore nonzero. This proves the lemma. $\square$
