# An ordinary Foulkes comparison from overlapping sets of transfers

Research draft, 14 December 2026. Characteristic zero. Independent mathematical review pending.

Let $1\le a<b$, $k=b-a$, $\lambda\vdash ab$. Set
\[
       S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]
More than $a$ rows give $S=0$ by Pieri. Otherwise pad to $a$ rows and put
\[
        r=\#\{i\le a:\lambda_i<b\},\qquad
        s=\#\{i\le a:\lambda_i>b\}.
\]
Thus $r+s$ counts rows different from the rectangle $(b^a)$.

**Theorem 1.** For $k\ge2$ let $M=p-1$ for the least prime $p>k$. Put
\[
 n=4M,\qquad t=n+1 .                                           \tag{1}
\]
In particular $4k\le n<8k$ by Bertrand's postulate. Assume $a\ge n$ and $\lambda_a\ge t$. Then $S\le T$ whenever
\[
               b\text{ is odd}\quad\text{or}\quad
                    \max(r,s)>2(k-1).                             \tag{2}
\]
More precisely, a single equivariant linear map on these full-column components is injective under (2). Outside (2) its kernel is supported on shapes having at most $2(k-1)$ exceptional rows on each side of the rectangle. For $k=1,2,3$ one may instead take $t=3,6,13$ respectively, always with $a\ge t-1$. At $k=1$ the rectangle itself needs a separate comparison when $b$ is even.

**Corollary 1.** Under the hypotheses of Theorem 1, if $a\ge8k$ one can replace the second condition in (2) by $\max(r,s)>k-1$. Indeed the necessary equations (9) in the proof imply this by [Matching.md, Theorem 3](Matching.md). The condition on $r,s$ can be dropped altogether for $k=1,2$, and for $k\ge3$ at a cost of $4k$ additional complete columns and old slots. See [Surplus.md, Theorem 2](Surplus.md). The proof of Theorem 1 itself is independent of those arguments.

## 1. Idea and setup

The starting point is the [earlier balanced transfer](../../ordinary-1015/balanced-lift.txt). That map asks the same $D+1$ labels to donate to each of $k$ new slots, where $D=b-t$ is the residual degree. We use a common set of only $D-k+1$ donors. Each recipient then takes one letter from each of $k$ donors in its own ordered list. The lists overlap. A donor may be used late in one list and early in subsequent lists, when the receiving degree is still low. Only the last transfer in each list can fail the strict degree test. A commutator turns all these failures together into an annihilation identity for $k$ disjoint pairs of old slots.

Averaging the output erases the labels on the donors. To recover the intended derivatives, we differentiate rectangular invariants in an auxiliary matrix. The pattern of donor sets splits into four blocks. In each block the row supports are nested after ordering, so the row and column sums alone determine the binary matrix of derivatives. This keeps the cost in full columns linear in $k$.

Work in coordinate dimension $a$ with $a$ vector variables $X=(x_1,\ldots,x_a)$ and $k$ more $U=(u_1,\ldots,u_k)$, all written as columns. We take polynomial variables with the convention that the span of one column of coordinate functions is the defining representation. The coordinate and slot actions commute. For the slot action write
\[
        E_{y,z}=\sum_{h=1}^a y_h\,\partial_{z_h}.
\]
In the Fischer inner product, with squared monomial norms given by the product of factorials, $E_{y,z}^*=E_{z,y}$. For independent slots $y,z$ and a multihomogeneous polynomial $H$,
\[
 \|E_{y,z}H\|^2-\|E_{z,y}H\|^2=(\deg_z H-\deg_y H)\|H\|^2.       \tag{4}
\]
This follows by commuting the two operators. In particular a transfer is injective when the donor has strictly higher degree than the recipient.

In the source model a symmetric polynomial of degree $b$ at each of the $a$ slots and coordinate type $\lambda$ factors uniquely as
\[
                       \det(X)^t F(X).
\]
Indeed matrix Cauchy and multiplication by the determinant identify the full summands for the two shifted partitions. The residual polynomial has type $\mu=\lambda-(t^a)$, degree $D=b-t$ in each variable, and slot character $\operatorname{sgn}^t$. It is enough to work in this dimension by stability of the prescribed Schur coefficients.

Use the integers
\[
               L=a-n=D-k+1,\qquad m=D+1=L+k.
\]
The first $L$ old labels form a common set $C$. Split the other $n$ labels into four blocks of size $M$ and group these blocks in pairs. Split the ordered list of $k$ recipients into consecutive batches of sizes $\lceil k/2\rceil,\lfloor k/2\rfloor$. Give each batch one pair of blocks, called left and right.

For a batch of size $h$, line up $k$ labels of the left block followed by $2(h-1)$ labels of the right block, indexing this line from $0$. The local recipient numbered $i=0,\ldots,h-1$ uses the ordered interval
\[
                      2i,\ 2i+1,\ \ldots,\ 2i+k-1 .
\]
Write $I_v$ for the resulting list for global recipient $v=1,\ldots,k$. Unused labels are spectators. We record three properties.

* Inside a left block each label occurs at a prefix of the batch, and inside a right block at a suffix. This uses $2(h-1)< k$. The empty set is allowed. Thus the column supports in each block form a chain under inclusion.
* At position $j=0,\ldots,k-1$ in any list, the donor has occurred in at most $\lfloor(k-1-j)/2\rfloor$ previous lists. In particular the last two donors are fresh.
* The union of the first $v$ lists has size $w_v\le 2v+2(k-2)$, since a nonempty batch of $h'$ lists uses $k+2(h'-1)$ labels.

For instance, at $k=5$ the first three lists are $01234,23456,45678$ and the last two are $01234,23456$ on an entirely new line. Define
\[
      G=\prod_{v=1}^k\prod_{i\in C\cup I_v} E_{u_v,x_i}.          \tag{5}
\]
All factors commute, since none of the recipients is a donor. Write $d_i$ for the number of recipients to which label $i$ donates, counting all $k$ on $C$. The degrees of $GF$ are $D-d_i$ at old slots and $m$ at new slots. If $D=k-1$ the common set is empty and all other donors occur at most $\lceil k/2\rceil\le D$ times.

## 2. A polynomial selecting specified Taylor coefficients

**Lemma 2.** There is a polynomial $Q$ on a $k$ by $M$ matrix $A$, of degree $k$ in each column and transforming by $\det^M$ on the rows, with
\[
                         [\prod_{v,i} A_{vi}]Q=1.               \tag{6}
\]
It is a sum of products of $M$ maximal minors.

Here is a direct proof using the prime-minus-one case of the Latin square coefficient, cf. [Glynn, The Conjectures of Alon–Tarsi and Rota in Dimension Prime Minus One](https://epubs.siam.org/doi/10.1137/090773751). Let $W$ be an $M$ by $M$ matrix. Over an algebraic closure of $\mathbb F_p$, the substitution $z\mapsto Wz$ on the algebra with relations $z_i^p=0$ acts on its one-dimensional top degree by $\det(W)^M$. Indeed it preserves the relations by Frobenius. For a shear only the unchanged term of $\prod_i z_i^M$ survives, and diagonal matrices and permutations act as claimed since $M$ is even. These generate the general linear group. By density,
\[
            \det(W)^M=[\prod_i z_i^M]\prod_i(\sum_j W_{ij}z_j)^M
\]
as polynomials in characteristic $p$. Thus the coefficient of the product of all entries on the left is $(M!)^M\ne0$ modulo $p$, and in particular nonzero over $\mathbb Q$. Over $\mathbb Q$ take the coefficient of the product of all entries in the last $M-k$ rows in $\det(W)^M$. Laplace expansion along the first $k$ rows in each factor shows that the result is a sum of products of $M$ maximal minors on the remaining matrix $A$. Its degree per column is $M-(M-k)=k$. Divide by the squarefree coefficient to obtain (6).

For a $k$ by $a$ matrix $A$ take a copy $Q_B$ on each block $B$ and form
\[
        P(A)=\left(\prod_{v=1}^k\prod_{i\in I_v}\partial_{A_{vi}}\right)
                         \prod_B Q_B(A_B).                       \tag{7}
\]
The differentiated entries are distinct even when a column occurs several times. Each row has degree $n-k$, and column $i$ has degree $k-d_i$, including zero on $C$. Derivatives of a minor are signed smaller minors or zero, including repeated differentiation of the same determinant factor. Thus the products in $P$ use at most $n$ minors.

For any polynomial $H(A)$ of degree $d_i$ at each column $i$, we have
\[
       [\prod_{v,i} A_{vi}]\,P H =
       \Big[\prod_{v=1}^k \prod_{i\in C\cup I_v} A_{vi}\Big] H . \tag{8}
\]
Indeed only squarefree terms can contribute. Inside each block a contributing term of $H$ has row sums fixed by the row degrees of $P$ there. These sums equal the counts of differentiated entries in the respective rows. The column sums also equal the counts of differentiated entries. The specified zero-one matrix is unique with these margins. To see this, order the rows so that each column support is an initial segment, possible by nesting. For every $u$, the sum over the first $u$ rows is the maximum allowed by the column sums, namely $\sum_{i\in B}\min(u,d_i)$. Thus every column separately attains the maximum at every $u$. The common columns have to be supplied in full by $H$. Finally the coefficient of the complement monomial in $P$ is one by (6), since all the variables differentiated in the original squarefree monomial have exponent one. This proves (8) over any coefficient space.

## 3. Lifting and taking the adjoint

Declare on the open set of invertible $X$ that
\[
                     B(X,X A^{\mathsf t})=\det(X)^t P(A).
\]
This extends to a polynomial in $X,U$. Indeed every minor of $A$ is the ratio to $\det X$ of a determinant obtained by putting the corresponding new vectors in the indicated positions of $X$, with the orders matched. Since $P$ uses at most $n\le t$ factors, clear denominators term by term. All determinants transform by the same coordinate character. The degrees of $B$ at old slots are $t-k+d_i$, and they are $n-k$ at each new slot. Consequently $B G F$ has degree $a$ everywhere. Let
\[
       \mathcal T(\det(X)^t F)=\operatorname{Av}_{\mathfrak S_b} B G F .
\]
This is a linear equivariant map from the chosen source type into the ordinary target.

**Claim.** Its kernel on that type consists precisely of the $\det(X)^t F$ for which $GF=0$.

Substitute $U=XA^{\mathsf t}$ in the averaged polynomial, divide by $\det(X)^t$, and retain degree $D$ in each $x_i$ and the coefficient of $\prod_{v,i}A_{vi}$. After division, every permuted $B$ becomes a polynomial in $A$ alone. This follows from factoring $X$ from each of the $t$ determinants with columns chosen from $[X\ U]$. If any new role of $GF$ lands at an old slot it already has degree $m>D$ there, so that term does not survive. This excludes precisely the permutations mixing the two sets of slots.

First use the unpermuted term. For the retained old degrees, the polynomial $H$ obtained from $(GF)(X,X A^{\mathsf t})$ has exactly the column degrees in (8), since selecting a letter $x_i$ from a new slot brings one factor $A_{vi}$. Thus (8) applies. The indicated Taylor coefficient sends each new column back once to each of its donors. There are no factorials because the selected powers are all one. The result is precisely
\[
                       G^*G F .
\]
Here the adjoint is the product of the transfers $E_{x_i,u_v}$ in the opposite direction. All new degrees are exhausted. The old variables in the substitution are not differentiated during this Taylor expansion.

Permuting the new slots just permutes rows of $A$ and preserves the extraction. An old permutation $\sigma$ permutes the $x_i$ and the columns of $A$ simultaneously and multiplies the extracted term by $\operatorname{sgn}(\sigma)^t$ from the determinant. Thus the recovered expression from the full average is
\[
        \binom{b}{k}^{-1}
        \operatorname{Av}_{\sigma\in\mathfrak S_a}
               \operatorname{sgn}(\sigma)^t\, \sigma(G^*G F).
\]
Its Fischer inner product with $F$ is $\binom{b}{k}^{-1}\|GF\|^2$, since $F$ has the indicated character. This proves the claim, the reverse implication being immediate.

## 4. Converting failures into disjoint root operators

Suppose $GF=0$. By the character of $F$, this holds for every relabelling of $C,I_1,\ldots,I_k$ preserving their incidence pattern. For distinct old indices $j,l$ abbreviate $E_{x_j,x_l}$ to $E_{jl}$. We prove
\[
          E_{j_1l_1}\cdots E_{j_kl_k} F=0
        \qquad\text{whenever the $2k$ indices are distinct}.      \tag{9}
\]

First fix $C$ and apply the common transfers
\[
        F_C=\left(\prod_{v=1}^k\prod_{i\in C}E_{u_v,x_i}\right)F.
\]
This product is injective on its input multidegree. When $L>0$ even the last donor degree before a transfer is at least $D-k+1=L$, and the receiving degree is at most $L-1$. Use (4). For $L=0$ the product is the identity. The same injectivity holds if old indices outside $C$ have been modified by root operators. Each $u_v$ now has degree $L$.

We argue by induction on the number $j$ of lists already replaced by disjoint pairs. Put $v=k-j$. For every relabelling of the first $v$ lists outside $C$, and every set of $j$ disjoint ordered pairs outside $C$ avoiding these lists, the product of the pair operators and the transfers from the lists to $u_1,\ldots,u_v$ kills $F_C$. Only the incidences within the first $v$ lists are prescribed. At $j=0$ this follows from (5) and character symmetry.

For the step fix the $j$ pairs and the first $v-1$ lists. Prescribe any two further labels $p,q$ outside them and $C$. Complete the first $k-1$ positions of the $v$-th list with their prescribed overlaps, avoiding all pairs and $p,q$. This is possible since its last donor is fresh and
\[
        2j+(w_v-1)+2\le 4k-3\le n.                             \tag{10}
\]
Let $Z$ be the result of the fixed operations followed by those $k-1$ transfers to $u=u_v$. The degrees at $u,x_p,x_q$ all equal $D$ since $L+k-1=D$. Either $p$ or $q$ can fill the final position, so the induction hypothesis gives $E_{u,x_p}Z=E_{u,x_q}Z=0$. By (4) both reverse transfers also kill $Z$. The commutator $[E_{x_p,u},E_{u,x_q}]=E_{pq}$ therefore kills $Z$.

Move $E_{pq}$ through the last $k-1$ transfers, whose indices avoid $p,q$. At position $i=0,\ldots,k-2$ the donor has degree at least
\[
     D-\left\lfloor (k-1-i)/2\right\rfloor
                        > D-(k-1-i)=L+i ,
\]
where $L+i$ is the receiving degree. This is exactly where the order and overlap of the lists matter. Cancelling these injective transfers by (4) proves the induction step. At the end the root operators commute through the common transfers and we can cancel those too. For any prescribed $k$ pairs we can choose $C$ outside them by $n\ge2k$. This proves (9). Compare the equal-degree commutator in [the adjacent transfer proof](../../ordinary-1015/bottom-transfer.txt).

## 5. The untouched slots

Suppose $F\ne0$. Choose a nonzero product of a maximum number $j$ of disjoint root operators on $F$, allowing the empty product, and denote its value by $Z$. By (9), $j\le k-1$. All root operators between the $a-2j$ untouched old slots kill $Z$. These slots have degree $D$ and hence carry the determinant character $\det^D$ for their full general linear group, since elementary unipotents generate its special linear group.

There are at least two untouched slots by (10). A transposition there acts both by $(-1)^D$ and by $(-1)^t$, the latter because it commutes with the chosen root operators. Thus $b=D+t$ must be even.

By matrix Cauchy the column type of $Z$ is still $\mu$, since the old slot operators preserve its ambient isotypic space. On restriction to the untouched slots the rectangle $(D^{a-2j})$ occurs. Branching by removing $2j$ variables gives
\[
                \mu_i\ \ge\ D\ \ge\ \mu_{i+2j}
                         \qquad(1\le i\le a-2j).
\]
Indeed each removal deletes a horizontal strip and yields interlacing. Thus at most $2j$ rows lie on either side of $D$, or equivalently of $b$ after restoring the $t$ columns. This proves Theorem 1.

## 6. Small gaps

At $k=1$ take $n=2,t=3$. Use one block on two labels with $Q=A_{11}A_{12}$, and a list of one donor. The second label is spare. There are no intermediate transfers to cancel, and the left side of (10) is two. Thus (9) holds, forcing the even-$b$ rectangle in the presence of any kernel. At that rectangle the source has dimension one. The target contains it as well, since the complement in $(b^b)$ has one row $(b)$ and the determinant twist by $b$ is trivial on permutations, giving the one-dimensional symmetric weight $(1^b)$.

At $k=3$ take three disjoint lists, each of size three, one per block of size $M=4$. Here $n=12$, $w_v=3v$, and the left side of (10) is at most ten. The same proof applies with zero prior uses for each list position.

At $k=2$, $a\ge5$, $\lambda_a\ge6$, take $t=6$, $n=5$, $L=a-5$. Use two disjoint lists of size two, two blocks of size two as in (7) and one further spectator $i_0$. Multiply $P$ by $A_{1i_0}A_{2i_0}$. Now each row has degree $3=n-k$, (8) still holds, and at most $4+2=6=t$ minors occur. The left side of (10) equals five. Consequently (2) suffices in this range, and the comparison in Surplus needs only six complete columns at gap two. In particular, at $a=2s+2,b=2s+4$ with $s$ rows at $b+3$, two rows at $b$ and $s$ rows at $b-3$, the theorem applies for every $s\ge3$. These were the test shapes at the end of the earlier [review](../reserve/Review.md).

Nothing in this proof forces the kernel to be zero on all the remaining labels. The hypothesis on the number of complete columns is also used before the rank calculation, to turn auxiliary minors into polynomials and rule out incorrect placements of the added slots.


