# Normalization at a frame of three pair variables

Companion to [the ordinary comparison](Proof.md). Use (3)–(4) there with $F=\mathbb C^d$, $d=r+g\ge3$ fixed. The pair variables $q$ have $(i,v,j)=(2,0,0)$. They are three rows of forms of degree $d$ in dimension $d$. The auxiliary tensor is untouched throughout.

## 1. The assertion

Give pure sites of $U$ degree zero and one orders two and one, respectively, and all other sites order zero. For order at least $w'$ take the component of order exactly $w'$, called the leading component even if zero. Work in the free algebra including all sites.

**Normalization lemma.** At a suitable common frame $q^0$ we can obtain the following leading components of solutions to all the equations $A,D,B_U,B_V,C_U,C_V$. From the source residual space counted in $N$ at given $n,w$ we obtain a linear family with the same dimension even on specializing $q=q^0$. These components have order $w'=w+2g$, difference $R_b$, highest types $\sigma,\beta$ on $V,W$ and common site count and core and alphabet degrees bounded by $C_{r,g} M$. They lie in a core and $\mathrm{GL}(U)$ stable subspace $\mathcal L$ of leading components closed under every polynomial multiplier in $q$. At each final count the leading projection onto this subspace admits an equivariant section to actual solutions.

The proof uses two operations. First normalize the five families that kill $q$ exactly. Then impose $B_U$ by a full product of contractions on additional pure triples. Under $B_U$ each $q$ entry goes to positive order, which will give the module property.

## 2. Pivots at a frame

Choose the frame $q^0$ of degree-$d$ forms $q^0_{ab}$, $1\le a<b\le3$, spanning a balanced plane with projective stabilizer equal to the center in $\mathrm{SL}(F)$. Use [the balanced-plane lemma](../exterior-rectangle/Comparison.md#6-balanced-planes-of-forms) and [its complex stabilizer argument](../linear-sites/Proof.md#5-averaging-with-prescribed-values). The dimension condition holds since $3\le P_{d-1}$. Require also the open conditions
$$
        (l_{ab})\longmapsto\sum_{a<b} l_{ab} q^0_{ab}
                 \ \text{ injective on three linear forms},\qquad
        x\longmapsto(\partial_x q^0_{ab})_{a<b}
                 \ \text{ injective on }F .
$$
The first holds on three different pure powers. The second holds if the plane contains a Fermat form. Each condition is dense open on planes, is preserved by core changes, and can be imposed at the perturbation before balancing. In the formulas for contractions use the polynomial convention $q(z)=q(z^d)$ for a form on the symmetric power. Thus derivatives on pure directions give the stated multiplication or directional derivative maps up to nonzero scalar factors.

At the following site types select pivot coordinates. In each row of the table the count is per copy of the indicated $V,W$ letters. The choices on core and $U$ coordinates are identical over those letters, ensuring equivariance for $V,W$.

| $i$ | $v$ | $j$ | Number removed | Translation |
|---:|---:|---:|---:|---|
| 1 | 1 | 0 | 3 | $D$ |
| 2 | 1 | 0 | $d$ | $B_V$ |
| 2 | 0 | 1 | $d$ | $A$ |
| 3 | 0 | 1 | 3 | $C_U$ |
| 2 | 1 | 1 | 1 | $C_V$ |
| 3 | 0 | 0 | $3d$ | $B_U$ |

For each chosen translation the coefficient on its row is a matrix of pair entries. For $D$ one inserts a vector of $U$ next to each of the three possible single letters. Since $q^0$ is independent on the exterior square, all three parameters are detected. For $B_V$ the map is $l\mapsto(l q^0_{ab})_{a<b}$. The $A$ system is the directional derivative map. For $C_U$ the three omitted indices of a triple give the three independent rows. For $C_V$ use one nonzero entry. On pure triples the $B_U$ translation is the sum of the three linear forms times the complementary pair forms with the exterior signs. These tests give all the claimed ranks. Choose corresponding nonzero square minors. Write $P$ for the product of these determinants, taking a minor only once regardless of the number of later or deficit letters.

There are still enough nonpivot coordinates to embed the free residual factors from the source. For each $(i,v,j)$ the number of copies of $\bigwedge^v V\otimes\operatorname{Sym}^j W$ before deletions is
$$
                  \binom3i\binom{2t-3+i+v-j}{t-1}
$$
in dimension $t$, using zero for negative symmetric degree. All counts increase. In detail the pure triple difference is $Q_d-Q_r\ge3d$ since $Q_t=\binom{2t}{t+1}$, and $Q_3-Q_2=11$. The $C_U$ difference is $P_d-P_r\ge3$. For $D,C_V$ the difference is $3(P_d-P_r)$, for $B_V$ it is $3(Q_d-Q_r)$, and for $A$ it is $3(\binom{2d-2}{d-1}-\binom{2r-2}{r-1})\ge d$. The bounds follow directly by successive binomial ratios. Select the copies linearly, preserving both small alphabet actions, the indices and the parities. Embed the auxiliary by the coordinate inclusion. Multiply by $g$ copies of one pure empty entry. It commutes, and multiplication is injective in the ambient free algebra. Its effect is to change order from $w$ to $w'=w+2g$ and difference from $R_a$ to $R_b$.

## 3. Exact normalization of five families

The derivations preserve the filtration by order at least $w'$ because they do not decrease the order on generators. On pure entries the first five rows of the table act trivially. The last row maps pure triples to pairs, pairs to pure singles and pure singles to pure empty entries.

For now omit $B_U$. Use even translation parameters for $A,D$ and exterior odd parameters for $B_V,C_U,C_V$, multiplying odd operators by their parameters to use even exponential substitutions. The supercommutators in these five families are zero except for $[A,B_V]$ and $[D,C_U]$, which take values in the central $C_V$ family. This follows from replacing and differentiating a single letter, with odd contractions anticommuting. All five kill $q$ and $P$. Work after inverting $P$. As in [ordered normalization](../linear-sites/Slice.md#3-solving-the-equations), these substitutions compose in any fixed family order after modifying the final central parameters. All series are finite since each operator removes at least one occurrence of $V$ or $W$.

The first four pivot systems must be solved jointly. The first two systems involve one $V$ letter each, no $W$. No second operation among these five can act after removal of that letter. For each letter the translations of the selected entries therefore have a linear coefficient matrix of the form
$$
                      \begin{pmatrix}
                           P_1(q)&L\\ T&P_2(q)
                      \end{pmatrix}.
$$
Here $P_i(q)$ are the two chosen square matrices and $L,T$ are respectively matrices of odd pure singles and triples. Indeed contracting the later letter on a $D$ pivot leaves a single, and replacing the later letter on a $B_V$ pivot leaves a triple. The same statement holds for the next two systems with one $W$ letter, for $A,C_U$. Signs in the off-diagonal blocks are determined by the odd product rule and do not affect invertibility. Each diagonal block is invertible on the chart. The off-diagonal entries lie in the ideal generated by the **fixed finite set** of odd pure singles and triples. That ideal is nilpotent even with the other variables present. Hence the matrices are invertible by finite geometric expansion, and the denominators divide bounded powers of $P$ depending on $d$ alone. This treats every later or deficit index with the same inverse matrices.

Finally at the $C_V$ pivot, with one letter of each kind, the earlier substitutions give known corrections, of order at most two in the translation parameters. The change by the central parameter is the selected nonzero pair coordinate. Solve for it last. It does not alter the earlier pivot conditions. All five systems thus have unique parameters bringing every orbit to the chart of zero pivots. Substitution of these parameters in a polynomial gives a rational solution to the five families. Indeed composing with any of their formal translations before normalizing leaves the same final point by uniqueness and the composition rule, so all first derivatives vanish. This works over supercommutative coefficients, including independent exterior parameters, as the two odd blocks above were inverted over that algebra.

The operations preserve the order filtration, since the substituted coefficients have no negative order and no denominator outside the pair entries. The normalized value agrees with the input when those five sets of pivots are zero. It preserves $V,W$ types, total $U$ degree and site count before clearing. One way to see the degree statements is to use uniqueness under scalings of the sites, $U$, $V$ and $W$ separately. Each pivot set is homogeneous and the parameter spaces transform by the opposite translation weights. Likewise changes of basis on $V,W$ preserve the full sets of pivot conditions.

Each generator with $v$ later and $j$ deficit letters needs at most $v+j$ translation parameters. Each substituted parameter has denominator dividing $P^{C_d}$ for a fixed constant, by the two block inverses and the last scalar system. Thus multiplication by one common $P^{C_d(E+H)}$, increasing $C_d$ if necessary, clears the whole list. This adds $O_d(E+H)$ sites, preserves the difference, and keeps the order filtration. At $q^0$ and zero pivots the clearing is a common nonzero scalar.

## 4. Return to the full kernels

Write $\Theta$ for the exterior product of the $3d$ selected pure triple entries. Use $\mathcal B$ for the product in a fixed order of the $3d$ contractions $B_U$. If $f$ is one of the cleared solutions, put
$$
                               \mathcal B(\Theta f).               \tag{1}
$$
The first five families kill $\Theta$. Commuting them through $\mathcal B$ gives only $C_U$ and $B_V$ in addition to the original equations, which kill the input and anticommute with the other contractions. Thus (1) satisfies all six families. In particular the $B_U$ equations follow by anticommutation and square zero. The extra $3d$ sites contribute $9d$ letters in $U$ and the operators remove $3d$ of them. Hence the difference is unchanged. The sites and degrees at this stage are $O_{r,g}(M)$.

Specialize $q=q^0$, set all six pivot sets to zero, and take order $w'$. Each nonzero term must hit every factor of $\Theta$, since untouched triple pivots vanish. There are just enough contractions. The signed assignment is a determinant of the last pivot matrix up to common sign, times the evaluation of $f$. By Section 3 this gives the original independent embedded products times a common nonzero scalar, all in order $w'$. Since the extra pivot deletions preserve order, independence holds already on evaluating just the pairs.

For precision, let $\mathcal L$ be the image in order $w'$ of $\mathcal B$ applied to **all** polynomial solutions of the first five families of order at least $w'$, taking the required $V,W$ types and final difference. This includes the expressions from (1). The product $\mathcal B$ transforms by a character under core and first-row changes, so the image is stable. All its elements are leading components of actual solutions, and the leading map on the actual image splits equivariantly in each finite degree by complete reducibility. The later and deficit highest spaces are preserved.

For an arbitrary polynomial $Q(q)$ and any such input $z$, the first five families kill $Q$, and
$$
                  \mathcal B(Qz)\equiv Q\,\mathcal B(z)
                       \pmod{\text{order at least }w'+1}.
$$
Indeed the first $B_U$ acting on $Q$ introduces a pure single, of positive order. All later operations preserve the filtration, even if they hit that same factor. The equality holds without a restriction on the other variables. Hence $\mathcal L$ is closed under polynomial multiplication by pairs, as claimed. This proves the normalization lemma. $\square$
