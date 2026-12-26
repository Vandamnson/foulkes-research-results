# A hook and two binary tests

We work at $b\ge18$ even with $1\le t\le3$, $N=b/2-1$ and $d=(2^{N-2},3,3)$. The last notation means $N-2$ twos followed by two threes. Let $D_0=x^d$.

**Coalesced lemma.** On weight $h$ of $\mathbb S_{(b,1^t)}U$, the map $P_{D_0,b}$ of [the main draft](Proof.md#2-a-projection-for-the-deficit-hook) is zero if some $d_i+h_i>b$. In every other weight it is injective. Different input weights have different output weights.

The zero assertion follows from the width of the target. For injectivity suppose $f(Y,Z)$ has weight $h$, $|h|=b+t$, all $d_i+h_i\le b$, and the projection of $A^df$ vanishes.

## 1. Extracting one tall determinant

Use the monomial factorial inner product. For an ordered subset $H$ of size $t+1$ write $[Y,Z]_H$ for the determinant on these columns and define
$$
 [\partial_Y,\partial_Z]_H f =
                    g_H Y^{h-\mathbf 1_H}.
$$
If a coordinate in $H$ has weight zero the derivative and $g_H$ are zero. The scalars $g_H$ determine $f$. Products $[Y,Z]_H Y^{h-\mathbf 1_H}$ span the hook space in this weight, and the displayed derivatives compute their pairings up to nonzero factorials. The spanning statement follows by taking all column substitutions of the standard highest product in matrix Cauchy and extracting weight $h$.

For an ordered set $K$ of $t+2$ positive-weight positions, let $\epsilon_i=(-1)^{p-1}$ for the position $p$ of $i$ in $K$. Unless otherwise indicated use increasing orders and induced orders on subsets. A duplicate first row in the determinant of differential operators gives
$$
                  \sum_{i\in K}\epsilon_i h_i g_{K\setminus i}=0 .      \tag{1}
$$
In particular it suffices to know all coordinates containing any one chosen positive position. For a coordinate missing that position apply (1) after adjoining it.

The target highest products have a tall determinant on $A,Y,Z$ and $b-1$ ordinary determinants on $A,Y$. All such products test the projection by the same spanning argument. Apply the differential operator of the tall determinant on $K$. Expanding in the $A$ row shows that the following sum must have zero binary invariant projection:
$$
          \sum_{i\in K} z_i\, A^{d-\varepsilon_i}
                             Y^{h-\mathbf 1_K+\varepsilon_i},
                \qquad z_i=\epsilon_i d_i g_{K\setminus i}.              \tag{2}
$$
Here $\varepsilon_i$ is the coordinate vector. There is no extra $h_i$ in $z_i$, since $g_H$ is the scalar coefficient of the differentiated monomial. Pairing the derivative with products of ordinary determinants is equivalent to pairing the original input with the full highest products. We may test (2) by any binary invariant functional on the column tensor product in the indicated multidegree, by [matrix Cauchy in two rows](../bounded-exceptions/Monomials.md#1-columns-and-projections).

If $K$ contains exactly one position $i$ with $h_i=0$, only the $i$ term in (2) is present. In that case no negative exponents are used. This observation also works with arbitrary first exponents $d_i$ when the tall determinant is forced to take its first entry at $i$.

## 2. Two scalar calculations

We use binary columns $(x,y)$ for monomials of first and second exponents $x,y$. An order-$j$ transvectant subtracts $(j,j)$ from the combined exponents. We use the [three-group reduction](../three-groups/Three.md#1-orders-on-three-columns) and the proof of its [projection criterion](../three-groups/Three.md#3-the-projection-criterion). We spell out the extensions to the lists needed here.

Consider first a binary word with both sums $W$, all first entries positive, and largest column degree at most $W$. Suppose any two first entries have sum at most $W/2$. A completely diagonal word is allowed only at even $W$. Order the columns by decreasing degree $n_i$.

* If the largest degree equals $W$, multiply the rest together and pair by full contraction. The same works for any subset of sum $W$.
* If $n_2+n_3>W$, the argument of [the last case of the criterion](../three-groups/Three.md#when-n_2n_3a) works with the pair bound above. In detail the first three degrees total more than $3W/2$ and their first entries total at most $3W/4$. Choose $s>3$ with $x_s>y_s$. For $c=n_2+n_3+n_s-W$ we have $c<x_2+x_3<y_2+y_3$. The first inequality follows from $y_1>W/2-x_1\ge x_s$. Also $n_2+n_s\le W$ by comparison with the disjoint pair $1,3$, so $n_2,n_3\ge c$. Couple $2,3$ at order $c$ if possible. Otherwise order $c-1$ is nonzero by the [adjacent-order lemma](../bounded-exceptions/Monomials.md#2-adjacent-orders), and the resulting column has more second than first letters. Order one with $s$ works. This reduces the subset of degree $W+c$ by $(c,c)$, allowing the final complementary contraction.
* If $n_2+n_3\le W$ and the positions after the first are not proportional, use the [greedy proof](../three-groups/Three.md#3-the-projection-criterion) verbatim, starting with the choice of a nonproportional pair. When the word is diagonal and $W$ even use its diagonal case. These steps use no size bound on the first entries once that pair has been chosen.

The only remaining issue is proportionality after the first position for a nondiagonal word with $n_1<W$. Apply these rules to the following two families.

**A. The missing position.** Take $W=b-1$ and first list $d-\varepsilon_i$ with second entry zero at $i$. The word cannot be diagonal since the first entry at $i$ is positive. The pair bound is clear. If all positions after the largest have a common ratio of second to first, it is positive since $n_1<W$. It is less than $3/2$ since $W\ge17$ and $x_1\le3$. A two remains after deletion of the largest, so the ratio is an integer or half-integer. Ratio one would make the whole word diagonal. At ratio $1/2$ all the remaining columns equal $(2,1)$. Their total degree is at least $3(W-3)/2\ge W+2$. Select them until reaching $W+2$ or more. The excess $c$ over $W$ is between two and four. There are at least seven selected columns, so they can be divided into three groups of degree at least $c$ each. The three-group reduction applies to these off-diagonal groups. Therefore the invariant projection is nonzero.

**B. A merged position.** Take $b\ge38$, a set $K$ of $t+2$ positions, and positive $h_i$ of sum $b+t$. Put
$$
    D=\sum_{i\in K}d_i-1,\qquad H=\sum_{i\in K}h_i-(t+1).
$$
For $e=0,1$ use the outside columns $(d_i,h_i)$, $i\notin K$, with one additional column $(D-e,H-e)$, and $W=b-1-e$. We have $4\le D-e\le11$, $H\ge1$, and at least $b/2-6\ge13$ outside columns. The merged degree is at most $W-2$ since the outside second sum is at least 13. Any outside degree is at most $W+3-12$. Any two first entries sum to at most $14\le W/2$.

Assume the word is nondiagonal or $W$ is even. For the proportional case the same ratio as above is positive and less than $3/2$ since $W\ge36$ and $x_1\le11$. A two remains after deletion of the largest. Again the only nondiagonal possibility is $1/2$. The remaining degree is $3(W-x_1)/2$. This is at least $W+2$ since $x_1\le11$ for $W\ge37$ and $x_1\le10$ for $W=36$. If the merged column remains take it first, then take columns $(2,1)$ to reach degree at least $W+2$. The excess is again two to four. The merged column, if used, has degree at most 15, so there are enough ordinary columns to make three groups each of degree at least four. The same reduction finishes the proof. Thus the second word ($e=1$) always works, and the first works whenever at least one outside column is off the diagonal.

## 3. Applying the tests

**A zero in $h$.** Fix a zero $i$. If some position has total degree $b$, insist that the coordinates $g_J$ tested contain that position. There is at most one such position since each would use at least $b-3$ second letters. By (1) these coordinates suffice. Otherwise take all $g_J$ supported on positive positions. Use $K=J\cup\{i\}$ in (2). The unique residual word has first list $d-\varepsilon_i$ and second list $h-\mathbf 1_J$. Its largest degree is at most $b-1$. Part A forces $g_J=0$.

**Full support.** Assume first $b\ge38$ and fix $K$ of size $t+2$. Multiplying the columns of $K$ in (2) leaves the merged column $(D,H)$ independent of $i$. Part B with $e=0$ gives
$$
             \sum_{i\in K}z_i=0
                   \quad\text{if any outside position is off the diagonal}.    \tag{3}
$$
Instead take order one between $j,k\in K$ before multiplying within $K$. With $n_j=d_j+h_j-1$ and $L=\sum_{i\in K}z_i$, the resulting coefficient is
$$
            (Ld_j-z_j)n_k-(Ld_k-z_k)n_j .
$$
The merged column now is $(D-1,H-1)$, so by Part B with $e=1$ all these expressions vanish. Summing the resulting proportionality gives
$$
                    z_j=L\left(d_j-\frac{D}{D+H}n_j\right).             \tag{4}
$$
Consequently every coordinate indexed by a face $K\setminus i$ vanishes if even one outside position is off the diagonal. If every outside position is diagonal then $D=H$, so (4) reads $z_j=L(d_j-h_j+1)/2$.

Let $F=\{j:h_j\ne d_j\}$. It is nonempty because $|h|=b+t$. Every $(t+1)$-subset missing any member of $F$ can be enlarged to $K$ still missing that member, so its coordinate is zero. Now take $K$ containing $F$. The $z_j$ for $j\in F$ vanish by the preceding sentence. For $j\notin F$ in this $K$ we have $z_j=L/2$. Relation (1) says
$$
                        \sum_{j\in K}(h_j/d_j)z_j=0 ,
$$
so all $z_j$ vanish. This also handles $K=F$ directly. Thus all coordinates are zero.

## 4. The shorter full-support lists

For $b=18,20,\ldots,36$ use the [finite binary tests](Endpoints.md#1-binary-words-on-a-tall-determinant). On all but 411 of the enumerated outside lists the preceding tests give (3) whenever needed and give (4) in every case. For those 411 the full equations from (1) and (2) force every $g_{K\setminus i}$ to vanish, except for two blocks at the single weight pattern
$$
           b=18,\quad t=3,\quad
           (d_i,h_i)_{i=1}^8=((2,1)^6,(3,1),(3,14)).
$$
In this pattern both exceptional blocks omit the position $(3,14)$. Every block containing that position has all faces zero, since outside it there is always an off-diagonal position and no exceptional block applies. Every face is contained in such a block, by adjoining that position if necessary. This proves the coalesced lemma. $\square$
