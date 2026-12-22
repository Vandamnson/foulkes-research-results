# Coupling two receivers in the ordinary Foulkes comparison

Research draft, 22 December 2026. Independent mathematical review pending.

## 1. Result

Let $b=a+k$ with $k\ge4$ and $\lambda\vdash ab$. Over characteristic zero write
$$
             S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
We may assume $\ell(\lambda)\le a$ by Pieri and pad to $a$ rows. Write $\rho$ for the positive deficits below $b$ and $\delta$ for the positive excesses above $b$, each in decreasing order. Put $r=\ell(\rho)$, $s=\ell(\delta)$, $w=b-\lambda_a$ and $c=|\rho|=|\delta|$.

**Theorem 1.** Let $M$ be the least even integer at least $k$ for which either $M-1$ or $M+1$ is prime. Then
$$
           \boxed{\quad a\ge3M,\qquad\lambda_a\ge3M+1
                         \quad\Longrightarrow\quad S\le T.\quad}       \tag{1}
$$
In particular $\lambda_a\ge3M+k-1$ suffices without a separate height test. A simpler sufficient condition at **every** gap $k\ge1$ is
$$
                           \boxed{7\lambda_a\ge30k}.                 \tag{1a}
$$
There is no asymptotic cutoff. Section 8 proves these corollaries.

The [three-block theorem](../three-blocks/Comparison.md) used $M+1$ equal to the next prime above $k$. Under the two size hypotheses with that choice it gave the comparison for odd $b$, for $\max(r,s)\ge k$ or for $b\ge4k+2r-3$. In particular it covered $b\ge6k-5$. Here the additional size condition at even $b$ disappears. The earlier results at gaps [one](../../ordinary-1015/bottom-comparison.txt), [two](../distinct-omissions/Omissions.md) and [three](../three-receivers/Three.md) use last parts $2,4,8$ respectively.

Here is a stronger conclusion at even $b$. On the spaces of highest vectors let $R$ be the coefficient extraction of [Three blocks, Section 1](../three-blocks/Comparison.md). Set
$$
                j=\lceil k/2\rceil,\qquad l=j-1.
$$
For each partition of $c$ into at most $l$ parts $e_i\ge2$, count the simultaneous highest polynomials of type $(\rho,\delta)$ in two alphabets, with degrees $(e_i,e_i)$ at each labelled site, invariant under permutations of equal parts. Let $H_l$ be the sum of those dimensions, counting the empty profile for $c=0$. These are unrestricted polynomials before imposing contractions. In particular $H_l=0$ when $\max(r,s)>l$ by Pieri.

**Theorem 2.** Under (1) at even $b$,
$$
           S-\operatorname{rank}R\ \le\ H_l\ \le\ \dim\ker R .       \tag{2}
$$
In the [descent statement](../three-blocks/Descent.md) take $q=2\lceil k/2\rceil+4$. If $r+s\le a-q$, remove $q$ rows equal to $b$ and subtract $q$ from the remaining rows, obtaining $\lambda'$ for $(a-q,b-q)$. Then
$$
                              T-S\ge T'-S'                           \tag{3}
$$
with no additional size test on $a-q$. Here the primed multiplicities are at the new pair and shape. The existence condition on the middle rows remains.

The improvement comes from forcing only $j$ disjoint root operators to kill a possible lost vector, in place of $k$ such operators. We group consecutive rows in pairs and vary the final donor of each second row. A single extra minor encodes all the changes, even though changing a donor can destroy the nesting needed for the preceding coefficient argument. We give the details below.

**Choice of determinant size.** The only prime input for the three blocks is
$$
           \left[\prod_{\alpha,\beta}X_{\alpha\beta}\right]\det(X)^M
                                         \ne0                       \tag{1b}
$$
on a square matrix of size $M$. When $M+1$ is prime, the truncated polynomial argument of [Transfers, Lemma 2](../disjoint-transfer/Transfers.md) proves (1b). When $M-1$ is prime use [Drisko's theorem on Latin squares of order $p+1$](https://doi.org/10.1006/aima.1997.1623). Indeed the determinant expansion assigns to each of the $M$ labelled factors the positions of one symbol in a Latin square, with the product of the signs of the symbol permutations. This sign differs from the product of row and column signs by the fixed factor $(-1)^{\binom M2}$. To see it, permute the set of ordered pairs through the cycle
$$
   (i,j)\to(i,s)\to(s,i)\to(s,j)\to(j,s)\to(j,i)\to(i,j),
$$
where $s$ is the symbol at $(i,j)$. There are three coordinate swaps and one permutation family of each kind. The cycle is the identity, proving the sign relation. Thus Drisko's inequality of the even and odd counts gives (1b). Extracting the product of all entries in the last $M-k$ rows and normalizing now gives the polynomial used in Section 4 by Laplace expansion.

In particular the odd-$b$ proof of [Three blocks, Sections 1–4](../three-blocks/Comparison.md) applies with this $M$ as well. Those sections require only (1b), $M\ge k$ and the two size hypotheses (1). We use the original lists there at odd $b$.

## 2. A local implication for two receivers

For slots $x,y$ let $E_{xy}=x\cdot\partial_y$ and $D_{u,A}=\prod_{i\in A} E_{ui}$, using indices also for their slots. In the Fischer inner product on polynomials, $E_{xy}^*=E_{yx}$, so on multihomogeneous polynomials
$$
       \|E_{xy}F\|^2-\|E_{yx}F\|^2=(\deg_y-\deg_x)\|F\|^2.            \tag{4}
$$
In particular a transfer is injective when the donor has strictly greater degree than the receiver. The adjective *strict* below refers to this degree inequality.

**Lemma 3.** Suppose $i,p$ have the same degree $d\ge1$ in $V$ and their transposition acts on $V$ by $(-1)^d$. Take two empty receivers $u,v$. Take two lists $A_0,B_0$ of $d$ other labels each, with no repetition within a list. The lists may overlap. Assume the transfers to $u$ from $A_0$ are strict in order and those to $v$ from $B_0$ are strict after $A_0$ has donated. Write $A=A_0\cup\{i\}$. If both
$$
           D_{v,B_0\cup\{p\}}D_{u,A}V=0,\qquad
           D_{v,B_0\cup\{i\}}D_{u,A}V=0,                            \tag{5}
$$
then $E_{ip}V=0$.

**Proof.** Put $D=D_{u,A_0}V$, $G=E_{ui}D$, $N=D_{v,B_0}G$. The last transfer from $p$ in (5) is at equal degrees $d,d$, so $E_{pv}N=0$ by (4). Also $E_{vi}N=0$, hence $[E_{pv},E_{vi}]N=E_{pi}N=0$. Commuting through the strict transfers from $B_0$ and cancelling them gives $E_{pi}G=0$.

The degrees at $p,i$ in $G$ are $d,d-1$. On this weight the kernel of $E_{pi}$ is the highest line in each copy of the two-slot type $(d,d-1)$. On these lines
$$
                        E_{ip}G=(-1)^{d-1}\tau_{ip}G.                \tag{6}
$$
Indeed this follows on the polynomial $[p,i]_{12}^{\,d-1}p_1$, with the bracket denoting a two-coordinate minor, and hence on its letter translates by two-slot Cauchy. The other slots are coefficients. This is the swap calculation from [the gap-two argument](../two-receiver-lift/Two.md).

Now $\tau_{ip}D=(-1)^d D$, so (6) gives $E_{ip}G=-E_{up}D$. Meanwhile $[E_{ip},E_{ui}]=-E_{up}$ gives
$$
                  E_{ip}G=E_{ui} E_{ip}D-E_{up}D.
$$
Consequently $E_{ui} E_{ip}D=0$. The donor $i$ has degree $d+1$ in $E_{ip}D$, while $u$ has degree $d$. Cancel this strict transfer. Then commute $E_{ip}$ through the $A_0$ transfers and cancel them too. All cancellations involving $A_0,B_0$ preserve the degree checks since their indices avoid $i,p$. $\square$

**One receiver.** If a single empty receiver takes $d$ strict transfers avoiding two untouched slots $i,p$ of degree $d$, and vanishing holds with either slot as final donor, the commutator in the first paragraph gives $E_{ip}V=0$ directly. This needs no swap hypothesis.

## 3. Lists with a choice of last donor

Use dimension $a$ and put
$$
 n=3M,\qquad t=n+1,\qquad d=b-t,\qquad L=a-n=d-k+1.
$$
In the square matrix $Z$ of old slots, write a source highest vector uniquely as $\det(Z)^t F$. The residual $F$ has degree $d\ge k-1$ at each old slot and permutation character $\operatorname{sgn}^t$ by matrix Cauchy. Throughout Sections 3–6, $b$ is even, so this character on transpositions is $(-1)^d$.

Split the old slots into a common list $C$ of size $L$ and three blocks $P,Q,W$ of size $M$ each. Write $P[m]$ for the first $m$ labels of $P$, and similarly for the other blocks. Number the receiver rows $v=0,\ldots,k-1$. For even $k$ group consecutive rows in pairs starting at zero. For odd $k$ keep row zero single, then group consecutive pairs from row one. Mark a second row of a pair by $\beta_v=1$ and every other row by $\beta_v=0$. Put $h=\lfloor k/2\rfloor-1$. The **augmented** lists are concatenations
$$
 T_v=
 \begin{cases}
        P[k-2v+\beta_v]\,Q[2v],&v\le h,\\
        Q[k-2(v-h)+\beta_v]\,W[2(v-h)],&v>h .
 \end{cases}                                                       \tag{7}
$$
Each has size $k+\beta_v$. All lengths are between zero and $M$, since at odd $k$ the final $W$ prefix has length $k+1\le M$ and its accompanying prefix has length zero. In each block all rows are prefixes.

Prepend $C$ to each list. The following rules concern only its remaining part $T_v$.

* For a single row keep $T_v$, designating its last slot as the final donor.
* For a first row of a pair keep $T_v$. Designate its last slot as $i$, except that at $v=0$ take the penultimate slot. Move $i$ to the end for the transfer order.
* In the second row take $p$ to be the last slot of $T_v$. Both $i$ and $p$ belong to this list. Delete them both and append **one** of them as final donor. Make the choices independently for each pair.

Thus in a pair the ordered prefixes before the final transfers, including $C$, are the lists $A_0,B_0$ in Lemma 3. Each actual row uses $L+k=d+1$ donors.

For $k=4$ the augmented lists outside $C$ are
$$
  (0,1,2,3),\quad(0,1,2,4,5),\quad(4,5,8,9),\quad(4,8,9,10,11).
$$
The two choices in row one are $2,5$, and those in row three are $9,11$.

**Freshness.** The two labels $i,p$ in any pair are distinct and absent from all earlier augmented groups. Indeed the growing prefix increases by two in each phase. Within a phase $i$ occurs in the next, longer prefix. At the join $v=h$ to $h+1$, if $h$ is the first row of a pair then $i$ is the last element of $Q[2h]$ and the next row starts with $Q[k-1]$, which contains it. At $v=0$ in an even gap the next row starts with $P[k-1]$, explaining the penultimate choice. The label $p$ is fresh even relative to the first row. These statements hold for the augmented lists, before any choice of omissions.

**Strictness.** We count previous donations using *all* augmented rows, even counting both possible choices in every earlier second row. This gives upper bounds valid simultaneously for all actual patterns. A common donor starts its transfer in row $v$ at degree $d-v\ge L$, against a receiving degree at most $L-1$. In the remainder of a row remove its designated final donor and any omitted label. We must check that at its zero-based position $m=0,\ldots,k-2$ the label has at most $k-2-m$ previous uses. This makes the donor degree at least $L+m+1$ against the receiver's $L+m$.

1. For the shrinking $P$ prefix the count is at most $v$. The last original index is $k-2v+\beta_v-1$, which suffices when $v\ge1+\beta_v$. Row zero has no earlier uses. At $v=1$ with $\beta_v=1$ the removal of $i$ leaves just $k-2$ labels of $P$.
2. For the shrinking $Q$ prefix write $u=v-h$, and let $z$ be its zero-based index. There were at most $v-1-\lfloor z/2\rfloor$ earlier uses, since its earliest possible appearance is row $1+\lfloor z/2\rfloor$. Here $z\le k-2u+\beta_v-1\le2(k-1-v)$ by $2h+\beta_v\le k-1$. Thus $v-1-\lfloor z/2\rfloor\le k-2-z$. Its actual position is at most $z$.
3. For a growing prefix of length $2u$ in either phase, index $z$ has at most $u-1-\lfloor z/2\rfloor$ previous uses. When $\beta_v=0$, remove the last label. Now $z\le2u-2$ and $m=k-2u+z$, giving the estimate. When $\beta_v=1$ and $u=1$, the removal of $i$ is in the shrinking block. The only retained growing label is fresh. When $\beta_v=1$ and $u\ge2$, the removed indices are $2u-3$ and $2u-1$. For $z\le2u-4$ one has $m=k-2u+1+z$ and $\lceil z/2\rceil\le u-2$, as required. The last retained index $2u-2$ is fresh.

This verifies every strict step in Lemma 3. The last donor in a second row may have degree $d-1$ when it is $i$. There is no strictness assertion at that position.

## 4. One correcting minor for all the choices

We explain why the transfer equations survive the average over all $b$ slots. Let $A$ be a $k$ by $a$ matrix of indeterminates and use square brackets for coefficient extraction. For the target highest space the map
$$
                   R(H)(Z)=\left[\prod_{v,x}A_{vx}\right]
                                      H([Z\mid ZA^{\mathsf t}])
$$
lands in the source highest space. Indeed each old slot acquires degree $k$ and permuting the old slots permutes columns of $A$. We use the coefficient argument in [Three blocks, Section 3](../three-blocks/Comparison.md), with a change to the polynomial that selects the transfers.

For each of $P,Q,W$ use the polynomial on its $k$ by $M$ matrix from [Transfers, Lemma 2](../disjoint-transfer/Transfers.md), with the choice of determinant size justified below, normalized to have coefficient one on the product of all entries. It is a sum of products of $M$ maximal minors, with row degrees $M$ and column degrees $k$. Write $\mathcal Q$ for the product of the three polynomials and set
$$
               P_{\mathrm{aug}}(A)=\left(\prod_v\prod_{x\in T_v}
                                      \partial_{A_{vx}}\right)\mathcal Q.
$$
This polynomial uses at most $n$ minors per term, since differentiating a minor gives smaller minors or zero.

Work temporarily modulo the squares of all entries of $A$ **after** differentiating. In each block any surviving squarefree monomial has as complement the row and column counts of the specified differentiation pattern. Those counts force that pattern. Indeed the first $m$ columns attain in total the sum over rows of the smaller of $m$ and the row count, since the prescribed rows are prefixes. Therefore every row attains that maximum for each $m$. The complement is unique and its coefficient in the derivative is one by the normalization. Thus
$$
                P_{\mathrm{aug}}(A)\equiv
                \prod_v\prod_{x\notin C\cup T_v} A_{vx}
                                      \pmod{(A_{vx}^2:v,x)} .       \tag{8}
$$

Fix an actual pattern $\eta$. Let $v_1<\cdots<v_m$ be the second rows of the pairs, and $x_1,\ldots,x_m$ the corresponding **omitted** labels, each the unused one of $i,p$. Define
$$
          B_\eta(A)=P_{\mathrm{aug}}(A)\det(A_{v_g,x_h})_{1\le g,h\le m}.
$$
These columns are distinct by freshness. Every nonidentity permutation in the determinant has some $g$ mapped to $h>g$. Then $x_h$ is absent from the earlier augmented row $T_{v_g}$ and from $C$. Hence $A_{v_g,x_h}$ is already present on the right of (8), so its square kills that summand. The diagonal term inserts exactly the missing factors. If $I_v$ is the actual row including $C$, this proves
$$
                B_\eta(A)\equiv\prod_v\prod_{x\notin I_v} A_{vx}
                                      \pmod{(A_{vx}^2:v,x)} .       \tag{9}
$$
The cost is one additional minor in each product, regardless of the number of pairs. This is why $t=n+1$ still suffices.

**Rank consequence.** Write $G_\eta=\prod_v D_{u_v,I_v}$ with $u_v$ the empty receivers. For every old label $x$ let $d_x$ be its actual number of donations. In $B_\eta$ the row degrees are $n-k$ and the column degrees are $k-d_x$. Clear the at most $t$ minor denominators by replacement determinants to obtain a polynomial $B_\eta^\sharp$ defined by
$$
           B_\eta^\sharp(Z,ZA^{\mathsf t})=\det(Z)^t B_\eta(A).
$$
Its old degrees are $t-k+d_x$ and its receiver degrees $n-k$. The product with $G_\eta F$ therefore has degree $a$ everywhere. Let $\Psi_\eta(F)$ denote its normalized average over all $b$ slots.

For clarity, in $R\Psi_\eta(F)$ divide out $\det(Z)^t$ after substitution. Each of the $t$ determinants contributes a polynomial in $A$ after division, in every placement. The extracted residual degree in each old slot is $d$. Placing a receiver role of $G_\eta F$ at an old slot would already give degree $d+1$, so only permutations preserving the two groups contribute. In the identity placement (9) forces the Taylor coefficient returning one letter from each $u_v$ to each donor of $I_v$. This gives $G_\eta^*G_\eta F$, as every factorial in the Taylor coefficient is one. Permuting receivers only permutes the rows of $A$. The old permutations contribute the determinant sign to the power $t$, cancelled in the pairing with $F$. Thus
$$
 \left\langle \det(Z)^{-t}R\sum_\eta\Psi_\eta(F),F\right\rangle
                       =\binom bk^{-1}\sum_\eta\|G_\eta F\|^2 .
$$
If $K$ is the dimension of the common kernel of the $G_\eta$ on residual source highest vectors, then
$$
                            S-\operatorname{rank} R\le K.            \tag{10}
$$

## 5. Removing pairs in reverse order

Suppose $G_\eta F=0$ for all the choices. All relabellings of the old slots also give zero because $F$ transforms by a character. We claim
$$
             E_{i_1p_1}\cdots E_{i_jp_j} F=0
                  \quad\text{for any }2j\text{ distinct old labels}.  \tag{11}
$$

Starting at the end, replace each group by one ordered pair. After $z$ groups have been removed the induction assertion is vanishing for all choices and relabellings of the earlier augmented groups, with $z$ disjoint root operators outside the common list and those earlier groups. We may require avoidance of the *augmented* groups, even when a label is omitted in the actual pattern. The claim holds at $z=0$.

Fix the groups before the one to be removed, the $z$ pairs and two further unused labels $i,p$. Relabel the current augmented group with these labels in the designated roles, avoiding the $z$ pairs. There is room because each of the later groups introduced at least two labels absent from everything up to the current group, even in the augmented lists. Hence the current and preceding augmented union, including $C$, has size at most $a-2z$. Since both designated labels of the current pair are fresh relative to the preceding groups, one can complete the injection with the prescribed $i,p$.

Apply the previous groups and the fixed root operators to $F$, giving $V$. The slots $i,p$ retain degree $d$ and swap sign $(-1)^d$. All other degrees needed in the two lists satisfy Section 3, since the fixed root operators avoid those lists. The induction hypothesis provides both choices (5), with the same $V$. Lemma 3 now gives the next root operator on $V$, as required.

If there is a single row, it is removed last. Fix $i,p$ off the $z$ pairs and $C$. Choose the remaining $k-1$ labels of its prefix outside these and $C$. This is possible since $3M\ge2z+k+1$. Either designated last label is then permitted by relabelling. The one-receiver calculation gives the final root. Finally $C$ can be placed off any prescribed $j$ disjoint pairs as $3M\ge2j$. This proves (11).

## 6. Comparison and descent

Apply [Three blocks, Lemma 2 and Section 5](../three-blocks/Comparison.md) to (11) with $N=a$, since $a\ge3M\ge3j$. As there, twist by $\det^{-d}$ and apply inverse transpose in the old slot group. The slot weight becomes zero, the permutation character becomes trivial and the root equations are preserved as a system. The support theorem yields $K\le H_l$. In particular $K=0$ when $\max(r,s)>l$.

For $\max(r,s)\le l$ apply the construction of [Three blocks, Sections 6–7](../three-blocks/Comparison.md) to just these profiles. We spell out the change in the inequalities. The marked block of size $p_0=2\lceil k/2\rceil$ contains every profile of length at most $l$. The coefficient-vanishing factor uses $q=p_0+4$ columns. Since $M\ge p_0$ and $p_0\ge4$ we have $p_0+q\le3M$, so the final block has size at least $k$ and at least $w$. The [restriction lemma](../reserve/Restriction.md) for independence on the incidence locus now requires
$$
                          b\ge 2(k+r)+2l-1.
$$
This holds since $2k+4l-1\le4k-3$ and $b\ge3M+k\ge4k$. The same auxiliary factor still lies in the kernel of the same $R$, which does not depend on the chosen donor lists. This proves the second inequality of (2), trivially true for $H_l=0$. Equations (10)–(11) give the first. Rank plus nullity proves (1) at even $b$, completing Theorem 1.

For descent, $a>q$ and $\lambda_a\ge q$ follow from (1). If $r+s\le a-q$, the [harmonic multiplication proposition](../three-blocks/Descent.md) gives $\dim\ker R\ge T'$. To get $K\le S'$ there is nothing to check for $H_l=0$. Otherwise $\max(r,s)\le l$ and
$$
          a-q\ge 3M-q\ge 2p_0-4\ge3l\ge2l+\min(r,s).
$$
Here $2p_0-4=4l$ since $p_0=2j$. Thus the profile independence argument on the smaller source in [Descent, Section 2](../three-blocks/Descent.md) applies with $l$ in place of $k-1$. This proves $K\le H_l\le S'$, giving (3).

These arguments require enough full columns for the determinant lift. They do not resolve the unrestricted ordinary conjecture.
## 7. A family at the new boundary

For every prime $k+1\ge5$ take $a=3k$, $b=4k$, and
$$
       \lambda=((5k-1)^{k-1},\ (4k)^{k+2},\ (3k+1)^{k-1}).
$$
Here $M=k$ and both inequalities in (1) are equalities. The earlier [three-block test](../three-blocks/Comparison.md) has $b$ even, $r=s=k-1<k$, and $b=4k<6k-5=4k+2r-3$. Thus none of its three alternatives applies.

The source is positive. In the mixed source model use $m=k-1$ marked columns and the polynomial $\det(X)^m\det(Y)^m$ on those columns, of row types $\rho=\delta=(m^m)$. It has equal degrees $m$ on each site and is invariant under simultaneous permutations, since the two signs cancel. To check that its symmetric extension is nonzero on the incidence locus, take three sites per coordinate $i=1,\ldots,m$, with $X$ columns $e_i,e_i,e_i$ and $Y$ columns $e_i,e_i,-2e_i$. Set remaining columns to zero. The incidence sum vanishes. In the sum over all $m$-subsets the only nonzero terms choose one site per coordinate, giving $(2-2^m)^m\ne0$ since $m$ is odd and at least three. Thus the class is nonzero in the [mixed source model](../dual-count/Slices.md). Here $H_l=0$ since $r>l$, so $R$ is surjective onto this positive source multiplicity space. At $k=4$ the family begins with $(19^3,16^6,13^3)$ at $(a,b)=(12,16)$.
## 8. A bound in terms of the gap alone

If $\lambda_a\ge3M+k-1$ then $b\ge3M+k-1$. For $b\ge3M+k$ equation (1) applies directly. For equality $b=3M+k-1$ the only possible shape is $(b^a)$. At odd $b$ and $a\ge2$ the determinant power in the source is alternating and the source multiplicity is zero. At even $b$ it is one and the target is nonzero by rectangular existence, for example [Surplus, Section 1](../disjoint-transfer/Surplus.md) with row count $a$.

We check that
$$
                    3M+k-1\le\left\lceil 30k/7\right\rceil           \tag{12}
$$
for $k\ge4$. For $k>396738$ take a prime $p$ in
$$
             k<p\le k\left(1+\frac{1}{25\log^2 k}\right)
$$
by [Dusart, Proposition 6.8](https://arxiv.org/pdf/1002.0442#page=8). Then $M\le p-1$, and $4+3/(25\log^2 k)<30/7$ proves (12).

For $4\le k\le396738$ the [finite certificate](orders.txt) uses 117 consecutive intervals. Each interval $[u,m]$ gives a prime $p=m\pm1$ and an even $m$ with $3m+u-1\le\lceil30u/7\rceil$. Thus $M\le m$ throughout the interval, and $\lceil30k/7\rceil-k$ is increasing. The [generating check](orders.py) uses trial division and checks every integer as well. With the least $M$ the only gaps requiring the extra rectangle step for (1a) are $5,7,25$. The earlier small-gap results cited in Section 1 imply (1a) at $k=1,2,3$. This proves the stated corollaries.

For $a\ge2$ the gap in (1a) may be replaced by $\min(k,\max(0,\lambda_2-a))$ using [first-row propagation](../../ordinary-1015/width-propagation.txt). At reduced gap zero one starts at equality.
