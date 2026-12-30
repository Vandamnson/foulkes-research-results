# Two extra sites suffice for the unrestricted source at full height

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## 1. Statement

Let $\mu$ be a partition with $a-1$ positive parts. Put
$$
 q=\mu_1=a+s,\qquad s\ge2,\qquad H=s-1,\qquad
 S=\sum_{i=1}^{a-1}(\mu_i-a-1)_+,\qquad B=H+S .
$$
Write $\lambda(N)=(N-|\mu|,\mu)$ whenever this is a partition. In particular $B\ge2H\ge2$ and $s\le B$.

**Theorem (proposed).** Suppose $a\ge \max(3B,2B+22)$. For every $b\ge a+2$ we have
$$
\begin{aligned}
 [s_{\lambda(ab)}]h_a[h_b]
 &\ \le\ [s_{\lambda(aq)}]h_a[h_q]\\
 &\ \le\ [s_{\lambda(a(a+2))}]h_{a+2}[h_a]\\
 &\ \le\ [s_{\lambda(ab)}]h_b[h_a].
\end{aligned}                                                       \tag{1}
$$
For $b=a+1$ the ordinary comparison of the first and last expressions holds under the separate hypothesis $a\ge4S+18$ whenever $\lambda(ab)$ is a partition.

In particular $a\ge\max(3B,2B+22,4S+18)$ gives the ordinary comparison for all gaps at full height without counting the parts equal to $a+1$. When $\mu_2\le a+1$ it suffices that $\max(6(s-1),4(s-1)+22)\le a$. The middle inequality of (1) compares a stabilized source with one target at gap two, even for $q>a+2$. The unrestricted Foulkes conjecture remains open here.

Indeed
$$
  a(a+v)-|\mu|-q=a(v-1)-B+\sum_{i=1}^{a-1}(a+1-\mu_i)_+ .
$$
This is positive for $v\ge2$ in our range, so all the labels in (1) exist. The separate adjacent claim is [Adjacent powers](../adjacent-all-levels/Proof.md). We prove (1) below.

## 2. Reducing to a single comparison of vector spaces

We use [One excess box, Sections A–D](../one-over/Proof.md), abbreviated OE, and [Direct blocks, Sections 2–4](../ordered-blocks/Direct-blocks.md), abbreviated DB. Put
$$
             \rho=(q-\mu_{a-1},\ldots,q-\mu_1),\qquad
             \delta=(1^q).
$$
A prime denotes partition transposition. Work on the odd alphabet $E$ of dimension $q$, with last letter $u$. In the notation of OE, Section C, a variable $u_I$ is a site with the exterior letters of $I$ in increasing order, of size $|I|$ and parity $q+|I|$ modulo two. Site products are supercommutative. A contraction deletes one specified letter with the exterior sign, obeying the odd derivation rule. At threshold $t$ only sizes at least $t$ are allowed and contraction below this size is discarded. A joint invariant is killed by every simultaneous contraction. Equivalently one may use labelled exterior sites projected to site character $\operatorname{sgn}^q$, with the sign convention of OE.

Let $\mathcal U$ be the highest space of type $\rho'$ among joint invariants at threshold zero on $a$ sites. Let $\mathcal J_v$ be the highest space of type $\rho'+v\delta$ at threshold $s$ on $a+v$ sites, again in joint invariants. Then
$$
 \dim\mathcal U=[s_{\lambda(aq)}]h_a[h_q],\qquad
 \dim\mathcal J_v=[s_{\lambda(a(a+v))}]h_{a+v}[h_a]\quad(v\ge2).
$$
These are the complement and transposition rules of OE. In ordinary letters the first type is $\rho$ and the second is $(q^v,\rho)$, of lengths less than their site counts. In the first expression of (1) the source has threshold $\max(0,q-b)$. The unrestricted space projects onto this one, by OE, Section B, since
$$
           |\rho|=(a-1)q-|\mu|\ge a\max(0,q-b).
$$
For $q>b$ this follows from dominance of $\lambda(ab)$. For $b\ge q$ the threshold is zero, equivalently the original degree caps are automatic since the first part of the tail is $q$. Thus the middle source multiplicity has stabilized. This proves the first inequality.

Write $Z=u_{[q]}$ for the even full variable. The full-site derivative
$$
             \partial_Z:\mathcal J_{v+1}\longrightarrow\mathcal J_v
$$
is onto for $v\ge0$. Indeed this is the integration argument of OE, Section D, whenever $|\rho|+vq\ge(a+v)s$, using the length bound above. Otherwise $\mathcal J_v=0$. This proves the last inequality of (1). It suffices to prove $\dim\mathcal U\le\dim\mathcal J_2$.

### Marker count

Write $E=A\oplus V\oplus\mathbb C u$, with $A$ spanned by the first $H$ letters, $\dim V=a$. In type $\rho'$ a highest vector uses no $u$ since $\rho'_q=0$. The number of occurrences of $A$ is $(a-1)H-S$. Thus on the $a$ sites the total number of omissions of $A$ is exactly $B$.

Call the sites of sizes below $s$ markers, with those of size $H$ called ordinary markers. The remaining sites are active, with size $s$ called small. Filter $\mathcal U$ by the least number $j$ of markers. At that count a leading tensor has $j$ markers with full contractions down to zero and $a-j$ active sites with threshold-$s$ contractions. It is killed by the tensor sum of these contractions. Indeed a contraction crossing below $s$ on an active site increases the count and is the only operation that changes it.

Let $\mathcal F_j$ be the space of all such tensors of highest type $\rho'$ satisfying the tensor sum equation. We have
$$
        \dim\mathcal U\le\sum_{j=0}^{a}\dim\mathcal F_j,\qquad
                  \mathcal F_0=\mathcal J_0 .
$$
We will supply $\mathcal F_1$ in the kernel of $\partial_Z$ on $\mathcal J_1$, and all $\mathcal F_j$, $j\ge2$, jointly in its kernel on $\mathcal J_2$. Surjectivity of the two derivatives then proves (1). The mixed contraction equation works also with only small active sites or no active sites at all.

## 3. A statistic for the marker sizes

On a marker tuple $I_1,\ldots,I_j$ put
$$
 \beta_i=H-|I_i|,\quad \beta=\sum_i\beta_i,\quad
 \gamma=\sum_i\lfloor\beta_i/2\rfloor,\quad z=j+\gamma,\quad
 t=\#\{i:\beta_i>0\}.
$$
If a marker misses $h_i$ letters of $A$, then it uses $h_i-\beta_i$ letters of $V$. Consequently
$$
    2\gamma\le\beta\le B,\qquad
    z=j-t+\sum_{\beta_i>0}(1+\lfloor\beta_i/2\rfloor)\le j-t+\beta .      \tag{2}
$$
Each marker can be raised to threshold or higher using $2+2\lfloor\beta_i/2\rfloor$ letters. This is the smallest positive even number of letters that suffices. Thus $2z$ is the total for these choices.

Let $w$ count the active sites of size above $s$. For each $j\ge2$ filter $\mathcal F_j$ by the least occurring tuple
$$
                         (\beta,t,\gamma,w)
$$
in lexicographic order. Take linear complements of successive subspaces. Every nonzero vector of a complement has a nonzero part at its assigned tuple. In particular no term has deficiency below the assigned $\beta$. We will use the tuple to select an insertion and to read a coefficient. We apply the insertion to the entire vector. Projecting to one tuple during the construction could destroy the contraction equation.

Put $n_0=\max(t,4)$. Use the following rules.

* If $j+\beta+w\le B$ or $j\le n_0$, keep the markers together, put $n=j$, and use Section 5.
* Otherwise let $p$ be the greatest odd integer at most $j-n_0$. Split into groups of $p$ and $n=j-p$ as in Section 6. Thus $n=n_0$ or $n_0+1$. The first reading tags $p$ ordinary markers singly. The remaining $n$ markers use the direct test below.

In both cases the direct test on the selected tuple uses $D=2(n+\gamma)$ letters. The number of ordinary markers in it is $Q=n-t$. We have $Q\le5$ unless the markers are kept together with $j+\beta+w\le B$.

### Conventions for the insertions

Use ordinary translation-invariant polynomials of type $(q^v)$ for $v=1,2$ on the marker positions and $v$ new positions, symmetric on the marker positions. We call such a polynomial a prefix. Its odd evaluation has type $\det^v$ on $E$. Place this exterior tensor on the left of the labelled markers, project the positions to character $\operatorname{sgn}^q$ and threshold $s$, then pass to symbols. For a scalar power $(\sum_i b_i x_i)^q$ the odd tensor is
$$
                  \prod_{y=1}^q\left(\sum_i b_i e_{y,i}\right)
$$
where $e_{y,i}$ denotes letter $y$ at position $i$. Products of linear forms are treated by polarization. We detail the two-row evaluation in Section 5.

As in DB, Section 4, translation invariance kills the prefix under simultaneous contractions. Passing through it gives sign $(-1)^{vq}$, canceled by the change of the labelled-to-symbol conversion sign on adding $v$ sites. Threshold projection commutes with contractions to that threshold. The insertion on symbols is even and intertwines the contractions. Multiplication by the active coefficients therefore gives joint invariants of the required shifted type. We also use the two-site operation of DB, Section 3, on a single marker.

## 4. A direct coefficient test

Fix a homogeneous symmetric polynomial $P$ of degree $D$ in the $n$ marker positions. For a set $C\subset V$ of $D$ omitted letters, the reading on a labelled tensor $G$ is
$$
 P(x)=(\textstyle\sum_i c_i x_i)^D
     \quad\longmapsto\quad
 \mathcal R_{P,C}(G)=
       \left[\prod_{y\in C}\left(\sum_{i=1}^n c_i e_{y,i}\right)\right]G       \tag{3}
$$
extended linearly from pure powers, before requiring symmetry of $P$. This is well defined by polarization. Use a fixed order on the letters, project the $n$ positions to threshold $s$, pass to symbols and multiply by the remaining old factors. When the group was split, all factors from the first group except its distinguished site are included among those remaining factors. Each has become a small site by one tag from $V$. In particular all $A$ intersections are unchanged.

Consider a nonzero coefficient at a monomial $L$ of the remaining $a-n$ factors, and at an ordered tuple $I_1,\ldots,I_n$ of the markers. No $u$ occurs here. There are at most $a-j$ nonsmall factors in $L$, and the total number of omissions of $A$ across $L$ and the markers is $B$. All originally deficient markers are among these $n$, so their total deficiency is still $\beta$.

### Choosing the letters

In a relation at a fixed pair of sizes, choose a smallest assigned $\beta$, then greatest $j$ among those at this $\beta$, then the least remaining tuple at that $j$. We arrange that the sizes fix $p$, with $p=0$ when the markers are kept together. Consequently every competing term has deficiency at least $\beta$, and at equality there are at most $n$ markers in its direct test.

For our chosen tuple put $w_i=2+2\lfloor\beta_i/2\rfloor$ on the $n$ markers numbered from $1$ to $n$. Then $\sum_i w_i=D$ and $|I_i|+w_i\ge s$. At fixed $(n,D)$ we use the same polynomial $P$ throughout. It will have nonzero coefficient at this multidegree. We seek disjoint subsets $C_i\subset V$ of sizes $w_i$, avoiding every $I_i$, and take $C=\bigcup_i C_i$.

For each site $b$ of $L$ let $h_b$ be its number of omissions of $A$ and $X_b$ its letters of $V$. Forbid the $V$ letters of the $I_i$ and also $h_b$ letters of $X_b$ for each $b$. The latter is possible since $|X_b|\ge h_b+1$. This costs at most $B-\beta$ letters by the count preceding (2). There remain at least
$$
                             N=a-B+\beta
$$
letters. This suffices for $D$. Indeed when $j+\beta+w\le B$ and the group is kept together we have $D\le2B$. Otherwise $n\le t+1$ or $n\le5$. In the first case $D\le2\beta+2$ by (2), and in the second case $D\le B+10$.

First choose the pairs $C_i$ of the $Q$ ordinary markers. For each site $b$ where at least two letters of $X_b$ remain after its own exclusions choose one edge between two of those letters. Small sites contribute no edge. We want an independent set of $2Q$ allowed letters.

* At $j+\beta+w\le B$ with $n=j$, deleting one endpoint per edge leaves at least $N-w\ge2j$ letters since $w\le B-j-\beta$ and $a\ge3B$.
* Otherwise $Q\le5$. A graph on $N'$ vertices with $m'$ edges has an independent set of size at least $(2N'-m')/3$. In a random order keep each vertex preceding all its neighbors. The probability at degree $d$ is $1/(d+1)\ge(4-d)/6$ by $(d-1)(d-2)\ge0$ for integers. After forbidden vertices are deleted our lower bound is
$$
                  \frac{2N-(a-j)}3\ge\frac{22+j}3>2Q-1 .            \tag{4}
$$
Here $j\ge2$, and $Q=5$ requires a split with $j\ge6$.

Choose the $Q$ pairs inside this independent set. Fill the other $C_i$ from any remaining allowed letters. Only the pairs on ordinary markers need the independence condition.

### Reading the coefficient

Read the monomial
$$
                            L\prod_i u_{I_i\cup C_i}.               \tag{5}
$$
The prescribed new sites are distinct since the $C_i$ avoid all marker data. They are also distinct from every factor of $L$. In fact a site $b$ of $L$ used as an inserted site must receive its $A$ letters and the $h_b$ forbidden letters of $X_b$ from the old marker. These total $H$, so the marker must be ordinary. An ordinary marker prescribed above would supply exactly the forbidden and $A$ letters, leaving a pair from the independent set as all remaining letters of $X_b$. This contradicts the edge choice. Thus (5) is nonzero also for exterior variables.

In any contribution to (5), a prescribed site used as an insertion must receive all of $I_i$ from its old marker because these letters are outside $C$. Its original deficiency is therefore at most $\beta_i$. A reassigned site of $L$ comes from an ordinary marker, as just seen. Thus the total deficiency is at most $\beta$. Equality is required by the choice of reading. In particular every prescribed deficient site is inserted, with exactly its original marker data. The same is true of any retained prescribed ordinary site. All the letters of their $C_i$ are forced on these sites.

There are at most $n$ inserted sites at equality. If $r$ ordinary prescribed sites are missed, the remaining $2r$ letters belong to the independent set. No reassigned site of $L$ can consume two or more of them. Indeed the $H$ compulsory old letters leave every other letter of $X_b$ to be supplied by these pairs. If two or more such letters remain, their selected edge contradicts independence. As at most $r$ reassigned sites are available, this forces $r=0$.

Hence the whole tuple, the entire monomial $L$ and the number $n$ are forced. In (3) the ordered assignment has coefficient equal to its old coefficient times a fixed sign and a nonzero normalization times
$$
       \frac{[x_1^{w_1}\cdots x_n^{w_n}]P}{\binom D{w_1,\ldots,w_n}} .        \tag{6}
$$
This follows first for pure powers and then by linearity. Reordering into sites depends on the forced assignment and the old data. The sum over assignments differing by a permutation of the prescribed sites reinforces because $P$ is symmetric and the labelled tensor has the required character. This proves the direct test.

### One marker

Apply the generator $Q_1$ of DB, Section 3, to $\mathcal F_1$. On two sites take the odd evaluation of the $q$th power of their difference and lift the old marker to their mean. Every old marker letter fills both sites and every other letter fills one. The two choices of site order reinforce under projection to character $\operatorname{sgn}^q$. The construction intertwines contractions. A full site would leave the other below threshold.

Read the site containing $u$ at size $q-B$ with omitted set $C\subset V$ of size $B$. The other site is $I_1\cup C$ for $I_1$ disjoint from $C$, and the contribution is zero otherwise. This is (3) for one position up to sign and nonzero normalization. The two pieces of a marker letter are obtained by wedging its difference with its mean. Here $B\ge s,2$ independently of the earlier parity rule.

Take a coefficient of least deficiency. Use the same exclusions as before and select any $B$ allowed letters except for the sets $X_b$ minus their own forbidden $h_b$ letters at sites having exactly $B$ letters remaining. There are at most $a-1$ such sets, while $\binom{a-B}B>a-1$ by $a\ge3B$, $B\ge2$, $a\ge26$. Thus no old site can supply the second site in the insertion, as it would have to take all $B$ letters. The argument at (5) now injects $\mathcal F_1$ into the required kernel.

## 5. Polynomials with controlled degrees

We construct the polynomial $P$ in (3) at a given $(n,D)$, $n\ge2$. We use all positive even profiles $w_i$ summing to $D$ with $w_i\le H+2$. This includes the profiles required by Section 4. Put
$$
             M=\max\left\{H+2,\ 2\left\lceil
                      \frac{D}{2\lfloor n/2\rfloor}\right\rceil\right\}.
$$
We will have degree at most $M$ at each position and also the trivial bound $D$.

Divide the positions into two classes as equally as possible. For a given profile send $w_i/2$ directed edges from each vertex $i$ to vertices of the opposite class, allowing repetitions. Each receiving vertex $k$ has capacity $\lfloor(M-w_k)/2\rfloor$. This is feasible. The largest even integer at most $M$ multiplied by either class size is at least $D$. Hence the total receiving capacity on either side covers the opposite demand, and every edge between the two sides is available.

For each directed edge $i\to k$ take the factor $(x_i-x_k)^2$. Their product has degree at most $M$ at each vertex. Its coefficient at the chosen profile is positive, since choosing the square at each sender contributes one, and all terms giving even degrees throughout have positive signs. Indeed orient every square from the same side and count the total degree on the other side. Average over all position permutations and sum over the profiles to obtain $P$. It is symmetric and translation invariant. Every required coefficient is positive, also after symmetrization.

### A common size bound

The constructions use $q-D$ further factors with exponents $r_i$ as equal as possible across the $n$ positions. The maximum allowed size for a distinguished site containing $u$ in the direct test is $q-R$, with $R=D$ for one new site. For two new sites the smaller of their two bounds is $q-R$ with $R=D/2+1$. We need all the other sites in this insertion to satisfy
$$
             \lceil(q-D)/n\rceil+M'+H<q-R,\qquad M'=\min(M,D).
$$
Equivalently, we need
$$
               a\ge M'+R+\frac{M'+R-D+H+1}{n-1}.                   \tag{7}
$$
Recall $a\ge\max(3B,2B+22)$, so also $a\ge5B/2+11$. Throughout, $D\le B+2n$ by $2\gamma\le B$.

* At $n=2,3$ the group is kept together. Take $M'=D=2z$, $R=z+1$. The right side of (7) is $3z+1+(z+H+2)/(n-1)$. Since $z\le n+B/2$, this is at most $5B/2+11$ at $n=2$ and $2B+25/2$ at $n=3$.
* For $n\ge4$ bound $R$ by $D$. At $n=4,5$ use $D\le B+10$ and $M\le B/2+7$. The resulting bound is at most $11B/6+59/3$.
* At $n\ge6$ we have either $j+\beta+w\le B$ with $n=j$, or $n\le t+1$. Thus $D\le2B+2$ by (2). Since $\lfloor n/2\rfloor\ge3$ and $2n/\lfloor n/2\rfloor\le14/3$, we have $M\le\max(B/2+2,B/3+20/3)$. The bound in (7) is at most $\max(27B/10+23/5,5B/2+51/5)$. This suffices using $3B$ for the first expression when $B\ge16$, and $2B+22$ otherwise.

### Two sites inserted together

When the markers are kept together use $n=j$, $D=2z$, and two new positions $0,*$ with
$$
                  D_0=z-1,\qquad D_*=z+1 .
$$
Both are positive and they have the same parity. Work on ordinary two-row columns $v_i$, writing $[v,w]$ for a determinant. Use
$$
     \Delta_i=[v_0-v_i,v_*-v_i],\qquad
     \underset{\pi\in S_n}{\operatorname{avg}}\prod_i\Delta_i^{r_{\pi(i)}}
                                                                     \tag{8}
$$
as the first factor of the prefix. Each summand of $P$ has a list of $D$ differences $x_i-x_k$, using every edge twice. For each difference in the list take
$$
         [v_0-v_i,v_i-v_k]\quad\text{or}\quad [v_*-v_i,v_i-v_k].
$$
Average over the choices using the first option $D_*$ times and the second $D_0$ times. Take the same symmetric average and sum as for $P$, and multiply by (8). Every minor uses only differences, and the result is symmetric in the $n$ marker positions. This is a translation-invariant prefix of type $(q,q)$. Each difference uses each of its endpoints at most once in the corresponding minor, since $[v_i,v_i]=0$. Thus (7) applies.

Use the odd evaluation with the old markers as in Section 3. The two new positions have sizes at most $q-D_0$ and $q-D_*$. The two copies of $u$ cannot be on the same exterior site. By (7) at the simultaneous maxima their sites are forced and distinguishable. Every occurrence of $v_0$ and $v_*$ in the minors must be taken. The projection to the site character contributes a common nonzero coset factor there.

Read disjoint sets $C_0,C_*\subset V$ of omitted letters of sizes $D_0,D_*$ on these positions. We show that the reading on the remaining sites is exactly (3) for $C=C_0\sqcup C_*$ up to normalization and sign. Any $C$ of size $D$ allows this split.

At the maxima the assignment average of the last $D$ minors is the symmetric multilinear polarization, in the $D$ directions, of the following expression for a common direction $c$:
$$
         [v_0,v_*]^{q-D}
         [v_0,v_c]^{D_*}[v_*,v_c]^{D_0},\qquad v_c=\sum_i c_i v_i .    \tag{9}
$$
The first factor here comes from (8). This equality holds at the indicated multidegree, where the subtracted $v_i$ in the first entries of the last $D$ minors have disappeared. Thus it suffices to check the reading at the pure power $(\sum_i c_i x_i)^D$.

On the site space odd evaluation is the natural inclusion of the Cartan component of type $(q,q)$ in the tensor product of $q$ bivectors, one per letter, as in DB, Section 5.1. It preserves the distinguished degrees. Formula (9) belongs to the three-dimensional site space $T=\langle e_0,e_*,\sum c_i e_i\rangle$ for nonzero $c$. On this space $\operatorname{Sym}^q(\bigwedge^2 T)=\mathbf S_{(q,q)}T$ by $\bigwedge^2 T\simeq T^*\otimes\det T$. Thus ordinary symmetric polarization of the bivectors is the whole Cartan inclusion here. Its normalization is common by naturality.

Letters outside $C$ must supply $e_0\wedge e_*$. Those in $C_0,C_*$ supply respectively $e_*\wedge(\sum c_i e_i)$ and $e_0\wedge(\sum c_i e_i)$. Their counts agree with (9), giving a nonzero multinomial normalization. Extracting the two distinguished volumes contributes a sign fixed by the ordered split. This leaves exactly the pure-power operation (3). Polarization now proves the assertion for $P$. This step does not assume that arbitrary bivectors in a larger site space are decomposable.

## 6. Two sites inserted separately

In the split case $p$ is odd, $1\le p\le a-4$, $n=j-p\ge4$ and $D=2(n+\gamma)$ is even. Split the marker product by the component of bidegree $(p,n)$ of the coproduct making each marker symbol primitive. Use all marker sizes together. This commutes with the tensor sum of contractions by the signed product rule since contractions are linear on the symbol space. Apply a separate insertion to each group and multiply with the active coefficients.

### The first group

For $p\ge2$ use the scalar prefix
$$
       \underset{\pi\in S_p}{\operatorname{avg}}
                    \prod_{i=1}^p(x_0-x_i)^{r_{\pi(i)}},
$$
where the $r_i$ are as equal as possible with sum $q$. Each marker must receive at least one prefix letter to meet threshold. Thus the new site has size at most $q-p$, while the others have size at most $H+\lceil q/p\rceil<q-p$, since $p(a-p)\ge2(a-2)\ge q$.

Read $u$ at size $q-p$ with an omitted set of $p$ letters in $V$. This requires all $p$ markers to have had size $H$, receiving exactly one letter each. The coefficient of $x_0^{q-p}\prod_i x_i$ is $(-1)^p\prod_i r_i\ne0$. Polarization gives the alternating coproduct of the omitted letters, wedging one into each marker. The resulting small sites multiply the active coefficient. For $p=1$ use $Q_1$ as in Section 4. Its maximum size is $q-1$ by the other site's threshold. Equality forces an ordinary marker, and the same singleton reading results.

### The second group

Use a separate new position, again denoted by $0$ within this group. With $P$ from Section 5 the scalar prefix is
$$
       \left(\underset{\pi\in S_n}{\operatorname{avg}}\prod_i
                 (x_0-x_i)^{r_{\pi(i)}}\right)P(x_1,\ldots,x_n),
$$
where the $r_i$ have sum $q-D$ and are as equal as possible. This is translation invariant and symmetric on the marker positions. The new site has size at most $q-D$ and every other site within this insertion has smaller size by (7). Reading $u$ at size $q-D$ forces the monic $x_0^{q-D}$ term of the first factor. On the omitted letters $C$ the remaining polarized factor gives precisely (3), up to common normalization and sign.

The two sizes at simultaneous maxima are different because $p$ is odd and $D$ is even. The omitted sets of the two readings may overlap since the determinants belong to separate groups. At these sizes we may perform the first reading with the second group's markers as spectators, and then the second reading on the resulting tensor. Indeed one can extract the two distinguished sites from the respective labelled factors before multiplying the other sites. Moving a distinguished site across the remaining factors gives only the tensor product sign, fixed at the selected site counts and degrees. The first group at its reading consists entirely of ordinary markers, and the second group's degrees are recovered by (5).

### Injectivity of the first reading on the chosen tuple

Projection of the coproduct onto $p$ ordinary markers in the first group is injective on the selected part of the input, since $j-t\ge p$. Multiplying back on any monomial returns the scalar $\binom{j-t}p$, with signs from splitting and multiplication canceling. This projection is used only in the reading.

Fix the $n$ spectator markers, the $w$ active symbols of sizes above $s$, and the multiset of intersections with $A$ on the remaining $N'=a-n-w$ positions. The first reading preserves all of these choices. Regard the spectator and nonsmall symbols as coefficient indices. The letter group in the tag argument acts only on the remaining positions, where we may allow the entire coefficient space. If $f$ is the sum of the omission counts $h_i$ of $A$ on these remaining positions, then $f\le B-\beta$ since all original deficiencies occur on spectators. Consequently
$$
                 N'+f-a\le B-\beta-n-w<p                            \tag{10}
$$
by the split rule $j+\beta+w>B$.

Apply the restricted tag argument of [Adjacent powers, Sections 3–4](../adjacent-all-levels/Proof.md#3-freezing-the-first-h-letters). We spell out why the change of site count is harmless. On the remaining positions, a marker has $V$ degree $h_i$, and a small active site has degree $h_i+1$. After tagging they all have degree $h_i+1$. Transposing the $V$ positions including the $p$ tags turns exterior multiplication and coproduct into ordinary multiplication and coproduct. Within each fixed intersection the old characters on marker and small symbols have exponents $a-1$ and $a$. Transposition adds $h_i$ and $h_i+1$ respectively, giving the same exponent $a-1+h_i$ after reduction modulo two. The exponents depend on $q,H$, independently of the spectator count.

On an old irreducible $V$ copy evaluate the transposed symmetric tags on $x^p$ for a fresh ordinary letter $x$, using lower letters for the old type in stable dimension. A nonzero multiplicity vector gives a nonzero polynomial $F$, as the $x$ positions identify the old markers and the stabilizer characters agree. A kernel for the test over every omitted set would contain an irreducible copy killed after tensoring with all tags. Schur–Weyl transposition and specialization back to $V$ preserve the multiplicity maps on exactly the ordinary full types of first part at most $a$. Thus $F$ would have only first parts greater than $a$.

At even $a$ the positions with $h_i=0$ have the alternating character, so contribute at most one column. The remaining positions have degree at most $2f$, giving first part at most $1+2B\le a$. At odd $a$ the singleton positions have the trivial character, so merge into one symmetric position. The total degree is $N'+f$. If it exceeds $a$, the number of required two-letter minors is $N'+f-a<p$ by (10). The chain argument of the cited Section 4 applies verbatim with $p$ tags, since the nonsingleton positions have at least $f$ lower letters and each has at most one $x$. It gives a nonzero pairing with a polynomial having first part at most $a$. This again excludes a kernel, including with no active sites.

Thus some choice of the first omitted set leaves a nonzero tensor at the chosen tuple. No other tuple can disturb this conclusion at the same $j,p$. At this reading the spectator markers determine $\beta,t,\gamma$ and the nonsmall old factors determine $w$. The first group used only ordinary markers and turned them into small sites.

## 7. Combining the readings

Each construction for $j\ge2$ gives an element of $\mathcal J_2$ independent of $Z$. Indeed every new position stays below full size, the other positions of the insertions do also, and the old active factors lack $u$.

In a proposed relation consider the two sites containing $u$. Measure their omissions by subtracting their sizes from $q$, and sort the pair increasingly. Each construction has a nominal pair, given by its simultaneous maxima. The actual pair is componentwise at least the nominal pair after sorting. Equality requires both maxima. Choose the lexicographically least nominal pair with a nonzero initial input. A larger nominal pair cannot contribute at this reading.

The nominal pair in Section 5 is $(z-1,z+1)$, of equal parities. The pair in Section 6 has odd member $p$ and even member $D$. Thus the reading fixes the construction, including $p,D$ in the split case. Choose smallest assigned $\beta$, then greatest $j$ among those at that $\beta$, then the least tuple at that $j$, as in Section 4. Combine all initial inputs on the same complement. The leading component of a nonzero sum on the chosen complement is nonzero by construction. At $n=j$ use this component as it stands. In the split case use Section 6 to obtain a nonzero coefficient with $n=j-p$ markers.

Apply Section 4 to such a coefficient. Its reading forces equality of deficiencies, the full marker count and the entire remaining monomial and marker tuple. These determine the selected tuple of Section 3. Terms from higher tuples of that complement or from other remaining complements cannot alter the coefficient. Formula (6) is nonzero by the choice of $P$. This contradicts the relation and proves joint independence.

Together with the single-marker test and the two full-site derivatives in Section 2 this proves (1). $\square$
