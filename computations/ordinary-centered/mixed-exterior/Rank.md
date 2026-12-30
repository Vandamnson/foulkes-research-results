# Simultaneous powers of inhomogeneous exterior forms

Appendix to the [comparison by mixed exterior degrees](Proof.md). We prove the rank and codimension estimates used for two different steps of that comparison. All generic ranks in the result are over characteristic zero. We use reduction of an integral matrix modulo two in proving the bound. The parameters $H,W$ in this appendix are local. The main proof substitutes its $h,U$ for them.

## 1. Statement

Let $H\ge1$, $W\ge1$, $s=H+1$, and let $a$ be the site parameter. Choose an integer $t\ge1$ and put
$$
    T=H+W+t,\qquad
    N=H+W+\left\lceil\frac{a+2}{t+1}\right\rceil .
$$
In the main proof we use $t=31$ for one form. For two forms we use the smaller variant for generic injectivity below. An alphabet $F$ may also be part of a larger alphabet $E$. In either case use the exterior algebra on $E$. We consider the following two choices.

* One form. Let $L=2T+3H$ and $\dim F\ge T+2L+N$. Take $X$ to be the sum of independent generic forms of each even degree $2,4,\ldots,2+2L$ on $F$.
* Two forms. Let $L=4T+3H$ and $\dim F\ge4T+4L+N$. Use the independent generic forms
$$
           X\in\bigoplus_{k=0}^L\Lambda^{2+4k} F,\qquad
           Y\in\bigoplus_{k=0}^L\Lambda^{4+4k} F .
$$
Thus $X$ and $Y$ may be read from one list of coordinates for an inhomogeneous even form, by the two disjoint residue classes of the exterior degrees.

Let the source coefficients $\alpha_{ij}$ be arbitrary elements of $\bigoplus_{d=0}^H\Lambda^d E$, independently for all $i,j\ge0$ with $1\le i+j\le W$. Omit $j>0$ in the one-form case.

**Claim.** Outside a closed locus of codimension at least
$$
          (T-H-W+1)(N-H-W+1)>a+1 ,                               \tag{1}
$$
we have injectivity of the map
$$
   (\alpha_{ij})\longmapsto
      \left[\sum_{i,j} X^{\wedge i}\wedge Y^{\wedge j}\wedge\alpha_{ij}
      \right]_{\text{degrees }s,\ldots,D} .                       \tag{2}
$$
Take $D=H+2W+2L$ with one form and $D=H+4W+4L$ with two. Larger upper cutoffs, including the full exterior algebra, work too. The claim holds if the generic forms also have further independent components of allowed even degrees. Without the lower cutoff one can include $(i,j)=(0,0)$ by the same rank bound. With the lower cutoff it must be excluded.

In particular $t=31$ in the one-form case needs $12H+6W+155+\lceil(a+2)/32\rceil$ letters. When only generic injectivity is required, put $T=N=H+W$ instead. This drops the codimension claim in (1) to codimension at least one. The proof is unchanged, with full-rank square matrices in Section 5. This gives dimension $33H+21W$ in the two-form case.

## 2. The binary code

Put $K=T$ or $2T$ respectively, so $L=2K+3H$. There exist $K$ binary rows $c_1,\ldots,c_K$ of length $L$ such that every nonempty sum of distinct rows has Hamming weight greater than $H$. Indeed for a random binary matrix each fixed nonempty sum is uniformly distributed. The expected number of bad sums is at most
$$
        2^{K-L}\sum_{i=0}^H\binom Li
        \le 2^{K-L}(\mathrm e L/H)^H <1 .
$$
For the middle inequality evaluate $(1+x)^L$ at $x=H/L$. For the last, $u=L/H\ge5$ and $\log_2(\mathrm e u)<(u+3)/2$ at $5$ and thereafter by differentiation. Here $(L-K)/H=(u+3)/2$. Thus all distinct subset sums of the rows differ in at least $H+1$ coordinates.

## 3. The integral specialization

Choose disjoint coordinates in $F$ as follows.

* There is a shared space $U$ of dimension $N$.
* For each row in the first group of $T$ rows take one private coordinate. For each row in the second group, where present, take three private coordinates. Write $b_\ell$ for the exterior product of the private coordinates at index $\ell$.
* There are $L$ further disjoint coordinate groups of even size $r$, with $r=2$ in the one-form case and $r=4$ in the two-form case. Let $z_k$ be the exterior product of the group at position $k$.

For a vector $c$ of length $L$ write
$$
                        E(c)=\prod_{k=1}^L(1+c_k z_k).
$$
The even $z_k$ commute and square to zero. Thus $E(c)E(c')=E(c+c')$. Take a column $A_\ell\in U$ for each row, using independent coordinates. Regard the binary rows as integral zero-one rows in
$$
    X=\sum_{\ell=1}^T b_\ell\wedge A_\ell\, E(c_\ell),\qquad
    Y=\sum_{\ell=T+1}^{2T} b_\ell\wedge A_\ell\, E(c_\ell).       \tag{3}
$$
These are integral linear specializations of the permitted form coefficients. The second expression is omitted when appropriate.

Use the universal matrix with each coefficient column in block $(i,j)$ divided by $i!j!$. This is a column scaling in characteristic zero. It gives an **integral polynomial matrix before specialization**. Expanding powers of a sum of positive-degree even exterior monomials, repeated factors vanish and the surviving factors commute, so every unordered choice occurs with the factorial multiplicity. In (3) the summands also commute and square to zero. Consequently in this matrix the normalized product at $(i,j)$ specializes to
$$
        \sum_{\substack{S\subseteq[K]\\
                   |S\cap [T]|=i,\ |S\setminus[T]|=j}}
           \left(\prod_{\ell\in S} b_\ell\wedge A_\ell\right)
              E\left(\sum_{\ell\in S} c_\ell\right).               \tag{4}
$$

After multiplying by any source coefficient, all terms in (4) have degree at most $D$. This uses the single product over the $L$ code groups in (4), even when many rows occur in $S$.

## 4. Separation after reduction modulo two

Reduce the integral matrix to the algebraic closure of $\mathbb F_2$. No factorial division is being performed in this field. Suppose the image in (2) of some coefficient vector vanishes for the normalized matrix. By the upper bound on the degree of (4), the unprojected result is a vector of degrees at most $H$.

On each code group, a coordinate exterior monomial is empty, full, or supported on a proper nonempty subset. Fix the exact proper nonempty subsets on all groups of the latter kind. Say there are $h$ such groups. Multiplication by $E(c)$ preserves this grouping, and its coordinates on those $h$ groups are ignored since $z_k$ kills a proper nonempty subset as well as a full group. These $h$ groups consume at least $h$ exterior letters. The remaining groups in any source coefficient are therefore represented by monomials $z_I=\prod_{k\in I}z_k$ with
$$
                            |I|\le\lfloor(H-h)/r\rfloor .
$$
The same support bound holds for the discarded vector of degrees at most $H$.

For the remaining groups the vectors $E(y)$ indexed by binary strings $y$ on them form a basis of the span of the $z_I$. Indeed this is the tensor product of the bases $\{1,1+z_k\}$. Since $z_k=(1+z_k)-1$, multiplication by $E(y)$ sends $z_I$ to a linear combination of $E(y')$ where $y'$ and $y$ differ only on $I$. Addition of the binary vectors here is in characteristic two. Thus (4) applied to its coefficient is supported, for each $S$, on the Hamming ball of radius $\lfloor(H-h)/r\rfloor$ about the corresponding subset sum with $h$ positions erased. The discarded low vector is supported on the same radius about zero.

Distinct centers, including zero, have distance at least $H+1-h>2\lfloor(H-h)/r\rfloor$. The supports are disjoint. This argument treats all letters outside the remaining code groups as vector-valued coefficients. No specialization of the old coefficients is required.

In the variant with no lower cutoff there is no discarded vector. If $(i,j)=(0,0)$ is included, the empty subset then has its own center at zero and the separation argument includes it.

Each $E(y)$ is invertible, with inverse $E(-y)$. Reassembling all proper subsets, we obtain for every indicated $S$ separately
$$
                  \left(\prod_{\ell\in S} b_\ell\wedge A_\ell\right)
                                     \alpha_{ij}=0.                \tag{5}
$$

## 5. Rectangular matrices and codimension

Require that the $N\times T$ matrix of columns $A_\ell$ in each group have rank at least $H+W$. We show (5) forces every $\alpha_{ij}=0$.

Otherwise fix a nonzero coefficient in $\alpha_{ij}$ after prescribing all coordinates outside $U$, including the exact private-coordinate set $I$, and choose one nonzero homogeneous component $\alpha\in\Lambda^d U$ there. Then $d+|I|\le H$. Avoid every private group meeting $I$. Among the available columns the span in either group still has dimension at least
$$
                             H+W-|I|\ge d+W .
$$
If a subspace has dimension at least $d+l$, its $l$-fold exterior products detect any nonzero $d$-vector on the ambient space by multiplication. Indeed extend a basis of the subspace and take $l$ basis elements avoiding one supporting $d$-set. This supporting coefficient survives. By multilinearity one can then take a product of $l$ of the given spanning columns themselves.

Apply this first to the $i$ columns required from the first group. The resulting nonzero degree-$d+i$ vector can then be detected using $j$ columns from the second group since $i+j\le W$. These choices define a subset $S$. Multiplication by the associated $b_\ell$ is injective on private monomials disjoint from those groups, and kills all other private monomials. Therefore the selected coefficient cannot be canceled, contradicting (5).

The locus where either rank fails has codimension $(N-H-W+1)(T-H-W+1)$ by the rectangular matrix dimension formula. For completeness, the stratum of rank $d_0$ has dimension $d_0(N-d_0)+d_0 T$ by first choosing the image and then a surjection onto it. The largest stratum in the bad set has $d_0=H+W-1$. Taking a finite union of these sets from the two groups does not reduce the codimension.

The rank-defect locus of the full matrix in (2) is cut out by homogeneous maximal minors because each column has a fixed polynomial degree in the form coordinates. Its codimension is at least the one on the linear subspace (3). Indeed every component of the homogeneous cone contains the origin and intersection with a linear subspace through that point cannot increase the codimension measured inside the subspace. The columns in (3) are independent parameters, already visible at their smallest exterior degrees. Hence (1) holds over the algebraic closure of $\mathbb F_2$.

The same bound holds in characteristic zero. In each polynomial degree the span of the monomial multiples of the integral maximal minors has rank in characteristic zero at least the rank modulo two. Thus the characteristic-zero quotient has no larger Hilbert function and its dimension is no larger. Over characteristic zero the original factorial column scaling does not change the rank. This proves the claim.

## 6. Use for the leading single-marker forms

Use the block $F_0$ for the one-form result. An exterior site at size $q-h$ corresponds by volume duality to an omitted $h$-set. Suppose the selected high variables have nonempty even omissions in $F_0$ of sizes $2,\ldots,2+2L$. At the terms of $T_w(I)$ with $w$ high variables and one remaining variable, the omitted sets $C_1,\ldots,C_w$ are disjoint from one another and from $I$. The remaining variable has letter set $I\cup C_1\cup\cdots\cup C_w$. It survives threshold exactly when the resulting degree is at least $s$.

The coefficient of this remaining variable agrees with the corresponding coefficient of $X^w\wedge e_I$ up to a nonzero scalar depending on $q,w,|I|$. The sign is independent of the individual even sizes, an extra point needed when mixing degrees. The following gives a direct check. Use the signed complement coordinates for each high factor, with $\epsilon(\overline C,C)$ the sign of putting the complement before the omitted set. For fixed sizes, permutation of the letter basis reduces the check to consecutive blocks $I,C_1,\ldots,C_w,C_{\rm rest}$ in that order. Equivalently the multilinear exterior multiplication into the full column is unique by Pieri, so it suffices to evaluate a single such coordinate for those sizes.

In this order all complement signs and the final wedge permutation are positive since the $C_i$ have even sizes. In the formula [Direct blocks](../ordered-blocks/Direct-blocks.md), Section 3 for $Q_w$, bringing the means at the $I$ letters into their own letter blocks costs a sign depending only on $d=|I|,q,w$. At each such letter the mean times the alternating omission sum is its full volume. Each nonmarker letter has an increasing list of $w$ sites omitting one position. The omission signs are constant over each block. Their product is independent of the sizes since the $|C_i|$ are even and $|C_{\rm rest}|\equiv q-d$ modulo two.

For the reordering by sites, cross-block inversions involving $C_i$ and a different block have even multiplicity. The cross-block term between $I$ and the remaining block is also fixed in parity. Within each block of nonmarker letters the inversion parity is $\binom w2\binom{|C|}2$. Summing over those blocks gives $\binom w2\binom{q-d}2$ modulo two, since at most one block has odd size. The labelled-to-symbol sign likewise depends only on the site parities. The site permutations reinforce with a fixed multiplicity, and the exterior power expansion counts each disjoint selection $w!$ times. Thus all high degree choices have the same normalization as claimed.

The rank statement therefore applies simultaneously over all generator levels and marker sizes even when different pairs use the same satellite degree. A restriction to any fixed set of letters outside $F_0$ works as well. This is stronger than separate injectivity for each generator level.

## 7. Finite checks

The accompanying [binary rank tests](binary.py) and [sign tests](signs.py) contain finite checks. The first implements the integral divided-power expansion after reduction modulo two, checks its subset expansion, projects away degrees below $s$, and performs exact column elimination over the binary field. It checks five small examples, including two independent forms with $H=W=2$ on 69 letters. All 13,781 tested columns were independent in their respective matrices. It also verifies 20,000 dimension and cutoff settings. The second tests the single-marker exterior sign at different even omitted sizes. These computations support the formulas but are not needed for the proof. See [the counts](binary.txt) for the first output.
