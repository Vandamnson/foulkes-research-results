# A length bound for lifting and a two-site comparison

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## 1. The proposed comparison

Let $\mu$ be a tail with $a-m-1\ge1$ positive parts, padded to $a-1$ parts, where $m\ge1$. Define
$$
 \lambda(N)=(N-|\mu|,\mu),\qquad
 q=\mu_1=a+s,\qquad s\ge2,\qquad H=s-1,\qquad
 B=H+\sum_i(\mu_i-a-1)_+ .
$$
Thus $B\ge2H\ge2$. The number $m$ counts missing rows of $\lambda$ relative to $a$. Set $v=1$ for even $a$ and $v=2$ for odd $a$.

**Theorem (proposed).** Suppose
$$
              q\ \ge\ 20 B+(70s+80)(m+2).                         \tag{1}
$$
For every $b\ge a+v$ one has
$$
 \begin{aligned}
 [s_{\lambda(ab)}]h_a[h_b]
   &\ \le\ [s_{\lambda(aq)}]h_a[h_q]\\
   &\ \le\ [s_{\lambda(a(a+v))}]h_{a+v}[h_a]\\
   &\ \le\ [s_{\lambda(ab)}]h_b[h_a].
 \end{aligned}                                                      \tag{2}
$$

For example, at $\mu_1=a+2$, $\mu_2\le a+1$ use $a\ge220m+478$, interpreting a missing $\mu_2$ as zero. Here $m$ may grow linearly with $a$. There is no restriction on the number of rows of size $a+1$ and no extra condition on the first row. Indeed
$$
          a(a+i)-|\mu|-q
               =a(i-1)-B+\sum_{\ell=1}^{a-1}(a+1-\mu_\ell)_+
$$
is positive for all $i\ge1$ because of the $m$ zeros. For $m=0$ see the [full-height result](../sparse-markers/Proof.md). The unrestricted ordinary Foulkes conjecture remains open here.

The [earlier comparison](../multiple-missing-rows/Proof.md), denoted MR, supplied the stabilized source using $m+1$ extra sites. Here the first new site handles a single marker by a quotient construction. We lift joint invariants from the quotient **after** the insertion. The relevant obstruction has Schur length larger than that of the requested output. The second new site, when needed, accommodates an arbitrarily large group of markers. We also allow all but one of the new large symbols to have sizes already present in the input. This gives the dependence on $m$ in (1).

## 2. Joint kernels and leading spaces

Use [One excess box](../one-over/Proof.md), Sections A–D (OE), and [Direct blocks](../ordered-blocks/Direct-blocks.md), Sections 2–4 (DB). Write $\delta=(1^q)$ and
$$
       \rho=(q-\mu_{a-1},\ldots,q-\mu_1).
$$
The last part of $\rho$ is zero, so $\ell(\rho)\le a-2$. A prime indicates transposition. On the odd alphabet
$$
         E=A_0\oplus V\oplus\mathbb C u,\qquad
         \dim A_0=H,\qquad \dim V=a,
$$
take these letters in the displayed order. A site with letter set $I$ has symbol $u_I$ of parity $q+|I|$. The symbol algebra is free supercommutative, which is the labelled exterior model with site character $\operatorname{sgn}^q$ and the conversion signs of OE. Write $A$ for the algebra on symbols of size at least $s$, $Z=u_{[q]}$ for its even full symbol and $A^\circ$ for the subalgebra omitting $Z$. The joint kernel uses the simultaneous contractions $D_i$ deleting the indicated letter with exterior sign, with results below threshold discarded. They commute with $\partial_Z$.

As in MR, Section 2, use the unrestricted joint kernel on $a$ sites of highest type $\rho'$ for the second term of (2). For the first term the site threshold is $\max(0,q-b)$. The unrestricted kernel projects onto this space by OE, Section B, since $\ell(\rho)<a$ and $|\rho|\ge a\max(0,q-b)$ by dominance. Write $\mathcal J_i$ for the highest joint kernel in $A$ at $a+i$ sites of type $\rho'+i\delta$. The third and fourth terms are the dimensions of $\mathcal J_v$ and $\mathcal J_{b-a}$. At every $i\ge0$,
$$
              \partial_Z:\mathcal J_{i+1}\twoheadrightarrow\mathcal J_i
$$
by OE, Section D, since $\ell(q^i,\rho)<a+i$ and a nonzero target already meets the minimum degree of OE, Section B. Thus it remains to supply the unrestricted source in $\mathcal J_v$.

Call a site of size below $s$ a marker, a site of size at least $s$ active and a site of size exactly $s$ small. Filter the unrestricted source by its least marker count $j_0$. Each leading tensor is killed by the tensor sum of the full marker contractions down to size zero and the active contractions at threshold $s$. The other terms of the unrestricted differential increase the marker count. **Keep all degrees on the markers together.** The $j_0=0$ part is supplied by $\mathcal J_0$.

At the source weight the letter $u$ occurs $m$ times, and the total omissions of $A_0$ across the sites are $B$. Indeed the total degree in $A_0$ is $(a-1)H-(B-H)$. Removing a determinant and one site decreases the last-letter count by one and leaves the omissions unchanged. In particular at most $B$ markers can differ from the marker $A_0$ itself. If $a$ is even, the symbol $u_{A_0}$ has odd parity $q+H\equiv a-1\bmod 2$, so
$$
                              j_0\le B+1.                            \tag{3}
$$

We give two independent allocations. In the first, every $1\le j_0\le B+1$ can be supplied together in $\ker(\partial_Z:\mathcal J_1\to\mathcal J_0)$. For even $a$ this suffices. For odd $a$ use just $j_0=1$ there, and supply all $j_0\ge2$ in $\ker(\partial_Z:\mathcal J_2\to\mathcal J_1)$. The spaces on which we take filtrations are spaces of already highest, joint inputs. A filtration by a non-equivariant statistic below is used to choose linear sections on these spaces. The map is always applied to the entire section.

For both allocations set
$$
 \begin{gathered}
      W=m+1,\qquad U=m+2,\qquad R=2s,\qquad K=5U,\\
      D_0=4B+6UR+4U,\qquad D_*=4B+7UR+16U,\qquad T=q-D_*.
 \end{gathered}
$$
Then (1) says $q\ge5D_*$. In particular $q-R>WR+H$ and $T>WR+H$.

## 3. The first new site

Use the generators $Q_w$ on one marker from DB, equation (3). They intertwine contractions and add $w$ sites and $w$ determinant factors. The omission formula there gives
$$
  \partial_Z Q_w=Q_{w-1},\quad Q_0=0,\quad
  T_w=Q_w|_{Z=0},\qquad
  D_i T_w=T_w D_i-(D_i Z)T_{w-1}.                                   \tag{4}
$$
For the normalization see also MR, Section 6. The formulas apply through $W$ here since $q\ge2s$. In $A^\circ$ take the ideal $\mathcal I$ generated by the $T_w(I)$ for $1\le w\le W$, $|I|\le H$, and put $\overline A=A^\circ/\mathcal I$.

We use three facts proved in the [lifting appendix](Lifting.md), all through $a+1$ sites.

* The associated graded algebra for powers of $\mathcal I$ is the free supercommutative algebra on the abstract generator spaces over $\overline A$. The generator on a marker of degree $d$ at level $w$ has $w+1$ sites, determinant twist $w$ and the same parity $q+d$ as the marker.
* There is a separate increasing filtration counting the variables of size $q-R$. The corresponding graded algebra of $\overline A$ is a tensor product of a quotient in the reserved sizes $q-R$ and $wR+d$ with a free algebra on all other sizes. The count of reserved variables of sizes $wR+d$ is a grading there.
* At $k$ sites the map on joint kernels from $A^\circ$ to $\overline A$ is onto in ordinary lengths $<k-1$. This uses the vanishing of the positive cohomology of the successive quotients in lengths below $k+i-1$ in cohomological degree $i$.

### 3.1. A contribution inside the ideal

At $j_0=1$ take the joint leading tensor $F$ of Section 2. Use the telescope
$$
               \sum_{r=0}^m(-1)^r Q_{1+r}[\partial_Z^r F] .         \tag{5}
$$
Brackets mean insertion on the marker followed by multiplication by the active coefficient. The result is invariant in $\mathcal J_1$, and (4) gives zero full-symbol derivative because $\partial_Z^{m+1}F=0$ by weight. Thus setting $Z=0$ keeps the whole output and puts it in $\mathcal I$. Its class in ideal degree one records every coefficient of $Z^r$ modulo $\mathcal I$ at the distinct generator level $1+r$, with scalar $(-1)^r r!$. This works simultaneously at all marker degrees. Send a complement of the common kernel by (5).

### 3.2. The inputs to be supplied in the quotient

For the residual one-marker inputs and all the other $j_0$ being handled in $\mathcal J_1$, take the greatest $Z$ exponent $w_0-1$, then the least ideal degree $p$ of its coefficient. Here $p\ge1$ for the residual single marker, while $p=0$ is allowed at $j_0\ge2$. In ideal degree $p$ take the greatest total level of the generator factors. At each step retain the leading space. Differentiating $Z$ lowers its exponent, and differentiating a generator either acts on its marker or lowers the level by (4). The coefficient differential descends to the quotient. Thus after removing the determinant twists one obtains joint tensors, with the full contraction action on **all** markers, in the following groups.

* There are $j_0$ original markers, called the root, with level $w_0$.
* There are $p$ auxiliary markers of positive levels $w_1,\ldots,w_p$, in nondecreasing order. The coefficient after removing the generators belongs to $\overline A$.
* Put
$$
     n=j_0+p,\quad w=w_0+\sum_{i=1}^p w_i,\qquad k=a+1-w-n.
$$
The coefficient has $k$ sites. The type of the whole tensor is $\rho'-(w-1)\delta$. Thus $w\le W$, and $2\le n\le B+w$ by the cutoff on $j_0$. The total omissions of $A_0$ are $B$ and the count of $u$ is $W-w$.

These filtrations are equivariant with the indicated twists. At fixed total level we may take separate bounds for the different lists of levels because the surviving differential preserves those lists. In labelled exterior notation the site character within the root and among auxiliary markers of each equal level is $\operatorname{sgn}^q$, by the generator parity just recorded. At $n=2,p=1$ split the two labelled positions into the two characters $\operatorname{sgn}^{q+\iota}$ with $\iota=0,1$. This commutes with the joint equations. Taking separate images only increases the dimension to be supplied. In all other cases set $\iota=0$.

Sections 5–7 produce independent outputs of these joint tensors in $\overline A$ with $a+1$ sites and type $\rho'+\delta$. This has ordinary length $\ell(\rho)+1\le a-1<a$. The third fact above therefore lifts the outputs to $A^\circ$, with highest sections by complete reducibility. Their quotient images separate them from (5). No lifting of an active coefficient alone or condition on its degree is required.

## 4. The second new site

We now use $j_0\ge2$ in the odd-$a$ allocation to $\mathcal J_2$. This part uses $A^\circ$ without a quotient. Take the greatest exponent $r$ of $Z$ in the leading tensor. Its coefficient is joint, has $a-r$ sites, $m-r$ copies of $u$ and the same omission count $B$. We need to add $r+2$ determinants and sites without introducing $Z$.

At each $(j_0,r)$ filter by the greatest multiset $P$ of sizes of active symbols containing $u$ and strictly larger than $s$. Use decreasing lists padded with zeros and lexicographic order for all multisets. Strict comparison is preserved by taking union with a common multiset, by the largest size with unequal multiplicities. Truncating to sizes at least a threshold preserves weak comparison.

Put $N=B+2$ and $J_*=N+2m+1$.

* In the **bounded family** $j_0\le J_*$, use $n=j_0$ markers, $w=r+2$ new sites and the old multiset $Q=P_{\ge T}$.
* In the **split family** $j_0>J_*$, reserve $n$ markers with $N\le n\le N+2m$ for the bounded insertion, here with $w=r+1$ new sites. First make a separate insertion on $p=j_0-n\ge2$ markers adding one site. In this section $p$ denotes the split size.

At fixed $r$ match the split keys injectively by
$$
                  (j_0,P)\longmapsto(n,P^+),\qquad
                    P^+=P\sqcup\{q-p\},                              \tag{6}
$$
requiring $q-p$ absent from $P$. Each key has at least $2m+1-|P|\ge m+1$ choices. Each right vertex has at most $m+1$ predecessors, since deletion of the appended size recovers $p,j_0,P$. Counting incident edges gives Hall's condition. Put $Q=(P^+)_{\ge T}$ for the split family. In particular the extra size may enter $Q$. In both families $|Q|\le U-w$.

### 4.1. The separate insertion on $p$ markers

Apply the ordinary coproduct of the supercommutative symbol algebra on the markers, with the symbols primitive. Take the $p,n$ component on all degrees. It intertwines the tensor-sum contractions. Use the scalar prefix
$$
        \underset{\pi\in S_p}{\operatorname{avg}}
                    \prod_{i=1}^p (z_0-z_i)^{b_{\pi(i)}},
                    \qquad\sum_i b_i=q,
$$
with the $b_i$ as equal as possible. Evaluate on odd letters, multiply on the left of the $p$ labelled markers, project to site character and threshold and pass to symbols. Its odd evaluation contributes one determinant. The operation intertwines contractions by translation invariance and DB, Section 4. Multiply by the old active factors and move the $n$ spectator markers to the front with the tensor signs. Every marker must receive at least one letter. Hence the new site $0$ has size at most $q-p$, and each other insertion site has size at most
$$
                H+\lceil q/p\rceil<\min(q-p,T)
$$
by $p(a-p)\ge2(a-2)\ge q$ and (1). At size $q-p$ all $p$ old markers must have size $H$ and each receives one letter, becoming small. The coefficient of $z_0^{q-p}\prod_i z_i$ is $(-1)^p\prod_i b_i\ne0$. Reading the new site with $u$ and omitted set of $p$ letters of $V$ therefore gives the literal alternating coproduct of these letters, wedging one into each marker. This follows by polarizing the odd evaluation of a scalar power as in MR, Section 4.1.

After this insertion, keeping the $n$ other markers as spectators and multiplying by the active symbols, the multiset of $u$ sizes strictly above $s$ is at most $P^+$. If the original active multiset was $P'$ then it was at most $P$. The insertion can append at most one occurrence of $q-p$, with no other new sizes above $s$ in that case. If that maximum is missed, every appended size is strictly smaller than $q-p$ even if there are several smaller occurrences because the markers themselves contained $u$. Thus equality requires $P'=P$ and precisely the literal reading at the new site. Restricting to entries at least $T$ gives the upper bound $Q$, where equality need not impose the literal reading if $q-p<T$.

The literal reading at $P^+$ is injective. Indeed the new site is determined by its size and $u$ because of (6). The projection of the coproduct onto $p$ size-$H$ markers is injective. Every monomial has at least $j_0-B\ge p$ such markers, and with $m_0$ of them multiplication back after projection multiplies by $\binom{m_0}{p}$.

Fix the spectator marker tensor coordinates and the old active monomial on all sites larger than $s$. They are unchanged. Take a supporting monomial in the remaining $p$ markers and old small variables. Their total number of letters outside $A_0$ is at most
$$
                   B+(a-r-j_0)\le a-p
$$
by $n\ge B$. Choose $p$ different letters of $V$ avoiding all of them. After literal wedging the resulting small variables with a tag are distinct from one another and all old small variables. All must be inserted in any contribution, since each of the $p$ tags must be supplied and each inserted site takes exactly one. Removing the tags recovers the markers. The labelled assignments reinforce since the alternating tag character changes the marker site character to the small-site character under exterior multiplication. Equivalently the scalar prefix already has the required symmetry on these positions. This proves injectivity for the chosen data, with no condition on the number of large active sites.

## 5. A common insertion for $n\ge2$

The constructions for $\mathcal J_1$ and $\mathcal J_2$ use separate target spaces. We describe their insertions in parallel. In each case $w$ determinants are still to be added on $w$ new positions, the **cores**. The $n$ markers are placed on $n$ further positions, the **satellites**. We specify the maximum degrees on the cores by listing their omissions from $q$.

For $\mathcal J_1$, at each grouping of Section 3.2 filter first by the greatest degree in the filtration counting sizes $q-R$ in the coefficient of $\overline A$. There take the greatest multiset $Q$ of sizes $\ge T$ of **unreserved** symbols containing $u$. This is well defined in the graded algebra of the appendix, equation (A3). We have $|Q|\le W-w$. For $\mathcal J_2$ use $Q$ of Section 4, with no reserved sizes. In both cases the section chosen before insertion uses the full joint tensors.

### 5.1. A fresh primary size

Write $Q=Q_>\sqcup Q_\le$ by comparison with $q-D_0$. The primary omission $D$ is chosen by a matching
$$
     (\eta,Q_\le)\longmapsto Q_\le\sqcup\{q-D\},\qquad
                    q-D\notin Q_\le .                              \tag{7}
$$
For $\mathcal J_1$ let $\eta=\iota$ and take the first $2U-1$ integers from $D_0$ of parity $\iota$. For $\mathcal J_2$ let $\eta$ specify bounded or split, and use the first $2U-1$ integers from $D_0$ congruent respectively to $0$ or $2$ modulo four. In either matching $D_0\le D<D_0+8U$. Each left degree is at least $2U-1-|Q_\le|\ge U$, while each right degree is at most $U$ since deletion determines $\eta$ by the residue. Thus Hall's condition holds. Use one matching per target for all other parameters.

For the $w-1$ secondary cores use omissions $R_1=R+2$ and $R_2=R+4$. In $\mathcal J_1$ use multiplicities $w-w_0$ and $w_0-1$, respectively. In $\mathcal J_2$ use only $R_1$. Denote all omissions including the primary by $D_c$ and write $L=\sum_c D_c$. Then
$$
       R<R_i<D_0,\qquad L\le D_0+8U+U(R+4)=D_*.
$$
Our upper bound for the output multiset of unreserved sizes $\ge T$ containing $u$ is
$$
                Q^+= Q\sqcup\{q-D_c:1\le c\le w\}.                 \tag{8}
$$
Its entries at most $q-D_0$ determine (7), so the primary site will be distinguished. Old sites of the secondary sizes are allowed.

### 5.2. The polynomial and its coefficient at the caps

Use columns $x_c$ at the cores and $y_i$ at the satellites, of height $w$ in ordinary letters. Put $\bar y=n^{-1}\sum_i y_i$. For a direction $c'_i$ of sum zero with nonzero coordinates take
$$
  \Delta_i=\det(x_1-y_i,\ldots,x_w-y_i),\qquad
  \Theta_c=\det(x_1-\bar y,\ldots,\textstyle\sum_i c'_i y_i,\ldots,x_w-\bar y),
$$
with the direction replacing column $c$. Use the translation-invariant prefix
$$
 \left(\underset{\pi\in S_n}{\operatorname{avg}}
             \prod_i\Delta_i^{b_{\pi(i)}}\right)
             \prod_c\Theta_c^{D_c},\qquad \sum_i b_i=q-L ,          \tag{9}
$$
with the $b_i$ as equal as possible. Section 7 specifies the directions. This has type $(q^w)$. Evaluate in odd letters, multiply on the left of the labelled marker tensor and apply the site character, threshold and symbol conversion. Use the concatenated conversion of DB, Section 4. Passing contractions across the prefix gives $(-1)^{wq}$, exactly cancelling the change of conversion sign. This is an even intertwiner on symbols after the weight shift. Multiply by the active coefficient, in the quotient when relevant.

The core caps are $q-D_c$. Each satellite has degree at most
$$
              \lceil(q-L)/n\rceil+L+H\le q/2+D_*/2+s<T.
$$
Indeed a determinant $\Delta_i$ is linear or constant in $y_i$, since two copies in its columns give zero. No inserted site can be full or have size $q-R$. For $\mathcal J_1$ the filtration by that size cannot increase. At its leading degree, or directly for $\mathcal J_2$, (8) is an upper bound. Equality requires the incoming multiset $Q$ and $u$ on each core at its cap. This follows by sorted comparison, since only cores can contribute new entries and each loss strictly decreases their multiset.

At the caps the first factor of (9) becomes $\det(x_1,\ldots,x_w)^{q-L}$. Each remaining minor uses the indicated replacement direction with the other columns $x_c$. On the span $M$ of the cores and this one direction,
$$
         \operatorname{Sym}^q(\Lambda^w M)=\mathbf S_{(q^w)}M
$$
by $\dim M=w+1$. Hence ordinary symmetric polarization of the minors computes the odd evaluation there, as in MR, Section 4.2. At each letter the prefix uses either all cores or all but one and the common direction. In particular the omission sets on the cores must be pairwise disjoint. For prescribed such sets with union $C_{\rm all}$ the operation left on the labelled markers is
$$
             \prod_{x\in C_{\rm all}}
                       \left(\sum_i c'_i e_{x,i}\right),             \tag{10}
$$
by exterior multiplication, followed by the projections and multiplications above. Each omitted letter forces the corresponding replacement. The normalization is nonzero and independent of the direction. Permuting equal-cap cores gives sign to the power $q$ in (9), so their assignments reinforce. These cores have even omission size and commute as symbols. The only possible odd core is the uniquely distinguished primary.

## 6. Recovering repeated secondary sizes

### 6.1. Selecting a coefficient

Consider a putative nonzero relation separately in either target. For $\mathcal J_1$ first take the greatest input filtration degree counting sizes $q-R$. Now take the greatest nominal multiset (8) among nonzero inputs. In evaluating that component we may retain just the incoming $Q$ in each input. The equality condition on (8) justifies this even for the split family with $q-p<T$.

For $\mathcal J_2$ group together at this stage all tensors just before (9) with the same $n,w$ and retained multiset. These include the separate insertion and active product in the split case. The matching identifies the family. The value $w$ then determines $r$, and deleting the known secondary copies and primary recovers $Q$. At least one of the grouped tensors is nonzero. Indeed in the bounded case $n=j_0$, and taking the greatest original $P$ in a group recovers its leading input. In the split case take the greatest $P^+$ of (6) in a group. That component was retained by the definition of $Q$. It determines the original key at fixed $r,n$ and is injective by Section 4.1. This explains the order of the two matchings.

For $\mathcal J_1$ the corresponding groups are specified by the lists in Section 3.2 and $\iota$, with $Q$ recovered from those data and (8). Their retained coefficients are nonzero on nonzero leading inputs. Take the least count of reserved satellite variables, of sizes $lR+d$ for $1\le l\le W$, $0\le d\le H$. An insertion cannot decrease that count in (A3). Reading at this count excludes any newly inserted reserved variable. Separate a weight basis on the reserved quotient. The remaining old symbols form free monomials, just as for $\mathcal J_2$.

In these retained data take the least sum of omissions of $A_0$ on the old symbols containing $u$ at the two secondary sizes. At this minimum take the greatest $n$, then the greatest $w$. Choose a supporting labelled marker tuple $I_1,\ldots,I_n$ at these values with old free monomial $L_0$, writing $d_i=|I_i|$. Old free factors number at most $a$. The total omission count on them and the markers is at most $B$ since reserved spectator variables can only use part of the budget. This also holds after the separate insertion because it adds one site and one determinant.

### 6.2. Choosing the omitted letters

Let $O$ be the union in $V$ of the omissions on the old $u$ sites of the secondary sizes. Choose pairwise disjoint secondary omission sets $S_c\subset V$ of the prescribed sizes avoiding $O$ and every $I_i$. Write $S'$ for their union. Here $|O|+|S'|\le2U(R+4)$, while all the $I_i$ contain at most $B$ letters of $V$ in total. These choices are possible by (1). We will put every letter of $S'$ at the first satellite.

The primary omission set $C\subset V$ is partitioned into disjoint words $C_i$ of lengths $l_i$, totaling $D$. These words will avoid $S'\cup O$ and every $I_i$.

* For $\mathcal J_1$ start with $l_i^0=2+H-d_i$ for $i\ne1$, and choose $l_1^0$ to make the total $D-RK$. Use all
$$
                 l_i=l_i^0+R f_i,\qquad \sum f_i=K,\quad f_i\ge0      \tag{11}
$$
with integer entries. The other baselines total at most $2(B+U)+B$, so $l_1^0\ge B+UR+2U>WR+H$. At the nonpadding positions the resulting sizes are $H+2+R f_i$ with $H<H+2<R$. Therefore all the readings avoid the reserved satellite intervals, also at the first position where $S'$ is added.
* For $\mathcal J_2$ take even $l_i\ge\max(2,s-d_i)$ of total $D$. The smallest such sizes total at most $2n+B\le2J_*+B<D_0$ by the omission bound.

All words have at least two letters and the satellites reach threshold. To choose their letters, for each old free factor missing $h$ letters of $A_0$ forbid up to $h$ of its letters outside $A_0\cup O\cup S'$, taking that many if possible, with $u$ first if present. If at least two remain select one edge between two remaining letters. An edge with an unavailable endpoint is already avoided. The individual exclusions and the marker letters together cost at most $B$ letters of $V$. Thus the graph on allowed letters has at most $a$ edges and at least
$$
         N'\ge a-B-2U(R+4)\ge q-D_*\ge4q/5
$$
vertices. It has an independent set of size at least
$$
          (N')^2/(N'+2a)\ge16q/75>D_* ,
$$
by taking vertices earlier than all their neighbors in a random order and applying Cauchy–Schwarz. Fix $D$ letters of this set as $C$. Use that same union for every test in (11), changing only its partition into words.

### 6.3. Forcing the cores and the satellites

Read the following free monomial at the chosen spectator coefficient, using $c$ just for the secondary sites here. It is
$$
 L_0\ u_{[q]\setminus C}\prod_c u_{[q]\setminus S_c}
          \prod_i u_{I_i\cup C_i\cup S'_i},\qquad
        S'_i=\begin{cases}S'& i=1,\\ \varnothing& i\ne 1.\end{cases}       \tag{12}
$$
The new cores are distinct from one another and from the old ones by the matching and the choice outside $O$. The satellite words make the displayed satellites distinct. The argument below that each old low factor can receive at most one primary letter also shows that none equals a displayed satellite. Thus (12) is nonzero even for exterior factors.

In any competitor at (12) the primary site is forced by the matching. Each secondary core must be one of the old or new $u$ sites at a secondary size. In fact each chosen secondary site contains every $A_0$ letter. Indeed all prescribed secondary sites do so, and the old secondary $A_0$ omissions in a competing input are exactly those in the displayed multiset minus those on its chosen cores. Any loss would contradict the selected minimum of the old secondary omissions. Every competing secondary omission set is consequently a subset of $O\cup S'$.

At all core maxima the common-direction calculation of Section 5.2 applies. In particular no chosen core omissions can overlap in a nonzero contribution. Each letter occupies either all cores, or all but one plus a satellite, since the directions span dimension $w'+1$ at a competing core count $w'$. Every primary letter of $C$ must therefore appear once as an inserted satellite letter. A reassigned factor of $L_0$ can receive at most one such letter. Indeed if there were two or more available after its $h$ exclusions, the forbidden letters and the additional unselected edge endpoint require at least $h+1$ old marker letters outside $A_0$. None of these is a secondary letter by the exclusions of $O\cup S'$. All $A_0$ letters must also come from the old marker, a contradiction. Otherwise the factor contains at most one primary letter.

All $n$ displayed satellites are therefore forced. A missing satellite would displace at least two primary letters onto the at most one available reassigned site per loss, by maximality of $n$. In particular the entire displayed padding site is an inserted satellite.

Every prescribed secondary core must now be inserted. If one were omitted, its whole $S_c$ lies on the displayed padding satellite but is disjoint from the primary omissions, all other $S_{c'}$, and every possible old secondary omission. Hence all of $S_c$ would have to come from the padding marker itself, impossible since $|S_c|>H$. At this $n$ no competitor has more cores by the greatest-$w$ choice. Thus the core list is exact, and in $\mathcal J_1$ its two secondary multiplicities recover $w_0$. Now the old free monomial is unchanged. The prescribed primary and secondary tags occur on just their indicated satellites within the satellite list, so removing them recovers every $I_i$.

## 7. Separating the assignments of the markers

At $\mathcal J_2$ use $c'=(n-1,-1,\ldots,-1)$ in (9). All $n$ markers have their common site character. Summing over assignments in the projection gives the chosen coefficient up to a nonzero scalar and the factor
$$
                  \sum_{\sigma\in S_n}\prod_i(c'_{\sigma(i)})^{l_i+|S'_i|}.
$$
This is positive since all exponents are even. This contradicts the relation in this target.

At $\mathcal J_1$ with $n=2$ use $(1,-1)$. Now $w,w_0$ are known. Either there are two root positions, or there is one root and one auxiliary marker of level $w-w_0$. Since $L\equiv\iota\bmod 2$, interchanging the two satellites multiplies the prefix at (10) by $(-1)^\iota$. This gives exactly the required character with the prescribed marker summand. Thus the two assignments reinforce.

Finally suppose $n\ge3$ in $\mathcal J_1$. Choose one root position as anchor. Give the other root positions level $\alpha_i=0$ and each auxiliary position its own positive level $\alpha_i$. The sum of these nonanchor levels is $\ell=w-w_0\le W-1$. For an integer $b_*>n$ use the directions
$$
       c'_i=b_*^{\alpha_i}\quad (i\ne h),\qquad
                    c'_h=-\sum_{i\ne h} b_*^{\alpha_i}
$$
with anchor $h$, before assigning the labelled inputs to the order in (12).

For all (11) the equations at (12), after removing common nonzero scalars, are
$$
       \sum_{\text{groupings and assignments}}
                    \left(\prod_i t_i^{f_i}\right) Z_{\rm assignment}=0,
                    \qquad t_i=(c'_{\sigma(i)})^R .                  \tag{13}
$$
Here $\sigma$ records the assignment. The coefficients include the ordered marker coordinates and the nonzero baseline powers $(c'_{\sigma(i)})^{l_i^0+|S'_i|}$. To see their independence of the tested composition, transport each site permutation through (10) to the marker tensor and to the direction before placing the words. The site character and labelled exterior signs on the input are then included in the assigned coordinate. Exterior multiplication by the ordered words on the left and reordering the output has a common sign for the fixed ordered tuple, independent of the assignment. Normalizations from the specified cores are also common. This is the same convention used for the two preceding character calculations.

The equations test all homogeneous polynomials of degree $K$ on the $t_i$. Prescribe the anchor position $h$ of a nonzero assigned coefficient. For two distinct positions $y,z\ne h$ use the product
$$
           \prod_{i\in\{y,z\}}\ \prod_{d=-\ell}^{\ell}
                           (t_i-b_*^{Rd} t_h).
$$
If the anchor is elsewhere, at least one of $y,z$ is also a nonanchor together with $h$, and the product vanishes. If the anchor is at $h$, its absolute direction is strictly between $b_*^{\max\alpha_i}$ and $b_*^{1+\max\alpha_i}$ since $2\le n-1<b_*$. Thus the product is nonzero.

With this anchor, the nonanchor level vector determines the grouping and assignments up to permutations of the other roots and of equal-level auxiliary markers. Those permutations reinforce by their marker characters. The degree-$\ell$ monomials with exponent vectors $\eta$ among these level vectors give the matrix
$$
                   G_{\alpha,\eta}=b_*^{R\langle\alpha,\eta\rangle}.
$$
It is strictly positive definite. For $c=R\log b_*>0$ and any scalar family $z_\alpha$ one has
$$
     z^*Gz=\sum_{d\ge0}\frac{c^d}{d!}
                    \left\|\sum_\alpha z_\alpha\alpha^{\otimes d}\right\|^2 .
$$
Vanishing implies vanishing of all polynomial moments, and polynomials separate a finite set of distinct points by products of affine linear factors. This includes the singleton case $\ell=0$.

Multiply these monomials by the anchor test and the same power of $t_h$ to reach degree $K$, possible since $4\ell+2+\ell\le5U$. This multiplies the rows of the matrix on the desired assignments by nonzero scalars. Thus (13) forces the chosen coefficient to vanish, the final contradiction.

The quotient readings are therefore independent and lift as in Section 3.2. The readings for $\mathcal J_2$ land in its full-symbol derivative kernel, since neither the stripped coefficients nor the insertions use $Z$. Together with Section 2 and (5), rank–nullity at the indicated surjections proves (2). $\square$
