# Four positions and a Capelli identity for the adjacent transfer

Research draft of 30 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

## 1. Results

Work over $\mathbb C$ and put $b=a+1\ge4$. Use the operators
$$
 E_{ij}=X_i\cdot\partial_{X_j},\qquad
 M_u F=\left(\prod_{j\ne u}E_{uj}\right) F_{\widehat u},\qquad
 M=\sum_u M_u,\qquad N=\sum_u\sum_{j\ne u}E_{uj}E_{ju} M_u
$$
on symmetric polynomials in $a$ vector slots of degree $b$ each. The receiver $u$ is the extra position and $\widehat u$ denotes its omission from the input. Thus $M$ and $N$ give maps
$$
             \operatorname{Sym}^a(\operatorname{Sym}^b V)
                    \longrightarrow \operatorname{Sym}^b(\operatorname{Sym}^a V).
$$

**Theorem 1 (proposed).** Suppose $b$ is even and $\lambda\vdash ab$ satisfies $\lambda_{a-1}\ge22$. On the $\lambda$-isotypic component the transfer $M$ is injective with exactly one exception. At
$$
                             (2b,b^{a-2},0)
$$
it loses one copy, when the type fits in $V$. The pencil $M+\tau N$ is injective throughout this range at every transcendental $\tau$.

In particular the ordinary Foulkes inequality holds at adjacent powers whenever $\lambda_{a-1}\ge22$, by combining this theorem with the [odd-width theorem](../odd-adjacent/Proof.md). The odd-width hypothesis there is only $\lambda_{a-1}\ge17$. All these comparisons allow $\lambda_a=0$.

For even $b$ the [one-short-row theorem](../even-adjacent/Proof.md) gives the result when $\lambda_{a-1}\ge b$, apart from an additional exception at $b=6$ outside the present range. The new assertion about $M$ is injectivity when
$$
                          22\le\lambda_{a-1}<b.
$$
We use the [two-full-column theorem](../four-slot-transfer/Four.md#1-statements) for $\lambda_a\ge2$. Pad partitions with zeros throughout. Source types of length greater than $a$ are absent by Pieri.

The main ingredient is a local condition on a linear map out of a weight space. It applies independently of the transfer. In particular a bounded number of disjoint copies of a single determinant test will suffice to get an annihilator in **any** omission rank, as explained in Section 4.

## 2. A local condition for the center

Let $W$ be an irreducible rational representation of $\mathrm{GL}_n$ of highest weight $\nu$ of sum zero. Write $e_{ij}$ for the Lie algebra generators. Let $v$ have weight zero and let $L$ be any linear map on $W$, with values in any vector space. Write
$$
  \delta_i=(n+1-2i)/2,\qquad \kappa_i=\delta_i+\nu_i.
$$

For a set $I$ of $k$ positions define the local central operator
$$
         Z_I=\operatorname{cdet}\big((e_{ij})_{i,j\in I}
                                  +\operatorname{diag}(k-2,k-3,\ldots,-1)\big).
$$
We order $I$ increasingly and take the determinant in column order, multiplying from left to right.

**Theorem 2.** Let $n\ge4$. Suppose
$$
                   L Z_I v=0\qquad (|I|=3,4).                           \tag{1}
$$
If $Lv\ne0$, then
$$
                   \nu=(h,0,\ldots,0,-h)\quad\text{for some } h\ge0 .
$$
There are no symmetry assumptions on $L$ or $v$. In fact the argument uses only the two sums of the equations over sets of the respective sizes.

### 2.1. The centered Capelli polynomial

We give the central calculation, including our order convention. In the enveloping algebra put
$$
 \mathcal C(z)=\sum_{\pi\in\mathfrak S_n}\operatorname{sgn}(\pi)
       \prod_{i=1}^n\big(e_{\pi(i)i}+(z+\delta_i)\mathbf1_{\pi(i)=i}\big)
           =\sum_{j=0}^n C_j z^{n-j},
$$
with factors from left to right in increasing $i$. This is central and acts by $\prod_i(z+\kappa_i)$.

Indeed let $\theta_i$ be the exterior basis of the dual defining representation, commuting with the enveloping algebra, and $\eta_i=\sum_k\theta_k e_{ki}$. The map $\theta_i\mapsto\eta_i+s\theta_i$ is equivariant under the simultaneous exterior and adjoint actions. Directly from the commutator,
$$
               \eta_i\eta_j+\eta_j\eta_i=-\theta_i\eta_j-\theta_j\eta_i .
$$
Thus $(\eta_i+s\theta_i)(\eta_j+(s-1)\theta_j)$ changes sign on interchanging $i,j$. The ordered product at the successive shifts $z+\delta_i$ defines an equivariant map on the top exterior power. Its coefficient after removing $\theta_1\cdots\theta_n$ is $\mathcal C(z)$, invariant for the adjoint action. On a highest vector the largest moved column of a nonidentity permutation acts by a raising operator, so only the diagonal survives.

### 2.2. A factorial expansion

Use the rising factorial $u^{\overline{m}}=u(u+1)\cdots(u+m-1)$ with empty product one. Put $Z_k=\sum_{|I|=k}Z_I$, using the same definition in every size and $Z_0=1$. Then
$$
        \mathcal C\left(u+\frac{n-3}2\right)
             = \sum_{k=0}^n u^{\overline{n-k}} Z_k .                  \tag{2}
$$
To verify this directly write $H_{ij}=e_{ij}-\mathbf1_{i=j}$. On the left we add to $H$ the diagonal $u+n-i$. Each $Z_I$ adds instead the number of larger selected indices to the corresponding diagonal of $H_{II}$. Compare coefficients of the ordered minors of $H$ by expanding in the added scalars. Fix the set $J$ of columns using $H$ and process indices in decreasing order. Members of $J$ are selected into $I$. At $i\notin J$ we can select $i$ using the scalar number of larger selected indices, or skip it using $u$ plus the number of larger skipped indices, the next factor in the rising factorial. The two choices sum to $u+n-i$ independently of earlier choices. Backward induction on this calculation proves the identity. No reordering of the entries of $H$ is required.

It follows that all $Z_k$ are central since the rising factorials are a basis. In particular (1) and $Lv\ne0$ imply that $Z_3,Z_4$ have eigenvalue zero on $W$. Their eigenvalues on the trivial representation also vanish, since the shift in $Z_I$ has a zero there. The eigenvalue of $Z_1$ is $-n$ on both representations by the zero sum of $\nu$.

## 3. Two moments force a single change on each side

Let $d=\delta_1=(n-1)/2$. Write $\Delta_j=\sum_i(\kappa_i^j-\delta_i^j)$. Set $z=u+(n-3)/2$ in (2) and subtract the trivial eigenvalue. The term of index two on the right is a scalar $c$ times $u^{\overline{n-2}}$. All other terms have index at least five. Dividing by the trivial eigenvalue $(u-1)u^{\overline{n-2}}(u+n-2)$ gives
$$
       \prod_i\frac{z+\kappa_i}{z+\delta_i}
                 = 1+\frac{c}{z^2-d^2}+O(z^{-5}) .
$$
Comparing the formal logarithms at infinity gives $c=-\Delta_2/2$ and
$$
             \Delta_3=0,\qquad
             \Delta_4=\tfrac12\Delta_2^2+2d^2\Delta_2.                  \tag{3}
$$

Put
$$
    D=\sqrt{d^2+\Delta_2/2},\quad x_i=\kappa_i,\quad
    (y_1,\ldots,y_n)=(D,\delta_2,\ldots,\delta_{n-1},-D).
$$
Here $\Delta_2\ge0$ since $\sum_i\delta_i\nu_i\ge0$ by the common decreasing order and zero sums. Thus $D\ge d$ and both lists are strictly decreasing. By (3) and the definition of $D$,
$$
                         \sum_i x_i^j=\sum_i y_i^j\qquad (1\le j\le4).
$$

The interior differences $x_i-y_i=\nu_i$ are nonincreasing. After zero differences are removed, the signs therefore change at most three times, including the two endpoints. For each nonzero difference take the closed interval between $x_i$ and $y_i$. At a sign change all preceding intervals lie strictly above all following intervals. Indeed if $i<j$ are the consecutive nonzero indices at a change from positive to negative, the separating inequality is $y_i>y_j$. For the reverse change use $x_i>x_j$. Both lists of lower and upper endpoints decrease.

If any differences remain, place one simple real root in each of the separating gaps. The polynomial $Q$ with those roots and no others can be signed to agree with $x_i-y_i$ on each interval. It has degree at most three, so
$$
                           0<\sum_i\int_{y_i}^{x_i}Q(t)\,dt=0 ,
$$
the last equality following from the four power sums. This contradiction shows $x=y$, proving Theorem 2. $\square$

### 3.1. Obtaining the local equations

We will use [the classification of symmetric vectors killed by disjoint shears](../two-color-transfer/Proof.md#3-symmetric-equal-weight-vectors-killed-by-disjoint-shears). In the untwisted convention of Theorem 2, a weight-zero vector symmetric on a set $U$ of at least four labels and killed by $e_{ij}e_{kl}$ for all disjoint pairs there can have only types
$$
                          (t,0,\ldots,0,-t)
$$
on $\mathrm{GL}(U)$. For any $I\subseteq U$ of size $k=3$ or $4$, interlacing shows that each type present on $I$ has second through penultimate entries zero. Indeed one may delete letters one at a time, preserving every interior zero between equal consecutive zeros. The eigenvalue formula of Section 2.1 on $I$ shows $Z_I$ kills the vector. Its penultimate shift is zero.

## 4. A consequence for determinant tests of arbitrary rank

Return to $a$ old vector slots. For $1\le r<a$, a rank-$r$ bracket is a determinant differential on the first $a-r$ letter rows omitting an ordered list of $r$ labels. Its sign is the sign of listing the omissions first and the remaining labels in order. By the support of a bracket polynomial we mean a set containing every **omitted** label in its expansion. An order-$w$ bracket polynomial is homogeneous of degree $w$ in the brackets.

Let $F$ be a symmetric letter highest vector of type $\lambda$, of degree $b$ per slot. By matrix Cauchy the slot representation on the space of such letter highest vectors before imposing symmetry and separate degrees is irreducible of type $\lambda$. Twisting the slot action by $\det^{-b}$ gives highest weight $\nu_i=\lambda_i-b$ and puts $F$ at weight zero. The off-diagonal generators still act by $E_{ij}$.

**Corollary 3.** Let $b$ be even. Let $\beta$ be an order-$w$ bracket polynomial supported on $s$ labels. Suppose
$$
                      E_{ij}E_{kl}\beta F=0                             \tag{4}
$$
whenever the four labels are distinct and outside its support. Here and henceforth a bracket polynomial acts by differentiation. Suppose $a\ge s+4$ and there is room for five disjoint relabelings $\beta_1,\ldots,\beta_5$ of $\beta$. Then
$$
                    \big(\prod_{\ell=1}^5\beta_\ell\big)F=0              \tag{5}
$$
unless $\lambda=(b+h,b^{a-2},b-h)$ for some $0\le h\le b$. The formal product is nonzero whenever $\beta$ is nonzero as a constant-coefficient differential.

Indeed an order-$w$ test on the unused positions intertwines their slot action up to $\det^{-w}$, since each determinant differentiates every one of those positions in a single alternating list. After twisting the source by $\det^{-b}$ and the result by $\det^{-(b-w)}$ it intertwines exactly. The resulting weight-zero vector on unused positions is symmetric there since $b$ is even.

For each three- or four-set $I$ choose a copy whose support avoids $I$. All copies satisfy (4) by symmetry. Apply this copy first, intertwining $Z_I$ through it in the twisted actions. Section 3.1 then shows $Z_I$ kills the result. This verifies (1) for $L$ the product of all five copies. Theorem 2 proves (5). The last statement uses that constant-coefficient differentials form a polynomial ring. $\square$

The corollary only assumes local identities for the original vector. No assumption about the action of central operators on derivatives of arbitrary order is needed.

## 5. Rank one and the adjacent kernel

We now prove Theorem 1. Suppose $F$ is a nonzero symmetric letter highest vector in $\ker M$ with
$$
            22\le l=\lambda_{a-1}<b,\qquad \lambda_a\le1 .
$$
In particular $b\ge24$ and $a\ge23$. We write $[i]$ for the rank-one bracket omitting $i$, and
$$
       D_d=\prod_i[i]^{d_i},\quad H_d=D_d F,\qquad
       K=\sum_i d_i,\quad D=b-K .
$$
The list $d$ is a profile. It is viable if $H_d\ne0$. Write $S$ for its support size and $h$ for the number of heavy entries, those of size at least two. An entry of size one is a singleton. Unused positions are vacant. The old slot degrees in $H_d$ are $D+d_i$, and on the vacant positions it transforms under permutations by $\operatorname{sgn}^K$.

We use the [odd-width paper](../odd-adjacent/Proof.md), abbreviated OW, for the following constructions. We specify the parity changes below. The initial-minor and factorial adjunction argument of OW §1 works at both parities. Each viable profile extends to a viable one of order $l$. Indeed $H_d$ is highest on the first $a-1$ rows and the last of those weights is $l-K$. If positive, the initial-minor description puts it in the ideal of maximal minors on those rows, so some adjoint minor acts nontrivially. Viability is preserved under lowering entries and permuting positions.

### 5.1. The commutator at even width

We recall the argument to distinguish the two parities. In a binary test of order $K$ use the signed complementary differential with omissions $i,j$ for each factor $[i,j]=z_i x_j-x_i z_j$. At a receiver $u$ all its occurrences supply $z_u$. Each old label supplies at most one $z$, called a mark. The other occurrences specify the old profile. Each unmarked old label donates by $E_{uj}$. The scalar is the coefficient in the binary expansion times the orientation sign given in OW §1.1. In particular, when one receiver and one marked pattern are forced, the nonzero coefficient can be canceled. The same applies to a sum over internal patterns with the same receiver.

Use a forced cubic receiver $u$ and three private marked labels as in OW §2. Let $G$ be the sum after the transfers from the other occupied labels, with receiver degree $h_0\le D$. There are $D+5-h_0$ vacant old positions $Z$ counting the three private positions. Suppose the private labels can be assigned arbitrarily in $Z$ without changing $G$ up to common scalar. Thus $\prod_{j\in J} E_{uj}G=0$ for all $J\subset Z$ of size $D+2-h_0$.

After $D+1-h_0$ transfers every transfer to $u$ from the remaining four labels kills the result. On these five positions every constituent present has first part $D+1$. Indeed the common kernel of the transfers to $u$ is at the highest $u$ degree, as seen by taking highest vectors for the other four slots with $u$ first. Consequently $E_{xy}^2$ on two remaining labels kills the result by degree.

Fix four distinct labels $i,j,x,y$ in $Z$. Make $D-h_0$ transfers avoiding them and take either $i$ or $j$ as next donor. Move $E_{xy}^2$ through all those transfers. Before the last donation the degrees at $u,i,j$ are equal. Annihilation by $E_{ui}$ implies annihilation by $E_{iu}$ by adjunction, so commutation with $E_{uj}$ gives annihilation by $E_{ij}$. The common $D-h_0$ transfers commute with $E_{ij}$ and can be canceled, giving
$$
                       E_{xy}^2 E_{ij} G=0 .
$$
Here we use the factorial inner product identity
$$
       \|E_{ij}T\|^2-\|E_{ji}T\|^2=(\deg_j T-\deg_i T)\|T\|^2 .
$$
In particular every donation from a strictly larger degree to a smaller one is injective.

The swap of $x,y$ acts by $(-1)^K$ on $E_{ij}G$. On a pair of degree $D$ the two-row summands $(2D-t,t)$ have swap sign $(-1)^t$ on the middle weight. As $D+K=b$ is even, the length $D-t$ of the raising string from that weight is even. If the second transfer kills a vector there, so does the first. Hence
$$
                         E_{xy}E_{ij}G=0 .                              \tag{6}
$$
In the unique-pattern tests below the internal donations are also strict and avoid $Z$. Commuting the two shears through those donations and canceling gives (6) for the old coefficient itself.

### 5.2. The first profiles

The cubic test of OW §2.2 gives (6) for $H_d$ off the support of each profile
$$
                   (2^{3+j},1^{6-2j})\qquad (0\le j\le3).                \tag{7}
$$
We recall the selection because the even-width conclusion is different. Use the product over three disjoint pairs $p,q$, with a separate private label $t$ for each pair, of
$$
                     \det_{\operatorname{Sym}^2}(p^2,q^2,u\,t).
$$
This is the polarized binary Vandermonde construction of order nine. When neither probe of a pair receives, its two columns must use $x^2,xz$ in some order. The last argument must supply $z_u z_t$. At most one probe pair can contain a receiver, so at least two such requirements force $u$. Each pair has one internal donor, giving $h_0=3$.

After (6), the expression to which the disjoint shears apply is the product over the three pairs of
$$
         X_u\cdot\big(\partial_p[p]^2[q]-\partial_q[p][q]^2\big)
$$
acting on $F$, up to nonzero scalar. Here $\partial_p$ is the column of letter derivatives at $p$. Substitute for $X_u$ a linear combination of three differential vectors, one per pair, and select the coefficient using all three. For each pair take the cofactor at $p$ of $[r]$ with $r$ fresh, or the cofactor at $p$ of $[q]$. These give $[p]^2[q][r]$ and $2[p]^2[q]^2$, respectively. In the second choice contraction with $\partial_q$ gives $-[p]$, and every off-pair contraction vanishes by repetition. This is exactly (7).

For clarity the shear indices are chosen outside the original probes and all fresh $r$. Their operations commute with these cofactor substitutions since each cofactor contains both indices in a single alternating derivative list. In particular (6) passes to the indicated coefficients. By relabeling it holds for all disjoint pairs off their support.

## 6. A bound on the profile

The profiles in (7) have the following useful property. A profile of support $S$ with $h$ heavy entries contains one of them if and only if
$$
                         h\ge3,\qquad S+h\ge12 .
$$
Indeed truncate the entries at two and retain three doubles. The remaining six units can be selected arbitrarily from the other entries.

**Lemma 4.** The following profiles are impossible.
$$
                     (2^h,1^{20-2h})\qquad 7\le h\le10.                 \tag{8}
$$

Suppose a profile $d$ on this list is viable. Use $L=D_d$ on the slot representation in Section 4. For any three or four labels $I$, deleting those labels from $d$ leaves at least three doubles and at least twelve units. Thus we may choose a profile from (7) outside $I$ whose differential divides $D_d$. Apply this factor first. Just as in Corollary 3, Section 3.1 gives $D_d Z_I F=0$, with $Z_I$ calculated in the twisted action. Theorem 2 forces $\lambda=(b+t,b^{a-2},b-t)$. This contradicts $\lambda_{a-1}<b$. $\square$

## 7. Splitting doubles

For distinct $x,y$ the cofactor sign convention gives
$$
          [E_{xy},[j]]=\mathbf1_{j=y}[x],\qquad
          D_d E_{xy}=E_{xy}D_d-d_y D_{d-\mathbf e_y+\mathbf e_x},
$$
omitting the last term if $d_y=0$. Indeed one replaces column $x$ by $y$ in the determinant differential.

Call a nonnegative profile $c$ protected for this paragraph if it satisfies (6) for $H_c$ on its vacant positions. Every multiple of its differential has the same property on the remaining vacant positions, by commutation. Suppose a list $d$ contains $c$ and has doubles at $i,j$ outside $c$, and vacant positions $x,y$. To split a double at $i$ move one unit to $x$, and similarly move from $j$ to $y$. Denote the two profiles by $d^i,d^j$ and the result of both moves by $d^{ij}$. Since $c$ avoids all four labels, (6) and this identity give
$$
  0=D_d E_{xi}E_{yj}F
    =E_{xi}E_{yj}H_d-2 E_{yj}H_{d^i}-2 E_{xi}H_{d^j}+4H_{d^{ij}} .        \tag{9}
$$
Thus if the unsplit profile and the two single splits vanish, the double split vanishes.

We now obtain the remaining vanishing statements
$$
                       (2^h,1^{20-2h})\qquad 3\le h\le6 .               \tag{10}
$$
Descend in $h$ starting with $h=6$. For the double split giving the desired profile the unsplit one has $h+2$ doubles, and the single splits have $h+1$. These vanish by (8) or induction. Outside the four positions of the move there are $h\ge3$ doubles and sixteen units in the unsplit list, so a profile from (7) can be chosen there. Equation (9) proves (10).

Consequently every viable profile with at least three heavy entries satisfies
$$
                              S+h\le19.                               \tag{11}
$$
Indeed ten doubles are already impossible, and a violation with $3\le h\le9$ allows lowering to (8) or (10).

## 8. Maximal support

We repeat the parity-independent part of OW §3 with the new bounds. In this section $q$ is a required number of heavy entries.

For $q\in\{1,2,3\}$ consider all viable profiles with at least $q$ heavy entries. If this class is nonempty choose a member maximizing the support size $S$, and subject to this maximizing the number $h$ of heavy entries. Extend it to order $l$ without decreasing either number.

We claim that each of the following cases is impossible.

1. $q=3$, $S\ge5$.
2. $q=2$, $S\le12$, and $h=2$ whenever $S\ge5$.
3. $q=1$, $S\le12$, and $h=1$.

In case 1 with $S+h\ge16$ we claim $h\le4$. Otherwise set aside two heavy entries $i,j$. The other positions retain at least three heavy entries and at least twelve units after truncation at two, so they contain a profile from (7). Take two vacant positions $x,y$, available by $S+h\le19$ and $a\ge23$. Equation (9) still holds for higher entries at $i,j$, replacing $2,2,4$ by $d_i,d_j,d_i d_j$ in the respective terms. Each shifted profile has larger support and at least the three retained heavy entries. This leaves $E_{xi}E_{yj}H_d=0$. Both transfers are strict, a contradiction.

In cases 2 and 3 we have $S+2h\le16$. In case 1, if $S+h\ge16$ we have $S+2h\le23$ by (11). For $S+h\le15$ we have $h\le7$, hence $S+2h\le22$.

We explain the shifts of heavy entries. At a position $i$ with $d_i\ge3$ the degree of $H_d$ is $b-l+d_i$ and at most one letter lies in row $a$. Some derivative in the first $a-1$ rows therefore survives. Write $\partial_i^0$ for the column of those derivatives. By the adjugate identity $\sum_j\partial_j^0[j]=0$,
$$
                \partial_i^0 H_d
                =-\sum_{j\ne i}\partial_j^0 H_{d-\mathbf e_i+\mathbf e_j}.
$$
Every viable shift from $i$ must land on another heavy entry by maximality of $S,h$, since $i$ stays heavy. Case 3 is already impossible because its only heavy entry has degree at least three.

Suppose first that some entry $C$ has $d_C\ge4$. In cases 1 and 2 we can arrange a second entry $C'$ of degree at least three. If all other heavy degrees are two, then $d_C=l-S-h+2\ge5$ since $S+h\le19$. Shift one occurrence from $C$ to another heavy entry by the preceding argument.

If there is no such $C$, then $22\le l\le S+2h\le23$, so we are in case 1 and all heavy entries are triples except possibly one double. If all are triples, a shift from one triple creates a four and leaves at least one other triple unchanged. If a double occurs, then $l=22$ and $S+2h=23$, forcing $S=15,h=4$. A shift between triples again suffices.

It remains to exclude the possibility that for each of these three triples $i$ every viable shift goes to the unique double $j$. Let $s_{ij}$ interchange the two slots. The new profile interchanges their entries, and since $l=22$ is even the derivative identity becomes
$$
                       \partial_i^0 H_d=-s_{ij}\partial_i^0 H_d .
$$
First keep any component with no last-row letter at $i,j$. In the polarized derivative the free derivative index is symmetric with the remaining $b-l+2$ letter indices at $i$. By the negative swap it is also symmetric with the $b-l+2$ indices at $j$. These symmetries generate all permutations of the two groups and the free index, contradicting the negative swap unless the derivative vanishes. The degree at $i$ then gives vanishing of that component of $H_d$.

This applies for every triple $i$ with the same $j$. Since there is at most one last-row letter, the only possible remaining terms have it at $j$. But in that case the two sides of the negative swap identity place it at different slots. Again the derivative vanishes, a contradiction.

Thus cases 1 and 2 both admit a maximizing profile with $d_C\ge4$ and $d_{C'}\ge3$.

In the first two cases use a fresh intended receiver $u$. Call a bracket to a fresh position a satellite. Select the following target profile by decreasing entries on the same $S$ old positions.

* Keep $C,C'$ at degrees four and three. Use $[C,u]^3[C,v]$ and three separate satellites $[C',v_i]$.
* In case 1 keep a further heavy $H$ at degree two. Use $[H,p]^2[H,w]$, taking $p$ among the remaining old support positions with its entry decreased to one.
* There are now $S-(2q-2)$ support positions left. If that number is odd and $h>q$, reserve one extra heavy $J$ there, decreasing its degree to two and using two separate satellites $[J,w_i]$. Choose $p$ above to leave such a heavy available. In case 1 this is possible since $S\ge5$.
* Keep all remaining support positions at degree one, pairing them by squared brackets. If a singleton $s$ remains, necessarily $h=q$. Replace $[C,v]$ by $[C,s][s,v]$.

All satellites and the extra $w$ in $H$'s block are on distinct fresh labels. The order $k$ is $S+5+(q-2)$ plus one if $J$ is used. The occupied count including $u$ is $S+5+(q-2)$ plus two if $J$ is used. In case 1 we have $S\le16$, and if $J$ is used $S\le15$. Thus both counts are at most $23$. In case 2 both are at most $19$.

One of $C,u$ must be full since their three shared brackets cannot be marked otherwise. Thus every paired singleton block is fully marked, giving its old singletons. If present, the $H$ block must be fully marked too, giving exactly the intended heavy and singleton. The old $C'$ always remains heavy, and marking it would add a new occupied satellite. The optional $J$ stays positive even if marked and then also adds an occupied satellite. These additions preserve the $q$ protected heavies.

If $C$ is full, $u$ replaces $C$ by an old triple and $[C,v]$ gives a fresh positive at $v$. In the path variant $[C,s][s,v]$, $s$ is positive and either $v$ is positive too or $s$ is a new heavy. This last possibility has unchanged support only with more than the maximal $h=q$ heavies. The very same alternatives hold if $u$ is full and $C$ marked, since $C$ then remains an old triple.

All those alternatives are impossible, so $u$ is full, the satellite donors $C,C'$ and optional $J$ are unmarked, and every other occupied label is marked. The coefficient is the prescribed viable old profile times a nonzero scalar. Put $D=b-k$. Each unoccupied label donates from degree $D$ first. There are $D$ such labels or $D-1$ if $J$ is used. The remaining two or three donations from the unmarked heavies each start at least at $D+2$ and bring $u$ to degree $D+2$. Every step is strict and thus injective. This contradicts $MF=0$.

We have proved all three exclusions, in particular
$$
               h\ge3\quad\Longrightarrow\quad S\le4
                     \qquad\text{for viable profiles}.                \tag{12}
$$

## 9. The last heavy entries

We use the first, third and fourth forced tests of [OW §4.1](../odd-adjacent/Proof.md#41-construction). Here only (6) is needed from each test.

| Required heavy entries | Test order | Internal donors | Base singletons | Base support |
|---|---:|---:|---:|---:|
| $2,2$ | 11 | 4 | 7 | 9 |
| $2$ | 10 | 5 | 8 | 9 |
| none | 9 | 6 | 9 | 9 |

Here is the construction in the notation of Section 5. In a row with $q$ doubles use $[v_i,p_i]^2[v_i,w_i]$ at each double $v_i$. Take a cubic receiver $u$, using $q$ brackets $[u,s]$ to fresh positions. For each of its other $3-q$ occurrences take a separate quadratic probe $P$ and fresh $s,t,v$, using
$$
              [u,s][P,t][P,v]+[t,v][P,u][P,s] .
$$
All unshared labels are distinct. When $P$ has one mark this is proportional to $z_u x_s z_t x_v-x_u z_s x_t z_v$ after the common probe monomial is removed.

If the receiver is displaced, the old $u$ gives an extra heavy entry. Even if a double block contains the receiver, its two remaining positions carry three old letters and so retain a heavy entry. When $u$ receives, an unmarked probe also gives an extra heavy entry. In the first row any such unwanted term has support at least five. Indeed its excess (order minus support) is at most six, with at most three from the two double blocks together, at most two from the cubic, and at most one from the probe. Thus (12) excludes every unwanted term. For the later rows we will have excluded all profiles with more than the indicated number of heavy entries.

In each application the intended pattern is unique. The private marks are the $w_i$ and the $t$ in each probe factor. The internal donors are the $s$ and the $v$ in those factors and the $s$ in the separate brackets at $u$. Each donates strictly, since $b\ge24$. By Section 5.1 this proves (6) for the base profile in that row.

For the first row, adjoining a double in any vacant position kills its coefficient by (12). Now use (9) with the base profile and two further doubles. Both the unsplit profile and the single splits vanish. Thus adding four singletons to the base also gives zero. This excludes $(2^2,1^{11})$ and forces $S\le12$ on every viable profile with two or more heavy positions. By (12) and case 2 of Section 8 this entire class is empty.

For the second row the same argument excludes $(2,1^{12})$ since an extra double is impossible. Thus $S\le12$ in the class with one heavy position. Case 3 excludes the class.

Finally the last row gives vanishing at $(1^{13})$ by exactly the same two splits. No profile of order $l\ge22$ can survive. Since even the empty profile is viable and must extend to order $l$, this contradiction proves injectivity in the new range.

The remaining case $\lambda_{a-1}\ge b$ follows from [the even-width classification](../even-adjacent/Proof.md). That paper also proves the asserted cokernel repair by $N$. On a summand where $M$ itself is injective, a maximal minor of $M+\tau N$ has nonzero constant term. All the maps and highest weight spaces admit rational forms, so transcendental $\tau$ works simultaneously. This proves Theorem 1. $\square$
