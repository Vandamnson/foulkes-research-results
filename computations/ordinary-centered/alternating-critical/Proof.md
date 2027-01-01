# The critical alternating transfer in odd degree

Research draft of 1 January 2027, developed with OpenAI Codex. Proposed proof over $\mathbb C$. Independent mathematical review and formal verification are pending.

For odd $d\ge3$ consider the equivariant map
$$
 D:\bigwedge^{d+1} S^d V\longrightarrow
             S^{d+1}V\otimes\bigwedge^{d+1} S^{d-1} V
$$
extracting one letter from every argument into one common symmetric power. Equivalently, a vector of the kernel is an alternating multilinear form on $d+1$ degree-$d$ forms vanishing on all tuples $uQ_1,\ldots,uQ_{d+1}$ with a common linear factor.

**Theorem.** For every such $d$, put $b=d(d+1)/2$. Then
$$
              \boxed{\ker D=\mathbf S_{(b,b)} V
                                \ \oplus\ \mathbf S_{(d^{d+1})} V .}
$$
Each displayed summand occurs once when its number of rows permits. In polynomial notation the two highest vectors are the binary Vandermonde product $\prod_{i<j}[x_i,x_j]$ using the first two letters, and the $d$th power of the determinant on $d+1$ letters. This is the exterior-power counterpart of the [symmetric critical problem](../three-donors/Proof.md). It is not a general multiplicity comparison between two orders.

## 1. The induction

Use slots $x_1,\ldots,x_{d+1}$ each of degree $d$. For a fresh slot $z$ put $D_{z,J}=\prod_{j\in J} E_{zj}$, where $E_{ij}=x_i\cdot\partial_{x_j}$, $x_z=z$. The map $D$ is $D_{z,[d+1]}$, up to the common normalization. This follows by polarization from powers. In particular the map vanishes on two letters, since $\dim S^{d-1}\mathbb C^2=d$. The exterior source there is a line, giving exactly the first stated summand. Full height $d+1$ gives precisely the second by [full-height descent](../critical-factor/Descent.md). The determinant power alternates since $d$ is odd, and using the same determinant twice in a common extraction gives zero. By the [labelled critical-height theorem](../critical-height/Height.md#1-what-the-transfer-detects), there is no kernel at height $d$. This already proves the result at $d=3$.

Suppose $d\ge5$ and the theorem holds in degree $d-2$. Choose a nonzero highest vector $A$ of the kernel of label $\lambda$ with $3\le\ell(\lambda)\le d-1$. Take two slots $x,y$ and let $I$ be the $d-1$ other slots.

The [three-receiver lemma](Three.md) gives
$$
                 D_{w,I}D_{v,I}D_{u,I} E_{xy}A=0.
$$
Consequently $D_{v,I}D_{u,I} E_{xy}A$ is in the critical alternating kernel for $d-2$ on $I$, with the other variables as spectators. The induction hypothesis allows only a two-row type and the rectangle $((d-2)^{d-1})$. By the [rank recovery lemma](Residue.md) with $m=d-1$, this proves
$$
                   E_{xy} A\text{ has at most two rows on }I.          \tag{1}
$$
This holds for every ordered pair.

## 2. The width and height restrictions

Some $E_{xy} A$ is nonzero. Otherwise the slots transform by $\det^d$, which is excluded at this height. The type on $I$ in (1) has $d(d-1)$ boxes and is contained in $\lambda$ by branching. Thus
$$
                         \lambda_1+\lambda_2\ge d(d-1).                \tag{2}
$$
For a triple $T$ of slots write $P_T$ for projection onto types of length three for its slot group. At least one $P_T A\ne0$, since otherwise all three-column minor derivatives would kill $A$, forcing at most two rows. For $x,y\notin T$ we have $E_{xy}P_T A=P_T E_{xy} A=0$ by (1). Hence $P_T A$ transforms by $\det^d$ on the $d-2$ complementary slots. This implies
$$
                              \lambda_{d-2}\ge d .                      \tag{3}
$$
Indeed the projection is internal to the slot action and preserves the full slot type $\lambda$, equal to the letter type by matrix Cauchy.

For $d\ge7$, (2) and (3) give
$$
             d(d+1)=|\lambda|\ge d(d-1)+d(d-4)>d(d+1).
$$
It remains to exclude $d=5$.

## 3. Six quintics

Here $T^c$ is also a triple. Since $P_T A$ has type $(5,5,5)$ on $T^c$, we have $P_{T^c}P_T A=P_T A$. The projections commute. The same argument with the roles reversed gives $P_T A=P_{T^c} A$. Thus a nonzero projection has the determinant character on both triples. The Littlewood–Richardson rule gives $\lambda_1\le10$ (the sum of the two widths), so (2) forces $\lambda_1=\lambda_2=10$.

Restrict to a pair $x,y$ and its four complementary quintics $I$. The pair types are $(5+j,5-j)$ for even $j=0,2,4$ by alternation. On every nonzero component with $j>0$, the transfer $E_{xy}$ is nonzero and injective at the equal pair weight. Projection to types on $I$ commutes with it. Thus (1) forces type $(10,10)$ on $I$, since it has 20 boxes and width at most ten. In the product of this type with the pair type, the skew diagram $\lambda/(10,10)$ is a straight shape below the first two rows. Hence
$$
                        (5+j,5-j)=(\lambda_3,\lambda_4).
$$
In particular there is only one possible positive $j$ on **any** pair.

We show that the $(10,10)$ component of four alternating quintics requires **both** positive pair indices. This assertion on the slot multiplicity space can be checked in two letters by Cauchy. Put $U=S^5\mathbb C^2$, of dimension six. It has a nondegenerate $\mathrm{SL}_2$-invariant alternating form by the binary tensor-product rule. Write $\omega\in\bigwedge^2 U$ for an invariant bivector of full rank. The invariant line in $\bigwedge^4 U$ is spanned by $\omega\wedge\omega$. Indeed $\bigwedge^4 U\simeq\bigwedge^2 U^*$ on $\mathrm{SL}_2$, and
$$
                        \bigwedge^2 U\simeq S^8\oplus S^4\oplus S^0
$$
in binary notation. The invariant line is the required $(10,10)$ type.

Contraction of $\omega\wedge\omega$ with a bivector of the dual gives an isomorphism $\bigwedge^2 U^*\to\bigwedge^2 U$. For an explicit check take $\omega=\sum_{i=1}^3 e_i\wedge f_i$. The three dual pairs from the same indexed planes map to twice the sum of the other two pairs, up to a common sign. This $3$-by-$3$ block is invertible. The twelve mixed basis bivectors map to distinct mixed basis bivectors times $\pm2$. Thus viewing the four slots as two pairs, the tensor has nonzero projections on every pair summand, including $S^8$ and $S^4$. These are the indices four and two respectively.

A nonzero such component occurs on $I$ after projection to the chosen positive index on $x,y$. That projection commutes with the projections for each pair inside $I$, so both positive indices must occur in the original $A$. This contradicts uniqueness and completes the induction. $\square$
