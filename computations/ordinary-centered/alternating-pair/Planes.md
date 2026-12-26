# Common factors and missing directions

This proves the remaining cases of the [root lemma](Roots.md) in its notation. We may use orthonormal torus bases adapted to invariant subspaces. Strict variation holds in every basis. Root counts and the numbers of subsets of negative value are unchanged by basis changes within weight spaces.

## 1. A kernel acting only on missing directions

Suppose an invariant subspace $C$ is absent from the high part, meaning the high terms lie in the exterior powers of $C^\perp$. Consider the connected kernel of the stabilizer action on $C^\perp$ and the auxiliary factors. Its Lie algebra contains all root spaces acting only on $C$. Let $V\subseteq C$ be the orthogonal complement in $C$ of its fixed space. This is invariant under the full stabilizer by normality. The two-vector has no mixed terms between $V$ and its complement, since the kernel would fix the coefficients in $V$. Its restriction to $V$ is nonsingular by $N>0$.

In a torus eigenbasis on $V$ put this restriction in paired form. Indeed the skew matrix pairs character spaces that are complementary for the character of the two-vector. Use singular value decomposition between distinct spaces and orthogonal skew blocks within a self-complementary space. For the latter decomposition, contraction with the skew matrix after Hermitian identification gives an antilinear map whose square is minus the positive Gram operator. On each eigenspace normalize to square $-I$, pair a unit vector with its orthogonal image and repeat on the invariant complement.

Each resulting pair $i,\bar i$ has $x_i+x_{\bar i}=p_*$. Write $d_V$ for the number of negative two-element subsets in $V$, and $l$ for the number of paired blocks with unequal values. The number of negative roots acting only on $C$ is at most
$$
                                d_V+l .                                   \tag{1}
$$
Indeed their matrices on $V$ preserve the nonsingular two-vector $\omega$ infinitesimally. The map $B\mapsto B\omega$ in matrix notation is injective there and gives symmetric matrices by $B\omega+\omega B^{\mathsf t}=0$. The entry $(i,j)$ has direction difference $x_i+x_j-p_*$, since it uses the column paired to $j$. Off-diagonal negative entries account for $d_V$, and negative diagonal entries give exactly one per unequal pair. If $l=0$ then also $d_V=0$.

For any high support $P$ of size four, each unequal paired block in $V$ supplies at least four distinct negative sets outside $V$. For each $s\in P$, exchange $s$ with a member of this paired block having unequal value, in the direction decreasing the sum. One output type is a pair meeting both $P$ and $V$, the other a four-set retaining three positions of $P$ and one of $V$. Outputs belonging to different blocks are disjoint as lists. This more than pays the extra $l$ in (1). We keep track of possible reuse below.

## 2. No negative high set

Assume $D_+=0$. Every high support is a four-set. A larger one would permit all flips of two positions while staying high, and their nonnegative changes would make it minimal over the entire even parity class by summing disjoint pairs of flips. This contradicts the existence of a negative set.

Assume first that $v_4$ is not decomposable. Let $A$ be the common factor space $\{u:u\wedge v_4=0\}$, and $C$ the space of missing directions, those whose Hermitian contraction kills $v_4$. They are invariant and orthogonal. Let $B$ be their common orthogonal complement. Then $\dim A\le2$, since three factors would imply decomposability.

Every supported four-set minimizes its sum. Thus in a torus basis every position with value less than the fourth smallest value $t$ is a common factor and every position with value greater than $t$ is absent. In particular $B$ has just the value $t$. Take a supported four-set $P$ in an adapted basis. Negative root matrices have entries only in $A$ and $C$. The number projecting nontrivially to $A$ is at most one, by its dimension and the distinct root characters. Those supported on $C$ satisfy (1). If $l>0$, the extra four outputs per unequal block pay both $l$ and the possible root on $A$ with strict room left.

If $l=0$, it suffices to check the case $\dim A=2$ with values $x_1<x_2\le t$. Then $p_*=x_1+x_2+2t$. Since some pair is negative and $x_1,x_2$ are the smallest values, $t>0$. There is a low support omitting position one by variation. Hence $p_*\ge x_2+t$, so $x_2+t>x_1+t\ge0$. Each pair of position one with either of the two remaining positions of $P$ is negative, proving strictness.

## 3. A single four-plane

Suppose $k\ge6$ and $v_4$ is decomposable on a four-plane $P$ with no other high term, or with just a volume term in dimension six. Let $C=P^\perp$, of dimension $s\ge2$. The two-vector splits as
$$
          \phi+\psi+\theta\ \in\
         \bigwedge^2 P\ \oplus\ (P\otimes C)\ \oplus\ \bigwedge^2 C .
$$
The stabilizer preserves $P$ and $C$. In a torus basis write $t=\max_{i\in P}x_i$ and $x(P)=p_*$. Write $J_P$ for the number of unequal unordered pairs in $P$. At most $J_P$ negative roots act nontrivially on $P$. Write $d_P$ for the number of negative low pairs inside $P$. By taking complementary pairs in $P$, this is also the number of pairs in $P$ of strictly positive sum.

**Case $\theta\ne0$.** Use Section 1 for the kernel on $C$. If $l>0$, choose an unequal paired block for $Q$ and reserve the four exchanges for each other unequal block. If $l=0$, choose any supported pair $Q\subseteq C$. We need only exceed $J_P+{\bf1}_{l>0}$ using pairs in $P$ and exchanges between $P$ and $Q$, counting each high exchange with weight three. Each unequal comparison gives an output, and all these exchanges are distinct since they start from a pair and a four-set, respectively.

If the smaller value in $Q$ is below $t$, there is at least one high exchange. Let $M$ be the largest multiplicity of a value in $P$. We have at least $2(4-M)$ unequal comparisons, with at least two additional units available for the high exchange. For $M=1,2,3,4$ this gives at least $8,6,4,2$ against $J_P\le6,5,3,0$. When $l>0$ the values in $Q$ are distinct. There are at least four unequal comparisons, so the bound is then at least six. In the only possible tie $M=2,J_P=5$, the three distinct values of $P$ give at most three equal comparisons with $Q$, leaving at least five unequal ones. This suffices.

Otherwise $p_*=x(Q)\ge2t$. Thus $t\ge0$. If $p_*>2t$ then $d_P=6$ and the larger position of $Q$ gives four negative low exchanges. If $p_*=2t$, both values in $Q$ are $t$ and $l=0$. When $t>0$ let $m$ count occurrences of $t$ in $P$. We have $m\le3$, $d_P=6-\binom m2\ge J_P$, and there is an additional negative exchange. When $t=0$, all values in $P$ are zero and $J_P=l=0$, so strictness follows from the existence of a negative set.

**Case $\theta=0$.** The mixed matrix $\psi$ gives an injection $C^*\to P$ by $N>0$. Write $L$ for its image and $R=P\ominus L$. Both are invariant. The action of a root on $C$ is determined by that on $L$ by invariance of $\psi$, since roots act trivially on auxiliary factors. Hence $n\le J_L+J_R$ with the same unequal-pair notation. Here $s=\dim L\ge2$, so $J_R\le1$. There is a matching of the values in $L$ with those in $C$ adding to $p_*$ by the torus action on $\psi$. For every unequal pair in $L$ use its smaller member with the outside partner of its larger one, yielding $J_L$ distinct negative low pairs.

If any position of $C$ has value below $t$, a high exchange already supplies three further units. Otherwise for each $j\in L$ the three positions in $P$ other than $j$ sum to at least $t$. This implies $t\ge0$. For $t=0$, choosing two different $j$ shows every value of $P$ is zero, and then all values on $C$ vanish too, impossible. Thus $t>0$.

If $d_P\ge2$ we are done. Otherwise sort the four values as $x_1\le x_2\le x_3\le x_4=t$. Only the pair of the two largest could have positive sum, so $x_2\le-t$. For $j=3,4$ the other three sum to at most $-t$. Thus $L$ must use precisely positions one and two. The two inequalities for $j=1,2$ force $x_1=x_2=-t$ and $x_3=t$. This gives $J_R=0$ and $d_P=1$, again strict.

## 4. Dimension five

Here $v_4$ determines a four-plane $P$ with missing unit direction $q$. Write
$$
                    v_2=c\,q\wedge u+u\wedge w+\omega
$$
with $u$ unit in $P$, $w\in P\ominus\mathbb C u$, and $\omega$ a two-vector on that three-dimensional complement. We have $c\ne0$ by positivity. The two-vector has rank four. Otherwise its two-plane meets $P$ and gives a row moment eigenvalue one. Thus $\omega\ne0$ and is decomposable on a plane $D$. The stabilizer preserves the lines of $q,u$, the plane $D$, and its remaining orthogonal line inside $P\ominus\mathbb C u$.

If a root occurs, it acts on $D$. Its matrix and adjoint on $D$ have no nonzero common kernel. They kill $w$ by invariance of the mixed terms, so $w\perp D$. The two-vector is therefore a sum on two orthogonal planes, one being $D\perp q$. In particular when both sizes have mass $1/2$, we have
$$
                   2N-I=S-qq^*,\qquad
                 \operatorname{spec}(S)=(u_0,u_0,v_0,v_0,0),
                 \qquad u_0\ge v_0>0,\quad u_0+v_0=1 ,
$$
where $S$ is the row moment of the normalized two-vector. The plane $D$ keeps its doubled eigenvalue under subtraction. By rank-one interlacing the first and third eigenvalues after subtraction are $u_0,v_0$. If $D$ carries $u_0$, the first two coincide. If it carries $v_0$, either the second and third or the third and fourth coincide. Indeed the last eigenvalue is at most zero and the third is $v_0>0$. Thus outside the asserted ties there are no roots and (R) follows immediately. $\square$
