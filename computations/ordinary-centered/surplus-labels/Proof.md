# Singletons with a bounded excess of labels

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. The restriction

Use $b=a+1$. At an ordinary failure
$$
                 [s_\lambda] h_a[h_b]>[s_\lambda]h_b[h_a]
$$
take any nonzero letter highest vector $F$ of type $\lambda$ in the kernel of
$$
     M=\operatorname{Av}_{a+1}\prod_{i=1}^a E_{ui},
                      \qquad E_{ij}=z_i\cdot\partial_{z_j}.
$$
Here the input is symmetric in $a$ vector slots, each of degree $b$, and $u$ is a new slot. Use $a$ letter coordinates. Equivariance and matrix Cauchy supply such a vector.

Fix $r\ge2$. As in the [balanced case](../singleton-blocks/Proof.md#1-statement), an ordered bracket $[I]$ on $r$ labels is the determinant differential in the first $a-r$ coordinates on the slots outside $I$ in increasing order, signed by the permutation listing $I$ first. Use products without projection. The degree at a label counts its appearances in the bracket lists. For a monomial $G$ of order $k$ (number of brackets), put
$$
      s(G)=|\operatorname{supp}G|-k,\qquad
      n_1(G)=\#\{i:\deg_iG=1\},\qquad m(G)=\max_i\deg_iG.
$$
The support consists of labels of positive degree. Products with $s=0$ are balanced. Labels of degree one are singletons.

Consider a sequence of failures with $a\to\infty$, and fix a nonempty balanced monomial $Q$ such that for every fixed number of disjoint copies their product acts nontrivially on $F$ infinitely often. We call a fixed polynomial persistent if it retains this property on adjoining arbitrarily many disjoint copies of $Q$ on fresh labels. In this definition all labels of a given pattern are distinct unless specified to coincide, and a relabeling only introduces a common sign and permutes the resulting slots. The sizes of the fixed patterns do not grow with $a$.

Use the following generous thresholds for integers $L\ge m(Q)$,
$$
 \begin{aligned}
       N_0(L)&=r+5,\\
       N_1(L)&=N_0(L)+r+20,\\
       N_s(L)&=N_{s-1}(L+1)+L+6s+2r+30\quad(s\ge2).
 \end{aligned}                                                        \tag{1}
$$

**Theorem 1.** There exists a fixed persistent polynomial $B$ with the following property for each fixed $S\ge1$ and $L\ge m(Q)$. After adjoining a fixed number of disjoint fresh copies of $Q$ to $B$, write the resulting product as $B'$. Then $B'F\ne0$ infinitely often. For all sufficiently large indices, every nonempty monomial $G$ on fresh labels with $G B' F\ne0$ satisfies

* $s(G)\ge0$, and if $s(G)=0$ then $n_1(G)=0$,
* if $s(G)=1$ then $n_1(G)<N_1(L)$, **regardless of $m(G)$**,
* if $2\le s(G)\le S$ and $m(G)\le L$ then $n_1(G)<N_{s(G)}(L)$.

These conclusions also hold on every subcollection of $G$ by commutation. For a single extra label the estimate in (1) is independent of the other degrees. The existence of a repeating balanced pattern is a hypothesis. We do not deduce the unrestricted comparison.

## 2. A maximum and private sets of labels

Use the ordinary bracket ring on $r$ rows and the operator $R$ keeping all terms modulo the squares of the entries in a chosen row. The differential substitution respects the bracket identities by exterior duality. Call a nonzero polynomial admissible here if it is homogeneous in the individual labels, has positive order, and has either of the following forms.

* Its support size is at most its order and $R$ kills it. This includes any support smaller than the order.
* It is balanced of **even** order and has a singleton.

Maximize the number $p$ of disjoint admissible factors in a persistent product. The empty tuple is allowed. The maximum is finite by the [squarefree-row theorem](../squarefree-descent/Proof.md#1-statement) and the [balanced singleton theorem](../singleton-blocks/Proof.md#1-statement), expanding a homogeneous polynomial of the second kind into monomials. In particular $Q$ has no singleton.

We work with **any** tuple $P=P_1\cdots P_p$ of disjoint admissible factors, including tuples of replacements whose persistence is unknown. In the presence of such a tuple an additional disjoint admissible factor gives a nonpersistent product by maximality. A fixed nonpersistent product vanishes eventually with sufficiently many disjoint copies of $Q$, also after multiplication by any further commuting operators of our bracket algebra. This follows by negating the definition, and applies uniformly to finitely many patterns up to relabeling. Write
$$
        e=\sum_i(\operatorname{ord}P_i-|\operatorname{supp}P_i|)\ge0 .
$$

Recall the [output coefficient rule](../bounded-pieri/Proof.md#7-three-disjoint-sets) for $MF=0$. Use brackets of size $r+1$ on the output and view their formal columns as an extra row $x$ above the old $r$ rows. At receiver $w$ substitute the first basis vector at $w$ and reduce modulo the squares of $x$ elsewhere. At each fixed set of marks (positions of exponent one) use the resulting old bracket coefficient on $F$, followed by transfers to $w$ from the unmarked old positions. The sum over receivers and marks vanishes with the orientation signs. At a fixed receiver and multidegree the sign for the coefficient expansion is common.

As in [the private group construction](../singleton-blocks/Proof.md#3-private-groups-of-labels) take each $P_i$ with an even number of added disjoint copies of $Q$. With $m$ brackets in this product pad the set of labels by degree-zero positions to size $m$. Use $m$ output brackets on the set, prescribing the coefficient marking the whole set to be this product. This is possible for sufficiently many copies by the [bounded coefficient theorem](../bounded-pieri/Proof.md#1-results). For even $m$ use surjectivity. For odd $m$ the outgoing map vanishes on the desired product by $R P_i=0$, so use exactness. At an external receiver every mark on this set is forced. At an internal receiver any resulting nonzero coefficient has $m$ old brackets on at most $m-1$ labels, giving an admissible factor in place of $P_i$.

Additional separate sets each giving a sufficiently large fixed even number of copies of $Q$ supply a reserve. At most one set is hit by the receiver. If a reserve set is hit we may discard its old polynomial when proving vanishing by commutation. Thus we always keep $p$ disjoint admissible factors and can make the unhit reserve as large as needed. The next output factors can share labels with the $P_i$ only at explicitly specified positions. In a coefficient calculation we first fix the marks within each private and reserve set and then those in the next factors, requiring disjointness of the marks. This permits the prescribed linear combinations on every unhit set.

## 3. Induction and attached positions

We prove simultaneously for all tuples of size $p$ that $PG$ is nonpersistent whenever $G$ is a fresh monomial with
$$
                 s(G)=s\ge0,\qquad m(G)\le L,\qquad n_1(G)\ge N_s(L).  \tag{2}
$$
Induct on $s$, allowing arbitrary $L$. Negative excess of labels is already excluded by maximality. Suppose $PG$ is persistent. Each singleton of $G$ is in a different bracket. Indeed if two were together, dropping that bracket reduces $s$ by at least one and loses at most $r$ singletons. This is impossible by the induction or by maximality. The thresholds in (1) are increasing in $s$ and nondecreasing in $L$.

For this fixed $G$, consider the products $P G_j$ obtained by replacing $j$ singleton positions of $G$ by labels from the support of $P$ (with no such choices when $p=0$ and $j>0$). We call these the attached positions. Their labels can repeat, but there is at most one such position per bracket. We show nonpersistence in descending order
$$
                            j=s+1,s,\ldots,0.
$$
The step from $j+1$ is used only near the end. At a given $j$ suppose $P G_j$ persistent and include many more disjoint copies of $Q$ in the product $G_j$, increasing its order to $k$. Use the same padding in $G$ before attachment. We continue to call these padded monomials $G_j$ and $G$. The padding is fixed first and can ensure every use below of the bounded coefficient theorem on a large even order. Neither the singletons nor $s(G)$ change.

Put
$$
       \delta=\mathbf 1_{j=s+1},\qquad
       l=3+s+\delta-j,\qquad
       b_0=3+s+\delta+\sigma ,
$$
where $\sigma\in\{0,1\}$ makes $k-b_0$ even. Take **any** $l$ free singleton labels as donors, writing the first three as $i_1,i_2,i_3$. Distinguish the $l$ donor factors and the $j$ attached factors, as well as one more singleton factor at $h$ if $\sigma=1$. These are $b_0$ factors. Let $V$ consist of the $k+s-b_0$ remaining labels of $G$, deleting the distinguished singleton labels before any attachments. Reserve $s$ further singletons $c_1,\ldots,c_s$ in $V$. There are enough by (1). In every distinguished factor write $[t A_t]$ with the list $A_t$ in $V$ consisting entirely of original nonsingletons. The index $t$ refers to the occurrence when needed.

## 4. The output brackets

On these $k$ factors use the following output of order $k$.

1. Use $[u i_\nu A_{i_\nu}]$ for $\nu=1,2,3$. If $\sigma=1$ replace the third one by
$$
                    [u h A_h]\,[h i_3 A_{i_3}].
$$
2. List $\min(j,s)$ attached positions followed by the extra donors beyond the first three. The list has size $s$. For entry $t$ in position $\nu$ use
$$
                              [c_\nu\, t\, A_t].
$$
If $\delta=1$, for the last attached position use $[z\,t\,A_t]$ with $z$ a new old label outside the support of every old factor.
3. On $V$ use $k-b_0$ output brackets. Prescribe their coefficient with marks exactly $V\setminus\{c_1,\ldots,c_s\}$ to be the remaining old product. This uses the even case of the bounded coefficient theorem with degrees at most $L$. Include all indicated positions even if some degree in the remaining old product is zero.

Call these three parts together the active factors. Their output degrees are three at $u$, two at $h$ when present, one at each free donor and at $z$ when present, and the attachment multiplicity at each attached label. At every member of $V$ the degree is its original degree plus one. Each $c_\nu$ occurs once in part 2 and once in part 3.

We claim that, with the reserve chosen large enough, the only surviving coefficient comes at receiver $u$ with precisely $G_j$ from the active factors. All exclusions below take place **before** the transfers. We can expand the output into monomials when proving vanishing, keeping the unhit prescribed coefficients on the private and reserve sets.

### 4.1. Receiver in the remaining set away from the $c_\nu$

If $w\in V\setminus\{c_\nu\}$, keep just part 3 of the active factors. Its old order is $k-b_0$ and its support has size at most $k-b_0+s-1$. It is fresh relative to the private sets. For $s=0$ this suffices. For $s=1$ equality of support and order requires the unique $c_1$ to appear. Its degree there can only be one. Since $k-b_0$ is even, this gives an admissible factor. This step imposes **no bound** on the degree lost at $w$.

For $s\ge2$ the maximum degree in part 3 after taking the coefficient is at most $L+1$. Among the original singletons at least $N_s(L)-b_0-s$ are in $V$ away from the $c_\nu$. Each has degree two in part 3 before choosing marks. If the receiver occurs $t$ times in part 3, the number of nonreceiver positions in $V$ left unmarked by that part is $s-1+t$ with $t\le L+1$ (the formula includes $t=0$). Thus at least
$$
                     N_s(L)-b_0-s-(s+L+1)
$$
of these singletons still have degree one there, allowing also for the receiver. This suffices for the smaller-$s$ induction with $L+1$ in (1).

### 4.2. Other receivers except $u$

There remain receivers outside the active labels, at a donor, at an attached label, at $h$ or $z$, or at a $c_\nu$. Let $d$ be the number of distinct attached labels. The active factors use
$$
                         n=k+s+1+\delta+d-j
$$
labels, including $u$. Write $t_w$ for the active output degree at $w$ and $\epsilon=\mathbf 1_{t_w>0}$. Exactly $k-t_w$ marks are needed in the active factors, so the number of their nonreceiver labels left unmarked by them is
$$
                    q=n-\epsilon-k+t_w\le s+3 .
$$
Here a receiver at an attached label has $t_w-1\le j-d$, and the other internal receivers have degree at most two.

Let $q_A$ count the attached labels among those $q$ unmarked positions, and let $j'$ count the retained occurrences of attached labels after the choices. Then
$$
          j'-q_A=j-d-\mathbf 1_{w\ {\rm attached}}(t_w-1).
$$
In fact each nonreceiver attached label of multiplicity $m$ contributes $m-1$ to the difference, whether or not marked. Drop the $j'$ factors retaining these occurrences, one per occurrence. The remaining order $k-j'$ is on fresh labels, including when a private set was hit and replaced. Its support size is bounded by
$$
          |V|+\sigma+1-\mathbf 1_{w\in\{h,c_1,\ldots,c_s\}}+q-q_A
                              \ \le\ k-j'+s-1 .                        \tag{3}
$$
Absent positions are ignored. Indeed $V,h,u$ account for all possible labels except attachments and degree-one positions, which latter can survive only when unmarked. For the inequality, the excess over the claimed bound after substitution is
$$
              t_w-\epsilon-\mathbf 1_{w\in\{h,c_1,\ldots,c_s\}}
                              -\mathbf 1_{w\ {\rm attached}}(t_w-1)=0 .
$$
If $s=0$ use maximality. Otherwise the old degree bound on the fresh labels is $L+1$ (in particular $L\ge r\ge2$). At least $N_s(L)-b_0-s-(s+3)$ original singleton labels remain singletons. Indeed those in $V$ away from $c_\nu$ occur only in part 3, and a mark on such a label reduces its degree to one. Apply the smaller-$s$ induction.

### 4.3. Receiver $u$

Every attached label is marked in its private set. If any free donor is marked, drop the $j$ factors retaining the attached labels. This leaves order $k-j$ on at most $|V|+\sigma+l-1=k-j+s-1$ fresh labels, since $z$ occurs only in a dropped factor. Use the same exclusion as in (3). The active factors need $k-3$ marks and the only possible positions besides donors and attachments are $V,h,z$, numbering exactly $k-3$. Thus when all donors are unmarked every one of these latter positions must be marked.

If some $c_\nu$ is marked in part 3 it disappears from that part, giving excess at most $s-1$ there. Every original singleton in $V$ away from the $c_\nu$ still has degree one there. Use the smaller-$s$ induction again. Consequently every $c_\nu$ must be marked in part 2. The position $h$, when present, must be marked in the factor containing $i_3$, and $z$ must be marked when present. Part 3 gives its prescribed coefficient. This leaves exactly $G_j$ up to a common sign.

The choices above involve only finitely many active and private patterns up to relabeling. Each smaller-$s$ invocation applies with **any** tuple of size $p$ after replacing a hit factor if necessary. We take a reserve sufficient for all the exclusions.

## 5. From the transfers to a determinant

Let $g$ be the full old product applied to $F$, including $P,G_j$ and all additional copies. Write $K$ for its total order, $D=b-K$, $I$ for all the free singleton labels of $G_j$, and $Z$ for all slots outside the full old support. Then
$$
   |Z|=D-1+e-s+j,\qquad
   |I|\ge\max(r+2,l+1).
$$
Slot degrees on $Z$ and $I$ are $D$ and $D+1$ respectively. By persistence $g$ is nonzero infinitely often, with $D$ arbitrarily large. In using the construction we may prescribe the $e+\delta$ zero positions in the private sets and at $z$ arbitrarily in $Z$, and the $l$ donors arbitrarily in $I$. The derivative $g$ is unchanged up to nonzero scalars. Writing $T_J=\prod_{v\in J} E_{uv}$ we obtain
$$
        T_J T_A g=0,\qquad J\subset Z,\quad |J|=D+2-l,\quad
                               A\subset I,\quad |A|=l .                \tag{4}
$$
Indeed $|Z|-e-\delta=D+2-l$. This is the reason for the extra position when $j=s+1$.

For distinct $i,i'\in I$ use the same $J$ and $l-1$ other donors as common first transfers. They are all injective in that order by the factorial norm identity
$$
       \|E_{uv}f\|^2-\|E_{vu}f\|^2=(\deg_v f-\deg_u f)\|f\|^2.
$$
At the last step the degrees agree, so (4) implies the reverse transfers also kill the common vector. Commuting a reverse with the other forward transfer and cancelling the common strict steps gives
$$
                             E_{ii'}g=0\quad(i\ne i'\in I).
$$
Thus the slots of $I$ transform by $\det^{D+1}$.

### 5.1. An unused zero position

Suppose $e+\delta>0$. As in the [extra zero argument](../singleton-blocks/Proof.md#6-when-there-is-an-extra-zero-position), apply (4) to $T_Jg$. By the determinant character on $I$, all products of $l$ transfers from $I$ to $u$ kill this vector. Indeed ordered independent combinations of the $l$ transfers are dense among all combinations. It follows that on $\{u\}\cup I$ every type has width at most $D+1$. Exponentiating a sum of transfers into $u$ raises its degree $D+2-l$ by at most $l-1$. Following by transformations preserving this upper bound (block lower triangular with $u$ first) gives a dense set in the group. In particular $E_{iu}T_Jg=0$ since $i\in I$ already has degree $D+1$.

Commuting through $T_J$ gives $\sum_{v\in J}T_{J\setminus\{v\}}E_{iv}g=0$. For a set $W\subset Z$ of size $D+3-l$ use $J=W\setminus\{w\}$ for each $w$ and apply $E_{uw}$. These are all the sums omitting one of the quantities $T_{W\setminus\{v\}}E_{iv}g$. They all vanish, so the quantities are zero for large $D$. Cancel the strict steps to obtain $E_{iv}g=0$ for $i\in I,v\in Z$.

Every type on $Z$ in $g$ has width at most $D+1$. Indeed take highest vectors on $Z$ in the common kernel with the determinant condition on $I$, giving highest vectors with $I$ first. Complement at width $D+1$ on $Z$. The resulting weight is multilinear and permutations act by $\operatorname{sgn}^{D+1+K}$ since all old determinants use all positions of $Z$. By Schur–Weyl duality the complement is a single row or a single column. In the former case all but at most one part on $Z$ equal $D+1$, in the latter all parts equal $D$. Twisting back, some type in $F$ on $Z$ has all but at most one part equal to $b+1$ or all equal to $b$. The slot type of $F$ is $\lambda$. Since $a-|Z|$ is fixed, interlacing forces all but boundedly many parts of $\lambda$ to coincide. This contradicts the [bounded-exception comparison](../reverse-growth/Theorem.md#1-statement) along a sequence of failures.

This settles in particular the start $j=s+1$ of the descending induction.

### 5.2. No unused zero position

We have $e=\delta=0$, hence $j\le s$ and $|Z|\le D-1$. In the factor of any $i\in I$ replace $i$ by a different label $t$ on the full support. The resulting derivative vanishes for sufficiently large reserve, as follows.

* For $t$ in one of the admissible factors this is exactly an additional attachment, excluded by the descending induction.
* Otherwise drop the $j$ attached factors. The fresh product remaining from $G_j$ now has at most $k+s-j-1$ labels in order $k-j$. If $t$ was in an added copy of $Q$ outside $G_j$, include that copy in the remaining product, increasing both counts by the order of $Q$. Set aside this one copy when counting the reserve. The number of original singletons retained is at least $N_s(L)-j-2$, since the removed factors contained no other original singleton. The degree bound is $L+1$. Use maximality for negative excess and the smaller-$s$ induction otherwise.

These nonpersistences require only fixed patterns up to relabeling. They may be included in choosing the reserve before deriving (4). Enlarging the reserve leaves $s,j,e$ unchanged.

For $n=a-r$ write $E^0$ for the transfers restricted to the first $n$ letter coordinates. Expanding a determinant with a repeated row gives $\sum_t\partial_{(z_t)_c}[t A]=0$ for each $c\le n$. Apply to the factor $[i A]$, commute the other operators and multiply by $(z_i)_c$ after differentiation. A move to $t\in Z$ gives $(-1)^K s_{it}g$, with $s_{it}$ the slot swap. Thus
$$
            E^0_{ii}g+(-1)^K\sum_{t\in Z} E^0_{it}s_{it}g=0 .
$$

Apply the [tail projection and determinant compression argument](../singleton-blocks/Proof.md#7-when-all-the-fixed-factors-are-balanced). More explicitly, maximize total degree on $I$ in the last $r$ letter rows, then resolve by tail degrees at every slot. A nonzero component $v$ with at least two zero-tail slots $I_0$ in $I$ exists by concentrating the tail of a nonvanishing evaluation into at most $r$ columns of $I$ using its determinant character. Write $Z_0$ for the zero-tail slots in $Z$. Projecting at $i\in I_0$ gives
$$
                    (D+1)v+(-1)^K\sum_{t\in Z_0} E_{it}s_{it}v=0.
$$
Indeed positive tail at $t$ would require a higher total on $I$ before the swap. The projection preserves the determinant character on $I_0$. The linked compression estimate $|\langle E_{it}s_{it}v,v\rangle|\le\|v\|^2$ uses only that character, $|I_0|\ge2$ and the slot degree $D$ at $t$. Hence $D+1\le|Z_0|\le D-1$, impossible.

Descending to $j=0$ contradicts persistence in (2), completing the induction.

## 6. Uniformity over further products

Choose a persistent maximizing tuple $P$. Enlarge it by a maximal number of disjoint fresh balanced monomials with a singleton, of either parity, keeping persistence. This number is finite by the balanced singleton theorem. Denote the resulting product by $B$. We do this last enlargement only after the induction, so no odd-order balanced singleton factor needs a private coefficient construction. For this $B$ the addition on fresh labels of any monomial with negative excess, any balanced monomial with a singleton, or any monomial covered by (2), gives nonpersistence.

Fix $S,L$ as in Theorem 1. Apply [fixed-row equivariant Noetherianity](../bounded-pieri/Proof.md#6-a-finite-list-of-hall-violations) to the ideal generated by all the forbidden monomials of Theorem 1. In the case $s=1$ allow **all** maximum degrees, using (2) with $\max(L,m(G))$ since $N_1$ is constant. A finite sublist of these generators suffices up to relabeling. Taking the column multidegree and averaging the multipliers over the compact special unitary group expresses each forbidden monomial as a sum of bracket multiples of sublist members on its own labels. These identities apply to the cofactor substitution. Choose a common reserve of copies of $Q$ for the finitely many nonpersistences with $B$. This proves Theorem 1. $\square$

The argument does not give uniformity in $s$, nor does it establish that balanced patterns must repeat. Both issues matter when passing from these restrictions to ordinary multiplicities.
