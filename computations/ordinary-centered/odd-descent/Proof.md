# Odd adjacent injectivity at every fixed distance from the bottom

Research draft of 30 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

Work over $\mathbb C$. Use vector slots $X_i$, and put $E_{ij}=X_i\cdot\partial_{X_j}$. For $b=a+1$ set
$$
 M F=\sum_u\left(\prod_{j\ne u} E_{uj}\right)F_{\widehat u},\qquad
 M\colon\operatorname{Sym}^a(\operatorname{Sym}^b V)
        \longrightarrow\operatorname{Sym}^b(\operatorname{Sym}^a V).
$$
The input is symmetric in the $a$ old slots of degree $b$ each. In the summand indexed by $u$, it is placed at the other $a$ positions. This is the sum convention for the adjacent transfer.

**Theorem (proposed).** Suppose $b=a+1$ is odd. For each fixed $r\ge1$ there is $B_r$ such that for $a>r$ and $\lambda\vdash ab$,
$$
            \lambda_{a-r}\ge B_r
            \quad\Longrightarrow\quad
            M\text{ is injective on the }\lambda\text{-isotypic component}.
$$
Pad partitions with zeros. For $r=1$ the [penultimate theorem](../odd-adjacent/Proof.md) gives $B_1=17$. The proof here gives no effective numerical threshold for larger $r$ and no control as $r$ grows.

The [even-width descent](../adjacent-descent/Proof.md) instead finds an exceptional kernel and an exchange that repairs it. Together the two arguments describe the adjacent transfer at any fixed row distance when that row is sufficiently long. An [earlier comparison](../fixed-rank-polynomials/Proof.md) established the multiplicity inequality in this range without identifying the adjacent map. The ordinary conjecture remains open in this work.

### Structure

The proof is in two parts. Here we give the general reduction, including a test for the part of a rectangular tensor product seen by a differential operator. Its obstruction is the locus of tensor lists that are at most linear in a common direction. The [second part](Square.md) treats precisely that locus. It lifts the rank-one graphs to a plane recovered from tensor probes. An additional term occurs when a probe takes the receiver role. Controlling this term is the purpose of Sections 8–9 there.

Let $F$ be a nonzero symmetric highest vector in the kernel of $M$ of type $\lambda$. Use the definitions, signed complementary brackets and ideals of [the even-width descent](../adjacent-descent/Proof.md), abbreviated ED, and the list spaces of [the polynomial row argument](../fixed-rank-polynomials/Proof.md), abbreviated RT. In particular $[I]$ is the determinant on $r$ formal columns indexed by $I$, acting as a signed complementary differential on the first $n=a-r$ rows. The support records omissions. The symbol $\#$ requires the displayed groups of omitted labels to be disjoint.

## 1. The exterior constraint

Fix $r\ge2$. We may suppose for the induction on rank that $\lambda_{a-r+1}$ is bounded. The case $r=2$ uses the [odd penultimate theorem](../odd-adjacent/Proof.md), abbreviated OP. Thus every monomial has at most some fixed $L$ letters below row $n$. All tests here have fixed orders and use bounded supports as $a$ increases.

Use the cubic-receiver test of ED Section 2.1, with the three private marks there. In the notation of that section take $G_0$ after the first $h$ internal donations. By OP Section 2, including the case of equal donors, we now have
$$
                E_{xy}E_{xz}G_0=0                                      \tag{1}
$$
on the vacant labels when $x\ne y,z$. Indeed the common strict donations and the equal-degree commutator give the identity with a further disjoint transfer $E_{ij}$ in front of it. The raising length on that pair is odd, so one can cancel that transfer. The cofactor substitution in ED Section 2.2 commutes with the shears away from its support. Therefore the selected old bracket $P$ including the isolating determinants satisfies
$$
                 E_{xy}E_{xz}P(\partial)F=0
                \quad(x,y,z\text{ outside }\operatorname{supp}P,\
                     x\ne y,z).                                      \tag{2}
$$
One can enlarge the support by a fixed number of positions. By symmetry all the exterior identities also hold after any relabeling.

Write $U_0$ for the slot space of dimension $N$ outside that support and $D=b-\operatorname{ord}P$. The submodule generated on those slots by $P(\partial)F$ is, if nonzero, a copy of
$$
                       \det^{D+1}\operatorname{Sym}^N U_0^\vee
                   \quad\text{with direction }\prod_{i=1}^N y_i .      \tag{3}
$$
Here the $y_i$ are dual variables. This is OP Section 2.1. The first part is at most $D+1$ by (2) and the dense cell of the general linear group. After complementing, the weight is multilinear and the permutation character is trivial since $b+1$ is even.

### 1.1. Two copies suffice for a first annihilator

For any two fixed tests $P_1,P_2$ satisfying (2) on disjoint supports,
$$
                        (P_1P_2)(\partial)F=0                        \tag{4}
$$
when $a$ is sufficiently large. Put $H=(P_1P_2)(\partial)F$, $D'=b-\operatorname{ord}(P_1P_2)$. Choose $r$ labels $J$ outside both supports. For any $x\notin J$, one of the tests avoids $x$. The other commutes with $E_{xy}$ for $y\in J$ since every determinant differentiates at $y$, and replacing the column of derivatives at $x$, if present, by the column at $y$ gives zero. Thus
$$
           E_{xy}E_{xz}H=0\quad(x\notin J,\ y,z\in J).
$$
On the dense chart where the first $n$ rows of $(X_x)_{x\notin J}$ form a basis, use coordinates
$$
             X_y=\sum_{x\notin J} t_{xy}X_x+Y_y,\qquad y\in J,
$$
with $Y_y$ supported on the lower rows. Then $E_{xy}=\partial_{t_{xy}}$, so all the entries of each row of $t$ together occur at most once in a monomial. The degree in the $Y_y$ is at most $L$. If $H\ne0$, counting degrees of donor columns gives $rD'\le n+L$, impossible for fixed $r\ge2$ and sufficiently large $a$.

Apply this to two disjoint copies of the nonzero test (6) of ED, obtained there without a prior relation. We have a fixed nonzero bracket $R$ of some positive order $w$ with
$$
                            R(\partial)F=0.                           \tag{5}
$$
Our next step describes exactly which other brackets such a relation controls in the presence of (3).

## 2. How far a relation propagates

Let $U=\mathbb C^r$ be the space of formal bracket columns. For $0\ne\alpha\in U^\vee$ put
$$
 W_e(\alpha)=\ker\big(\partial_\alpha^2:\operatorname{Sym}^e U
                          \to\operatorname{Sym}^{e-2}U\big).
$$
Take the target to be zero in degrees zero and one. Use $Y_*$ for lists contained, in all degrees, in $W_e(\alpha)$ for some common $\alpha$. These lists form a stable closed irreducible set. The incidence equations use a projective covector, so each finite projection of the condition is closed. A common covector exists if one works on every finite truncation, by the finite intersection property on projective space. Stability follows from contraction. Irreducibility follows by varying one fixed family by row changes, or by a vector bundle over the covector space on each finite projection.

If $Q$ is a nonzero bracket of order $k$ in columns $v_i=(v_{1i},\ldots,v_{ri})$, let $\ell(Q)$ be the largest number of distinct first-row variables that occur together in any monomial of $Q$ with nonzero coefficient. The first-row degree is $k$. Put
$$
                    d(Q)=k-\ell(Q).
$$
Both $\ell$ and $d$ add on products in disjoint sets of columns. The test ideal $P(Y_*)$ contains $Q$ exactly when $d(Q)>0$. Indeed the test for one fixed first coordinate reads off the monomials squarefree in its variables. All other directions follow by the determinant character.

**Propagation lemma.** Suppose $P$ satisfies (2) and $R$ satisfies (5). If $Q$ is on fresh columns away from $P$, of order $k\ge w$ and $d(Q)\ge d(R)$, then
$$
                         (P Q)(\partial)F=0.                           \tag{6}
$$
We require enough exterior labels for the tests and $r+1$ unused columns. In particular, if $R$ is nonzero on $Y_*$, then in (6) we can take $Q=\Delta^{\# w}$ where $\Delta$ is one determinant. Without any such condition on $R$, any $w$ disjoint bracket factors from $P(Y_*)$, each of positive order, suffice.

*Proof.* The brackets of order $k$ on the $N$ exterior labels form the rectangle $\mathbb S_{(k^r)}U_0$. The complementary action has an additional determinant twist, common to every bracket of this order. Applying the differentials to the submodule (3) is therefore an equivariant map up to the common twists, with source
$$
                   \mathbb S_{(k^r)}U_0\otimes\operatorname{Sym}^N U_0^\vee .
$$
By the dual Pieri rule, for $N$ sufficiently large this is multiplicity free with highest weights
$$
           \mu_c=(k^{r-1},k-c,0,\ldots,0,-N+c),\qquad 0\le c\le k .
$$

We claim that $Q\prod_i y_i$ has a nonzero projection on exactly the components with $0\le c\le\ell(Q)$. Apply the equivariant contraction
$$
           \mathcal D^c,\qquad
           \mathcal D=\sum_i\partial_{v_{1i}}\partial_{y_i},
$$
followed by evaluation on the locus $A y=0$ where $A=(v_{ji})$ is of row rank $r$ and $y\ne0$. Coordinates are paired so a row of the matrix and the column $y$ transform contragrediently. Contraction of order $c$ has $rk-c$ positive and $N-c$ negative occurrences. Hence no $\mu_j$ for $j<c$ can occur in its target, by the sum of positive entries. For $j>c$ the restricted evaluation vanishes on $\mu_j$. By transitivity on these incident tuples it suffices to evaluate at a coordinate frame with row one in position $r$, rows two through $r$ in positions one through $r-1$, and $y$ in the last position. Only weight $\mu_c$ can survive at this frame. It is absent from $\mu_j$ for $j>c$ by the sum of the first $r$ entries.

On $Q\prod_i y_i$ the expression after contraction is
$$
           c!\sum_{|I|=c}
              \left(\prod_{i\in I}\partial_{v_{1i}}\right)Q
                                       \prod_{i\notin I}y_i .
$$
It is nonzero exactly when $c\le\ell(Q)$, since the $y$ monomials separate the subsets. Restriction preserves nonvanishing. On the open set where the $y_i$ are nonzero, divide by $\prod_i y_i$ to see that only the coordinates at the support of $Q$ matter. Use fresh columns to solve $Ay=0$ and arrange full rank, taking $r+1$ fresh columns if necessary. Finally this restricted operator is nonzero on the component $\mu_c$ itself, by applying the same calculation to $k$ separate determinants. Thus by irreducibility it detects precisely that projection. This proves the claim.

Now take the annihilator $R\Delta^{\#(k-w)}$ on exterior columns, using disjoint positions. Since differential operators commute, (5) says its tensor with $\prod_i y_i$ is killed by the map above. Its projections are nonzero for every $c\le k-d(R)$. Each of those components is therefore annihilated. All projections of $Q\prod_i y_i$ lie in their sum. This gives (6). $\square$

## 3. Descent to the common direction

As in ED, let $I$ be the ordinary multihomogeneous ideal on the $a$ old formal columns generated by bracket annihilators of $F$. Brackets lying in $I$ annihilate $F$. We want a bound on the length of any viable product on disjoint supports. This will suffice. Sections 6 and 7 of ED apply unchanged once the matching bound is available, because in their transfer tests the two final donations are strict. In rank one we already have OP, and the bound on $\lambda_{a-r+1}$ needed in Section 1 is the induction hypothesis. A nonzero highest vector has a viable product of order $\lambda_{a-r}$ by the initial-minor argument in RT.

Recall the descent condition at a stable closed set $Y$ of lists on $U$,
$$
                          P(Y)^{\#q}\Delta^{\#q}\subset I .            \tag{7}
$$
Initially $Y$ contains every list and $q=1$. We explain the changes to ED Sections 4 and 5. All notation for the principal and auxiliary tests, normal costs $K_m$ and ordinary generators $\mathcal V$ is as there. We use the choice of a component by successive maximal ranks, comparing degree-one and degree-two ranks first, then the rank of the stacked quadratic annihilators, before the higher ranks. The stacked rank is the codimension of their common radical. The ordering is legitimate since those first ranks determine the quadratic annihilator computation. The quadratic Newton step and cost estimates in ED Section 4 involve no parity restrictions.

### 3.1. Stages that miss the common direction

If $Y$ does not contain $Y_*$, choose a multihomogeneous test in $P(Y)$ nonzero on $Y_*$. Complete it by a separate vector frame as in RT Section 4 to a bracket in the same ideal still nonzero on $Y_*$. Indeed the ideal is row invariant and the vector list on $Y_*$ can span $U$. Take $q$ copies and $q$ separate determinants, obtaining by (7) a fixed relation (5) with $d(R)=0$. Thus (6) supplies the conclusion of ED (7) on adding $w$ fresh determinants, and hence also on adding $2w$. The cubic equality now gives (2) before this step. Every remaining part of ED Section 5 applies. All subsequent stages still miss $Y_*$.

### 3.2. Stages containing the common direction

Suppose $Y\supseteq Y_*$. If a selected component $Y_0$ is not contained in $Y_*$, take a low-degree bracket nonzero on $Y_0$ and vanishing on $Y_*$ by the same completion argument. Enlarge the fixed cutoff in advance as necessary. Multiply the old auxiliary polynomial $f$ of ED Section 4.4 by this bracket on separate positions.

We need each untouched auxiliary coefficient $B$ to be in $P(Y_*)$. If $Y_*$ lies in another component this follows already from the component filters. If $Y_*\subseteq Y_0$, the error terms in ED Section 4.4 belong to $P(Y_0)\subseteq P(Y_*)$, and the terms containing $f$ belong to $P(Y_*)$ by construction. These alternatives exhaust the possibilities by irreducibility. In either case any product of $w$ untouched auxiliary coefficients supported outside $P$ will suffice as $Q$ in (6), using the initial relation of Section 1.1. Zero coefficients may be discarded.

In ED (14) retain $l,h_{\max}$ and take
$$
                         L_m=l+q+h_{\max}+w.
$$
Use $l$ auxiliary blocks in the transfer as there. After isolation we have (2) with $P$ the desired coefficient including $l$ intact blocks and $h$ fresh determinants. Multiply by $w$ further untouched coefficients as just justified. This gives the replacement for ED (15),
$$
                \beta G\,\mathcal B^{\#(l+w)}\Delta^{\#h}\subset I .
$$
Expand $q$ additional coefficients to supply the frame and $G$, and $h_{\max}$ to supply the determinants, exactly as in ED. This proves the assertion at cost $m$ and gives a strict decrease at cost zero.

It remains to describe when a component contained in $Y_*$ could be selected. Since $Y_*$ is irreducible and the components are maximal, it must itself be a component. Its degree-one rank is full. Its degree-two rank is $\dim\operatorname{Sym}^2 U-1$. At full degree one any larger degree-two rank would be selected before it. At the same degree-two rank the generic old quadratic annihilator is spanned by one nonzero form. If the form has rank one, it is a square, so all higher tensors are annihilated by that square because their contractions belong to the generic quadratic space. This puts the whole component in $Y_*$. If it has higher rank its enlarged stacked rank is greater, since the physical square adds one to both ranks. Thus, when $Y_*$ is selected, every other component has strictly smaller degree-one or degree-two rank.

### 3.3. The remaining task

By the descending chain condition of RT Section 1 we have reduced to the following step. At a stage (7) with selected component $Y_*$ and all other components as in Section 3.2, produce a fixed bracket in $I$ nonzero on $Y_*$. It will serve immediately as (5) with $d(R)=0$, and the argument of Section 3.1 then works on the current and every later stage.

For clarity, if $H$ is a positive-order old bracket nonzero on $Y_*$ and vanishing on all the other components, then (7) gives
$$
                      P(Y_*)^{\#q} H^{\#2q}\subset I.                 \tag{8}
$$
Indeed pair each of the first $q$ factors $H$ with a test in $P(Y_*)$ and expand the other $q$ factors in bracket monomials. The same holds with different $H$'s meeting the same vanishing condition. This is the starting bound used below. No claim that $P(Y_*)^{\#q}$ alone is contained in $I$ is required.

## 4. Completion

The [square-zero direction argument](Square.md) supplies a bracket nonzero on $Y_*$ in the last situation of Section 3.3. Its equation (1′) is obtained from (8) here. Its passive test $H$ vanishes on the other components because it requires full quadratic rank after adding the new direction. At a point of a stable component one may enlarge each list by all higher contractions, by RT Section 1. This operation cannot increase a list rank beyond the generic maximum on that component. The enlarged quadratic span is contained in the old quadratic span plus $z$ times the old degree-one span. Hence the rank comparison in Section 3.2 applies to these evaluations as well.

We now have a relation with $d(R)=0$ whenever the special stage occurs. At every remaining stage the propagation lemma supplies ED (7), so the finite descent gives a bound on disjoint omissions. ED Sections 6 and 7 give a bound on all viable products of this rank. Each support or size requirement excludes only finitely many $a$ for fixed $r$. Enlarge the row threshold to absorb those sizes using $(a-r)\lambda_{a-r}\le ab$. This proves the theorem by induction.

**Consequence for arbitrary gaps.** Fix $r$. For $b=a+g$ and $g\ge2$ use the averaged transfer adding $g$ receivers and donating once from each old position to each receiver. For $g=1$ use the transfer of this paper at odd width, and the [exchange pencil](../adjacent-descent/Proof.md#1-statement) at even width with any fixed transcendental parameter. There exists a polynomial $P_r(g)$ such that these specified maps are injective on every type with $\lambda_{a-r}\ge P_r(g)$. Indeed for $g\ge3$ this is RT, and at $g=2$ use the [two-receiver theorem](../two-color-transfer/Proof.md). Increase the constant coefficient to accommodate the thresholds at the two smallest gaps.
