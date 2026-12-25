# Replacing two exterior squares by an exterior fourth power

Companion to [the ordinary comparison](Proof.md). All representations are over $\mathbb C$. We need a degree saving in a polynomial ring with a fixed number of copies of $\bigwedge^2Y$. The dimension of $Y$ may be arbitrary.

## 1. A small list of products

Fix $A\ge3$ and write
$$
                R=\operatorname{Sym}(\mathbb C^A\otimes\bigwedge^2 Y).
$$
A point is a tuple of two-forms $\omega_i\in\bigwedge^2Y^*$ for $1\le i\le A$. Use the following list of polynomial maps to $\bigwedge^4Y^*$.
$$
 \omega_i\wedge\omega_i,\qquad
   \sum_{i<j,\ i+j=h}i^u\,\omega_i\wedge\omega_j
                 \quad(3\le h\le2A-1,\quad u=0,1,2).                \tag{1}
$$
Use all the coordinate functions of these maps to generate an ideal $I$ in $R$. The number of maps is $B=7A-9$. They commute with change of basis in $Y$. In particular their coordinates are an image of $\mathbb C^B\otimes\bigwedge^4Y$ in degree two.

**Lemma 1.** At every common zero of (1), all products $\omega_i\wedge\omega_j$ vanish.

Restrict to any four-dimensional subspace of $Y$ and identify the top forms there with scalars. The symmetric matrix $M$ of the products has rank at most six by factorization through the second exterior power. Its diagonal is zero. If it is nonzero take the least $h$ with a nonzero entry on $i+j=h$. In the strictly upper triangle at least four entries there are nonzero, since the first three moment equations in (1) are a Vandermonde test on any set of at most three indices. Counting reflections gives at least eight nonzero entries on the whole line. Take their rows in increasing order and the corresponding columns in decreasing order. This square submatrix is triangular with nonzero diagonal, a contradiction. The restrictions therefore vanish on every four-dimensional subspace, which suffices. For $\dim Y<4$ the conclusion holds directly. $\square$

The zero set has a useful description. Every nonzero $\omega_i$ is decomposable by its self-product, for instance by skew normal form. The supporting two-planes meet pairwise. Either all have a common line or all lie in a common space of dimension at most three. Indeed take two distinct planes, with intersection a line and sum a three-space. Any further plane avoiding the line is spanned by its intersections with these two, so lies in their sum. If one such plane exists, every plane containing the line must also lie in that sum to meet it. The cases of a single plane or all zeros are included.

## 2. The quotient in any dimension

For a partition $\nu$ put $H_3(\nu)=\sum_{i>3}\nu_i$.

**Lemma 2.** There is a constant $C_A$ such that each $\mathbb S_\nu Y$ occurring in $(R/I)_m$ satisfies
$$
                      \nu_1\ge m-C_A
                     \qquad\text{or}\qquad H_3(\nu)\le C_A .        \tag{2}
$$
The same constant works for every dimension and every $m$.

First work in one fixed dimension. Let $J=\sqrt I$. The reduced coordinate algebra $R/J$ embeds by restriction in the direct sum of the two function spaces obtained from the preceding description.

* In the common-line family substitute $\omega_i=v\wedge w_i$. In degree $m$ this is polynomial of degree $m$ in $v$. The factor $\operatorname{Sym}^mY$ forces $\nu_1\ge m$ by Pieri.
* In the other family use three covectors $v_1,v_2,v_3$ and arbitrary scalar combinations of their pair products. The image is polynomial on three copies of $Y^*$ with extra scalar parameters. By matrix Cauchy $\ell(\nu)\le3$.

These substitutions cover the zero set. Their joint kernel is $J$ by the Nullstellensatz. To pass to the possibly nonreduced quotient use $J^q\subseteq I$ for some $q$, by finite generation. For each $0\le j<q$ the module $J^j/J^{j+1}$ over $R/J$ is generated in bounded degree. Take homogeneous generators and their full linear group spans. If one has degree $u$, its span has polynomial weight size $2u$. Tensoring it with degree $m-u$ of $R/J$ gives only partitions obtained by adding $2u$ boxes to a partition there. Thus either the first row is at least $m-u$ or the tail after row three has size at most $2u$. The layers of $R/I$ are quotients of these modules, proving (2) in fixed dimension.

It suffices to take the bound in dimension $2A$. To see this, use just the self-products in (1). For each copy the quotient by these Plücker quadrics in degree $n$ is a quotient of $\mathbb S_{(n,n)} Y$. Here are details of the length assertion. The quadrics straighten products of brackets $[ij]$ with $i<j$ to products whose top and bottom indices are both weakly increasing. In fact after sorting by top index, an inverted pair $[i l][j k]$, $i<j<k<l$, is replaced by terms $[i k][j l]$ and $[i j][k l]$ up to signs. This either increases the sorted top list lexicographically or preserves it and decreases the number of inversions below. Equal tops may be sorted freely. The resulting standard products are independent upon substitution of the two-row minors of a generic matrix, by their distinct diagonal leading terms. In the matrix algebra these minors have row type $(n,n)$, so the assertion follows by Cauchy. Tensoring the $A$ copies bounds all lengths in $R/I$ by $2A$ by the Littlewood–Richardson rule.

In larger dimension a highest vector of length at most $2A$ uses only the initial $2A$ letters, by its weight. It has a representative of that weight there. Setting later letters to zero is a retraction onto the small quotient since (1) projects to precisely the smaller list of coordinates. The nonzero highest vector therefore survives. Conversely a highest vector in a smaller dimension extends by the inclusion, split by the same retraction, and is still highest as the extra letters are absent. This proves uniformity. $\square$

### Why the bounded error is present

In fact the quotient need not be reduced. Take $A=8$ and $\dim Y=4$. Identify the top forms with scalars, and let $M$ be the matrix from Lemma 1. Its 36 independent symmetric entries are linearly independent polynomials, by their multidegrees in the eight colors and nonvanishing. On every line $i+j=h$ with fewer than four positions above the diagonal, the moments eliminate all entries. On $i+j=9$ they leave the upper entries proportional to $(1,-3,3,-1)$. Thus degree two in $R/I$ has one surviving copy of $\bigwedge^4Y$ from these products. Its first part is one and its tail after row three has size one. Neither alternative of (2) with zero error applies.

If $v$ is the class of $M_{1,8}$, then modulo $I$ the whole matrix is this anti-diagonal pattern times $v$. Since the Gram factorization is polynomial, all its seven-row minors vanish identically. A minor taking seven matching rows and columns of the pattern gives $v^7=0$, although $v\ne0$. The bounded layers in the proof of Lemma 2 account for such elements.

## 3. A multiplicity-preserving estimate

For every $n$ there is a $\mathrm{GL}(Y)$-equivariant inclusion
$$
 R_n\ \hookrightarrow\
   \bigoplus_{0\le k\le n/2}
      (R/I)_{n-2k}\otimes
               \operatorname{Sym}^k(\mathbb C^B\otimes\bigwedge^4Y).
                                                                    \tag{3}
$$
Indeed the degree-$n$ layer of $I^k/I^{k+1}$ is a quotient of the indicated tensor product by multiplication using (1). These layers exhaust the filtration and split in characteristic zero. Each quotient factor $(R/I)_m$ can itself be embedded in $R_m$ by splitting. Its types still obey (2). No splitting need be multiplicative.

Thus one can use $m=n-2k$ pair variables and $k$ fourth-power variables in place of $n$ pairs, giving a saving of $k$ sites. The inputs for the fourth powers have separate colors from any unchanged variables of the same type. The output counts for these colors and the remaining pairs determine $k,n$. The inclusion can be tensored with other alphabet modules and used simultaneously at different counts. The bound is on all multiplicities and does not require that one map in (1) work on a given highest space by itself.

Suppose a final row type $\tau$ of size $J$ and first part $h$ occurs after tensoring one such quotient type of degree $m$ with additional polynomial factors of total size $D=J-2m$. By (2) and containment of the smaller diagram in the final one,
$$
               \min\{J-2h,H_3(\tau)\}\le D+2 C_A .                 \tag{4}
$$
This will force a linear saving whenever both expressions on the left are large and most letters were originally in pairs.
