# A linear tail-excess comparison with one missing row

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending. References are to [One excess box, Sections A–D](../one-over/Proof.md) (OE), [Centered coefficients](../centered-coefficients/Proof.md) (CC), and [Two added sites](../two-added-sites/Proof.md) (TS).

**Theorem (proposed).** Let $b=a+g$, $g\ge1$, and let $\lambda\vdash ab$ have exactly $a-1$ parts. Append a single zero and put
$$
 q=\lambda_2=a+s,\quad s\ge2,\qquad h=\max(0,s-g),\quad H=s-1,\quad e=\lambda_1-q,
$$
$$
 S=\sum_{i=2}^{a}(\lambda_i-a-1)_+,\qquad
 T=\#\{i:2\le i\le a,\ \lambda_i<a+1\},\qquad M=a+S+H-T .
$$
Under the hypotheses
$$
     e\ge(g+1)a,\qquad 2a\ge25s+30,\qquad a-M=T-S-H\ge 4s+12,                         \tag{1}
$$
the ordinary Foulkes comparison holds,
$$
                     [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
Equivalently the last condition is
$$
               P+5s+12\le a,\qquad P=\sum_{i=2}^a(\lambda_i-a)_+,
$$
since $M=P+s$. The first-row condition may be replaced by $a\ge2P_2(g)$ with the polynomial from [the fixed-rank theorem](../fixed-rank-polynomials/Proof.md#the-result). Its coefficients and degree are not explicit. In particular, at each fixed $g$ the first-row condition can be dropped for sufficiently large $a$.

The zero row changes the construction. The last letter occurs once in the source and twice in the first target. We first separate inputs by the sizes of the two sites carrying this letter. When two assignments can give the same coefficient, the ambiguous part of the input is measured by a space of markers with two colors. A second construction recovers this space using a site of increased size.

For example one may take the padded tail
$$
                   (q^n,\ a^{a-4-n},\ 1,\ 1,\ 0),\qquad
                   n\ge1,\qquad ns+5s+12\le a
$$
under $2a\ge25s+30$. Choosing the first part by the total size gives $e=(g+3)a-(n+1)s-2\ge(g+1)a$ and $P=ns$. At fixed $s$ this permits linearly many copies of $q$ while both smallest positive parts stay equal to one.

## 1. Coordinates and reductions

As in OE, CC and TS Section 2 (including threshold zero when $q\le b$) use the ordinary complementary label $\rho=(q-\lambda_a,\ldots,q-\lambda_2)$ and odd letters $E=H_0\oplus\mathbb C u$ of dimension $q$, where $u$ is last. Write $\delta=(1^q)$ and $\tau=\rho'-\delta$. The source type $\rho'$ uses $u$ once. The intermediate target at $a+1$ sites and threshold $s$ has type $\rho'+\delta$ and uses $u$ twice. Both are joint kernels of the projected simultaneous contractions. The intermediate comparison suffices by integration in the full symbol $Z$ as in CC Section 2. We write $A$ for the threshold-$s$ symbol algebra and $A^\circ$ for its subalgebra without $Z$. The marker algebra has symbols of degrees $0,\ldots,H$ with every contraction including those from degree one to zero. All site symbols have parity size plus $q$. Put $C=\langle e_1,\ldots,e_s\rangle$.

A product on $a$ sites of weight $\rho'$ omits exactly $M$ letters of $C$, counting omissions over all sites. Indeed $\sum_{i\le s}\rho'_i=H(a-1)-S+T=as-M$. Likewise $\tau$ at $a-1$ sites and $\rho'+\delta$ at $a+1$ sites have the same omission count. A marker of $j$ sites and total degree $js-R$ has $R\le M$, and $j\le R$. Any subproduct of sites of sizes at most $s$ thus involves at most $s+M$ distinct letters. This remains true for all the coefficient spaces used below at the indicated highest weights, monomial by monomial.

Filter the source exactly as in CC Section 2. The zero-marker contribution is supplied in the image of $\partial_Z$ from the intermediate kernel. All subsequent constructions will belong to its kernel. At positive count $j$ we must supply the highest multiplicities of type $\rho'$ in
$$
       \text{low markers of sizes }h,\ldots,H
                     \quad\otimes\quad H^0(A_{a-j}).
$$
The active surplus is $e-ag+R>a$. When $j\ge2$, filter the active coefficients by the highest power of $Z$. Its exponent is zero or one. At one, remove that factor and reserve the resulting upper bound, of type $\tau$ on the same markers and $H^0(A^\circ_{a-1-j})$, for Section 8. At zero use $A^\circ$ in the active factor. When $j=1$ retain the original upper bound without this filtration for now.

For any fixed initial $j,R$ enlarge the marker to allow degrees $0,\ldots,H$. Extend every highest input to a combined invariant $f$ in marker times active algebra with this input as its term of largest total marker degree. Use the active algebra just specified. Indeed solve downwards in marker degree for the active contraction equal to the negative of the marker contraction of the preceding term, with the signs of the tensor product. Closedness follows from anticommutation. At each step the first cochain degree including its marker exceeds the active minimum by more than $a+1$. The full algebra has vanishing by OE Section B, and $A^\circ$ does also at last-letter weight at most one. For the latter use
$$
        0\to A^\circ_k\to A_k\xrightarrow{\partial_Z}\det E\otimes A_{k-1}\to0.
$$
The right-hand term after the shift has positive surplus, so all its kernel labels before transposition have length less than the number of sites and lift by OE. Integration makes the map onto on kernels. This proves the claimed first-cohomology vanishing by exactness, including for zero shifted sites where the right kernel in these degrees is zero. Choose equivariant solutions. Distinct original inputs give independent $f$ by descending initial marker degree. We use their direct sum and do not require a solution to preserve individual active site sizes.

## 2. The primary insertions

Here is a simultaneous construction for all marker degrees, keeping the full marker derivative. On labelled sites $0,1,\ldots,j$ multiply the marker on sites $1,\ldots,j$ on the **left** by
$$
              \prod_{i=1}^q\big(-j e_{i,0}+\sum_{p=1}^j e_{i,p}\big),
                                                                    \tag{2}
$$
in exterior letters, ordered by $i$. Project to sizes at least $s$ and the required site character. This supplies one determinant and is killed by the simultaneous contractions on the factor (2). It therefore intertwines the marker contractions, up to the common parity of this fixed insertion. Throughout use the signs of OE Section C on passage from labelled sites to symbols. More explicitly the conversion from the labelled simultaneous derivative to the symbol derivation at site count $n$ has the common sign $(-1)^{q(n-1)}$. Consequently adding one site and multiplying by a contraction-invariant factor of degree $q$ give cancelling signs. Denote the map by $T_j$. Its symbol parity as a map is even. There is no full symbol from it since a marker of total degree $js-R$ gives maximal site size $q-R<q$. For $j\ge2$ apply $T_j$ on the markers of $f$ and multiply by the active coefficients. This gives an invariant without $Z$.

For $j=1$ use the following two- and three-site maps $Q_{w,d}$ for $w=1,2$. On $w+1$ ordered labelled exterior sites write
$$
       \omega_i=\sum_{t=1}^{w+1}(-1)^{t-1}
             e_{i1}\cdots\widehat e_{it}\cdots e_{i,w+1},
                  \qquad \bar e_i=(w+1)^{-1}\sum_t e_{it}.
$$
On the marker $I$ of size $d<s$ use
$$
                   (-1)^{qwd}
                   \left(\prod_{i\in I}\bar e_i\right)
                              \prod_{i=1}^q\omega_i ,
$$
in increasing letter order. Project to threshold $s$ and take site symbols. Each $\omega_i$ is the volume in the centered site space for that letter. Thus the product supplies $w$ determinants on letters and has the required site character. Simultaneous contractions kill these volumes and act on the barred factors by ordinary exterior contraction. The displayed sign compensates for the derivative sign on passing to symbols. The two-site map is (2) up to an overall nonzero scalar, since modulo the centered difference for each letter one may use the old-site letter or its mean.

We can choose a single overall scalar for $w=2$ so that $\partial_Z Q_{2,d}=Q_{1,d}$ for all $d$. Indeed a repeated letter has its full exterior product on the sites, and every other letter omits one site with alternating sign. Selecting the first site to be full leaves the corresponding two-site expression, up to a sign and nonzero scalar determined by the sizes. All three choices reinforce because $Z$ is even. The scalar is independent of $d$ by commuting contraction with $\partial_Z$, using the nonvanishing of each two-site map in Section 3. Also $\partial_Z Q_{1,d}=0$ because the other site would have size $d<s$. Use the invariant
$$
          \sum_d \left(Q_{1,d}[f_d]-Q_{2,d}[\partial_Z f_d]\right),   \tag{3}
$$
where $d$ is marker degree and brackets multiply the active coefficients on the right. The intertwining identities give invariance since both maps are even as maps from the marker and $\partial_Z$ commutes with the active derivative. This lies in $\ker\partial_Z$ since $\partial_Z^2 f_d=0$. Read it by setting $Z=0$. We call the input from $\partial_Z f_d$ the full-site input, and retain its sign in (3).

## 3. A top coefficient computation

For a site containing $u$ of size $q-r$ use the complement of its other letters in $H_0$, of cardinality $r$. Apart from the common determinant on $H_0$, its symbol is $\bigwedge^r H_0^*$ by exterior duality. We call these $r$ missing letters its marks. Evaluating at an ordered wedge of basis marks reads the exterior coefficient at their complementary set, with the Hodge sign.

Take a marker of $j$ sites, degree $js-R$, and read (2) at a site containing $u$ of size $q-R$ and all other sites of size $s$. Fix an ordered set $W$ of $R$ marks, disjoint from the marker letters. The $W$ letters must occur once each in the remaining small symbols. For the moment require all $j$ symbols to receive marks, and project their $W$ letters to the determinant on $W$. After removing those letters, the resulting space identifies with the marker itself. A symbol receiving $r$ marks retains $d=s-r$ letters. The sign of exchanging the $r$-blocks changes the parity from $q+s$ to $q+d$, exactly as for the marker. Every $r$ from one to $s$ is allowed.

The induced endomorphism on the marker is invertible. To see this fix a labelled distribution of $W$ into the small sites for each vector of mark counts, since the determinant character specifies all other distributions. Keep the old positions labelled with their normalized site projector. If site zero is large, the coefficient is the identity times $(-j)^{q-R}$ up to fixed exterior signs, removable on the test coordinates. Indeed its required volume is the complement of $W$ and the other sites each receive precisely their prescribed marks. The remaining terms interchange site zero with one old position $i$. The coefficient from (2) now has absolute value $j^s$. For a fixed input monomial the only unmarked letters from (2) left for the small sites are the original letters of marker $i$, at most $H$ of them. They can be distributed to the $j$ small sites in at most $j^H$ ways. This determines the resulting small-site degrees and thus the fixed distribution of marks used on each test. All exterior signs have modulus one. In the labelled coefficient $\ell^1$ norm the sum of the other terms is therefore at most $j^{s+H+1}$ times the input norm, before the same overall normalization. Permutations of the old labels reinforce on the old-character subspace, leaving the coset sum over the large position. For $j\ge2$ we have $q-R>s+H+1$ by (1). At $j=1$ the two contributions agree by the site character, or directly by interchanging the two sites of the centered product. Thus the assertion follows.

The same test allows $u$ itself among the original markers so long as $W$ excludes $u$. Then a second occurrence of $u$ is in a small site. The argument just given uses only that the old letters avoid $W$. Multiplication by other small symbols free of marks separates those factors from the symbols with marks. If several $j$ occur, testing the largest $j$ first gives a triangular system, since no smaller count can supply that many marked symbols. These assertions hold on the small-site multiplicity spaces with all degrees $0,\ldots,H$ allowed.

## 4. Filtering by the two marked sites

Grade output monomials by the sum of the two numbers of marks at the sites containing $u$, using smaller sums first. The input terms of Section 2 have an associated integer $B$ given by the following rules.

* If $u$ is in an active site of size $q-r$ and not in the marker, put $B=R+r$, including $r=a$ for an active site of size $s$. In the full-site input of (3) use $r=0$.
* If $u$ is in the marker, put $B=R+a$.

Every output term has grade at least $B$. The difference is the sum of the excesses above $s$ of all the inserted sites not containing $u$. Indeed when $u$ is in the active coefficient, exactly one inserted site contains $u$. When $u$ is in the marker or the full-site input is used, two inserted sites contain it. In the latter case the three-site insertion has $2q+s-R$ letters. These counts give the assertion in each case. In particular equality requires all the other inserted sites to be small, meaning of size $s$.

Use the associated graded of the input space by its least $B$. Fix a leading input whose grade-$B$ output vanishes. First read the profiles with one site containing $u$ small and the other of size $q-R$. They can occur only from the terms with $B=R+a$ in the two cases above. The other active large symbols (sizes greater than $s$) are fixed separately. Read the test of Section 3 by choosing $W$ disjoint from all the small and marker letters of any coefficient to be recovered, which is possible by (1) and the $s+M$ support bound. All the marks in these visible sites are required by the insertion, so only the input projected off $W$ in the small symbols and marker contributes. Invert the test in descending $j$. Thus these inputs vanish. One may keep $u$ in the visible small sites and the marker together, as noted at the end of Section 3.

Next suppose both sites containing $u$ are large, with numbers of marks $R,r>0$. If one of these exceeds $M$, the other alone can be the inserted large site, so exactly the same test, fixing the other large sites, recovers every coefficient. In particular a nonzero leading kernel can involve only $R,r\le M$ and no $u$ in the marker, apart from the full-site term of (3), whose possible two mark counts also sum to at most $M$.

On these remaining leading inputs every active coefficient away from the site containing $u$ is invariant under the contractions in $H_0$, treating the $u$ site and the marker as spectators. Indeed in the combined invariant equation a derivative in $H_0$ on the marker or on that active site increases $B$ by one, and cannot contribute at the least $B$. This includes an active full site prior to removing $Z$ in (3). The other active factors belong to $A(H_0)$.

## 5. Two assignments of the marks

The following account of the only possible overlaps is useful. Temporarily keep the two large $u$ sites ordered, with numbers of marks $R_1,R_2$ summing to $B$, both positive. A relation at the leading grade can arise between a term inserting the first of these sites and a term inserting the second. When $R_1=R_2$ the relation is read after the graded symmetry projection. We use both orders, putting one half of an ordered term in each designation in the equal case. Equivalently in that case a kernel term in the ordered space is anti-invariant under graded interchange.

Fix all the other large sites as spectator monomials. Write $X_n$ for the space of products of $n$ small symbols over $H_0$. After removing the two determinant twists on the ordered sites, the target factors of interest form
$$
       \bigwedge^{R_1}H_0^*\otimes
       \bigwedge^{R_2}H_0^*\otimes X_n.                                \tag{4}
$$
Every coefficient with a nonzero contribution inserting the first site must have all its first set of marks in the small symbols. Here and below this refers to basis indices with multiplicity, since the corresponding determinant supplied by (2) cannot contribute to the high complementary volume at those indices. The analogous property holds for inserting the second site. This argument does not require that the marks be absent from the input. We now describe the intersection of the two images.

For disjoint formal sets $W_1,W_2$ of the given sizes and a residual alphabet $U$ disjoint from them, the visible small-symbol space with exactly one occurrence of each mark, alternating in each set, has an explicit description. Group the small symbols by pairs of mark counts $(r_{1i},r_{2i})$, with
$$
        r_{1i}+r_{2i}\le s,\qquad
        \sum_i r_{\alpha i}=R_\alpha .
$$
Delete the marks, leaving a marker slot of size $d_i=s-r_{1i}-r_{2i}$ at each marked symbol. The unmarked symbols remain size $s$. Within each equal pair take the symbol parity $q+d_i$ on the marker slots. Fixing one distribution of the labelled marks recovers its coefficient, and permutation of each whole set of marks determines all other distributions with sign. With the mark letters ordered first by set and then by slot, exchanging the two mark sets contributes $(-1)^{R_1R_2}$. The two large symbols have parities $R_1,R_2$ themselves, so their exchange cancels this sign. Thus the combined interchange acts as the ordinary exchange of the two counts in every pair, retaining the usual symbol signs for any subsequent reordering of slots.

Write $\Xi$ for the natural map from this direct sum of marker and unmarked factors, now evaluated in all of $H_0$, into (4). It inserts the two sets of marks by exterior comultiplication of the two exterior inputs followed by wedge product in each indicated small site and multiplication of all the small symbols. We are identifying the two dual factors of (4) with the inputs of such a map. Normalize using the fixed distributions just described. The map is equivariant. On evaluating it at disjoint basis marks with the other letters absent from these marks, this recovers exactly the coefficient description above.

### 5.1. Why the formal description suffices in finite dimension

We give the details to exclude relations from finite-dimensional exterior powers. For any of the spaces of coefficients after the spectators are fixed, take the equivariant image or intersection in question and decompose it using $GL(H_0)$. It suffices to consider constituents containing a weight whose first $s$ coordinates sum to at least $ns-M$. Indeed the small sites and the two high sites together omit at most $M$ letters of $C$ on the original monomials. Subtracting the two determinant factors removes exactly $2s$ occurrences. For an irreducible rational label $\beta$ write $\eta$ for its positive part and let $\nu$ be the absolute size of its negative part. Its signed size is $ns-B$, so weight dominance gives
$$
             \ell(\eta)\le s+M-B+\nu.
$$
Here $M-B+\nu\ge0$ since the sum of the positive parts is at least $ns-M$. The estimates also hold with $M$ increased by one when considering a derivative.

No constituent with negative part occurs in the intersection. Otherwise take a highest vector and a negative coordinate $p$. Every nonzero coefficient must have $p$ in both sets of marks and once among the small-site letters. Indeed each set of marks is required in the small letters separately. Choose a nonzero coefficient at a specified pair of mark sets. Every negative coordinate therefore has value $-1$ and belongs to both sets. The two sets have union of size at most $B-\nu$. Together with the positive coordinates they use at most $s+M$ indices. Thus (1) gives an intermediate zero coordinate $i<p$ outside both sets, so that the small coefficient uses no $i$. Raising $p$ to $i$ on those small letters gives a nonzero result because the reverse operation recovers the original since there is just one $p$ and no $i$. No other term acting on a dual position can cancel it, since the resulting pair would require an initial mark set missing $p$. This contradicts highestness.

For the common image after the determinant twists, all relevant labels $\beta$ are therefore polynomial. Take a highest vector there and put $U$ equal to the first $\ell(\beta)$ coordinate space. By $\ell(\beta)+B\le s+M$ there is room for disjoint sets of the required sizes outside $U$. Such a vector in (4) is determined by its evaluation on any fixed such sets. Indeed it is fixed by the general linear group on the remaining coordinates and by the upper shears adding $U$ to those coordinates. Their orbit on the chosen marked vectors contains every tuple with independent projections modulo $U$, a dense open set. At that evaluation, the weight forces exactly those marks and only $U$ letters otherwise. The highest vector therefore comes from $\Xi$. We read the marker coefficient with its highest conditions on $U$, then apply the same natural map over $H_0$. Both highest vectors agree on the disjoint evaluation, so agree everywhere. The same reasoning, or evaluating the highest inputs on those disjoint sets, proves injectivity of $\Xi$ on the needed constituents.

The individual map inserting one site, prior to taking the intersection, is injective on the relevant coefficients by Section 3, treating the other large symbol as a spectator. Conversely the visible coefficients from $\Xi$ are in its image, by applying the invertible triangular test on the first set, with the other marks counted among the remaining letters. To justify this last assertion equivariantly, the triangular inverse is a map on polynomial multiplicities in the remaining letters. It extends by naturality to the full space, using exterior multiplication for any other marks. Equality can also be checked on disjoint evaluations of highest vectors, since the constructed maps are equivariant and all relevant highest vectors are polynomial after removing both determinant factors.

### 5.2. Unmarked derivatives and the resulting upper bound

Reassemble the spectator monomials after applying the inverse of $\Xi$ to the common images. This is an equivariant operation at each profile and on the indicated constituents. Each recovered marker coefficient has the active unmarked joint-kernel condition. Indeed the unmarked contractions kill the marked small factors and act only on the unmarked algebra, and $\Xi$ remains injective on the resulting weight spaces with omission bound increased by at most one. The same applies to the original primary insertions on the leading profiles, since their marked sites are small and the rest are the active coefficients of Section 4. The full-site term in (3) has the same property.

Before removing the two determinants the $H_0$ highest type is the restriction of $\rho'+\delta$ to its first $q-1$ coordinates, so afterwards it is $\tau$ without its terminal zero. The resulting highest inputs can equally be taken in $E$ with no $u$. They have $a-1$ sites, counting the new marker slots in place of the marked small sites. Their marker deficit is $B$, so necessarily $B\le M$ whenever such an input is nonzero.

For each pair $R_1,R_2>0$ the common coefficient of a leading kernel gives a marker of the just described kind, with $J$ marked slots and $a-1-J$ unmarked active sites. For unequal counts use both orders with opposite signs, giving one copy of the anti-invariant part for color exchange. For equal counts the same anti-invariance was forced in the ordered space. The full-site term of (3) contributes only to $J=1$. The upper bounds reserved for a full active site at $j\ge2$ in Section 1 are included exactly by also allowing one color count zero and taking the anti-invariant part.

Consequently for $J\ge2$ the upper bounds for all these losses belong to the spaces
$$
    \left(\text{two colored marker assignments of deficit }B
                   \text{ on }J\text{ slots}\right)^-
                    \otimes H^0(A_{a-1-J,s}),                         \tag{5}
$$
taking highest weight $\tau$. The assignments allow all $r_{1i}+r_{2i}$ from one through $s$ and have the parity conventions of Section 5. The superscript denotes anti-invariance for simultaneous color swap. Any relation whose leading contributions to these spaces vanish can therefore only involve the single marked slot, which we treat separately.

## 6. The single marked slot

Here we resolve the possible leading relations with all the marks on one small site. The full-site contribution of (3) with both mark counts positive is itself of this form. To use Section 5 in its presence one first divides it equally between the two designations. It has a preimage under each by the two-site expansion below, so this does not change the assertion about the $J\ge2$ upper bounds.

At fixed $B$ the one-slot marker has size $d=s-B\ge0$ and the unmarked factors have $a-2$ sites. The one-slot preimages for an active large site missing $r$ letters are obtained by feeding a marker of size $d+r$ to the two-site map and putting the $r$ marks from that active site in this marker. No $j>1$ term is needed or possible by triangularity in Section 3. The full-site term is the three-site map on the size-$d$ marker. All the unmarked coefficients have type $\tau$ together with the stripped marker.

Here is the normalization of these expansions. On three labelled sites, each letter in the marker occurs at all three sites and every remaining letter is omitted at one of the sites, with the exterior sign. This follows from the product of centered exterior volumes in Section 2. Fix the first large labelled site and the set $W$ of its omitted letters. The other two labelled sites then carry the two-site centered product with the marker enlarged by $W$. Indeed each letter of $W$ occurs in both other sites and all other unmarked letters have the ordinary centered difference there. Exterior regrouping contributes precisely the Hodge sign at the fixed site and the wedge sign on adjoining $W$ to the marker, times one scalar for its size. Equivalently this is grouping the factors by their first-site degree before permuting any of the other letters. The scalar is nonzero and independent of all further degree choices on the other two sites. This calculation may be made before threshold projection. Projecting to both other sites of size at least $s$ preserves the equality. In the product of symbols the ordering of the two large slots is handled by the graded exchange, as in Section 5. Thus the same coefficients work whether the third site has size $s$ or size $s+1$.

With the size-dependent constants absorbed in the input coefficients, write $A_r$ for the single-slot coefficient with active large site omitting $r$ letters, $1\le r\le B-1$, and $F$ for the full-site input. All are tensors on the stripped marker and the unmarked factors. If a particular input is absent take it to be zero. At pair sizes of marks $(r,B-r)$ the leading equations are
$$
                          A_r+A_{B-r}+F=0,\qquad 1\le r<B.           \tag{6}
$$
The coefficients are normalized using the three-site product with those very assignments, so the common exterior sign has been removed. When the two counts coincide one can equivalently sum the two orders before dividing by the nonzero common normalization. Disjoint nonempty sets of marks give distinct actual large symbols.

Next use grade $B+1$ and require all the marks on a single site of size $s+1$. At this grade contributions from any primary inputs of initial grade $B+1$ cannot have this incidence because they put the marks of at least one designated large site entirely on small symbols. For the full-site term of such an input both sets would be on the small symbol. The leading inputs from (6) give
$$
                  A_r+A_{B+1-r}+F=0,\qquad 1\le r\le B,\qquad A_B=0.
                                                                    \tag{7}
$$
For clarity, these are necessary equations if the indicated output tests vanish. They still apply when $B=1$, in which case (6) is empty. To read (7) choose any nonzero coefficient on the putative tensor on the left and choose $B+1$ fresh marks avoiding its marker and its small sites and with no two in any one of its unmarked sites of size $s+1$. The elementary choice in Section 7 permits this. The resulting marked site is unique, and all its designated letters must be supplied by the two omitted sets. In (6) the same reading is simpler since all small symbols were visible together. In both tests the other unmarked symbols are fixed, so these equations hold on the coefficients themselves, with no quotient by products.

Subtract (6) from (7) on adjacent indices. It follows that $A_1=\cdots=A_B=0$ and then $F=0$. Thus keeping the single-slot part of a leading kernel costs just one further grade and no rank loss.

## 7. A choice of fresh letters

All raised-site tests use a positive integer $v\le V=\lceil3s/2\rceil+4$. We will be reading a marker of total deficit $B$ and active sites, together of type $\tau$. We need $B+v$ fresh letters absent from the original marker and all active small symbols, such that every active symbol of size $s+t$ contains at most $t$ fresh letters.

Choose them outside $C$. For a marker slot of size $s-r$ omitting $d$ letters of $C$, forbid the $d-r$ letters it has outside $C$. For an active slot of size $s+t$ omitting $d$ letters of $C$, forbid any $d$ of its $t+d$ outside letters. This forbids at most $M-B$ letters in total, by Section 1. Hence at least $a-1-M+B\ge B+v$ eligible letters remain in $H_0$. Choose the fresh letters among these. Each existing active slot has the required bound. In particular at $v=1$ a size-$(s+1)$ symbol contains at most one fresh letter.

## 8. The extra two-site insertions

It remains to supply (5). We will use two additional large sites on each such marker, with all remaining inserted sites of size at least $s$. The degree of a marker is $Js-B$. The new insertion has ordinary highest type $(q,q,\gamma)$ for each ordinary copy of type $\gamma$ in the marker. Its maximum possible sum of the two largest site sizes is $2q-B$. We will use a positive shift $v\le V$ and impose after threshold projection the following extra conditions.

1. No site has size $q$, and no two sites have total size greater than $2q-B-v$.
2. At this maximum sum read two large sites of sizes $q-B_1,q-B_2$ with $B_1+B_2=B+v$, and among the remaining sites one of size $s+v$ and the others of size $s$. Read the marked slots by omitting disjoint sets of sizes $B_1,B_2$ at the two large sites, then prescribing how those omitted letters are divided among the other sites. Require both large sites to contain $u$. Remove the marks in the prescribed slots, alternating within each mark set. Use only the particular tests specified below.

The first condition is imposed on the insertion prior to coupling any derivatives. In the second condition both $B_1,B_2>0$. Use the allowed ordinary insertions for which the centered label has first two parts $q,q$, exactly as in CC but retaining two rows. Their derivatives retain both parts, so after transposition they all have a common twist $(\det E)^2$. Thus the construction of CC Section 5 on the full module of successive derivatives works without change. The unmarked active surplus at the beginning is
$$
              e-(g+1)a+B>0 ,
$$
and increases in each step. These solutions use no $u$ since their total type before inserting the two determinants is $\tau$. A derivative can only reduce site sizes. Every output therefore belongs to $\ker\partial_Z$, and every grade is at least $B+v$. At grade $B+v$, if the derivative order is $b'$, the unmarked inserted sites have excess $v-b'$ over their minimum total size. In particular only the original insertion can contribute the indicated $s+v$ site.

We next specify the top tests and prove their availability. We use all marker types and all copies at once on each fixed $B,J$ and shift, as in the multiplicity-space test of CC Section 3.

### 8.1. At least five marker slots

For $J\ge5$ take $v=2$. To an ordered assignment $(r_{1i},r_{2i})$ of (5), and a distinguished position $p$, attach the assignment increasing each count at $p$ by one, leaving the other counts unchanged. The raised site there has size $s+2$. Prescribe the output coefficient in this assignment to be the input coefficient times $r_{1p}-r_{2p}$. Interchanging colors preserves this prescription because the original assignment tensor is anti-invariant. This is a map on the marker spaces, using exactly the normalizations of Section 5. It is injective since an assignment with both counts equal at every position gives no anti-invariant part, while every other assignment is recovered from some position with nonzero multiplier. Symmetry among equal slots is respected by taking every position and the corresponding normalized projections.

### 8.2. Three or four slots

Orient the original colors with totals $R_1\ge R_2$ and set
$$
      c=\begin{cases}
         \lceil B/2\rceil+2 & (J=3),\\
         \lceil B/4\rceil+2 & (J=4).
       \end{cases}
$$
Designate a position $p$ with maximal second count. Thus $r_{2p}\ge m=\lceil R_2/J\rceil$. Increase its second count by $c$ and its first count by $b_0$, where
$$
            b_0=\begin{cases}
            1 & R_2+c>R_1+1,\\
            2 & R_2+c\le R_1+1 .
            \end{cases}
$$
The shift is $v=c+b_0$. The totals are distinct. Inside a fixed $B,J$ the shift tells us which total is larger, and the two new totals then recover $R_1,R_2$. The raised position is recognizable by its size, so the two increments can be removed. If the original totals agree, use the original anti-invariant subspace inside the ordered coefficient space. For a tie among maximal positions use the equivariant sum over those choices. On labelled slots each projected coefficient with its distinguished slot reconstructs the old one by removing the increments and reprojecting to the original slot symmetries. Thus this prescription is injective.

### 8.3. Two slots

Fix the two old degrees $d_1,d_2$, in decreasing order, and use the ordered slots. Put $r_i=s-d_i$. The number of two-color assignments before taking the anti-invariant part is $(r_1+1)(r_2+1)$. Color interchange permutes the ordered assignments, and a fixed assignment has trivial action on the remaining letter factors. Hence after taking anti-invariants there are at most $\lfloor (r_1+1)(r_2+1)/2\rfloor$ ordered copies. Slot symmetrization can only decrease this number. Each ordered tensor $\bigwedge^{d_1} E\otimes\bigwedge^{d_2}E$ is multiplicity-free by Pieri. Work separately on each ordinary marker type $\gamma$.

We may use different color assignments in testing and in indexing the input copies. Indeed after ordering the two slots we are mapping the multiplicity space of $\gamma$ into a sum of tests on the very same exterior powers of sizes $d_1,d_2$. Prescribing the image in one such ordered test identifies an ordinary Pieri line, with the normalizations of Section 5. No particular split of the $r_i$ into two colors has to be preserved.

Raise the first position, with $2\le v\le s+4$ of a given parity as specified in Section 9. For each shift use any positive integers $B_1>B_2$ summing to $B+v$. The $r_1+v$ marks at the raised position and $r_2$ marks at the other position may always be colored to realize these totals with both colors present on the raised site. First place one of each there, then distribute the remaining colors to fill the two sizes. Use a single such assignment for each chosen ordered test.

There are at least $(s+2)/2$ shifts of either parity. Each gives $\lfloor(B+v-1)/2\rfloor\ge B/2$ choices and the second shift of that parity gives at least $B/2+1$. Thus we have at least
$$
        (s+2)B/4+1 \ \ge\ (r_1+1)(r_2+1)/2
$$
choices, using $sB\ge 2r_1r_2$. Assign distinct pairs $(v,B_1)$ to the required copies for fixed $d_1,d_2,\gamma$. Each test is read also after interchanging the two new sites.

## 9. Availability of the prescribed two-site tests

It suffices to consider marker labels $\gamma$ with $\gamma_1\le s+M-B$. Indeed a nonzero coefficient of a marker in (5) has at most $M-B$ letters outside $C$ because it has size $Js-B$ and omits at most $M$ of the $Js$ possible occurrences from $C$. By weight dominance any constituent contributing to that coefficient satisfies the asserted bound. The rank assumption therefore gives $\gamma_1<q-B-v$.

As in TS Section 3 use new positions $0,*$, first two rows $X_i=(x_i,z_i)^t$, bracket $[ik]=\det(X_i,X_k)$ and lower column $Y_i$, and put
$$
        \widehat Y_i=Y_i-
                    \frac{[i*]}{[0*]}Y_0-\frac{[0i]}{[0*]}Y_* .
$$
Write $D=B+v$. The ordinary adjoint of a specified marked test before averaging the sites is, up to nonzero constants,
$$
         [0*]^{q-D}\prod_i[i*]^{\alpha_i}[0i]^{\beta_i}\,
                              f(\widehat Y_1,\ldots,\widehat Y_J),    \tag{8}
$$
where $\alpha_i,\beta_i$ are the new mark counts and $f$ is the ordinary highest vector representing the corresponding marker coefficient. The old degrees of $f$ are $d_i=s+v\,1_{i=p}-\alpha_i-\beta_i$.

Here are details of this adjoint. Use the ordered letter positions before transposition. The $q-D$ unmarked letters at both new sites select the rectangular twist with two equal rows of that width. Together with the marker they select ordinary type $(q-D,q-D,\gamma)$. The highest inclusion into the two new symmetric factors and the marker is given by $[0*]^{q-D} f(\widehat Y)$. On the slice of zero lower rows of the two new sites this follows by their respective degrees and the determinant character, and the two highest-row shears give the displayed extension. Every marked letter in the first set occurs in the second large slot and its assigned old site, and every marked letter in the second set occurs in the first large slot and its assigned old site. On either set of $b'$ marks the selected type transposes to $(b',b')$. The large slot contains $b'$ of these letters and the several other positions carry their specified parts of the other $b'$. This is the unique inclusion giving the product of the corresponding brackets. For example the complementary slot degrees prescribe the unique row of degree $b'$ on those slots, paired to the other degree-$b'$ row by the determinant. Merging the alphabets selects the highest-weight sum, which multiplies these three polynomials. Equivalently polarize and group the two occurrences of each mark into its two-slot determinant. As in CC Section 3, exterior multiplication within each site transposes to symmetric multiplication with nonzero factorial constants. The signs from rearranging the marks are those of Section 5. In particular the old-site symmetry is the required one. Under exchanging $0,*$ the sign from brackets is $(-1)^q$, cancelling the site character. We may include both orders by summing the two expressions with $\alpha,\beta$ exchanged.

### 9.1. Separating large positions and upper caps

Test a relation among (8) after projection to the allowed centered labels, modulo the adjoints of all the forbidden profiles in Section 8. These latter adjoints are supported on those profiles before imposing the centered labels. The relation before that centered-label projection vanishes on the locus
$$
                           \sum_i X_i=0
$$
with the two new sites included. Indeed in an omitted summand the first two parts of the centered label sum to less than $2q$ by Pieri. Its first two centered rows therefore cannot supply all $2q$ letters of those rows. At least one first- or second-row mean is required. The lower rows need not be centered.

Normalize $X_0=(1,0)^t$, $X_*=(0,1)^t$, put $Y_0=Y_*=0$, and keep the old $Y_i$ independent. Read a fixed old lower multidegree $(d_i)$ in the relation. Each $d_i\le s$, and $\sum_i d_i=Js-B$. The old first and second row sums are both $-1$. Use the symmetric graph Laplacian $L$ of the path on the $J$ old positions. Its kernel consists of constants, it is positive definite on their orthogonal complement, and each row and column has at most three nonzero entries. Apply a constant-coefficient mixed differential operator of total order $D$ obtained from a polynomial in $L\partial_x,L\partial_z$ whose monomials have positive degree in each row and degree at most $s+v$ at each position. These directions preserve both row sums. Each summand after expansion differentiates at any one position at most $m_0=\min(D,3(s+v))$ times. Evaluate at $x=z=t$ with $\sum_i t_i=-1$.

A forbidden full site at $0$ or $*$ contributes zero, since all $q$ initial minors of each spanning highest product use that site. Its column specializes to a coordinate vector, leaving only one of the two old rows. A forbidden pair at $0,*$ with total degree greater than $2q-D$ also contributes zero since the remaining total degree in old $x,z$ variables is less than $D$. The desired terms with the two new sites at $0,*$ give a constant in $t$, the corresponding derivative of
$$
                         \sum x^\alpha z^\beta f(Y).                \tag{9}
$$
All other terms have an old site $i$ of degree at least $q-D$. After the fixed lower degree and the $D$ derivatives they are divisible by $t_i^{q-D-d_i-m_0}$. They have total degree in $t$ at most $q$. To see the latter, expand in products of $q$ initial minors of height at least two, taking their site degrees. In any contributing term each undifferentiated minor involving both old rows would vanish if it left two factors of $t$ since the two rows agree on the old positions. A differentiated minor leaves at most one such factor. Thus each minor supplies at most one.

A nonzero constant cannot be a sum of these latter polynomials on the indicated hyperplane. Otherwise homogenize to degree $q$ by the sum of the $t_i$ to find
$$
                    (\textstyle\sum t_i)^q\in (t_i^{q-D-d_i-m_0}:1\le i\le J).
$$
In fact
$$
        \sum_{i=1}^J(q-D-d_i-m_0-1)=J(a-D-m_0-1)+B\ge q.
$$
For $J\ge5$ it suffices that
$$
         (J-1)(a-B)\ge J(3s+9)+s
$$
since $v=2$ and $m_0\le 3(s+2)$. This follows from $a-B\ge a-M\ge4s+12$. For $J=2,3,4$ use $m_0\le D$, so it suffices that
$$
                    (J-1)a\ge 2JD+J+s-B .
$$
At $J=2$ the right side is at most $11s+18$ by $B\le2s$ and $v\le s+4$. At $J=3$ it is at most $25s+30$ by $D\le3B/2+9/2$. At $J=4$ it is at most $37s+36$ by $B\le4s$ and $v\le s+4$. All three inequalities follow from $2a\ge25s+30$ and $s\ge2$. All the exponents $q-D-d_i-m_0$ are positive, as is also immediate from these bounds on $D,m_0$ and $d_i\le s$. A monomial of degree $q$ with every exponent below the truncation exists and has nonzero coefficient. This contradiction forces every mixed differential just described to give zero on (9).

For each fixed value of $Y$, write $P(x,z)$ for (9). The individual degrees in (9) are at most $s+v$ and both row degrees are positive. Thus we may apply $\overline P(L\partial_x,L\partial_z)$, conjugating coefficients only. Its value on $P$ is the factorial pairing with the action of $L$ on both sets of variables. Diagonalizing $L$ by a real orthogonal basis exhibits this as a sum of nonnegative squared norms. The zero eigenspaces are precisely the monomials containing a constant-direction coordinate in either row. Hence $P$ vanishes on the two linear hyperplanes $\sum x_i=\sum z_i=0$ as required.

### 9.2. Independence on the two hyperplanes

For $J\ge5$, group the polynomial (9) by the raised position $p$ into summands $P_p$. In the two row variables at each slot these have degrees $r_i+2\,1_{i=p}$, with $r_i=s-d_i$. For a generic tuple $X_i\in\mathbb C^2$ take scalars $c_i$ with $\sum_i c_i X_i=0$ and all $c_i\ne0$. Rescaling the columns gives
$$
                                  \sum_p c_p^2 P_p(X,Y)=0.
$$
The squares of the $J$ coordinate functions on the dependence space are independent generically. For example in $J-2\ge3$ independent variables take their coordinate functions, followed by the sum of the first two and the sum of the last two. Their squares are independent by the mixed terms. These lists are the coordinate restrictions to a codimension-two subspace, and independence is open. Thus all $P_p$ vanish identically. Distinct ordered mark counts give distinct monomials in the two rows. Old symmetries and the interchange of the two large sites are precisely the identifications already made in Section 8.

For $J=3,4$ separate the ordered totals by bidegree as in Section 8.2. The shift $v$ determines the orientation, so we use $z$ for the color increased by $c$. The original $R_2$ and $m$ are common to this bidegree. Write $n=c+m$. Each $P_p$ is divisible by $z_p^n$ and after removing that power has $z$ degree $R_2-m$. Eliminate $z_p$ by the second-row sum. Modulo the powers $z_i^n$ for the $J-1$ other indices, all other summands vanish. Multiplication by $(\sum_{i\ne p} z_i)^n$ on the remaining degree is injective since
$$
                  2(R_2-m)+n\le(J-1)(n-1).
$$
Indeed this is $(J-2)c+Jm\ge2R_2+J-1$, which follows from $Jm\ge R_2$, $2R_2\le B$ and the two choices of $c$. This is the elementary tensor-product $\mathfrak{sl}_2$ test for truncated powers. On $\mathbb C[t]/(t^n)$ take raising by $t$, lowering $t^i$ to $i(n-i)t^{i-1}$, weight $2i-n+1$, and use injectivity of raising to power $w$ at weights at most $-w$. No individual exponent of the remaining polynomial reaches the truncation since $R_2-m<n$. Hence each $P_p$ vanishes on the two hyperplanes separately. For fixed $p$ it is multihomogeneous in each old column $X_i$, so rescaling by any generic dependence as just above now proves its unrestricted vanishing, since $J\ge3$.

For $J=2$ put $(x_2,z_2)=-(x_1,z_1)$. The resulting test monomials have distinct bidegrees by the choices of Section 8.3. Interchanging the old positions gives different lower multidegrees when $d_1\ne d_2$. When $d_1=d_2$, the interchange acts on the ordinary Pieri copy by a fixed sign $\sigma_\gamma$ since it has multiplicity one. The two contributions reinforce exactly if $(-1)^{q+v}\sigma_\gamma=1$, as the total increase of the two row degrees at one slot is $v$. Choose the indicated parity of $v$.

This proves independence of the specified adjoints modulo forbidden profiles. By finite-dimensional duality one may satisfy the upper caps and simultaneously prescribe all these selected coefficients, including zero on other selected positions and copies. The choices are equivariant on the letter modules. Coupling their derivatives gives the invariant outputs of Section 8.

## 10. Recovering the raised coefficients

We spell out why multiplying by active sites does not lose the rank of the tests. In a fixed output grade $B+v$ take the largest shift $v$ present among the leading two-site families, then the largest $J$ at that shift. The other possible terms under consideration are leading primary terms and the next grade of surviving one-slot relations. These have unmarked inserted excess at most zero and one respectively.

Consider one of the nonzero prescribed marker coefficients, with active factors. In a chosen monomial of it let the raised position have original degree $s-r$, where $r\ge1$. Choose the $v+r$ fresh marks of Section 7 for the raised slot, divided between its two colors as prescribed. Choose all other marks as in that section, and use the two complementary high volumes at the sites containing $u$. Read this component with the designated marks in the raised slot and the other marks in the specified $J-1$ small sites. Keep all other unmarked sites fixed. All the marks form disjoint sets, and each high site contains the entire opposite set, so one copy of every mark is required outside the two high sites by the two determinant factors.

In a two-site term every one of the $v+r$ fresh marks must occur in the unmarked part of the insertion itself. A primary term with both $u$ letters from an insertion containing a marker $u$ has grade at least $a+1$ and hence cannot occur, since $B+v\le M+V<a$. The top profile in any other primary term with two large $u$ sites differs in that only one set of marks necessarily comes from its determinant. At the leading grade of such a term that entire set must occur in small sites, impossible because the raised slot has positive counts in both colors and its fresh marks occur in no small site. For a surviving one-slot relation in the next grade, the two sets are supplied by the combined three-site expression of Section 6, and the same assertion about all the fresh marks holds.

In a two-site insertion with unmarked excess at most $v$, if the designated raised slot is not inserted, there are at most $v$ remaining nonsmall unmarked inserted slots. Each such slot of size $s+t$ contains at most $t$ of these fresh marks, by the choice in the monomial being read. All the smaller inserted slots contain none, and the sum of the $t$'s is at most $v$. This cannot account for $v+r$ marks. Thus the designated slot is inserted. It uses the entire excess $v$, so the shift is exactly $v$, the derivative order is zero and all other inserted unmarked symbols have size $s$. In particular the next grade of a one-slot relation has also been excluded.

In the raised slot and all the small slots together the total desired mark count equals the entire two-set requirement. Consequently the input marker and the active small symbols have no mark in them under this test. Every marked small symbol must be inserted. This requires at least $J$ slots including the raised one, so equality holds by maximality of $J$. All unmarked spectators of size greater than $s$ are now fixed. The small unmarked active symbols separate from the marked ones by freeness. This gives precisely the tested map of Section 8 on the marker with the identity on the active factors. In particular the chosen nonzero coefficient cannot vanish. This argument applies to each prescribed coefficient and each contributing monomial, choosing the fresh marks afresh when necessary.

## 11. Counting independent outputs

For precision we describe the elementary filtered linear algebra used here. In the primary input space of Sections 1–2 take the associated graded in $B$. At each value choose a complement to the kernel of its leading map. In that kernel use the projection onto the marker spaces with $J\ge2$ from Section 5. Retain its kernel, consisting of the one-slot relations of Section 6. Discard a complement to that last kernel. The discarded dimension is bounded by the positive-color portion of (5). Lift bases of all retained spaces arbitrarily to the original primary inputs.

A retained leading complement gives an output first seen at grade $B$, and a retained one-slot relation first at grade $B+1$ by (6)–(7). The two-site outputs of Sections 8–10 account for all of (5), including its zero-color portion reserved in Section 1. They are first seen at $B+v$. In a relation among these vectors take the smallest stated output grade. Read the two-site terms in decreasing $v$ and then decreasing $J$ by Section 10. Once they are removed, (7) removes the one-slot relations, and then the leading complement is independent by definition. This proves joint independence. Every such output belongs to the kernel of $\partial_Z$, whereas the zero-marker input was supplied in its image. Rank–nullity and integration to the final target now give the comparison in (1).

For the last assertion use [the fixed-rank polynomial](../fixed-rank-polynomials/Proof.md#the-result) for $r=2$. If $e<(g+1)a$, the total shortfall from $a+1$ in rows $2,\ldots,a$ is $e+H+S-a(g-1)<2a+H+S$. Removing the single zero row and the other $T-3$ short rows leaves
$$
           2(a+1-\lambda_{a-2}) < a+2+H+S-T .
$$
Hence $\lambda_{a-2}>(a+T-H-S)/2>a/2$. Thus $a\ge 2P_2(g)$ suffices by the earlier result. $\square$

## 12. Finite checks

[The sign checks](signs.py) compare the two- and three-site expansions on 4,360 assignments at 109 profiles. They also verify full rank of the one-slot equations modulo 1009 through $B=160$ and the coordinate-square argument for $5\le J\le69$. See [the counts](signs.txt).

[The two-site adjoint check](adjoint.py) compares the ordinary factorial pairing in (8) with the direct transpose in exterior letters for initial-minor products at ranks $q=3,4,5$. The [output](adjoint.txt) records 101 comparisons, including 83 nonzero pairings with a product different from the displayed adjoint itself.

[The numerical checks](bounds.py) test the width estimates, fresh-letter counts, two-slot assignments, orientations and truncation inequalities. [Direct restriction](restriction.py) eliminates the two row sums in Section 9.2 at $J=3,4$ and tests linear independence of the resulting monomials over a prime field, including tied maximal positions. The outputs are [here](bounds.txt) and [here](restriction.txt). These computations check parts of the proof in finite ranges.
