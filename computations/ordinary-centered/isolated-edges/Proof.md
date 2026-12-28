# A parity and row restriction at adjacent powers

Research draft of 28 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending, including for the earlier project inputs.

## 1. The comparison

Put $b=a+1$, let $\lambda\vdash ab$, and write
$$
                S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Use $a$ parts, padding by zeros. Longer shapes have zero source by Pieri.

**Theorem 1.** There are absolute constants $A,L,\epsilon>0$ such that for $a\ge A$ and $\lambda_{a-2}\ge L$, **any failure** $S>T$ satisfies all of
$$
 \boxed{\quad b\text{ even},\qquad \lambda_{15}\le b+2,\qquad
              \lambda_1>b+2+\epsilon a .\quad}                           \tag{1}
$$
In particular there is an eventual ordinary comparison at odd $b$ as soon as the third part from the end passes a fixed threshold. At even $b$ there can be at most fourteen rows longer than $b+2$ in a failure under this hypothesis. The constants are nonexplicit.

The [penultimate-row theorem](../singleton-zeros/Proof.md#1-the-comparison) already covers $\lambda_{a-1}\ge19$ for sufficiently large $a$. Here the penultimate and last rows may both be zero. The unrestricted comparison remains open.

### Strategy

Assume a sequence of failures with $a\to\infty$ and $\lambda_{a-2}\to\infty$. Take a nonzero letter highest vector $F$ of type $\lambda$ in the kernel of
$$
             M=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj},
                   \qquad E_{ij}=z_i\cdot\partial_{z_j}
$$
on symmetric polynomials of degree $b$ in each of $a$ arguments, in letter dimension $a$. Slot $u$ is new. Such vectors exist by equivariance and the assumed inequalities. This is the one-letter transfer.

We will force a large group of slots of a nonzero derivative to have all first parts at most $b+2$ after restoring the determinant twist. The proof has two stages.

1. Fix a bounded number of factors. On the remaining slots, six triples rule out every vertex of degree three or more, including vertices of trees.
2. A receiver occurring four times is then forced. One test gives a determinant character and the parity condition. A second test releases one zero slot and gives a highest weight condition. Only fourteen slots have to be left out.

## 2. Conventions for the graph calculation

Use the signed determinant differential $[ij]$ on the first $a-2$ letter coordinates and all slots except $i,j$, with sign given by the list $i,j$ followed by the other indices in increasing order. These unprojected operators commute and satisfy the binary bracket identities by exterior duality. For any product of $k$ brackets of graph degrees $v_i$ set $D=b-k$. Its value on $F$ has slot degrees $D+v_i$. Under permutations there is an overall $\operatorname{sgn}^k$ in addition to relabeling the oriented brackets.

We recall the [output rule](../common-receiver/Proof.md#2-the-output-rule-as-a-coefficient-calculation). Apply $k$ determinants of order $a-2$ to $MF=0$, each omitting a triple. For each possible receiver $r$ discard $r$ from every triple containing it, with alternating sign. In a triple avoiding $r$ mark one entry, again with alternating sign, and leave the bracket on the other two. Marks have to be distinct. At fixed receiver and mark set sum the old products by this rule, then transfer to $r$ once from every unmarked old label. Equivalently use
$$
                 [ijk]=X_i[jk]-X_j[ik]+X_k[ij]
$$
with $X_r=1$, the binary part at $r$ zero and $X_i^2=0$ elsewhere. The receiver-dependent overall sign is fixed for all products of a given ternary multidegree. We only isolate a single receiver or prove zero separately at each.

Call a product persistent if after adding any fixed number of doubled edges on mutually disjoint fresh pairs it is nonzero on $F$ infinitely often. We use the following previous facts.

* The empty product is persistent by the [double matching theorem](../double-matchings/Proof.md#1-statement) and its application to ordinary failures.
* Write
$$
 T_0(i,j,k)=[ij][jk][ki],\qquad
 W(i,j,k,l)=[ij]^2[kl]^2-[ik]^2[jl]^2.
$$
Choose the largest number $p$ of factors of these two kinds on mutually disjoint labels with persistent product. Then $0\le p\le2$ by the [common receiver theorem](../common-receiver/Proof.md#1-a-restriction-on-the-surviving-matchings). Allow all such maximizing products $P$.
* In calculations on labels disjoint from $P$ we may set $T_0=W=0$ and use $[ij]^3=0$ by the [tripled edge argument](../common-receiver/Proof.md#7-a-single-possible-vertex-of-degree-above-two). A doubled matching may thus be changed to any pairing of its labels. With $P$ fixed, say a graph survives if its product with $P$ is persistent. When testing an exclusion take the union over all choices of $P$.

These relations mean eventual identities after multiplying by $P$ and a sufficiently large fixed reserve of fresh doubled pairs. We use the same convention below when adding further factors. For a finite list of nonpersistent products take the largest reserve needed, then let $a$ tend to infinity. Commuting differential multipliers preserve every exclusion. Relabelings cost no further reserve by the symmetry of $F$. A fixed sum of nonpersistent products is nonpersistent.

## 3. At most three disjoint pairs with attachments

Put
$$
                    A(c,d,x)=[cd]^2[cx].
$$
We claim that no product of four disjoint $A$'s survives.

Use [the proof for attachments to several roots](../rooted-trees/Proof.md#2-edges-out-of-a-doubled-matching). We give the changes since its numerical thresholds are different. On a doubled matching $Q$ with four specified distinct roots $c_1,\ldots,c_4$ use four edges from these roots to leaves. As in the cited proof the outside endpoints can be permuted without sign since $Q[cd]=0$ for distinct roots. A repeated outside endpoint at two distinct roots gives a triangle by pairing those roots. This exclusion holds already with just those two edges.

First consider moving one leaf to a label $t$ in $P$. Take the blocks producing $Q$, $P$ and further pairs as in the cited proof. Write $I$ for the three ordinary leaves and $Z$ for the zero positions of old degree $D$. Then $|Z|=D$. Use the two tests of [Section 2.1 there](../rooted-trees/Proof.md#21-one-leaf-moved-into-p) with three ordinary edges. The first joins $u$ to all three leaves and uses $[c_4 t z]$ for $z\in Z$. The second joins $u$ to two leaves, subdividing one arm with the third, and uses $[c_4 t u]$. Each ordinary edge is a triple with its own root. At any competing receiver not already excluded inside a block, two occurrences of $u$ remain at distinct roots. This includes the second test when $u$ is chosen in an ordinary edge, since then the extra triple must give $[c_4u]$ if it contributes. This argument permits replacement of a factor in a hit block of $P$ as in the cited proof.

For the desired full derivative $g$ we obtain, with $T_J=\prod_{j\in J}E_{uj}$,
$$
             T_{Z\setminus\{z\}}T_Ig=0,\qquad
             T_Z T_U g=0\quad(U\subset I,\ |U|=2).                     \tag{2}
$$
For clarity, three leaves suffice here. For distinct $i,j$ in $I$ transfer all $Z$ and the remaining leaf. These $D+1$ transfers are strict, meaning the donor degree exceeds the current receiver degree, so are injective by the factorial metric and adjunction. The second identity allows either $i$ or $j$ last at equal degrees. Both reverse transfers also vanish. Their commutators with the forward transfers and cancellation of the common strict steps give $E_{ij}g=0$. Instead use $Z\setminus\{z\}$ and both leaves other than $i$ as common strict steps. The remaining leaf or $z$ can donate last by (2), with equal degrees for the leaf. This gives $E_{iz}g=0$. Now the [highest weight argument](../large-stars/Proof.md#3-an-elementary-transfer-consequence) applies. On $I$ we have $\det^{D+1}$, and complementing at width $D+1$ on $Z$ gives the symmetric multilinear type. Interlacing leaves only boundedly many exceptions to $b+1$ in $\lambda$, impossible by the [bounded-exception comparison](../reverse-growth/Theorem.md#1-statement). This excludes the move into $P$.

For four ordinary leaves $I$ we have $|Z|=D-1$. Use three arms with the fourth leaf subdividing an arm, choosing any three leaves as donors. Repetitions again vanish. The [same transfer and cofactor calculation](../rooted-trees/Proof.md#22-all-21-leaves-outside) gives $\det^{D+1}$ on $I$ and
$$
           E^0_{ii}g+(-1)^k\sum_{j\in Z}E^0_{ij}s_{ij}g=0,\qquad i\in I .
$$
The superscript restricts to the first $a-2$ coordinates. Moves to the other leaves give repetitions, to a doubled pair give a loop or join roots, and to $P$ were just excluded. The permutation $s_{ij}$ swaps the two slots.

Here is why four leaves are enough for the projection in this argument. Keep the nonzero part of largest **total** degree on $I$ in the final two coordinates. It still transforms by the same determinant character on $I$. At a point where it is nonzero, use an invertible column operation on $I$ to concentrate the two tail rows in at most two columns. Such an operation preserves nonvanishing. Therefore there is a nonzero component of this largest total degree, resolved by the individual tail degrees, having at least two zero-tail leaves. On these leaves the determinant character persists. The [compression argument](../double-matchings/Proof.md#8-keeping-track-of-the-two-unused-coordinates) now applies verbatim. In the projection of the displayed identity at a zero-tail leaf, any swap with a positive tail degree on $Z$ would require a larger total on $I$ before swapping. The remaining summands have compressed norm at most one and the diagonal is $D+1$. This contradicts $|Z|=D-1$. The claim follows.

## 4. Choosing further factors and lifting them

Choose the largest $m$ such that some maximizing $P$ together with $m$ disjoint $A$'s on fresh labels is persistent. Thus $0\le m\le3$. One can replace each $A(c,d,x)$ by
$$
                     R(c,d,h,y)=[cd]^2[ch][hy]
$$
on four distinct labels. In one direction drop $[hy]$. In the other, adjoin $[rs]^2$ on a fresh pair, expand $[cx][rs]$ by the Plücker relation and keep the second $[rs]$. Each term has a path of length three starting at $c$. Dropping its last edge gives the indicated form with new labels. At least one term persists. All replacements are on separate labels.

Fix such a product $P R_1\cdots R_m$ and abbreviate it by $B$. We will also use all other maximizing choices of $P$ with $m$ further factors, in either form. On labels disjoint from them, in addition to the previous relations we may use
$$
                            [ij]^2[ix]=0                                  \tag{3}
$$
for distinct labels. Indeed another such factor contradicts maximality of $m$. Call a fresh graph admissible if its product with some maximizing $B$ is persistent. The definition is unchanged by allowing the shorter form $A$ on the fixed labels.

Use the [private block construction](../large-stars/Proof.md#2-a-block-supplying-a-doubled-edge) on $MF=0$. A block contains as many triples as labels. When the receiver is elsewhere, every label of the block is necessarily marked in that block. We use the following blocks on disjoint sets.

* Each factor of $P$ is produced with one additional doubled pair, using five or six labels. Pure padding is produced in groups of three pairs on six labels.
* Each $R$ with an additional doubled pair is produced on six labels. The triple degrees are a permutation of $(4,3,2,3,3,3)$. Taking all six marks spans the entire binary space of degrees $(3,2,1,2,2,2)$. Indeed the dimension is
$$
              [t^6](1-t)\prod_i(1+t+\cdots+t^{d_i})=12
$$
for the displayed binary list $d$, by the binary weight multiplicity formula. The [rank certificate](activate.py) gives 12 independent coefficients by evaluating on integer binary columns modulo 10007. Nonzero minors certify the same lower rank bound in characteristic zero. Thus we can prescribe the coefficient $R$ times its extra pair.

The tests below use only additional labels outside the blocks. We explain the treatment of a receiver inside one of them.

1. In a pure padding block the internal old degrees are $(3,3,2,2,2)$, excluded with $P$ intact. A block of $P$ hit by a receiver supplies a replacement factor of $P$ in each term after expansion as in the cited private block construction, using the [two-cubic calculation](../common-receiver/Proof.md#7-a-single-possible-vertex-of-degree-above-two). All $m$ further factors are intact.
2. A hit block of $R$ gives six old brackets on five labels. With $P$ intact we may use the residual relations of Section 2. In every graph on those labels with six edges some connected component has more edges than vertices. Take a cycle in that component with an additional incident edge. Such a cycle exists since the component is connected and is not a single cycle. Expand the cycle in doubled pairings, using the [degree-two formula](../common-receiver/Proof.md#7-a-single-possible-vertex-of-degree-above-two). A triangle term vanishes. The additional incident edge in every pairing gives either a tripled edge, which vanishes, or a factor $A$. Therefore the hit block either vanishes or supplies a replacement for the lost factor.

We may drop all other multipliers in testing a fresh exclusion. In particular (3) remains available on the separate test labels in both cases. Reserve enough untouched padding blocks for every fixed exclusion and the possible loss of a block. There are finitely many hit types and choices up to relabeling. This argument concerns the original equation $MF=0$ throughout. It requires no kernel assertion about $BF$.

## 5. A six-triple test

**Lemma 2.** Every admissible graph has maximum degree at most two.

Here is an explicit calculation in eight labels $0,\ldots,7$ separate from the blocks. Write $ijk$ for the ordered ternary bracket on those labels. Take the four products below with their indicated coefficients and **sum over all six permutations of $5,6,7$**.
$$
\begin{array}{r|rrrrrr}
 -2&012&014&034&035&236&247\\
 -1&012&012&034&035&246&347\\
  2&012&013&034&035&246&247\\
  1&012&013&024&025&346&347
\end{array}
$$
The multidegree is $(4,2,3,3,3,1,1,1)$. In the output rule, modulo $T_0,W$, tripled edges and (3), every coefficient is zero except at receiver 1 with marks $0,2,3,4$. There the coefficient is
$$
                     -48[02][05][06][27][34]^2 .                         \tag{4}
$$

We give a finite rational certificate for this identity in [choices.py](choices.py). Take each of the eight receivers and one more case for a receiver outside. Expand by the ternary rule, collecting by the set of marks, orienting each old edge increasingly with its sign. Add $48$ times the indicated product at the desired coefficient. For each resulting multidegree, subtract multiples of the four allowed kinds of relation. Specifically, use multipliers given by two-row tableaux of the remaining content, with increasing columns and weakly increasing rows. Associate one bracket to each column. Only membership in the resulting span is needed. Substitute binary columns $(t_i,1)$ and reduce the coefficient vectors over the rationals. All remainders vanish. The substitution is injective by rehomogenization at fixed multidegree. The separate receiver and mark calculations make this check valid before the transfers, including the outside case of Section 4.

Use the blocks above with receiver $u=1$, and let $g$ be the derivative on the right of (4) including the blocks, without the scalar. The test has six brackets on seven old labels, and each block has as many brackets as labels. Thus $|Z|=D-2$ for the slots of degree $D$. The output identity is
$$
                           T_Z E_{u5} E_{u6} E_{u7}\, g=0 .
$$
All these steps are strict in the order of the zero positions and then the three leaves of degree $D+1$. The final receiver degree before the last step is $D$. Thus $g=0$ eventually. By persistence this excludes the product in (4), including the case of any fixed $B$ and any further disjoint pairs.

If a vertex has degree at least three, keep three incident edges. A repeated neighbor is excluded by (3) or by the tripled edge relation. For three distinct neighbors, use the fresh-pair expansion from Section 4 on one of the three edges. Dropping the last edge of the new path in each term leaves a star with one arm of length two and two of length one. This is exactly (4) apart from a freely available additional doubled pair. No such product is admissible. This proves Lemma 2. $\square$

## 6. Four occurrences of the receiver

Keep $B$ fixed. Adjoin a matching $Q$ of $N$ fresh doubled pairs, where $N$ is sufficiently large and fixed. Let
$$
                    g=BQF,\qquad k=\deg_{\rm brackets}(BQ),\qquad D=b-k.
$$
Write $I$ for the $2N$ matching labels and $Z$ for all old labels outside $I$ and the support of $B$. Thus $|Z|=D-1$ and the degrees on $I,Z$ are $D+2,D$ respectively. We will need, for any $z\in Z$,
$$
 \begin{array}{rl}
          T_Z T_U g=0 & (U\subset I,\ |U|=4),\\
          T_{Z\setminus\{z\}}T_V g=0 & (V\subset I,\ |V|=5).
 \end{array}                                                            \tag{5}
$$
Choose $N=p+m+4+3j$ with $j$ sufficiently large. Give each fixed factor its block with an extra pair, reserving four pairs for the active test, and use $j$ padding blocks. By switching on $I$ we can choose any eight active labels with any pairing. The other labels of $I$ can be assigned to all the blocks in pairs. All these tests give the same derivative $g$ on the target side, with the common sign convention.

In both tests slot $u$ occurs in four active triples. A different receiver leaves degree at least three there since at most one occurrence can be marked. This vanishes by Lemma 2, including for a hit block by the replacement argument of Section 4.

For the first test use two doubled triples through $u$ giving two doubled pairs on $U$. On the remaining four active labels use the four distinct triples, once each. All four labels have to be marked. Their coefficient is twice the sum of the three doubled pairings, by direct expansion. By $W=0$ this gives six times the desired pairing. This proves the first line.

For the second test put $0=u$ and $9=z$. Use labels $1,\ldots,8$ from $I$, with $4,\ldots,8$ the five desired donors. Take the following linear combination.
$$
\begin{array}{r|rrrrrrrr}
 4&012&014&034&035&156&267&278&389\\
-4&012&013&024&035&146&257&378&689\\
 4&012&012&034&035&146&257&378&689\\
-1&012&012&034&034&156&256&378&789\\
 4&012&013&024&045&156&267&378&389\\
 2&012&012&034&046&156&257&378&389\\
 2&012&012&034&045&156&268&378&379
\end{array}
$$
The degrees are $(4,3,3,3,2,2,2,2,2,1)$. At receiver 0 we must mark $1,2,3$ by Lemma 2. Of the possible fourth marks only 9 contributes, with coefficient
$$
                         -[12]^2[34]^2[56]^2[78]^2 .
$$
For the [exact certificate](four.py), expand the four triples missing 0 in each row and collect by the fourth mark. Marks 4 and 5 have no assignments. The remaining four identities reduce to zero as in Section 5, here using only $T_0,W$ since all binary degrees are at most two. Thus we have the second line of (5).

## 7. Highest weights and the ordinary conclusion

Transfer from $Z$ followed by any three distinct members of $I$. All $D+2$ steps are strict. By the first line of (5) each remaining member of $I$ can be used last with zero result at equal degrees. The reverse transfers vanish as well, so commutation and cancellation of the common steps give
$$
                        E_{ij}g=0\qquad(i\ne j\in I).
$$
Consequently $g$ transforms by $\det^{D+2}$ on $I$. On the other hand permutations there act by $\operatorname{sgn}^k$ by the pairing switches. Persistence gives nonzero results infinitely often, so the parity on such indices requires $b$ even.

Now transfer from $Z\setminus\{z\}$ followed by four distinct members of $I$. These $D+2$ steps are again strict. The next step from any further $i\in I$ vanishes by the second line of (5), and the next step from $z$ vanishes by the first. For the former the degrees are equal. As $[E_{iu},E_{uz}]=E_{iz}$, we obtain
$$
                        E_{iz}g=0\qquad(i\in I,\ z\in Z).
$$

We can include both $d$ and $h$ from each $R(c,d,h,y)$ in the determinant group. To see this, the mate $d$ can exchange with a fresh pair label by $W=0$. For $h$ use
$$
             [cd]^2[ch][hy][rs]^2=[cd]^2[cr][ry][hs]^2
$$
for a fresh pair $r,s$. The last check in [choices.py](choices.py) verifies this identity using only $T_0,W$, on the fixed degree list $(3,2,2,1,2,2)$. Thus either $d$ or $h$ can take part in the free matching, with $B$ now using fresh labels in the corresponding roles. These replacements keep $Z$ unchanged. To treat two specified new members together we can use separate fresh pairs or simply use commutators through a common member of $I$. All identities hold with a large enough reserve in $Q$, chosen before the tests. Write $I'$ for the enlarged group and $J=I'\cup Z$. The omitted labels are the support of $P$ and $c,y$ from every $R$. Their number $s$ satisfies
$$
                           s\le4p+2m\le14.
$$

Every slot type on $J$ occurring in $g$ has first part at most $D+2$. Indeed the character on $I'$ and the common kernel of the raising operators from $Z$ into $I'$ are stable under the group on $Z$. In each nonzero projection to a type on $J$ take a highest vector for $Z$ in this subspace. It is highest on $J$ with $I'$ ordered first, of first part $D+2$.

Here the derivatives themselves omit positions in $J$, so we give the step back to $F$. A signed cofactor, under the action on $J$, belongs to a polynomial representation tensored by $\det_J^{-1}$. This follows from the complementary two-index action on all slots or by restricting the exterior power of the dual. Thus multiplication of the $k$ operators and application to a slot component of $F$ of type $\eta$ on $J$ gives only types whose twist by $\det_J^k$ contains the diagram $\eta$, by the Littlewood–Richardson rule. For a nonzero $g$ some contributing component must therefore have
$$
                       \eta_1\le D+2+k=b+2 .
$$
The slot type of $F$ is $\lambda$ by matrix Cauchy. Deleting $s$ slots gives $\lambda_{s+1}\le\eta_1$ by interlacing. This proves the row condition in (1) at those indices.

Pass to a violating subsequence if necessary. The argument just given on that subsequence supplies infinitely many indices satisfying both the row and parity conditions. Hence both conditions hold eventually along every sequence of failures with $a,\lambda_{a-2}\to\infty$.

Finally let $U=\sum_{i=1}^{a-2}(\lambda_i-b-2)_+$. Along the sequence $\lambda_{a-1}+\lambda_a\le19$ eventually by the penultimate-row theorem and the [last-row comparison](../four-slot-transfer/Four.md#1-statements). Since $b=a+1$,
$$
        \sum_{i\le a-2}|\lambda_i-b-2|
                    =2U+\lambda_{a-1}+\lambda_a-6
                    \le 28(\lambda_1-b-2)_++13.
$$
Apply the [interval comparison](../upper-two/Proof.md#1-result) with $r=2,L=0$ there. Its cost is bounded by the displayed sum. If $\lambda_1\le b+2+\epsilon a$ with $28\epsilon$ strictly below the positive allowance, this gives $S\le T$ eventually. This proves the third condition. If the uniform thresholds $A,L$ in Theorem 1 did not exist for this $\epsilon$, taking both thresholds successively to infinity would give a contradicting sequence. $\square$
