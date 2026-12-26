# Separating a cubic among arbitrary degrees

Companion to [the fixed-interval comparison](Proof.md). Use the ordered core $F=\mathbb C Y\oplus Z$ with $Z=\langle X,W_1,\ldots\rangle$ of any finite positive dimension. Take an old highest tensor $v\ne0$ of type $\kappa=(p-\delta,\beta)$ in
$$
                      \bigotimes_{i=1}^{p-3}\operatorname{Sym}^{d_i} Z ,
       \qquad d_i\ge0,\qquad E=|\beta|,\qquad \delta\ge0 .
$$
Thus $\sum_i d_i=p-\delta+E$. Put $N_2=\#\{i:d_i\ge2\}$.

Add a position $*$ of degree three and increase the old output degrees to $d_i+1$, now on $F$. Consider the following tensors.

* The desired tensor has $Y^3$ at $*$ and is obtained by multiplying by $Y$ once at every position of $v$.
* The other tensors have pure $Y^{d_i+1}$ at some old position $i$ with $d_i\ge2$. Exactly $d_i-2$ of the remaining positions (including $*$ among the candidates) have no $Y$ and the others have one $Y$. Coefficients in the complementary letters are arbitrary.

**Lemma.** If $N_2\ge2E+6$ then a highest vector of type $(p,\kappa)$ has nonzero inner product with the desired tensor and zero inner product with all the other tensors.

This extends the [earlier test](../tail-transfer/Test.md) by leaving two boxes at old positions of arbitrarily large degree. In particular the number of positions of degree exactly two can be zero.

## 1. Choosing columns

By [column spanning](../tail-transfer/Test.md#2-extending-column-determinants) choose a product $P$ of column determinants of shape $\kappa$ on the labeled positions with nonzero inner product with $v$. A column uses distinct positions and the initial letters of $Z$ up to its height. Select all columns of height at least two. At each position retaining more than two boxes in unselected columns, select all but two of those remaining boxes. They are single-box columns. If $c$ columns have been selected, then
$$
           c\le E+\sum_i(d_i-2)_+ .
$$
The number of initially empty old positions is
$$
       N_0=\sum_i(d_i-1)_++\delta-3-E,\qquad
       N_0-c\ge N_2+\delta-3-2E\ge 3 .
$$
Give each selected column its own initially empty position. Enlarge each such determinant with that position and the new first letter $Y$. Write $Q$ for the product of the enlarged determinants. The assigned positions now have their full degree one. Each term of an enlarged determinant has precisely one $Y$.

## 2. The binary test

At each unassigned old position the number of boxes left is zero, one or two. Write $l,e,M$ for the corresponding numbers of positions. At most $2E$ old boxes lie in columns of height at least two, so $M\ge N_2-2E\ge6$. Counting remaining $X$ and $Y$ degrees separately gives
$$
                     2M+e=p-\delta-c,\qquad l+e+M+3=p-c ,
                     \qquad l=M-3+\delta .
$$
Use a binary highest test $R$ on the unassigned positions and $*$, with output degrees one, two or three. It has weight $(p-c,p-\delta-c)$ and selects the word with $Y,XY,X^2Y$ on the respective groups of old positions and $Y^3$ at $*$. It pairs to zero if the pure cube moves to any other residual cubic, exchanging with $X^2Y$.

Indeed pair off all but $e\bmod 2$ quadratic positions. On each pair $i,j$ use $(Y_i X_j-X_i Y_j)^2$, whose coefficient on $X_iY_i X_jY_j$ is $-2$. On the other positions use the [binary cubic test](../five-transfer/Binary.md#1-two-cubic-tests) with $M\ge(e\bmod 2)+5$ and $l=M-3+\delta$. The representing vector of the functional can be taken highest because it is on the isotypic component with difference $\delta$ and on its weight of $Y$-excess $\delta$. These factors give the stated $R$.

## 3. The equality in the count of missing letters

The product $QR$ is highest of type $(p,\kappa)$ since every enlarged column starts with $Y$ and $R$ uses only $Y,X$. For the desired placement, the separate $Y$ counts require all assigned positions to carry $Y$. Expanding the enlarged determinants there recovers precisely their old columns, up to sign. The binary coefficient then gives a nonzero multiple of $P$ with the prescribed insertions. Thus the pairing is nonzero by the factorial monomial norms at fixed multidegrees.

Suppose a term could pair with another placement, pure at $i$. Every selected column meeting $i$ must put its $Y$ there. Hence every such column forces a distinct assigned position to have no $Y$. There are at least $d_i-2$ such columns, while exactly $d_i-2$ positions have no $Y$. Equality is necessary.

In that case $i$ has exactly two unselected boxes and is a residual cubic. All missing letters are accounted for at assigned positions. Every other selected column has $Y$ on its assigned position. Hence the residual binary word must have $Y^3$ at $i$, one $Y$ at $*$, and one $Y$ at every other unassigned position. Its coefficient in $R$ vanishes. This argument works for each contributing term of $Q$ separately, including $d_i=2$. It proves the lemma. $\square$
