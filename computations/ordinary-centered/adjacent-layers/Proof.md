# The ordinary comparison at odd adjacent powers with missing rows

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## 1. The comparison

Suppose $a$ is odd and $\lambda\vdash a(a+1)$ has length $a-m\ge2$, where $m\ge1$. Pad with zeros to $a$ parts. Put
$$
 q=\lambda_2=a+s,\quad H=s-1\ge1,\quad B=H+\sum_{i=2}^a(\lambda_i-a-1)_+,
 \quad e=\lambda_1-q,\quad W=m+1,\quad U=m+2 .
$$
Thus $B\ge2H$ and $e+B=\sum_{i=2}^a(a+1-\lambda_i)_+\ge m(a+1)$.

**Theorem (proposed).** If
$$
               q\ge 51220B+(140s+51520)(m+2),                      \tag{1}
$$
then
$$
                   [s_\lambda]h_a[h_{a+1}]
                      \le [s_\lambda]h_{a+1}[h_a].
$$

Together with [Lifting and two extra sites](../length-lifting/Proof.md) (LL) this gives the ordinary comparison at **every** positive gap, for either parity of $a$, under (1) with the same row parameters. In applying it to a partition of $ab$, use the adjacent theorem only at $b=a+1$. There is no first-row condition. The unrestricted ordinary Foulkes conjecture remains open here.

The problem at odd $a$ is that the symbol on the first $H$ letters commutes and can occur arbitrarily often. We separate the two sides by the number of sites larger than $s$. Within each such part of the target we can make several different insertions. Near one endpoint all new factors have the two smallest admissible degrees. The intermediate counts require a single added site shared between two groups of markers. A pair of coefficient readings cancels the dependence on a distinguished direction, leaving polynomial interpolation in the missing degrees of those markers.

We use [One excess box](../one-over/Proof.md) (OE), [Direct blocks](../ordered-blocks/Direct-blocks.md) (DB), and the [lifting appendix to LL](../length-lifting/Lifting.md). Define
$$
 \begin{gathered}
      n=4(B+U),\qquad D=10n,\qquad K=4D,\qquad J=32D,\\
      R_0=2(s+1),\qquad K_0=5U,\qquad
      D_b=4J+6UR_0+2B+6U,\qquad D^*=D_b+UR_0+12U .
 \end{gathered}
$$
Thus (1) is $q\ge10D^*$. In particular $a>39J$, $J>B+2K$, $e>a-B$ and $e>2J+B+2$.

Use the complemented odd alphabet $E=A\oplus V\oplus\mathbb C u$ of dimensions $H,a,1$. Write $\rho=(q-\lambda_a,\ldots,q-\lambda_2)$, $\delta=(1^q)$. A site symbol $u_I$ has parity $q+|I|$. The source uses $a$ sites, threshold $H$, weight $\rho'$ of degree $aH+e$, and the target uses $a+1$ sites, threshold $s$, weight $\rho'+\delta$ of degree $(a+1)s+e$. The last coordinate of $\rho'$ is $m$. The omissions of $A$ on these source sites total exactly $B$. We always count at the highest type. The terms are joint invariants for the tensor sum of odd contractions, with results below threshold discarded. These facts are OE, Sections A–C.

## 2. Two filtrations

Enlarge the source to threshold zero. It maps onto the actual source by OE, Section B, since $\ell(\rho)\le a-2$ and $aH+e\ge aH$. To bound the actual source retain the quotient by the kernel of this projection.

Call a site of size greater than $s$ large, one of size $s$ small and one of size less than $s$ a marker. Filter source and target by **greatest number of large sites**. Its associated differential has threshold $s+1$ on the large sites. On the other positions it uses full contractions down to zero in the enlarged source, and zero on the small positions of the target. Indeed only the step from $s+1$ to $s$ changes that number and it decreases it.

On the source write $w$ for the number of large sites and $L=a-w$. The resulting leading tensor is jointly invariant with $L$ positions of sizes at most $s$, here called low positions. Its degree gives
$$
              aH+e\ge aH+2w-B,\qquad w\le(e+B)/2,                   \tag{2}
$$
by counting letters from $A$ and at least two outside $A$ per large site. At fixed $w$ also filter by the least number $j$ of markers among these $L$ positions. At this leading $j$ the $j$ markers have full contractions down to zero and the $L-j$ small sites are inert, because making a marker from a small site would increase $j$. Write $k=a-j$.

### 2.1. Lifting on the target

At a fixed number $N$ of large sites an invariant for the associated differential on the target lifts to an actual invariant with the same leading tensor whenever $e>N$. Indeed solve the successive equations at $N'<N$, with small positions inert. On the $N'$ large sites the degree including one cochain variable is $N's+e>N'(s+1)+1$. Positive cohomology in degree one therefore vanishes by OE, Section B at threshold $s+1$. The error is closed by the square-zero differential. Complete reducibility gives highest linear lifts.

We will use $N\le w+J+1$ for all insertions. By (2) and $e>2J+B+2$ this ensures $N<e$. Thus independence can be proved at each fixed $N$ separately. We need no full-symbol derivative on these different values of $N$.

### 2.2. The extreme count in the quotient of the source

There is one useful refinement before taking least $j$. Among the joint leading tensors at fixed $w$ consider the subspace supported on $k=a-j<K$, so every monomial has at least $a-K+1$ markers. To bound its contribution to the actual source, **project all the low positions to threshold $H$ at once**. This suffices modulo the kernel of the original source projection.

Indeed, a leading tensor in the kernel of this low-position projection has at least one site below $H$ in every term. It lifts to a true invariant of the enlarged source with this same property and at least $a-K+1$ markers in every term. Descend in large count $w'<w$, then at this count in total degree of the low sites. On this latter associated graded only the large differential acts. At zero large sites the degree bound below already precludes a degree-one error. Its error in degree one is closed. The degree of the low positions is at most $(a-w')H+K$, so the degree on the large sites including the cochain variable is at least
$$
           w'H+e-K > w'(s+1)+1
$$
because $w'\le w<K$ and $e>3K+1$. Hence OE, Section B gives a primitive acting just on the large sites. It leaves every low factor untouched. The crossing $s+1\to s$ and a further low contraction both preserve the lower bounds on the number of markers and on the number of sites below $H$. This constructs the required invariant in the original projection kernel. The argument is on the entire subspace with $k<K$, before choosing a particular $j$.

Consequently this contribution may be bounded after simultaneous projection and then taking the least marker count. There each of the $j$ markers has size exactly $H$, each small site is inert, and the large factors are invariant at threshold $s+1$. Also $w\le k<K$ and the large surplus is $e-k-w>0$. Hence $w\ge2$, since at zero or one large position there is no positive-surplus invariant. In particular $k\ge2$.

### 2.3. List of contributions

At fixed $w$ use the following disjoint steps of the filtration.

* When $L\le J$ keep the entire joint leading tensor. Send it to the all-large target $N=a+1$ in Section 3.
* When $L>J$, first split off $J$ low positions by the symbol coproduct. Project the other $L-J$ positions to size exactly $s$, a chain map to inert small positions. Its kernel consists precisely of the terms with more than $J$ markers. Indeed multiplying back multiplies a monomial with $c$ small sites by $\binom c{L-J}$, so the map is injective on all terms with at most $J$ markers. Use this image as one contribution, sent to $N=w+J+1$ in Section 4. This treats the zero- and one-marker spaces here without any separate formula.
* On the kernel take the least $j>J$ until reaching the subspace supported on $k<K$. All counts with $k\ge K$ go to $N=w+n+1$ in Section 5.
* On the last subspace use Section 2.2. The [endpoint insertion](Endpoint.md) uses $N=w+k\le2K$ with all $k$ new large outputs of size $s+1$. Its separation is in Section 6.

The projection-kernel assertion in Section 2.2 is enough for this list. At fixed $w$ the leading subspace of the kernel of the original projection contains every endpoint leading tensor killed by the simultaneous projection. Taking a quotient by just that subspace can only increase the dimension to be bounded.

## 3. At most $J$ low positions

All $a+1$ output sites now have threshold $s+1$. Use the first allocation into $\mathcal J_1$ of LL, Sections 2–3 and 5–7 and its lifting appendix, with the marker upper bound changed from $H$ to $s$ and the active threshold from $s$ to $s+1$. This is an application of that joint tensor argument, with the changes in its hypotheses and estimates given explicitly here. The role of the initial marker count $j_0$ is played by $L$. The case $L=0$ uses the full-symbol derivative by OE. In particular $e>a+1$ whenever this family occurs, by (2) and $w\ge a-J$.

For positive $L$ use the single-marker ideal, regularity and length lift of LL with $R_0,K_0,D_b,D^*$ of Section 1 in place of $R,K,D_0,D_*$. The bounds in the appendix hold because $q/(2R_0)>(35/2)U$, $q\ge2WR_0$ and the initial forms depend only on threshold and marker degree. At final odd type $\rho'+\delta$ the first part is at most $a-1$, so the lift applies. The input has the full low differential jointly with the large differential as required by LL, Section 3. The separate telescope at $L=1$ and the subsequent orderings by powers of $Z$, ideal powers and levels apply verbatim. All auxiliary markers have size at most $s$. After removing $r$ determinants and sites the type is $\rho'-r\delta$ on $a-r$ positions, with $m-r$ copies of $u$ and at most $B$ omissions of the **original** $A$ of dimension $H$ after fixing reserved spectators.

There are at most $J+W$ resulting marker positions. The primary matching, secondary sizes, prefix, and direction interpolation of LL, Sections 5–7 apply unchanged with the above substitutions. In particular the total of all omissions on the cores is at most $D_b+8U+U(R_0+4)=D^*$, the cut is $q-D^*$ and the two secondary omission sizes are $R_0+2,R_0+4$. The needed changes to the word choice and graph in LL, Section 6 are the following.

For original marker sets of sizes $d_i\le s$ use nonpadding baselines $3+s-d_i$ and choose the padding baseline as in LL (11), to make the sum equal to the primary omission minus $R_0K_0$. Since $\sum(s-d_i)\le J+W+B$, the other baselines sum to at most $4(J+W)+B$. Thus the padding baseline exceeds $WR_0+s$. The increments are $R_0 f_i$ with $\sum f_i=K_0$. All word lengths are at least three. The nonpadding output sizes are $s+3+R_0 f_i$ with $s<s+3<R_0$, avoiding all reserved intervals. The padding also avoids these intervals. The two-site test only uses the total parity as in LL, Section 7.

A selected marker missing $h$ letters of $A$ can now supply at most $h+1$ letters outside $A$. For the graph, first exclude the union of old and new secondary omissions as in LL, Section 6, costing at most $2U(R_0+4)$ letters. Avoid all marker letters of $V$ and forbid up to $h$ of the remaining letters outside $A$ on each old free factor missing $h$ letters of $A$. These further exclusions cost at most $B+J+W$ in $V$. If at least three letters remain on that old factor, select a triangle on three of them. Edges with unavailable endpoints are already avoided. The resulting graph has at most $3a$ edges and at least
$$
             t\ge a-B-J-W-2U(R_0+4)\ge q-D^*\ge 9q/10
$$
available vertices. An independent set has size at least $t^2/(t+6a)>D^*$ by taking the expected number of vertices preceding all neighbors in a random ordering. Choose all primary words inside it. Any reassigned old factor can consume at most two primary letters. Indeed if at least three remained, the two missed triangle vertices together with the forbidden letters require at least $h+2$ letters outside $A$ from the actual marker. They cannot be secondary letters by the first exclusion. If fewer remained, the assertion is direct.

A missed prescribed satellite now requires at least three primary letters on alternate factors, each of capacity two. This gives the same forcing argument as LL, Section 6.3. In particular the padding site is forced and the secondary omissions are recovered, since each secondary omission has size greater than $s$. All following steps of LL, Section 7 apply. This supplies the whole family at $N=a+1$. No bound on the omissions of the first $s$ letters is used.

## 4. Promoting low positions when $L>J$

At each output count $N\le a$ use the cut $T=3D$.
In this and the next section use the following multiset on the input. Count old sites carrying $u$ at sizes at least $T$. Sort their sizes in decreasing order with zero padding. Take the lexicographically greatest such multiset $P$ on each input. Take linear sections of leading subspaces, applying each construction to the entire joint tensor.

The output is in the layer $N=w+J+1$, so the source count $w$ is known when this family is identified. Use the projection of Section 2.3 to retain $J$ low positions of arbitrary sizes $d_i\le s$ and leave all other low sites small and inert. Choose an even omission $d$ from the first $2m+1$ multiples of four at least $4J+2B$, so
$$
                 4J+2B\le d\le4J+2B+8m+2.
$$
The target profile is $P^+=P\sqcup\{q-d\}$, with appended size absent from $P$. Use the common matching rule of Section 5.

For one new site $0$ and the selected $J$ positions use the ordinary prefix
$$
      \left(\underset{\pi\in S_J}{\operatorname{avg}}
                    \prod_i(z_0-z_i)^{b_{\pi(i)}}\right)\Psi_d(z_1,\ldots,z_J),
                  \qquad \sum b_i=q-d,
$$
with balanced $b_i$. To form $\Psi_d$, sum over all perfect pairings of the $J$ positions, and for each over all assignments of even exponents $r_{ij}$ to their pairs with $0\le r_{ij}\le 2D$, $\sum r_{ij}=d$. Use for each assignment the product
$$
                    \prod_{\{i,j\}}(z_i-z_j)^{r_{ij}} .
$$
Here $J$ is even. This sum is symmetric and translation invariant. Its degree at each position is at most $2D$. Its coefficient at any even slot degrees $l_i$ with $0\le l_i\le D$ and sum $d$ is strictly positive. Indeed in any pairing one can use the pair sums, and all contributing binomials have positive sign.

Evaluate on odd letters, multiply on the left of the selected low positions, impose threshold $s+1$ on those sites and the new one, and use the target site character. This intertwines the full contractions with the large-site differential by DB, Section 4. With the unchanged $w$ large and $L-J$ small slots this gives the required invariant in the target layer.

The newly inserted sites have size at most $q-d$ at site $0$ and at most $s+2D+\lceil(q-d)/J\rceil<q-d$ elsewhere by (1). At the maximum on $0$ the other inserted sizes are at most $s+2D<T$. Thus the output profile above $T$ is at most $P^+$ in lexicographic order, with equality requiring the old $P$ and $u$ at size $q-d$ on the new site. Indeed without that maximum every new entry is strictly smaller than $q-d$, and replacing one multiset entry by any list of smaller ones strictly lowers its lexicographic order.

On reading a set of $d$ omissions in $V$ at that site, one obtains the ordinary polarized reading for $\Psi_d$ on the low slots. Choose a nonzero ordered tuple and old monomial at $P$ in the projected tensor. For each position choose the least even $l_i\ge\max(4,s+1-d_i)$. These initial lengths sum to at most $4J+B$, since any amount beyond four is bounded by its missing $A$ letters. Add all remaining slack to one position. Each final length is at most $4+s+2B+8m+2<D$. Use disjoint words of these lengths as in Section 3. There is an independent set of size greater than $d$ by the same bound. The old small factors here are also subject to that graph rule, or can simply be omitted since no selected output is small. The argument of Section 3 forces all selected symbols and recovers the low factors. For each fixed word assignment the polarized coefficient is a nonzero multiple of the indicated ordinary monomial coefficient of $\Psi_d$, since it is the coefficient divided by the corresponding multinomial. Hence the ordered marker test is injective. The coproduct observation of Section 2.3 gives the entire desired contribution.

## 5. More than $J$ markers, with $k\ge K$

The leading tensor has $j$ markers of size at most $H$, $w$ large sites of threshold $s+1$ and $k-w$ inert small sites. The markers carry their full contractions. The projection of Section 2.2 is used only for the endpoints $k<K$. Take $N=w+n+1$. Hence $w$ is recovered after identifying the family. Put $p=j-n$. Use even $d$ between $4n$ and $D=10n$ and omission $R=p+d$. Then
$$
                 q-R=s+k+n-d\ge s+3D+n>T.
$$

### 5.1. Joint matching

Use $R\equiv1\bmod4$ for odd $p$ and $R\equiv2\bmod4$ for even $p$. Partition each of these residue classes into consecutive blocks of $2m+1$ positive omissions. At each $j$ the possible $R$ include a full block, since at least $3n/2\ge2(2m+1)$ consecutive values in the prescribed residue class are available. Choose one block for each $j$. At each $N$ match the keys $(\text{promotion},P)$ of Section 4 using their prescribed omissions divisible by four and $(\text{middle},P,\text{block})$ of this section using the omissions of the chosen block. Require the appended size, $q-d$ in Section 4 or $q-R$ here, absent from $P$. Each left degree is at least $2m+1-m=m+1$. A right multiset has at most $m+1$ predecessors by deleting one entry. The omission determines the family and the block. Thus Hall's condition holds.

A matched profile identifies the old $P$, the family and the appended size, possibly leaving several different $j$ in the present family. At a fixed $N$, to prove independence of these families take the greatest nominal matched profile among nonzero inputs. Only this key contributes at its test by the caps in Section 4 and below. The possible overlap with the endpoint family is dealt with in Section 6.

### 5.2. One new site for both groups

Split $p$ literal and $n$ shifted markers by the coproduct. Project the literal group to size $H$ on every marker. This is a chain map to inert positions. Also, the projected coproduct is injective at the given weight. At most $B<n$ markers have size below $H$, so multiplying back scales a monomial with $b_0$ ordinary markers of size $H$ by $\binom{b_0}p\ne0$.

Use ordinary coordinates $z_i$ on literal and $y_i$ on shifted positions, with $x_0$ the new position. Take the prefix
$$
 \left(\prod_{i=1}^p z_i\right)
 \left(\underset{\pi\in S_n}{\operatorname{avg}}
                   \prod_{i=1}^n(x_0-y_i)^{b_{\pi(i)}}\right)
 \left(\sum_{\sigma\in S_n}
                   \left(\sum_{i=1}^n c_{\sigma i} y_i\right)^d\right),
       \qquad \sum_i b_i=q-R,\qquad c=(1,\ldots,1,-(n-1)),
$$
with balanced $b_i$. This degree-$q$ prefix is translation invariant on the last $n+1$ positions. After odd evaluation, each literal marker receives exactly one letter and becomes a small, inert site. Impose threshold $s+1$ on the shifted and new slots. The first $p$ slots need no translation invariance. The resulting map intertwines the associated differentials. As before, passing the prefix through the simultaneous contraction gives $(-1)^q$, canceled by the change of site conversion. No completion or additional choice of primitive occurs here.

The cap at $0$ is $q-R$ and the shifted positions have cap $H+d+\lceil(q-R)/n\rceil<q-R$, using $n\ge4$ and $q-R\ge s+3D+n$. At maximum the shifted caps become $H+d<T$. Thus the output profile is at most $P^+=P\sqcup\{q-R\}$, with equality determining the new site and the old profile.

At this maximum read the omitted set of $R$ letters in $V$ at the new site. The remaining operation is the exterior coproduct on these tags, one tag per literal position and the other $d$ on the shifted positions. If their initial sizes are $H-\beta_i$ and the shifted sizes become $H+\gamma_i$, then
$$
 t_i=\gamma_i+\beta_i,\qquad \gamma_i\ge2,\qquad
             \Gamma:=\sum_i\gamma_i=d-\sum_i\beta_i                 \tag{3}
$$
where $t_i$ is the number of tags at that shifted position. The scalar multiplier of the exterior unshuffle into these degrees is, up to nonzero constants depending just on $p,d$ and the ordering convention,
$$
       \sum_\sigma\prod_i c_{\sigma i}^{t_i}
                    =(n-1)!\sum_{i=1}^n(1-n)^{t_i}.                \tag{4}
$$
This follows by polarizing the ordinary prefix. Each degree-$d$ power of a direction evaluates to the product of that direction over the $d$ exterior letters, so the unnormalized unshuffle has no additional $t_i$-dependent multiplier.

### 5.3. Fixing the old factors above a variable cut

In a relation at fixed matched profile write $h(I)=H-|I\cap A|$. Call a remaining site **fixed** for this step if
$$
                         |I|>H+20+h(I).                             \tag{5}
$$
Among the old inputs at the matched $P$ take the least number of such sites. Test that count on the output after removing the new site. Every fixed site there is then old and can be frozen with its entire monomial unchanged. Every other old large site uses at most $20+2h(I)$ letters outside $A$. We will only prescribe shifted slots outside (5).

If $N<2K$, also take the greatest number of old occurrences of $u$ at sizes at least $s+2$ in this retained input. All $m$ occurrences are then at such sizes. Indeed every site of size at most $s+1$ uses at most its $h(I)$ outside letters plus one extra if small and two if large. In total this costs at most $B+k+w<a$ by $j>J$ and $w<2K$. For a supporting monomial choose $v\in V$ absent there. If $u$ occurs there, replacing it by $v$ produces a monomial with a unique possible preimage from those sites, identified by the new $v$. Repeated commuting factors reinforce. Any competing replacement at a larger site would have a strictly greater old profile $P$, or the same $P$ and strictly greater count at sizes at least $s+2$. The number of sites satisfying (5) is unchanged by any replacement. This contradicts the highest equation on the original joint tensor.

For $N<2K$ we will therefore test outputs having every $u$ above size $s+1$. The tags are in $V$ and the inserted new site contains $u$ at its maximum. Our nonzero chosen tuples have no $u$ on markers or at old sites of sizes $s,s+1$. The tests below force the assignment to the selected shifted and literal positions, in particular forcing this same condition on every surviving competitor. This qualification matters for separation from the endpoint in Section 6.

### 5.4. At least $B+D$ old large positions

Suppose $w\ge B+D$. Choose a supporting old monomial and pair of literal and shifted tuples. To obtain positive (4), start each $t_i$ at the least even integer at least $2+\beta_i$. Their sum is at most $3n+B\le4n$. Distribute the remaining even slack in increments of two up to eight further letters per slot, possible since $d\le10n$. Then $\gamma_i=t_i-\beta_i$ lies between two and eleven, outside (5).

Choose $d$ shifted tags $C$ and $p$ literal tags $L_0$ in $V$ disjointly, avoiding all marker and old small-site letters. Designate $D$ old large sites. At every other old large site missing $h$ letters of $A$ forbid $h+1$ of its letters outside $A$, using $u$ first when present. This rules out its use as a shifted site since the actual marker can supply at most $h$ outside letters. Including the markers and old small sites the total forbidden cost in $V$ is at most
$$
                        k-w+w-D+B=k-D+B.
$$
At least $j+D-B\ge p+d$ letters remain. Pick $C$ first from this pool further avoiding the contents of the designated sites that are not fixed by (5), at an additional cost at most $20D+2B$. This is possible by $j>J$. Pick $L_0$ disjointly from the original pool.

Partition $C$ into the chosen tag words and put $L_0$ one per literal slot. Read the resulting monomial. All prescribed outputs are distinct from each other and from the old factors by the choices. Every shifted output is larger and all literal outputs are small. No reassigned old factor could receive a tag from $C$, so every prescribed shifted position is forced. There are exactly $n$ such positions and none meets $L_0$, recovering all shifted tags and their total $d$. Every letter of $L_0$ must be on its prescribed small output. This recovers all the data as $p=R-d$. The assignments reinforce by the character on each of the two marker groups and (4) is positive.

### 5.5. Fewer than $B+D$ old large positions

Assume $w<B+D$. Then $N=w+n+1<2K$. We may refine Section 5.3 by maximizing old $u$ on the fixed sites themselves. This keeps all $m$ original copies there because the same raising argument on sites outside (5) uses at most $2B+k+20w<a$ letters since $j>J$. In particular there is then no $u$ on the remaining positions. Test exactly that fixed spectator monomial. Any competitor at this reading must already have all $m$ original copies there, since the count (5) prohibits any inserted position there after the new site is removed. Fix the entire old monomial satisfying (5) and on all other positions keep the intersections with $A\cup\{u\}$. These latter data and all degree restrictions are $GL(V)$-stable. Call a small output with intersection exactly $A$ a plain position. Its $V$ part has degree one. The nonplain small outputs number at most $B+m$ since each misses an $A$ letter or contains $u$.

Suppose that the readings vanish at rank $a$ for every omitted set in $V$, hence on the entire tag argument $\bigwedge^R V$. After taking the spectator coefficient, test the direct sum of the full old spaces with the indicated size, intersection and character constraints at the retained key. The kernel on these spaces is a $GL(V)$-module, with all allowed degrees tested jointly. The original highest coefficients themselves need not span a submodule. Consider a nonzero irreducible copy in this kernel, keeping the maps from all summands to the same output together. Transpose the $V$ tensor positions including the $R$ tags. In stable ordinary letters put the tag tensor equal to $x^R$ for a fresh $x$ and the old type on lower letters $Y$. A nonzero old multiplicity vector stays nonzero at this stage. The resulting polynomial $F(x,Y)$ can have only full letter types of first part greater than $a$. Indeed the test vanishes on that whole copy tensored with all tags. These are ordinary tensor maps on the old data and the tag argument together. The same multiplicity vector specifies the old copy in stable rank, so the vanishing excludes every output type that survives specialization. See also the [endpoint appendix](Endpoint.md), Section 3. The multiplicity maps on surviving full types are preserved by Schur–Weyl transposition, and the surviving types are exactly those with first part at most $a$.

In this convention an exterior monomial is represented by the signed average of its ordered tensor, and an ordinary symmetric monomial by the unsigned average. Thus multiplication transposes to ordinary multiplication. An exterior unshuffle of the $R$ tags into the specified degrees transposes to the usual symmetric coproduct. At $x^R$ this contributes
$$
                         R!/\prod_i t_i!                            \tag{6}
$$
since each literal slot has one tag. Within an equal-intersection group of sites the ordinary character is sign to the power $q+$ the size of that intersection. Indeed the original site symbol parity is $q+$ the entire degree and the transposing sign removes the $V$-degree. This character is unchanged when tags are added. In particular the plain positions have trivial ordinary character because $a$ is odd. Merge all their singletons into one symmetric position $0$ of degree $N_0$. Keep every other position labelled.

For precision, at position $i$ put the parity shift $q$ and the $f_i$ fixed $A,u$ letters before the $v_i$ letters of $V$. Grouping all $V$ blocks on the right contributes $(-1)^{\sum_{i<j}v_i(q+f_j)}$. For a swap the two changes of grouping cancel the mixed terms in the site sign. Transposition cancels the $v_i v_j$ term, leaving exponent $(q+f_i)(q+f_j)$. The position signs are then those from the remaining fixed factors and parity shift $q$, independent of the variable $V$ degrees. Thus in an ordered assignment the tag coefficient is (4) times (6), up to nonzero constants depending on the old type of site, its marker content and the fixed grouping. Labelled site projection before merging gives the same constants as $\gamma$ varies. The distinguished shifted positions always number $n$ and all permutations onto those positions are counted in (4), including at coincident final sizes. Equivalently use the sum over assignments into the entire labelled output, with its common outer projection denominator. The definition of the assignment does not refer to an ordering of the values of $\gamma_i$.

In a nonzero transposed old coefficient after the coproduct of Section 5.2 choose a pair of tuples and the old factors so that the number $b$ of nonplain literal outputs is maximal. The $n$ shifted positions, denoted by $S$, and these $b$ literal positions, denoted by $M$, are now prescribed. The other labelled positions $O$ are old active factors. Here $b\le B$, since each such marker already omitted a letter of $A$. The old coefficient at this assignment is nonzero before adding tags. This follows by the agreed site characters on its stabilizer, since labelled assignments modulo that stabilizer record the given positions. Plain old small slots and plain literal slots are merged only after distinguishing their lower letters and $x$'s. For each shifted position define
$$
 h_i=H-\#(A\text{ in position }i), \qquad
 d_i=h_i-\mathbf1_{\{u\text{ present}\}}.
$$
Thus $0\le\beta_i\le d_i$, and the old $V$-degree is $d_i-\beta_i$. At least $n-B$ shifted positions are exactly $A$ before insertion. There $d_i=\beta_i=0$.

### 5.6. The bracket test

Set $\Gamma=d-\sum\beta_i$ for the selected coefficient and vary the $\gamma_i\ge2$ at fixed sum $\Gamma$. Keep $S,M,O$, their intersections and the old active sizes fixed. The output degree at $i\in S$ in the ordinary $V$ letters is $u_i=\gamma_i+d_i$. Write $u_i$ for the corresponding fixed ordinary degree at each other labelled position. Use independent vector parameters $Y'_i$ on the lower letters, one vector per labelled position. Apply to $F$ the commuting differential operators
$$
 \left(\prod_{i\in S\cup M}\partial_{x_i}\right)
 \prod_{i\in S\cup M\cup O}
 \left(
    \partial_{x_i}\,Y_i'\cdot\partial_{Y_0}
       -\partial_{x_0}\,Y_i'\cdot\partial_{Y_i}
 \right)^{u_i-\mathbf1_{\{i\in S\cup M\}}}.                        \tag{7}
$$
Here $x_i,Y_i$ denote variables at position $i$. The result must be zero. Indeed factorial pairing the remaining position against an arbitrary monomial would give a test polynomial containing $\sum_{i>0} u_i-(n+b)$ minors. By vertical Pieri its first part is at most $N_0+n+b\le a$, since $n+b$ positions were outside the merged group and no more than $a$ positions remained after extracting the new site.

In any contributing assignment every prescribed shifted position must have an $x$. It is larger than a small slot, so it must be shifted. This exhausts the $n$ available shifted positions. All prescribed $M$ positions must likewise be literal, and maximality of $b$ excludes any further nonplain literal position. Every $O$ position is old. For the same $S,M,O$, the only remaining possible differences are the $\beta_i$, the corresponding $d=\Gamma+\sum\beta_i$ and hence $p=R-d$, and the old coefficients with those parameters. In particular (3) holds for every surviving assignment.

Write its polynomial before (7), with scalar factors (4),(6) removed, as
$$
       x_0^{p-b}\ \prod_{i\in M} x_i\
                 \prod_{i\in S} x_i^{\gamma_i+\beta_i}
                       F_\beta(Y_0,Y_i).
$$
The old coefficients $F_\beta$ may absorb constants depending on $\beta$, the assigned marker data, and the fixed assignment, but not on $\gamma$. At least the originally selected $F_\beta$ is nonzero. In (7) exactly $\gamma_i+\beta_i-1$ first terms must be taken at $i\in S$ and no first terms elsewhere, since all variables in the labelled positions are differentiated. The scalar contributed there is
$$
 \binom{u_i-1}{\gamma_i+\beta_i-1}(\gamma_i+\beta_i)!
                        (d_i-\beta_i)!=(u_i-1)!(\gamma_i+\beta_i).
$$
The lower variable of that position has simply been substituted by $Y'_i$. The surviving transfers are powers of $L_i=Y'_i\cdot\partial_{Y_0}$. The number of $x_0$ derivatives is
$$
 \sum_{i\in S}(d_i-\beta_i)+
          \sum_{i\in M}(u_i-1)+\sum_{i\in O}u_i.
$$
It is independent of $\gamma$ and is at most $B+(B+m)+20w+B<24D$, because the old nonplain small sites together use at most $2B+m$ lower letters, with their omitted-$A$ contributions charged only once. Thus the needed power of $x_0$ is available by $p-b\ge J-n-B>24D$, and the sign and falling factorial can be absorbed into $F_\beta$. All powers of $x_0$ remaining are equal across the surviving assignments since $p+\sum\beta_i=R-\Gamma$.

### 5.7. Cancelling the transfers and separating the degrees

The old lower degree at $0$ is at least $k-w-B-m>D+H$. At most $D-n$ letters are transferred out of it, and the initial degree at each destination is at most $H$. The transfer $L_i^c$ on a bidegree $(r,t)$ is injective when $r\ge t+c$. This follows by the ordinary $\mathfrak{sl}_2$ string decomposition for the two variable positions. Consequently both the common operator $\prod_{i\in S}L_i^{\gamma_i-1}$ and the preceding transfers $\prod_{i\in S}L_i^{\beta_i}$ are injective on the spaces used, in any order. After applying the preceding transfers the source bidegrees for the common operator agree across $\beta$, since $p+\sum\beta_i$ is fixed and each destination has degree $d_i$.

Divide out the common factors in the differential calculation, including $R!$ and $\prod_{i\in S}(u_i-1)!$. Cancel the common injective transfer. Multiply by $\prod_{i\in S}(\gamma_i+d_i-1)!$. By (6) and (7) the resulting equations become
$$
  \sum_{\sigma,\beta}
       \left(\prod_{i\in S} c_{\sigma i}^{\,\gamma_i+\beta_i}\right)
       \left(\prod_{i\in S}
          \frac{(\gamma_i+d_i-1)!}{(\gamma_i+\beta_i-1)!}
       \right) G_\beta=0,                                         \tag{8}
$$
where $G_\beta$ is a nonzero scalar times $\prod_{i\in S}L_i^{\beta_i}F_\beta$. In particular the originally chosen $G_\beta$ is nonzero. No coefficient $G_\beta$ depends on $\gamma$.

Now choose two of the at least $n-B$ positions where the marker was exactly $A$. On these two positions $d_i=\beta_i=0$ in every surviving term. Compare
$$
                 (\gamma_1,\gamma_2)=(2,4)\quad\text{and}\quad(3,3),
$$
renumbering just for this comparison. At each position with $h_i>0$ vary $\gamma_i$ independently over $2,\ldots,2+d_i$. Choose the same filling of the other pure positions in the two readings, using integers from $2$ to $20$ to reach $\Gamma$. The minimum required total is at most $2n+2+B\le4n-B\le\Gamma$, while the maximum available is at least
$$
                   2n+2+18(n-B-2)>10n\ge\Gamma .
$$
This gives every point of the grid. Each selected position stays outside (5). Its status and the chosen old spectator therefore remain unchanged. The power of $x_0$ needed in every term is still available. The possible $\beta$ vectors in (8) depend on the sum $\Gamma$ and the old data, independently of the point of this grid. Missing coefficients can be taken to be zero.

For $z=1-n$, (4) shows that subtracting these two normalized equations cancels all terms in the direction sum except the common nonzero factor
$$
                       (n-1)!(z^2+z^4-2z^3)=(n-1)!z^2(1-z)^2 .
$$
The factorial ratios at pure positions are one. The resulting equations are
$$
              \sum_\beta\ \prod_{i:h_i>0}
                  \left(\prod_{l=\beta_i}^{d_i-1}(\gamma_i+l)\right)
                       G_\beta=0 .
$$
The polynomials in each coordinate are monic of distinct degrees $0,\ldots,d_i$ and are tested at $d_i+1$ different values. Tensoring these one-variable evaluations gives $G_\beta=0$ for every $\beta$, a contradiction. Thus the readings supply the entire middle range.

## 6. The endpoint and separation of the layers

At $k<K$ apply the [endpoint appendix](Endpoint.md) after Section 2.2. Its local cutoff is $s+2$. The conditions hold by (1), including $a>B+2K$ and $a\ge2B+4K$. At fixed $N=w+k<2K$ this gives independent leading invariants. The inserted positions have sizes only $s,s+1$. In particular every output monomial from this construction has at most $m$ copies of $u$ at sizes greater than $s+1$.

The all-large and promoted families have $N>2K$. For $N<2K$ take the greatest nominal matched profile among the nonzero **middle** inputs in a putative relation. Their readings in Sections 5.3–5.7 have $m+1$ copies of $u$ above size $s+1$, so the endpoint cannot contribute. The other middle profiles are smaller and cannot contribute either. This rules out a middle term, leaving only the independent endpoint inputs. For $N\ge2K$ the matching already separates the two families using a new site of a distinguished size, and neither of them has $N=a+1$.

Thus the allotted spaces are available at each fixed $N$. Lifting from the target filtration as in Section 2.1 and using the dimension bound on the actual source in Section 2.3 proves the theorem. $\square$
