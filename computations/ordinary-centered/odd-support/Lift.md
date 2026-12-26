# Using triples for the additions to later rows

Companion to [the comparison](Proof.md). We give the fixed-dimensional argument with a general degree shift, for odd reference width. Use source and target parameters $(t,m),(f,s)=(t+g,m+g)$ with $t\ge2$, $m\ge0$, $f\ge5$, $s\ge3$ and $g>0$. All those parameters and $k\ge3$ are fixed. Write $F=\mathbb C^f$, $U=\mathbb C^k$, $Y=U\oplus V$. Use the following generators, with nonnegative degrees, in the free supercommutative algebra
$$
    \operatorname{Sym}^{s+i-j}F\otimes
     \bigwedge^i Y\otimes\operatorname{Sym}^j W,
              \qquad \text{parity }1+i\bmod2 .                     \tag{L1}
$$
In this note $W$ denotes the deficit alphabet. The ring $\mathcal P$ consists of the commuting generators with just initial letters, meaning $j=0$, no $V$ and $i$ odd. The residual generators have at least one $V$ or $W$ letter. Use the old core dimension $t$ and degree shift $m$ for source residuals. The sizes of $V,W$ may vary. Each site has defect $i-1$.

## 1. The leading space

Use the [ordinary odd-width equations](../linear-sites/Proof.md#2-the-transposed-model). They consist of replacements $A$ from $W$ to $F$, contractions $B_U,B_V$ of core against the indicated row blocks, contractions $C_U,C_V$ of $W$ against those blocks, and additions $D$ replacing $V$ by $U$. All the contractions are odd. A pure empty has no alphabet letter. A pure pair has exactly two $U$ letters and no other alphabet letters.

Use the [leading module](../odd-interval/Module.md#1-the-module-for-the-interior) construction. Impose all equations except $B_U$ on inputs with at least $Q$ pure pairs and $T$ pure empties. Apply the ordered product of all $kf$ operators $B_U$, then project to exactly $Q-kf$ pure pairs and $T$ pure empties. Before projection these are solutions. Indeed the odd contractions anticommute, and commuting $A,D$ through the product gives only contractions already imposed. The projected space at given later highest types is an equivariant $\mathcal P$-module for $\mathrm{GL}(F)\times\mathrm{GL}(U)$. Every multiplier preserves the preliminary equations and every surviving differentiation must remove a pure pair. Thus multiplication passes through the product after projection. The ambient space is free over $\mathcal P$ on the other monomials, giving torsion-freeness. Each fixed bidegree has equivariant lifts by complete reducibility. Here bidegree means core and $U$ degrees. These and the later degrees determine site count since $s>0$.

**Claim.** Suppose a source residual space at one count and defect, of fixed later highest types and total cost $M$ in sites and letters, has dimension $N$. There is a choice of lists and a homogeneous subrepresentation of this module of combined core and $U$ degree $O(M+1)$ containing $N$ vectors independent over the field of $\mathcal P$. Either parity of the output defect can be prescribed.

## 2. The translation systems

Write $u_i$ for the single forms of degree $s+1$ on the $k$ initial rows. At a point choose the first two coprime and the first with injective directional derivative, for example a Fermat form followed by a single pure power. They give full rank $kf$ for
$$
                       (l_i)\mapsto(u_i l_j-u_j l_i)_{i<j}
$$
on linear forms. In fact the first relation forces $l_1=l_2=0$ by coprimality and degree, and the first row forces the rest. There is no requirement that all the $u_i$ be independent. Reserve a nonzero $kf$ minor on the pure pairs for the final contractions.

Use core coordinates $x_1,\ldots,x_f$. At two columns $x_1^{s+3},x_2^{s+3}$ of the pure triples we can prescribe two alternating three-forms $T_1,T_2$ on $U$ with
$$
                  z\ \mapsto\ (\iota_z T_1,\iota_z T_2)
                                      \quad\text{injective}.         \tag{L2}
$$
For $T_1$ use the sum of the disjoint triples of consecutive indices starting at one. Its kernel is the remaining zero, one or two coordinates. For $T_2$ complete those remaining coordinates to one triple using the first indices, or take zero if there were none. The two columns of $VUU$ entries at those same core monomials therefore have $k$ pivot positions per later letter translating by the $k$ additions in $D$.

Take the list of all pure empties, of size $T$. Take all pure pairs or omit one, choosing the omitted entry away from the $kf$ final pivots and away from the two core columns $x_1^{s+2},x_2^{s+2}$. There is room since
$$
        \binom k2\left(\binom{f+s+1}{f-1}-2\right)>kf.
$$
In the quotient by the two lists all preliminary equations are defined, since each kills their entries. The $VUU$ pivot positions are now killed by $B_V$ since the two corresponding pure pair columns were reserved. The other preliminary operators except $D$ also kill these pivots.

Use a chart with the chosen minors invertible. Set the $VUU$ pivots to zero by subtracting combinations of initial letters from each later letter, making the same substitutions throughout. This solves the additions uniquely by (L2). The coefficients are killed by the other preliminary equations in the quotient. Holding those coefficients fixed, the substitutions change the system of contractions by an invertible row change, since both $C$ blocks are present and $B_V$ is unchanged. In particular $B_U$ is not required at this stage.

Now use [ordered normalization](../linear-sites/Slice.md#3-solving-the-equations) for the remaining preliminary operators. We spell out the ranks.

* $B_V$ translates $VU$ pairs with rank $f$ per later letter, by the products $l u_i$.
* $A$ translates $WU$ sites with rank $f$ per deficit letter by joint directional differentiation. The $C_U$ action there gives only empty entries, already zero.
* $C_U$ translates $WUU$ sites with rank $k$ per deficit letter, by $(a_i u_j-a_j u_i)_{i<j}$ for scalar directions $a_i$. Two independent forms suffice. Include the preceding substitutions on these sites before solving.
* $C_V$ translates $WVU$ sites with rank one per pair of later and deficit letters since $u_1\ne0$. Again use their current values.

The earlier pivots are unchanged at each subsequent step. The only bracket among these last families is a $C_V$ from $B_V,A$ on matching directions. Thus ordered exponentials, using independent exterior parameters on odd directions, give a unique normalized point. Pullbacks of the unselected coordinates solve the preliminary equations by uniqueness. All choices are identical on copies of the later alphabets, preserving their actions.

## 3. Room, degrees and independence

Put $P_i=\dim\operatorname{Sym}^{s+i}F$ and $P_{0i}=\dim\operatorname{Sym}^{m+i}\mathbb C^t$. The copies lost at $VUU,VU,WU,WUU,WVU$ fit, respectively, because
$$
 \begin{gathered}
   \binom k2(P_3-P_{03})\ge k,\quad
   k(P_2-P_{02})\ge f,\quad k(P_0-P_{00})\ge f,\\
   \binom k2(P_1-P_{01})\ge k,\quad k(P_1-P_{01})\ge1.
 \end{gathered}
$$
Indeed $P_{0i}\le P_i/3$ at $i\ge0$ by the [one-step binomial ratio](../moment-padding/Matrices.md#1-the-first-frame), and $P_0\ge\binom{f+2}3$. Other old coordinates embed by multiplying each core monomial within the site by one fixed monomial of degree $g$. This embeds the source residual in the free unselected residual coordinates.

Pull back and clear common denominators in singles and triples. The cost is $O(M+1)$ by [the bounded systems argument](../linear-sites/Slice.md#4-cost-and-homogeneity). In detail each addition uses the same inverse of a fixed $k$-square matrix per later index. Each translated pivot involves at most three alphabet letters and the subsequent four systems have fixed inverse minors independent of the number of copies. The substitutions cost bounded powers per input letter and the remaining actions decrease letter counts. The clearing polynomials are killed by the preliminary equations. All systems are homogeneous under scalar degrees and site count. In particular $D$ has a parameter of defect zero, $B_V,C_U,C_V$ have parameters of defect one, and $A$ has parameter of defect zero. The clearing factors add even defect since they are made of singles and triples.

Finally multiply by the two exterior products and perform Section 1. The defect parity changes from that of the residual by
$$
                                Q-T-kf\pmod 2.
$$
Choose the omission accordingly. At the chosen point of the commuting variables extract the full empty list and the complement in the pair list of the final $kf$ pivots. No extra pure pairs can contribute. Set all other pure exterior entries and all selected residual pivots to zero. The final derivatives contribute the reserved nonzero minor and the preliminary normalization is the identity on the remaining inputs. Thus the coefficient map returns the embedded residual times a nonzero common scalar. Independence over the field follows by a nonzero coefficient minor. Taking the core and row span gives the stated homogeneous subrepresentation. $\square$
