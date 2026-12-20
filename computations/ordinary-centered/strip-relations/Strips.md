# Relations between successive Foulkes transfers

Research draft of 20 December 2026. Independent review is pending. The unrestricted ordinary Foulkes conjecture remains open.

## 1. Counting a relation only once

Two successive multiplications in a symmetric algebra can be interchanged. In a basis adapted to horizontal strips this gives an elementary rule for discarding dependent columns. Difficulties arise when two different swaps discard the same column. We give a matching theorem that tracks the resulting changes in rank. It works at every height and allows truncation at any number of strips.

Let $2\le a<b$, let $V$ be a complex vector space of dimension $h$, and put
$$
     W=S^a V,\qquad X_n=S^a(S^nV),\qquad Y_n=S^n W,\qquad
                         S^n=\operatorname{Sym}^n .
$$
Use the product in $X$ given by multiplication in each of the $a$ slots, and the polynomial product in $Y$. Both are graded modules over $Y$ because $X_1=W$. For $A=X,Y$ and $|\lambda|=an$ let $r_A(\lambda)$ be the multiplicity of $\mathbf S_\lambda V$ in $A_n$. Use partitions of length at most $h$, padded with zeros. The ordinary comparison asks whether $r_X(\lambda)\le r_Y(\lambda)$ at $n=b$.

Write $\mu\prec\lambda$ when $\lambda/\mu$ is a horizontal strip of $a$ boxes. Unless stated otherwise, order the predecessors $\mu$ in **increasing lexicographic order**. By Pieri, multiplication on the multiplicity space at $\lambda$ is a matrix with one block of columns for each $\mu$. Write
$$
     Z^A_{\lambda\mu}: A_{n-1}[\mu]\longrightarrow A_n[\lambda],
     \qquad
     t^A_{\lambda\mu}=\dim\frac{\sum_{\tau\le\mu}\operatorname{im} Z^A_{\lambda\tau}}
                                   {\sum_{\tau<\mu}\operatorname{im} Z^A_{\lambda\tau}} .
                                                                        \tag{1}
$$
Brackets denote multiplicity spaces. Sums over ordered labels always use valid predecessors. A Pieri identification is unique up to a nonzero scalar, which does not affect these ranks. Write
$$
      g_A(\lambda)=r_A(\lambda)-\sum_{\mu\prec\lambda}t^A_{\lambda\mu}.
$$
This counts new generators. It vanishes for $Y$ in positive degree and for $X$ in degree at least $a$. Indeed the adjoint of the product on $X$ transfers one letter from each donor to a new slot. With factorial norms the squared norm after a transfer minus that after the reverse transfer is the donor degree minus the receiver degree, times the original squared norm, by the commutator. The donors start at degree $n\ge a$, and the new slot has degree at most $a-1$ at each step. Thus the adjoint is injective.

**Main conclusions.** Sections 3 and 5 bound the ranks in opposite directions using earlier products and skew tableaux. The [earlier filtration argument](../averaged-pairs/Averaging.md#2-one-order-on-the-multipliers) gives an injection under termwise comparison. Here one can also compare totals. Sections 9 and 10 give a separate approach to all degrees at once. On the cokernel of $Y\to X$, every hyperplane in $W$ generates the next degree from degree $a$ onward. This gives a finite sufficient test on a single map at the square.

## 2. Strip paths and an exchange rule

A path of length $s$ from $\lambda$ is written in removal order
$$
                  P=(\lambda_1',\ldots,\lambda_s'),\qquad
            \lambda_s'\prec\cdots\prec\lambda_1'\prec\lambda .
$$
Here the primed symbols denote whole partitions. Order paths lexicographically, comparing the first removed strip by its remaining partition, then the second, and so on. For fixed end $\eta=\lambda_s'$ the paths index a Pieri basis of
$$
      \operatorname{Hom}_{\mathrm{GL}(V)}
           (\mathbf S_\lambda V,W^{\otimes s}\otimes\mathbf S_\eta V).
                                                                        \tag{2}
$$
Tensor positions of $W$ are in removal order. A leading path is the **last** nonzero component. Define two sets.

* $\mathcal P_s^+$ consists of paths that increase rank as their symmetrized images are added in order. Equivalently they are the paths that cannot lead a vector in the kernel of symmetrization.
* $\mathcal P_s^-$ consists of leading paths of nonzero vectors in the alternating subspace.

Form the sets separately at each endpoint, then take their union. Both sets contain all paths at $s=1$. The distinction between quotient and subspace will be important.

### 2.1. A basis for computing both sets

Use $h$ old vector slots and $s$ further slots labelled $1,\ldots,s$ in **addition** order, the reverse of removal. Fill the inner diagram $\eta$ with old label $i$ in row $i$. Fill $\lambda/\eta$ by the path, giving each strip its new label in addition order. Form the product of initial minors, one for each column, using the indicated slots in diagram order and the first as many coordinates as the column height.

These polynomials are highest of type $\lambda$ in the letter coordinates and highest of type $\eta$ in the old slots. Each old label in a column has all smaller old labels above it, so raising kills the minor. Cauchy decomposition on the old slots and Pieri on the new ones give exactly the dimension in (2). For independence, specialize the old slots to the identity matrix. Each column becomes a minor of the new slots on its consecutive skew rows. Order the matrix entries by row first and then by increasing slot label, giving earlier variables priority. The leading term is the diagonal product. These products record the multiset of new labels in each row, which determines the entire tableau. Thus specialization is injective on this space.

This basis is triangular with respect to the Pieri paths. To see this, keep the old slots and an initial segment of the new labels together. A column using $d$ slots of this group is alternating in them. Therefore all types on the group are dominated by the sum of the corresponding column weights $(1^d)$, one per column. This sum is the diagram at that intermediate stage. Equivalently, regarding the group of slots as vector factors and leaving later ones free, the product is the image of the tensor product of the indicated exterior powers. The partial isotypic projections for the successive groups commute by the nested tensor decompositions. Thus every path component is weakly earlier at every stage. Invertibility gives nonzero diagonal entries. Both sets above are unchanged by this triangular replacement.

### 2.2. Two strips

Take a path $(\mu,\nu)$ from $\lambda$. In each two-box skew column the new labels must be $1,2$ in that order. Exchange the numbers of unpaired ones and twos in each row. Denote the resulting intermediate partition by $\widehat\mu$. Explicitly, with $\lambda_{h+1}=0$,
$$
 c_i=\max(0,\lambda_{i+1}-\nu_i),\qquad
           \widehat\mu_i=\lambda_i-c_{i-1}-(\mu_i-\nu_i-c_i).                \tag{3}
$$
Set $c_0=0$. Row $i$ contains $c_i$ paired ones and $c_{i-1}$ paired twos. The tableau operation is the [Bender–Knuth involution, as in Pak and Vallejo, Section 3.1](https://arxiv.org/pdf/math/0408171#page=11). In the basis just constructed the swap of the two tensor factors gives exactly this exchange times $(-1)^{\sum_i c_i}$. Indeed double columns each contribute a sign. A single new entry in row $i$ has old labels $1,\ldots,i-1$ above it, so reordering single entries in the row only reorders identical column patterns.

**Pair rule.** The path belongs to $\mathcal P_2^-$ if and only if
$$
        \widehat\mu<\mu,\qquad\text{or}\qquad
        \widehat\mu=\mu\ \text{and}\ \sum_i c_i\ \text{is odd}.        \tag{4}
$$
The remaining paths are $\mathcal P_2^+$. This follows by taking the alternating line on each exchanged pair and checking the fixed lines.

For longer paths, an alternating leading path has every contiguous subpath in the corresponding minus set. A surviving symmetric path has every contiguous subpath in the corresponding plus set. Indeed the subgroup on consecutive factors acts separately for fixed surrounding path and fixed endpoints of the subpath. A leading component of an alternating vector remains leading within that block. A relation killed by the smaller symmetrizer can be inserted unchanged and is killed by the full one.

## 3. An upper bound on successive products

For $n\ge2$ define
$$
       C^A_{\lambda\mu}=g_A(\mu)+
                \sum_{\nu:\,(\mu,\nu)\in\mathcal P_2^+}t^A_{\mu\nu},
        \qquad e^A_{\lambda\mu}=C^A_{\lambda\mu}-t^A_{\lambda\mu}.    \tag{5}
$$
The path sets in a sum start at the displayed outer partition.

**Theorem 1.** For every graded equivariant $Y$-module $A$ with finite polynomial pieces of degrees $an$, one has $e^A_{\lambda\mu}\ge0$. More generally, fix $2\le k\le b$. For every path $P$ from $\lambda$ of length $2\le s\le k$, ending in $u,v$ in removal order, define $U_A(P)=0$ outside $\mathcal P_s^+$. On that set define it recursively by
$$
 U_A(P)=
 \begin{cases}
       t^A_{uv}, & s=k,\\
       \min\big\{t^A_{uv},\ g_A(v)+\displaystyle\sum_{x\prec v}U_A(P,x)\big\},
                         & s<k .
 \end{cases}                                                         \tag{6}
$$
Then
$$
            t^A_{\lambda\mu}\le g_A(\mu)+\sum_{\nu\prec\mu}U_A(\mu,\nu).
                                                                        \tag{7}
$$
In particular for $A=X$, summing (7) bounds $r_X(\lambda)$ from above without a product at degree $b$.

**Proof.** Refine the columns for $\mu$ by first using the products through its predecessors, in order, followed by a complement of dimension $g_A(\mu)$. Continue refining each product block in the same way. The contribution at a path ending in $u,v$ is at most $t^A_{uv}$, since every relation modulo earlier columns at that last step persists after the preceding fixed multiplications. It is zero if the path leads a relation under the symmetrizer. Indeed the iterated product factors through that symmetrizer by commutativity. Tensor the path relation with any vector in the remaining multiplicity space. Its other paths have the same endpoint and occurred earlier. Refining one more time yields the second bound in the minimum. This proves (6) and (7), with (5) the case of two strips. In particular the generator term must be allowed if the recursion goes below the range of surjective products.

## 4. What happens when two relations coincide

We need an elementary fact about two subspaces in a space decomposed into ordered blocks. The blocks are indexed by pairs $(i,j)$ from two ordered lists, allowing zero blocks. Use lexicographic order for elimination. For a subspace $L$, let $\ell_{ij}(L)$ be its dimension gained when intersecting with the initial segments through $(i,j)$ and just before it. This counts independent leading vectors in the block.

**Lemma 2.** Suppose $A$ decomposes over the second coordinate and $B$ decomposes over the first. Suppose also that $\ell_{ij}(A)$ is either zero or the full block dimension. Call a full block marked, ignoring blocks of dimension zero. Place
$$
\begin{aligned}
    d_{ij}&=\ell_{ij}(B)-\ell_{ij}(A\cap B)
                                   &&\text{units at a marked block},\\
    s_{ij}&=\ell_{ij}(A+B)-\ell_{ij}(B)
                                   &&\text{units at an unmarked block}.
\end{aligned}                                                        \tag{8}
$$
These are nonnegative and admit a bijection from the $d$ units to the $s$ units moving both coordinates weakly earlier. At least one coordinate strictly decreases.

**Proof.** The totals agree by the dimension formula. Let $J$ be any lower ideal in the coordinatewise order, and let $F_J$ be the direct sum over its blocks. Then
$$
       \dim(L\cap F_J)\le\sum_{(i,j)\in J}\ell_{ij}(L)
$$
for any $L$, by elimination. There is equality for $A$ and $B$ since each decomposes into fibers where $J$ is an initial segment. Now $(A\cap F_J)+(B\cap F_J)\subset (A+B)\cap F_J$. Taking dimensions gives
$$
 \sum_J\ell_{ij}(A+B)\ \ge\
          \sum_J\big(\ell_{ij}(A)+\ell_{ij}(B)-\ell_{ij}(A\cap B)\big).
$$
On a marked block the leading dimension of $A+B$ is full. On an unmarked one the leading dimension of $A\cap B$ is zero. Thus $\sum_J s_{ij}\ge\sum_J d_{ij}$, with unassigned counts set to zero. Apply the marriage theorem to any subset of $d$ units and the lower ideal it generates. The two endpoints of an edge have different markings, giving strictness.

### 4.1. A matching for three strips

Hold $\lambda$ and the endpoint $\xi$ fixed. Index paths by the two intermediate partitions $(\mu,\nu)$. Call the triple twice positive if both successive pairs satisfy the plus rule, and twice negative if both satisfy the minus rule. Take the following two sets.
* Take the twice negative triples outside $\mathcal P_3^-$.
* Take the twice positive triples outside $\mathcal P_3^+$.

**Corollary 3.** The first set matches bijectively to the second with $\mu,\nu$ both weakly decreasing in lexicographic order.

**Proof.** Let $A$ and $B$ be the alternating subspaces for the first and second adjacent swaps respectively in removal order. The first preserves $\nu$ and the second preserves $\mu$. Their leading paths are given by (4) on the respective pairs. Their intersection is the sign space since these swaps generate the symmetric group on three letters. Their sum is the kernel of symmetrization, as one sees by taking orthogonal complements in an invariant inner product. The blocks are lines. Formula (8) now gives exactly the two indicated sets.

The bijection counts paths before multiplication from the earlier grade. Its weights need not agree. For $a=3$, $b=5$, $\lambda=(8,6,1)$, the only two paths in these exceptional sets, written with their common endpoint, are
$$
\begin{aligned}
     &((7,5,0),(6,3,0),(4,2,0)) &&\text{on the negative side},\\
     &((7,4,1),(5,4,0),(4,2,0)) &&\text{on the positive side}.
\end{aligned}
$$
Their final steps have $t^Y_{(6,3,0),(4,2,0)}=1$ and $t^X_{(5,4,0),(4,2,0)}=0$. Indeed $X_3$ has no copy at $(5,4,0)$, whereas the highest copy at $(6,3,0)$ comes from $(4,2,0)$ under the second step of the [two-term formula](../averaged-pairs/Averaging.md#3-two-exact-contributions). Both ordinary multiplicities at $\lambda$ are one. To retain the weights we apply Lemma 2 after including the earlier multiplicity spaces.

## 5. A matching bound for the output

Fix $\lambda$ of size $ab$. All path sets in this section start at $\lambda$. The data in the construction come from the polynomial ring $Y$. We suppress its superscript on $r,t$ until the comparison. Write $\mathcal N_s=\mathcal P_s^-$ and use $P^-$ for the prefix obtained by removing the last vertex from a path $P$. A path $(Q,x)$ means $Q$ followed by $x$. The symbol $P^-$ is unrelated to the sign of a path.

Use levels $1$ through $k$, where $2\le k\le b$. The vertices on level $s$ are $P\in\mathcal N_s$. If $P$ ends at $v$, let
$$
      l(P)=
       \begin{cases}
             0, & s=1,\\
             t_{uv}, & s\ge2\text{ and the last two vertices are }u,v .
       \end{cases}
$$
Give it the nonnegative capacity
$$
    c(P)=r(v)-l(P)-
     \begin{cases}
       \displaystyle\sum_{x:\,(P,x)\in\mathcal N_{s+1}} t_{vx},&s<k,\\
       0,&s=k .
     \end{cases}                                                     \tag{9}
$$
In particular $c((\mu))=C^Y_{\lambda\mu}$ by (4) and (5).

Each vertex $Q\in\mathcal N_{s-1}$ ending at $w$ has receiving positions labelled by $x\prec w$ with $(Q,x)\notin\mathcal N_s$. A position has capacity $t_{wx}$. A unit from a vertex $P\in\mathcal N_s$ ending at $v$ may go to this position only if
$$
              Q\le P^-,\qquad x\le v .                              \tag{10}
$$
The first comparison is in path order and the second in partition order. A vertex counts both the units it sends and the units it receives. The sum must be exactly $c(P)$ at every level $2\le s<k$, and at most $c(P)$ at levels $1,k$. Require equality also at level $k$ if $k=b$. All counts are integers. There is no requirement to send a unit onward after receiving it.

**Theorem 4.** This matching problem is feasible. In fact some feasible choice has degree
$$
                       C^Y_{\lambda\mu}-t^Y_{\lambda\mu}              \tag{11}
$$
at every vertex $(\mu)$ of level one simultaneously. If $M_k$ is the maximum total degree at level one, then
$$
          r_Y(\lambda)\ \ge\ \sum_{\mu\prec\lambda}C^Y_{\lambda\mu}-M_k .
                                                                        \tag{12}
$$
Maximizing instead at a single vertex gives an individual lower bound for (1). Bound (12) increases weakly with depth and is exact at depth $b$.

**Proof.** First take full depth. Use the degree-$b$ Koszul complex of the polynomial ring $Y$ on $W$, on the multiplicity space of $\lambda$. Its terms and differentials are
$$
      D_s=(\bigwedge^s W\otimes Y_{b-s})[\lambda],\qquad
                     \partial_s:D_s\longrightarrow D_{s-1}.
$$
This complex is exact because $b>0$. For example the usual polynomial derivative followed by exterior multiplication gives a homotopy whose anticommutator with the differential is multiplication by $b$. Taking multiplicities is exact.

Using Pieri bases on the ambient tensor powers, $D_s$ has a triangular basis indexed by $P\in\mathcal N_s$ with a full block $Y_{b-s}[v]$ at the endpoint $v$. Indeed the alternating projection acts only on the tensor power, leaving the last multiplicity factor free. At each $s$ choose a basis of its alternating image with the indicated leading paths. In particular an alternating leading path has its prefix in $\mathcal N_{s-1}$.

For $2\le s\le b$ work inside
$$
       H_s=(\bigwedge^{s-1}W\otimes W\otimes Y_{b-s})[\lambda].
$$
Use blocks $(Q,x)$ with $Q\in\mathcal N_{s-1}$ and $x\prec w$ where $w$ ends $Q$. Each block is $Y_{b-s}[x]$. These coordinates arise by using the chosen triangular basis on the exterior factor and decomposing the last two factors by Pieri. Passing to the full tensor product leaves leading paths unchanged, since expanding the chosen exterior vector only adds earlier prefixes with the same endpoint of that prefix.

Let $A$ be $D_s$ under the inclusion separating its last exterior factor. Let $B$ be the kernel of multiplication of the last two factors in $H_s$. With nonzero scalar normalizations the restriction of this multiplication to $A$ is $\partial_s$.

* The space $A$ decomposes over $x$ and has full leading blocks at $\mathcal N_s$, zero elsewhere.
* The space $B$ decomposes over $Q$ with leading dimension $r(x)-t_{wx}$ at $(Q,x)$. Indeed a last coefficient can be completed to a relation exactly when its product is in the span of earlier products at $w$.

Apply Lemma 2. A marked block $P=(Q,v)$ sends the $d$ units of (8). An unmarked block $(Q,x)$ receives the $s$ units of (8) at the corresponding position of $Q$. These are bounded by $t_{wx}$ since the leading dimension of $A+B$ is at most $r(x)$. The order condition is precisely (10).

It remains to verify the degree equation, which couples successive matchings. Denote the total received at $P$ from level $s+1$ by $j(P)$, using zero if $s=b$. The leading dimension at $P$ of $\operatorname{im}\partial_{s+1}\subset D_s$ is
$$
                 \sum_{x:\,(P,x)\in\mathcal N_{s+1}} t_{vx}+j(P).
                                                                        \tag{13}
$$
For $s<b$, use the preceding construction in $H_{s+1}$. Multiplication is onto $D_s$ and acts separately on each prefix. Thus the initial segments ending at whole prefixes map onto the corresponding initial segments of $D_s$. The complete preimage of $\operatorname{im}\partial_{s+1}$ is $A+B$. The gain at a whole prefix $P$ is the sum over its blocks of the leading dimensions of $A+B$ minus those of $B$. This gives $t_{vx}$ at marked blocks and the received units at unmarked ones. This proves (13). At $s=b$ both sides are zero.

Exactness gives $A\cap B=\operatorname{im}\partial_{s+1}$ in the coordinates of $D_s$. By (8), $P$ therefore sends $r(v)-l(P)$ minus (13). Adding $j(P)$ gives exactly (9). At level one the image of $\partial_2$ is the entire kernel of multiplication, with leading dimension $r(\mu)-t_{\lambda\mu}$. Formula (13) gives (11). This proves feasibility and nonnegativity of every capacity.

Truncating drops incoming units at the last retained level and omits the subtraction there in (9). The resulting choice is feasible at the smaller depth. This proves monotonicity and (12) follows by summing (11). At full depth the alternating sum of the fixed degrees at levels $2,3,\ldots,b$ equals the total degree at level one since every edge joins neighboring levels. Thus all feasible choices have the same total there. This proves exactness of (12).

### 5.1. The role of exactness

For a general module $A$, the same local matchings exist. The multiplication on $H_{s+1}$ can now miss some columns in $D_s$, but its image is still a direct sum over the prefixes. Formula (13) still holds because it describes only the image of the differential. At $P$ the degree can fall short of (9) by the difference between the leading dimensions of $\ker\partial_s$ and $\operatorname{im}\partial_{s+1}$. These are nonnegative deficiencies whose sum on level $s$ is the dimension of the Koszul homology there. In particular, at level one the true degree plus the deficiency equals $C^A_{\lambda\mu}-t^A_{\lambda\mu}$. Applying the equality constraints to $X$ without controlling this homology would be unjustified.

## 6. Comparing the ranks

The sum of (7) on $X$ and the right hand side of (12) give an upper and a lower bound using only degrees below $b$ and the skew projections. The ordinary comparison follows if the upper bound does not exceed the lower one. The input bounds decrease weakly under further refinement by (6), and the lower bounds increase weakly by Theorem 4.

There is a short version at depth three. For each pair $(\mu,\nu)$ let $J^+_{\mu\nu}$ consist of the endpoints $\xi$ for which $(\mu,\nu,\xi)$ is twice positive but outside $\mathcal P_3^+$. Define $J^-_{\mu\nu}$ with negative in place of positive. Put $[z]_+=\max(0,z)$. Then
$$
\begin{aligned}
 r_X(\lambda)&\le \sum_{\mathcal P_2^+}
 \left(t^X_{\mu\nu}-
       \left[\sum_{\xi\in J^+_{\mu\nu}}t^X_{\nu\xi}-e^X_{\mu\nu}\right]_+\right),\\
 r_Y(\lambda)&\ge \sum_{\mathcal P_2^+} t^Y_{\mu\nu}
        -\sum_{\mathcal P_2^-}
             \left(e^Y_{\mu\nu}+\sum_{\xi\in J^-_{\mu\nu}}t^Y_{\nu\xi}\right).
\end{aligned}                                                        \tag{14}
$$
For the first line, expand (6) at a surviving pair and use (5), retaining $g_X(\nu)$ in both formulas. For the second, the total number sent from level two is at most the sum of its capacities. At a negative pair $(\mu,\nu)$ its capacity is $r_Y(\nu)-t^Y_{\mu\nu}$ minus the contributions of alternating leading triples. Substitute (5) to get exactly the parentheses in (14). Formula (12) additionally accounts for which destinations can be reached and at which capacities. Corollary 3 pairs the two sets of exceptional triples in (14), but the coefficients attached to a matched pair can differ.

**Example where the joint bound matters.** For $(a,b,\lambda)=(4,5,(13,6,1))$, the two-strip upper bounds on both sides are three. On the input side the only missed twice positive triple is
$$
                         ((10,6,0),(8,4,0),(4,4,0)).
$$
The last coefficient is one and the corresponding $e^X$ is zero. On the output side the missed twice negative triple is
$$
                         ((11,4,1),(8,4,0),(4,4,0)).
$$
Its last coefficient is one and there are no earlier losses in the negative pairs. Hence (14) gives $r_X\le2\le r_Y$. The three level-one vertices with capacity one are $(9,6,1),(10,5,1),(10,6,0)$. Each can receive the single unit when considered separately. Summing the individual minima would give a lower bound of zero. The joint constraint gives two. The direct ranks agree with that value.

**Dependence on the order.** For $(a,b,\lambda)=(3,5,(8,6,1))$ from Section 4 the depth-three input bound is two and the output lower bound is one. Depth four still gives these bounds. This is a loss in the estimates, since the ordinary multiplicities are equal. Section 7 recovers this missing relation by reordering.

## 7. Choosing the elimination order

One can change the order at the top input degree independently of the output matching when seeking an ordinary dimension inequality. The triangular tableau basis in Section 2 was specific to an order refining dominance. We now give a way to use the actual Pieri lines, so that no dominance condition is needed.

Fix $\lambda$ and place predecessors with $r_X(\mu)=0$ first. Order the other predecessors arbitrarily. For each $\nu$ project the alternating subspace of (2) for two strips onto the coordinates of these remaining predecessors. Let $B_\nu$ be its set of leading positions in this order. Then
$$
       r_X(\lambda)\le
       \sum_{\mu\prec\lambda} r_X(\mu)
             -\sum_\nu\sum_{\mu\in B_\nu}t^X_{\mu\nu}.                \tag{15}
$$
The ranks $t^X_{\mu\nu}$ still use the original order on the preceding degree. This follows from the proof of (7). An alternating relation with last active position $\mu$ eliminates the product through that position modulo earlier ones. Terms through absent predecessors vanish identically. At each $\mu$ the prior images so eliminated span at least the sum of their successive gains in the original order.

**Recovering the actual lines.** Use a matrix $M$ of old slots and two new slots $z,w$ as in Section 2.1, with $z$ added first and $M$ eventually specialized to the identity. On a tableau polynomial $f$ after specialization, the sum of exchanges between old letters and $z$ is
$$
  \Omega f=\sum_i\nu_i z_i\partial_{z_i}f
          -\sum_{p>i}z_p\partial_{z_i}
                    (z_i\partial_{z_p}+w_i\partial_{w_p})f .         \tag{16}
$$
Indeed, before specialization the exchange operator is
$\sum_{i,p,q} z_p M_{qi}\partial_{M_{pi}}\partial_{z_q}$.
At $M=1$ the derivative with respect to $M_{pi}$ vanishes for $p<i$ by the old raising condition and is multiplication by $\nu_i$ for $p=i$. For $p>i$, the total letter raise from $p$ to $i$ kills the vector, giving the negative of the operator in parentheses. Differentiate this identity in $z_i$ to get (16).

Put $c(\tau)=\sum_j\tau_j(\tau_j+1-2j)/2$. On the $\mu$ path the eigenvalue is $c(\mu)-c(\nu)-\binom a2$. To see this, the sum of all transpositions on $d$ tensor positions equals $(\sum_{i,j}E_{ij}E_{ji}-dh)/2$ by expansion. Commuting raises to the right on a highest vector gives the scalar $c$. Subtract the terms inside each group. Strict dominance strictly increases content, by moving boxes to earlier rows. Thus applying the product of $\Omega$ minus the eigenvalues of all strictly dominated path labels to the tableau at $\mu$ isolates its Pieri line. Coincident eigenvalues at incomparable labels do not matter by triangularity.

**Example.** Return to $(8,6,1)$ with $a=3,b=5$. The active predecessors, in the order $(7,4,1),(6,6,0),(8,4,0)$, each have input multiplicity one. At $\nu=(6,3,0)$ a basis for the projected alternating space, with the scaling of the accompanying calculation, has rows $(-16,20,0)$ and $(20,3,1)$. The last two positions are leading, both with preceding rank one. Hence (15) gives $r_X\le3-2=1$. Together with (12) at depth three this proves the comparison here, despite the failed termwise pairing in Section 4.

## 8. A certificate for the ordinary comparison

For a fixed $\lambda$ let $U$ be any upper bound from (7) summed over $\mu$, or from (15). The following certificate avoids solving for the actual transfers at $\lambda$.

Build a directed network from the matching of Section 5. It has source $s_0$ and sink $z_0$. For each vertex $P$ let $L_P$ equal $c(P)$ if its degree was required to be exact, and zero otherwise.
* Add an arc from $s_0$ to each even level vertex, and an arc from each odd level vertex above level one back to $s_0$. Add arcs from level one to $z_0$. In all three instances the interval on the arc for $P$ is $[L_P,c(P)]$.
* Orient all possible matches from the even vertex to the odd vertex, regardless of which one sent the unit in Section 5. For a receiving position $(Q,x)$ at an odd vertex, put the position just before $Q$ with a single arc into $Q$ of capacity $t_{wx}$, where $w$ ends $Q$. At an even vertex put it just after $Q$ with a single arc from $Q$ of that capacity. Connect the other end of every permitted match to the position. On the connecting arcs one may use the same capacity as the position. All arcs in this item have lower bound zero.

Impose conservation at every vertex other than the source and sink. For any set $S$ containing $s_0$ and omitting $z_0$, let $B(S)$ be the sum of upper bounds on arcs leaving $S$ minus the sum of lower bounds on arcs entering $S$.

**Corollary 5.** The ordinary comparison at $\lambda$ follows from a single set $S$ satisfying
$$
               U+B(S)\ \le\ \sum_{\mu\prec\lambda} C^Y_{\lambda\mu}.
                                                                        \tag{17}
$$
In fact $M_k=\min_S B(S)$.

**Proof.** Integral flows in this network are exactly assignments of units to the permitted matches with the required counts. Their value is the total at level one. The net flow out of $S$ is at most $B(S)$, proving sufficiency by (12). Start from a feasible integral flow, which exists by Theorem 4. Augment along paths from source to sink with unused upper capacity in the forward direction and flow above the lower bound in the reverse direction. Each integral augmentation increases the value by at least one, so the process stops. At that point take $S$ to be the vertices reachable from the source by such arcs. All leaving arcs are at their upper bound and all entering arcs at their lower bound, proving equality.

For $(4,5,(13,6,1))$ at depth three, take just the source. The only positive level-two capacity is one at $((11,4,1),(8,4,0))$ and the terminal level has lower bounds zero. Thus (17) reads $2+1\le3$. The same cut at $(3,5,(8,6,1))$ after reordering the input gives $1+1\le2$.

For a cut that improves on the source alone, take $(3,5,(9,4,2))$ at depth four. Delete vertices of zero capacity and their incident matches, which carry no flow. The only remaining even vertex is $P=((8,3,1),(7,1,1),(5,1,0),(3,0,0))$. Its capacity is one and there is no level-three vertex of positive capacity. Taking $S=\{s_0,P\}$ instead of $\{s_0\}$ reduces the cut bound from one to zero, giving $r_Y\ge2$.

**A limit of reordering.** For $(4,5,(9,8,3))$ there are five active input predecessors. Of their $120$ orders, $96$ give two in (15) and $24$ give three. Both actual multiplicities are one. Thus no choice of this order alone can prove (17). At depth four (7) gives one, so a longer relation recovers the missing unit on the input side.

Full depth recovers the exact output total. It is open whether some choice of order, depth and cut gives (17) uniformly, possibly with further input relations.

## 9. Can one comparison at the square propagate to every degree?

Here is a different sufficient condition that asks for a single map of modules. Let $\phi:Y\to X$ be the algebra homomorphism extending the identity on $W$. Write
$$
       I=\ker\phi,\qquad R=Y/I,\qquad D=X/\phi(Y),\qquad J=Y I_a .
$$
The cokernel $D$ is an $R$-module. In each degree the ordinary comparison is exactly the assertion that every multiplicity in $D_b$ is at most its counterpart in $I_b$. At the square, $X_a=Y_a$ as representations, so complete reducibility gives $I_a\simeq D_a$. Moreover $D_{\ge a}$ is generated by $D_a$ by the surjectivity in Section 1.

Use relative degree $d=b-a$ and put the generators in relative degree zero. Form two submodules
$$
\begin{aligned}
  N &=\ker\big(R\otimes I_a\longrightarrow J/IJ\big),\\
  H &=R\cdot\ker\big(R_1\otimes D_a\longrightarrow D_{a+1}\big)
                                      \ \subset R\otimes D_a .
\end{aligned}                                                        \tag{18}
$$
The arrows are multiplication. In the first line the quotient by $IJ$ makes the map well defined for coefficients modulo $I$. The second line retains only the relations generated by one multiplication.

**Proposition 6.** Suppose an equivariant isomorphism $B:I_a\to D_a$ satisfies
$$
                         (1\otimes B)N\subset H .                     \tag{19}
$$
Then the ordinary comparison holds for this $a,V$ and every $b\ge a$.

**Proof.** Condition (19) gives successive equivariant surjections
$$
        J/IJ\longrightarrow (R\otimes D_a)/H\longrightarrow D_{\ge a}.
$$
Indeed the first is induced by an isomorphism on free modules and the second by multiplication. Now $J_b\subset I_b$, so the comparison follows.

There is a finite linear test for (19) at fixed $a,V$. On any finite homogeneous generating set of $N$, project the images under $1\otimes B$ modulo $H$. Vanishing gives linear equations on the equivariant maps $B$. Such a set exists because $R$ is a quotient of a polynomial ring in finitely many variables. Invertibility then asks whether the determinant on the resulting solution space is a nonzero polynomial, with the empty determinant equal to one.

If $N$ is generated in relative degree one, only its first degree needs to be tested. In general higher relations can intervene. Condition (19) uses no products into $D_b$ for $b>a+1$, but computing $N$ can itself be difficult. The existence of $B$ in (19) is unproved. The unrestricted conjecture remains open.

## 10. A finite length theorem from one multiplication

We give a degree bound for (19) using only one multiplication of the cokernel, even before imposing the equations of $R$. Write $U^\vee$ for the complex linear dual of $U$.

**Theorem 7.** Let $n\ge a+1$ and $0\ne p\in W^\vee$. Then
$$
                  D_n=(\ker p)D_{n-1}.                               \tag{20}
$$
In particular the image of the dual product on $D_n^\vee$ in $W^\vee\otimes D_{n-1}^\vee$ contains no nonzero tensor of rank one.

**Proof.** First take $p=\ell^a$ for $0\ne\ell\in V^\vee$. Represent $F\in X_n^\vee$ by a symmetric polynomial in $a$ vectors $v_i\in V$, homogeneous of degree $n$ in each. Up to a common scalar the dual product on $X$ is
$$
                     \Delta F=\prod_{i=1}^a \partial_{v_i;u} F ,
$$
where the derivative in slot $i$ has direction $u\in V$. Indeed evaluation at $u$ pairs the extracted factor with $u^a$, which multiplies each slot by $u$. The product is onto by Section 1, so $\Delta$ is injective.

We claim that
$$
             \Delta F=\ell(u)^a G(v_1,\ldots,v_a)
             \quad\Longrightarrow\quad
             F\in\mathbb C\prod_i\ell(v_i)^n .                        \tag{21}
$$
Choose $e$ with $\ell(e)=1$ and write $v_i=x_i e+y_i$ with $y_i\in\ker\ell$. First we bound the degree of $G$ in each $y_i$. Fix $i$ and restrict $u=se+tz$, $v_i=xe+yz$ with $z\in\ker\ell$ arbitrary and $x,y$ scalar. The last derivative, taken in slot $i$, is $s\partial_x+t\partial_y$. It commutes with
$$
                   L=\partial_s\partial_y-\partial_t\partial_x .
$$
Before this last derivative the degree in $s,t$ is $a-1$, so $L^a$ kills the left side of (21). On the right it gives $a!\partial_y^a G$ after restriction. Since $z$ is arbitrary, $G$ has degree at most $a-1$ in each $y_i$.

Split $F=F_0+F_1$ by taking in $F_0$ precisely the terms divisible by every $x_i$. At $u=e$ we have $G=\prod_i\partial_{x_i}F_0$. Differentiation is injective on these monomials and preserves the degrees in the $y_i$, so the same bound $a-1$ holds for $F_0$. Every term of $\Delta F_1$ has degree at least $n-1$ in some $y_i$ because that slot started with no $x_i$. Since $n-1\ge a$, these terms cannot enter either $\ell(u)^aG$ or $\Delta F_0$. Hence $\Delta F_1=0$ and $F_1=0$.

Use divided powers in the remaining coordinates. With $f_{\mathbf d}$ of multidegree $\mathbf d$ in the $y_i$, write
$$
     F=\sum_{\mathbf d}f_{\mathbf d}(y_1,\ldots,y_a)
                 \prod_i\frac{x_i^{n-d_i}}{(n-d_i)!},
       \qquad f=\sum_{\mathbf d}f_{\mathbf d}.
$$
Take $u=e+tz$. In degree $n-1$ in each slot apply the same convention, deleting the divided powers of $x_i$ after expansion. An $x_i$ derivative leaves the coefficient unchanged. A $y_i$ derivative lowers $d_i$ by one, leaving the corresponding divided power unchanged. Thus the hypothesis of (21) becomes
$$
           \prod_i (1+t\partial_{y_i;z}) f = f
                             \qquad(z\in\ker\ell).                   \tag{22}
$$
The coefficients of positive powers of $t$ on the left, viewed as operators, generate all positive-degree invariant constant-coefficient differential operators as a nonunital algebra. Indeed Newton identities give the power sums in the directional derivatives. Polarizing in $z$ gives the sums over slots of every nonconstant monomial in the derivatives of a single slot. Products of these sums give the sums over distinct slots after subtracting terms with coincident slots, by induction on the number of slots used. Those distinct-slot sums span the invariants by orbit averaging.

The polynomial $f$ is invariant under slot permutations. For any positive-degree homogeneous component $f_j$ of $f$, the operator $\overline{f_j}(\partial)$ in a fixed coordinate basis is invariant. By (22) it kills $f$. Evaluation at the origin gives the sum of the squared absolute coefficients of $f_j$ weighted by the monomial factorials. Hence $f$ is constant. This proves (21).

A nonzero multiple of the product in (21) does not annihilate $\phi_n(Y_n)$ since it pairs nontrivially with $\phi_n((e^a)^n)$. Thus there is no such nonzero $F$ in $D_n^\vee$. By duality this proves (20) for $p=\ell^a$.

Finally, failure of (20) is closed in $\mathbb P(W^\vee)$ by the rank minors of multiplication restricted to the hyperplane bundle, and is invariant under $\mathrm{GL}(V)$. Every nonempty such closed locus contains a pure power. Indeed choose a vector where $p$ is nonzero and scale all other coordinates to zero in an adapted basis. This proves (20) everywhere.

### 10.1. A finite test from the square and the next degree

Let $m=\dim D_a$ and $T=\ker(W\otimes D_a\to D_{a+1})$. Set
$$
                     E=(Y\otimes D_a)/(Y T).
$$
This surjects onto the middle module in Proposition 6. Here $R_1=W$ because $\phi_1$ is the identity.

**Corollary 8.** One has $E_d=0$ in every relative degree $d\ge m$. Consequently (19) only needs testing for $1\le d<m$. In particular $D_{a+d}=0$ for $d\ge m$.

**Proof.** If $m=0$ the assertion is immediate. Take $m>0$. By Theorem 7 the bilinear forms $T$ have no common zero on $\mathbb P(W^\vee)\times\mathbb P(D_a^\vee)$. Indeed a common zero would be a decomposable tensor in the annihilator of $T$, which is the image of the dual product.

The Koszul complex on $T$ is exact there since locally one section is a unit after trivialization. Twist by $\mathcal O(m,1)$. For surjectivity on sections at the last map it is enough that
$$
               H^{j-1}(\mathcal O(m-j,1-j))=0\qquad(j\ge2),
$$
by successive connecting maps, with the exterior factors of $T$ constant. Use the [cohomology of projective space](https://stacks.math.columbia.edu/tag/01XS) and the [product formula](https://stacks.math.columbia.edu/tag/0BEC). Put $q=\dim W$. The second factor can contribute only in degree $m-1$ with $j\ge m+1$. For total degree $j-1$ the first factor must then contribute in positive degree $j-m$, necessarily $q-1$. But at $j=m+q-1$ its twist is $1-q$, too large for positive top cohomology. This argument includes a zero-dimensional factor.

Thus $Y_{m-1}\otimes T\to Y_m\otimes D_a$ is onto. This proves $E_m=0$ and generation gives the rest. Relative degree zero has $N_0=0$, proving the test range.

A version using only the square and the next degree dispenses even with $R$. Require $1\otimes B$ to carry $\ker(Y_d\otimes I_a\to Y_{a+d})$ into $Y_{d-1}T$ for $1\le d<m$. The source kernel uses ordinary polynomial multiplication. By the vanishing just proved this condition gives $J\twoheadrightarrow E$ in all degrees, hence is sufficient. Passing to $R$ in (19) can weaken this requirement.

The dimension $m$ may be very large. The bound expresses a consequence of the linear relations alone. It does not compare the two modules in the intervening degrees, and a uniform solution to the linear conditions with invertible $B$ is still missing.

## 11. What would a defect of rank two look like?

Fix $n\ge a+1$ and now allow the number of letters to vary. A strengthening of (20) would allow every subspace of codimension two in $W$. By duality and Theorem 7 this fails exactly when some nonzero member of $D_n^\vee$ has a dual product of rank two.

View $F\in X_n^\vee$ as a polynomial of degree $a$ on $S^n V$. With compatible nonzero scalar normalizations the same dual product is the polynomial $F(LQ)$ in $L\in V$ and $Q\in S^{n-1}V$. Indeed multiplication by $L^a$ sends $Q^a$ to $(LQ)^a$ in the slot algebra. The rank here is the dimension of the span of the coefficient polynomials in $L$ as $Q$ varies. Also
$$
    F\in D_n^\vee\quad\Longleftrightarrow\quad
                     F(L_1\cdots L_n)=0\quad\text{for all } L_i\in V .
$$
This follows by spanning $Y_n$ with products of pure powers. In particular $D_n=0$ for at most two letters because all complex binary forms split.

**Proposition 9.** A defect of rank two exists in some dimension if and only if there is a letter space $U$ with independent $x,y\in U^\vee$ and a nonzero homogeneous polynomial map
$$
       A:S^n U\longrightarrow (S^{n-1}U)^\vee
                       \qquad\text{of degree }a-1
$$
satisfying both identities
$$
\begin{aligned}
    A(LQ)(Q)&=0,\\
    A(LQ)(LP)&\in\operatorname{span}\{x(L)^a,x(L)^{a-1}y(L)\}
                     \quad\text{as a polynomial in }L .
\end{aligned}                                                     \tag{23}
$$
Here $Q\in S^{n-1}U$ and $P\in S^{n-2}U$ are arbitrary.

**Proof.** First suppose (23). Add one letter $z$ and define a degree-$a$ polynomial on $S^n(U\oplus\mathbb C z)$ by
$$
            \widetilde F(T+zQ+z^2P+\cdots)=A(T)(Q).
$$
The arguments on the right vary independently, so this is nonzero. Its product is
$$
   \widetilde F\big((L+tz)(Q+zP+\cdots)\big)
                  = A(LQ)(LP+tQ) = A(LQ)(LP).
$$
On a product of $n$ linear factors it is therefore independent of the $z$ coordinate of the first factor. By symmetry the same holds for every factor. Setting all those coordinates to zero gives zero. Thus $\widetilde F$ belongs to the dual cokernel. Its product has rank at most two by (23), hence exactly two by injectivity and Theorem 7.

Conversely, the locus of products of rank at most two in the projective dual cokernel is closed and invariant. If nonempty it contains a highest line. Indeed diagonal scaling first gives a weight vector by taking a limit. Among such vectors choose a lexicographically largest weight in the locus. Any nonzero simple raise would give a larger weight by taking the leading term in the corresponding one-parameter unipotent action. Use the order on the dual letters for this argument.

For such an $F$ the two-dimensional coefficient space in $S^a V^\vee$ is invariant under the upper triangular action. It is spanned by monomials and is closed under replacing any letter by an earlier one. Thus it is spanned by $x^a,x^{a-1}y$ for the first two dual letters. There must be some $v\in\ker x\cap\ker y$ for which
$$
                   A(T)(Q)=dF_T(vQ)
$$
is nonzero. Otherwise $F$ factors through the binary quotient by $\ker x\cap\ker y$, where vanishing on split forms forces zero. Take $U=V$. Varying $L$ by $tv$ in $F(LQ)$ gives the first identity. Varying $Q$ by $tvP$ gives the second. This proves the equivalence.

### 11.1. Detecting a missing letter

The first identity in (23) has a meaning on its own. Say a direction $v$ is absent from a polynomial on $V$ if the polynomial is unchanged by adding any multiple of $v$ to its argument.

**Corollary 10.** At fixed $a,n$, consider the linear map
$$
       A\longmapsto\big((L,Q)\longmapsto A(LQ)(Q)\big).              \tag{24}
$$
It is injective for every $U$ if and only if the following implication holds for every $V$ and $F\in X_n^\vee$. If $v$ is absent from $L\mapsto F(LQ)$ for every $Q$, then $F$ factors through $S^n(V/\mathbb C v)$.

**Proof.** Differentiating gives $A(T)(Q)=dF_T(vQ)$ in the kernel of (24). If $A=0$, the polynomial is constant in the directions $vS^{n-1}V$, exactly the kernel of the quotient to $S^n(V/\mathbb C v)$. Conversely any nonzero element of the kernel of (24) gives the polynomial $\widetilde F$ above. Its product omits the letter $z$ but $\widetilde F$ depends on the component $zQ$. In fact the same argument with split forms places it in the dual cokernel without using the second identity.

Suppose $D_n$ is nonzero for some letter space and let $h_0$ be the least dimension supporting it. Injectivity of (24) for every $U$ would imply a lower bound of $h_0$ for the rank of every nonzero dual product on $D_n^\vee$. Indeed take a highest line in the closed locus of products of minimum rank $r$ in a fixed dimension. Its coefficient space has $r$ monomials. If any uses the $j$th letter then closure under upper triangular substitutions forces the $j$ monomials obtained by retaining one of the first $j$ letters and filling all other positions by the first. Hence only the first $r$ letters occur. Corollary 10 would force the polynomial itself to descend to $r$ letters. It still vanishes on all split forms, giving $r\ge h_0$.

**The first identity on two letters.** For a binary form $T=L_1\cdots L_n$ with distinct projective factors, the $n$ products $T/L_i$ form a basis of $S^{n-1}U$. Indeed evaluation where $L_j$ vanishes kills all of them except $T/L_j$. Thus the first identity alone gives $A(T)=0$ on a dense set and $A=0$. In higher dimension split forms need not be dense.

**A check outside the degree range.** For $a=3,n=2$ on three letters identify a quadratic form $T$ with a symmetric matrix. Fix a nonzero coordinate row $c$ and take $A(T)=c\operatorname{adj}(T)$. This is a nonzero quadratic map. The matrix of $LQ$ is $(LQ^{\mathsf T}+QL^{\mathsf T})/2$ in column coordinates. For independent $L,Q$ it has rank two with image spanned by $L,Q$. Its adjugate kills this image. For dependent inputs the adjugate vanishes. Thus both equations of (23) hold with zero on the left. Here the dual product itself can have a kernel. The construction does not give a rank-two obstruction in the range of Proposition 9.

The two identities together retain the exact rank-two question for $n\ge a+1$. Even a proof excluding rank two would still leave the general comparison in Proposition 6 open.
