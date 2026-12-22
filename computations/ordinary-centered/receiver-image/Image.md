# A receiver with positive starting degree

Research draft of 22 December 2026. Independent review and formal verification are pending. We generalize [the one-transfer image lemma](../distinct-omissions/Omissions.md#2-a-restriction-on-the-image-of-one-transfer). The [eight-column proof at gap three](../three-receivers/Three.md) does not require the generalization or the seven-column analysis below.

## 1. Which determinant types are in the image?

Work over $\mathbb C$ with a finite dimensional space $V$. Use $m\ge2$ labelled covector slots $x_1,\dots,x_m$ of equal degree $d\ge1$ and a receiving covector slot $u$ of initial degree $h\ge0$. Put $E_{pq}=p\cdot\partial_q$, $D=\prod_i E_{ux_i}$ and $e=d-1$. Thus
$$
 D:(S^dV)^{\otimes m}\otimes S^h V
          \longrightarrow (S^e V)^{\otimes m}\otimes S^{h+m} V .
$$
Consider the intersection of its image with the $\det^e$ isotypic subspace for changes of the donors. As a letter module the latter is
$$
         \mathbf S_{(e^m)}V\otimes S^{h+m}V.
$$
By Pieri the possible labels are $(e+h+m-k,e^{m-1},k)$, for $0\le k\le\min(e,h+m)$, each with multiplicity one. Terms too long for the alphabet are dropped.

**Theorem.** The intersection is the multiplicity-free sum of the indicated types with $0\le k\le\min(h,e)$ subject to
$$
    \begin{cases}
    \text{no further restriction}, &h\ge d-1,\\
    d-k\text{ even},&h=d-2,\\
    \text{none},&h\le d-3.
    \end{cases}
$$

In particular, a nonzero output with the given determinant symmetry is impossible for $h\le d-3$. At $h=d-2$ the answer depends on parity. For example at $d=4$ the allowed indices are $0,2$ at $h=2$ and $0,1,2,3$ at $h=3$, subject to the letter dimension.

## 2. Reducing to a polynomial in $m$ variables

All maps commute with letter substitutions. The highest vectors use at most $m+1$ letters, and testing in the length of a label or a larger dimension gives the same answer by restriction and extension of highest polynomials. It suffices to prove the result at $0\le h\le e$. Indeed after $h=e$ we can multiply an input by any power of $u_1$, and $D$ commutes with this multiplication. The output highest lines below thus persist, and at $h=e$ all $k\le e$ are already included.

In $m+1$ letters write $\Delta$ for the determinant of the first $m$ coordinates of the old slots, and $J$ for the full determinant including $u$. A highest polynomial for the indicated output line is $J^k\Delta^{e-k} u_1^{h+m-k}$. The image question can be checked on highest vectors by complete reducibility. In the full square matrix every such input has the factor $J^k$ by matrix Cauchy, requiring $k\le h$. Each $E_{ux_i}$ kills $J$, so remove that factor and use only the first $m$ letters. Put $s=d-k$, $l=h-k$, $r=s-1-l=e-h$. Write $u=Xp$ in the basis of old columns, $z_i=p_i x_{i,1}$, and $U=\sum_i z_i=u_1$.

The possible input highest polynomials after division are
$$
              \Delta^{s-1}\left(\prod x_{i,1}\right)P(z)
$$
where $P$ is homogeneous of degree $l$. To check spanning, every highest polynomial of type $(s-1+l+m,(s-1)^{m-1})$ is spanned by products of $s-1$ maximal minors and $l+m$ first coordinates. A maximal minor in these letters is $\Delta$ or, up to sign, $\Delta p_i$. Balancing each old slot forces the first-coordinate product to include $x_{i,1}$ to power one plus the number of $p_i$'s. Unused copies of $u_1$ contribute $U$. Conversely any monomial of $P$ gives a polynomial because $l\le s-1$.

Here $X$ is the $m$ by $m$ matrix of old arguments after dropping the last letter. For generic $X$ all the $x_{i,1}$ are nonzero, so varying $p$ makes the $z_i$ independent.

## 3. A mixed derivative and its unique primitive

In the substitution $X\mapsto X+ut^{\mathsf T}$ write $T_i=p_i t_i$. Then $p$ changes to $p/(1+\sum T_i)$ and the determinant is multiplied by $1+\sum T_i$. The $\prod p_i$ from changing the coefficient variables cancels the denominator in $\prod_i(x_{i,1}+t_iU)=\prod_i(z_i+T_i U)/\prod_i p_i$. The degree $l$ of $P$ removes $l$ of the $s-1$ powers of $1+\sum T_i$. Taking the coefficient of $\prod t_i$ and dividing by $\Delta^{s-1}$ gives
$$
 [T_1\cdots T_m]\, (1+\sum T_i)^r
                 \prod_i(z_i+UT_i)P(z+UT)
 = U^{m-r}\partial_1\cdots\partial_m
               \left(U^r\prod z_i\,P(z)\right).
$$
The identity may be read in the localization at $U$ since $\sum_i(z_i+UT_i)=U(1+\sum T_i)$. The target after removing the determinant is $U^{h+m-k}=U^{l+m}$. Since $l+r=s-1$, the desired image is equivalent to
$$
           \partial_1\cdots\partial_m(U^r\prod z_i\,P)=U^{s-1}.
$$
The unique primitive divisible by $\prod z_i$ is a nonzero constant times
$$
          L_N(z)=\sum_{A\subseteq[m]}(-1)^{m-|A|}
                            \left(\sum_{i\in A}z_i\right)^N,\qquad
                  N=m+s-1 .
$$
Indeed every term omitting a variable is killed by the mixed derivative and the term containing all variables gives $N!/(s-1)!$ times $U^{s-1}$. The sum vanishes on every coordinate hyperplane by cancellation. On polynomials divisible by $\prod z_i$ the mixed derivative is injective by inspection of monomials.

The question reduces to divisibility of $L_N$ by $U^r$, since $U$ is coprime to the product of the variables.

On $U=0$ complementary terms agree up to the factor $(-1)^{s-1}$. Thus for $s$ even the restriction vanishes. At $z=(1,\ldots,1,1-m)$, the sum of terms omitting the last variable is the negative of the number of surjections from an $N$-element set onto an $(m-1)$-element set by inclusion-exclusion. It is nonzero, so if $s$ is odd the restriction is nonzero there. If $s$ is even, the last partial derivative at this point is up to sign $N$ times the same surjection count with exponent $N-1$, again nonzero. This gives orders zero and one respectively. After division by $U^r\prod z_i$ the remaining degree, when the division is possible, is $N-r-m=l$, as required. This proves the theorem. $\square$

The theorem concerns labelled donors. A preimage of an output with the stated character can also be projected to the donor character $\operatorname{sgn}^e$, since $D$ commutes with all donor permutations. The image of the opposite character cannot meet this determinant space nontrivially.

## 4. Caution at seven columns

In the tentative gap-three argument with $a=d+4$, $b=a+3$, $d$ even, and $F$ alternating after stripping seven full columns, a local polynomial can have degree $d$ in four slots $u,x,j,k$, with sign $(-1)^{d-1}$ on the three old slots. Even a factor $\det(u,x,j,k)^{d-1}$ leaves one letter in every slot. That factor and the old symmetry do not justify swapping $u$ with an old slot with the same sign. For example
$$
              \det(u,x,j,k)^{d-1} u_2 x_1j_1k_1
$$
has the old symmetry and is killed by $E_{jx}E_{ux}$ and all its old relabellings, but the extra interchange fails. This example tests the local implication only. Its occurrence in the full transfer image has not been established. The published argument uses an additional untouched slot and avoids this step.
