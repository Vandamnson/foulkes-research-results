# Two omitted slots in the adjacent transfer

Research draft of 28 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent review and formal verification are pending.

## 1. A necessary condition on the kernel

Write $b=a+1$, $\lambda\vdash ab$, $\ell(\lambda)\le a$, $a\ge4$, $w=\lambda_1-b$, $\delta=\lambda_a$. As in the [one-omission argument](../omission-blocks/Proof.md#2-a-graph-of-determinant-derivatives), on symmetric polynomials $F$ of degree $b$ per vector argument on $a$ arguments use
$$
        E_{ij}=z_i\cdot\partial_{z_j},\qquad
        MF=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj} F
$$
with new argument $u$. Injectivity on type $\lambda$ would give $[s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]$. Take the letter dimension to be $a$.

Use **one decomposable** alternating form of order $a-2$ throughout, that is, take the same $a-2$ coordinate directions for all the determinant derivatives, after any one linear change of coordinates. Let $D_{ij}$ be the corresponding determinant derivative on all old arguments except $i,j$, ordered increasingly in the remaining list $L$, times the sign of the permutation $(i,j,L)$. For a loopless multigraph $G$ on the old labels put
$$
                    f_G=\prod_{ij\in G} D_{ij}F .
$$
Orient each edge to specify a sign. Parallel edges are allowed. Write $v_i$ for the degrees in $G$, and put
$$
                t(G)=\max_{A\subseteq [a]}\big(|G[A]|-|A|\big),
$$
where $|G[A]|$ counts the edges internal to $A$. Equivalently $t(G)$ is the smallest number of edges to drop so that all others can be assigned distinct endpoints. Indeed, in the bipartite incidence graph the Hall deficiency on the edge side is this maximum. Append that many universal positions and apply Hall's theorem.

**Theorem 1.** Suppose $F$ is nonzero of type $\lambda$ in the kernel of $M$. Take
$$
                   1\le k\le\min(a,\lambda_{a-2}-\lambda_{a-1}).
$$
Project $f_G$ for $|G|=k$ to the letter type $\theta=\lambda-(k^{a-2},0,0)$, giving $g_G$. Some choice of the form and $G$ gives $g_G\ne0$. Every such choice satisfies
$$
                \max_i v_i\le w,\qquad
                t(G)\le 64(w-2)_+                                         \tag{1}
$$
where the subscript denotes positive part.

The theorem applies simultaneously to all vertex subsets, even when the graph is sparse as a whole. We also give a test independent of the maximum degree in Section 4. These are constraints on a possible kernel. They do not settle injectivity or the unrestricted ordinary conjecture.

For detection, the common kernel of these projected derivatives over all forms and graphs is stable under both general linear groups on the whole matrix component of type $\lambda$. In fact for a fixed form the complementary minors transform as $\bigwedge^2$ of the defining slot module times the inverse determinant. Under changes of letters we may change the form. By Cauchy the joint component is irreducible, and the adjoints include multiplication of a highest polynomial of type $\theta$ by the $k$th power of the leading minor of order $a-2$. The product is nonzero of type $\lambda$. This proves detection. Each slot degree $b-k+v_i$ is bounded by $\theta_1=b-k+w$ when $g_G\ne0$ by Cauchy again. In particular $w\ge1$.

We use the following straightening principle. Every polynomial identity in the binary brackets $[ij]$ of the [coefficient theorem](Proof.md#1-the-coefficient-theorem) holds for the commuting operators $D_{ij}$. For a matrix of $a-2$ rows and $a$ columns its signed complementary minors form a decomposable bivector by exterior duality, so they are the two-row minors of a binary matrix. Apply this polynomial identity to the matrix of derivative symbols. This uses decomposability of the chosen form. A sum of decomposable forms need not work.

## 2. Three disjoint blocks

Here we use the unprojected derivatives. Assume $MF=0$. Choose disjoint blocks of old labels $B_1,B_2,B_3$ of even sizes $p_i\ge8$ and put $P=p_1+p_2+p_3$. Suppose $P+6\le a$. From the graph select in each $B_i$

* $p_i$ internal edges, of maximum degree at most $p_i-2$ in this selection,
* two more internal edges, with no degree condition.

All edges here count with their multiplicities. If $b$ is even require also
$$
                 \lambda_{P+3}>b \qquad\text{or}\qquad
                 \lambda_{a-P-2}<b .                                     \tag{2}
$$

**Lemma 2.** Under these assumptions $f_G=0$.

It suffices to use just the $q=P+6$ selected edges, since extra derivatives commute. Denote the corresponding derivative of $F$ by $f$. Let $C$ be the complement of the three blocks, $N=|C|$, $d=b-q=N-5\ge1$. This $f$ has degree $d$ per slot in $C$ and is symmetric there since $q$ is even. We show
$$
                   \prod_{j\in J}E_{uj}f=0
             \quad (J\subset C,\ |J|=N-3=d+2).                             \tag{3}
$$

On the output of $M$ differentiate with $q$ determinants of order $a-2$, each specified by a triple of **omitted** slots. Expand by receivers as in the [one-omission rule](../omission-blocks/Proof.md#2-a-graph-of-determinant-derivatives). For receiver $r$, every triple avoiding $r$ must choose one of its three labels, all choices distinct. A determinant containing the receiver in its differentiated slots needs one of these labels from the product of the linear forms at the receiver. All others already occur in that determinant. The old cofactor then omits the two unchosen labels of that triple. A triple containing $r$ gives the old cofactor omitting the other two labels. Each old label never chosen donates once to $r$ by $E_{rj}$. This follows by evaluating on the same spanning symmetrized products of powers as in the one-omission rule. In both calculations at a nonreceiver with $h$ occurrences among the differentiated lists the scalar is $b(b-1)\cdots(b-h)$, since the old degree before the transfer is $b=a+1$.

For receiver $u$, put $u$ first in the differentiated lists. When the oriented triple is $(x,y,z)$ on old labels, the three choices give $D_{yz},D_{zx},D_{xy}$ up to a single common sign. Indeed the new old determinant on choosing $x$ has order $(x,L)$ for the remaining list $L$ and the sign relating it to $D_{yz}$ is the sign of $(y,z,x,L)$. Cycling does not change this sign. Thus after a choice of overall sign per triple, summing distinct choices is the ternary Laplace expansion with binary brackets replaced by $D$.

For each $i$ use $p_i$ triples entirely in $B_i$. Write $e_i,e'_i$ for the two more edges selected there. Add the triples $u\cup e_i$ and $l_i\cup e'_i$, where $l_1,l_2,l_3$ list $C\setminus J$. A receiver other than $u$ misses two entire blocks, say $B_i,B_j$. Their internal triples and those on $u\cup e_i,u\cup e_j$ would require $p_i+p_j+2$ distinct choices in just $p_i+p_j+1$ labels. Thus only $u$ contributes. For $u$ the internal triples use every label of the blocks once, forcing the three leaf choices $l_i$. The unchosen donors are exactly $J$.

Now use linear combinations of the internal triples in each block, with the signs just specified. By [Theorem 1 on coefficients](Proof.md#1-the-coefficient-theorem) and straightening, the result for those triples can be taken to be precisely the product of the chosen $p_i$ cofactors. Thus the derivatives of the zero output give (3), up to the common nonzero averaging factor.

For completeness, the [commutations following (6)](../omission-blocks/Proof.md#3-twelve-derivatives) apply unchanged with $N=d+5$. They give
$$
                         E_{ij} E_{pq} E_{pr} f=0
$$
for positions of $C$ with $i,j$ distinct and outside $\{p,q,r\}$, $q,r\ne p$, allowing $q=r$. At odd $b$ the integer $d$ is odd. A single transfer on a symmetric equal-degree pair is then injective, so the first part on $C$ is at most $d+1$. The complement in the rectangle of width $d+1$ has weight $(1^N)$ with trivial permutation character, hence first part $N>d+1$, an impossibility for a nonzero vector. At even $b$, use $q=r$ in the commutation. Vanishing of the square on a symmetric equal-degree pair at even degree gives vanishing of one transfer. Thus if $f\ne0$, either some $E_{ij} f\ne0$ transforms by $\det^d$ on the other $N-2$ slots or $f$ itself does. Every cofactor differentiates on all of those slots, twisting by the inverse determinant there. Consequently $F$ contains $\det^b$ on $N-2$ slots. Branching forces $\lambda_{P+3}\le b$ and $\lambda_{a-P-2}\ge b$, contrary to (2). This proves the lemma. $\square$

## 3. Shortening a graph by binary identities

Call a connected graph with minimum degree two and one more edge than vertex a bicycle. Any graph with positive edge excess contains a bicycle. Take a connected component of positive excess, a spanning tree and two further edges, then remove leaves repeatedly. In a bicycle there are either two vertices of degree three or one vertex of degree four, since the sum of the deviations from two is two. It consists of at most three paths between these vertices with interiors of degree two, allowing a path to return to its starting vertex.

**Lemma 3.** A product containing a bicycle is a linear combination of products of the same multidegree, each containing a bicycle on a subset of at most eight of its vertices. All factors outside the original bicycle can be left unchanged.

Use the traceless matrices $A_x=z_x(-v_x,u_x)$ of [Section 5 of the coefficient proof](Proof.md#5-pairings-on-quadratic-slots), here writing $z_x=(u_x,v_x)^{\mathsf T}$ for a binary column. The product on an oriented path from $s$ to $t$ with internal labels $x_1,\ldots,x_j$ is
$$
                  (-v_s,u_s) A_{x_1}\cdots A_{x_j} z_t.
$$
For traceless two by two matrices,
$$
       2ABC=\operatorname{tr}(AB)C-\operatorname{tr}(AC)B+
                    \operatorname{tr}(BC)A+\operatorname{tr}(ABC)\,\mathrm{Id}.
$$
Indeed $ABC+CBA$ gives the first three terms by anticommutators, and the adjugate of $ABC$ is $-CBA$. Each trace is a bracket product on the removed labels, up to sign. Reduce three consecutive matrices until every path has at most two internal labels. A path returning to its starting vertex that becomes a single loop contributes zero. All surviving terms still have the same branch vertices joined in the same pattern. The total number of vertices in the resulting bicycle is at most $2+3\cdot2=8$. This proves the lemma. $\square$

## 4. Two consequences

First suppose $a\ge78$ and either $b$ is odd or at least 75 rows exceed $b$ or at least 75 rows are smaller than $b$. If $G$ contains twelve vertex-disjoint bicycles then $f_G=0$. Apply Lemma 3 to them separately. In each of three groups use three shortened bicycles, adding a fourth only if the first three use exactly six vertices. Let $V$ be the vertex count of one such group. It is between seven and 24. Take those vertices and if needed one more label to make an even block of size $p$. The three sizes total at most 72, and any extra labels can be chosen outside all the used bicycles. Each group has at least $V+3\ge p+2$ edges and maximum degree at most four. Lemma 2 applies, proving the assertion. In this conclusion the original bicycles can be arbitrarily long.

Finally suppose $g_G\ne0$ and $t=t(G)>64(w-2)_+$. Then $w\ge3$. The degree cap gives
$$
                 t\le k(1-2/w),\qquad k>64w ,
$$
by counting endpoints within a maximizing set. In particular $a>64w$. Also
$$
        b-\lambda_a\ge b-\lambda_{a-1}\ge k-w .
$$
Thus the total excess above $b$ is at least $2(k-w)>126w$. More than 126 rows exceed $b$, so (2) holds for all the block sizes used here.

Fix a set attaining $t$. Within it, take a bicycle, shorten by Lemma 3 and select a term for which the **whole** projected derivative is still nonzero. Such a term exists by linearity and the straightening principle. Reserve the vertices of the shortened bicycle. Continue in the induced graph on the unreserved part of the set. In this process shortening preserves the number of edges internal to the current set and all degrees in the full graph. Reserving $s$ vertices of a shortened bicycle removes at most $sw-(s+1)$ edges of the current graph, since at least $s+1$ are counted twice in the degree sum. The excess drops by at most $s(w-2)-1$.

Make the three groups as above, in order. Before any choice at most 64 vertices have been reserved. Indeed each completed group uses at most 24, and a group being built has used at most 16 before another choice, including just six before a fourth choice. The current excess therefore remains positive whenever another bicycle is needed. Already reserved bicycles are untouched by later reductions. We reach a nonzero projected derivative containing three groups to which Lemma 2 applies. This contradiction proves (1). $\square$

For example, writing $s$ for the support size of the degree list, (1) implies
$$
                       s\ge k-64(w-2)_+ .
$$
When $k$ is close to $a$ and $w=o(a)$, almost all the slots are used. The subset version of (1) imposes the same control on any concentration of internal edges, even if the support already has size $a$.

## 5. Restriction to a subset of the slots

The bound has a basis-independent consequence on each coordinate subset. Keep the form fixed. The assignment from products of $k$ binary brackets to $g_G$ is a linear map
$$
                 L:\mathbf S_{(k,k)} E \longrightarrow W_\theta,
$$
where $E$ is the span of the $a$ labels and $W_\theta$ denotes the space of output polynomials of the specified letter type. No equivariance of $L$ is assumed. Fix a subset $A$ of labels, and consider the restriction of the **domain** to $\mathrm{GL}(E_A)\times\mathrm{GL}(E_{A^c})$. Then $L$ annihilates every summand of type $\beta$ on $A$ with
$$
                         \beta_2>|A|+64(w-2)_+ .
$$
Indeed, in the binary invariant description the type $\beta$ comes from the binary module $\det^{\beta_2}\operatorname{Sym}^{\beta_1-\beta_2}$ on the $A$ letters. Its polynomials are spanned by products with $\beta_2$ internal brackets, by taking highest vectors and their translates in matrix Cauchy. Factoring those brackets off commutes with taking special linear invariants by complete reducibility. The remaining invariants are again spanned by bracket products. Now use (1).

There is also a small set witnessing the largest possible deficiency. If $T>0$ is the maximum $t(G)$ for nonzero $g_G$ at the chosen order and form, take a nonzero product and a subset $A$ attaining this with $|A|$ as small as possible. The induced graph has minimum degree at least two by minimality and maximality. It has no component consisting only of a cycle, by minimality. Suppress the vertices of degree two, keeping the paths they represent. There are at most $2T$ branch vertices and at most $3T$ paths by the degree sum and the excess. Each path has at most two internal vertices. Otherwise the reduction of Lemma 3 splits off a separate cycle on two or three of the internal vertices in every surviving term. In a term with nonzero derivative we could discard that cycle from $A$ without changing its excess. Thus
$$
                            |A|\le8T.
$$
This witness concerns a maximum over nonzero products. The support bound in Section 4 holds for every nonzero product.
