# A linear bound in tail excess and missing rows

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## 1. Result

Let $b>a$, $\lambda\vdash ab$ and $\ell(\lambda)=a-m\ge2$ with $m\ge0$. Define
$$
    q=\lambda_2=a+s,\qquad s\ge2,\qquad H=s-1,\qquad
    B=H+\sum_{i\ge2}(\lambda_i-a-1)_+,\qquad C=B+m+2.
$$

**Theorem (proposed).** The ordinary Foulkes inequality
$$
                     [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
$$
holds under either of the following conditions.

* $q\ge1200C$ and either $a$ is even or $b\ge a+2$.
* $q\ge48000C$.

The second bound is uniform in the gap and parity. In particular, writing $S=\sum_{i\ge2}(\lambda_i-a-1)_+$, a simpler sufficient condition for all $b>a$ is
$$
                           a\ge96000(S+m+1),
$$
since $H\le S$. No constant depends on the number of rows of length $a+1$. In the first bound, for $m\ge1$, the proof gives the full fixed-tail chain of [Lifting and two extra sites](../length-lifting/Proof.md) (LL), equation (2). At odd adjacent powers we use the actual source comparison of [Adjacent powers by number of large sites](../adjacent-layers/Proof.md) (AL). For $m=0$ the ordinary conclusion already follows with smaller constants from [the full-height bound](../sparse-markers/Proof.md). The unrestricted conjecture remains open here.

The earlier sufficient bounds contain a product of the number of missing rows and the excess in the second row. Here we allow both to grow proportionally to $a$ with small absolute constants. For instance take $m=\lfloor a/200000\rfloor$, $\lambda_2=a+1+m$ and all following positive parts equal to $a+1$, with $a-m$ rows in total. The first part is determined by the total size. The uniform condition $q\ge48000C$ applies from $a\ge240000$. Indeed $C=3m+2$ and we need $a\ge143999m+95999$, which follows for $m\ge2$ from $a\ge200000m$ and for $m=1$ from the stated starting value.

### The change in the proof

We replace the regularity and bounded insertion in LL by two uses of the [simultaneous power lemma](Rank.md). First we reserve one set of exterior coordinates to obtain independent linear equations across **all** generator levels. Then we use a second set to distinguish the newly inserted sites. Their symbols can already occur in the old coefficient. We retain these symbols as polynomial variables and work over their fraction field. Two exterior forms of mixed degrees separate the number of new factors and the level of the original markers. This permits using at most a linear total number of letters in the second step.

## 2. The two applications

Assume $m\ge1$. Write $W=m+1$, $U=m+2$. Use the symbols of LL, Section 2, with the same ordered alphabet
$$
           E=A_0\oplus V\oplus\mathbb C u,\qquad \dim A_0=H,\quad\dim V=a .
$$
A symbol $u_I$ has parity $q+|I|$, $Z=u_{[q]}$ is the full symbol, and $\delta=(1^q)$. If $\mu$ is the tail of $\lambda$ padded to $a-1$ parts, put $\rho=(q-\mu_{a-1},\ldots,q-\mu_1)$. We keep the parameters $h$ (upper marker degree) and $J$ (bound used below) separate from $H$. Active symbols have threshold $h+1$, and markers use all degrees from $0$ to $h$. Write $A^\circ$ for the active algebra without $Z$. All inputs used in the insertion have the joint contraction equations on both groups.

Use one of the following sets of parameters.

1. For the fixed-tail chain of LL take $h=H$, $J=C$ and $q\ge1200C$. Use the first allocation of LL at $1\le j_0\le B+1$ for even $a$, or only $j_0=1$ for odd $a$. In the latter case the second allocation supplies $j_0\ge2$. These are the same two allocations as in LL.
2. For odd $a$ and $b=a+1$ take $h=s$, $J=1280C$ and $q\ge48000C$. This is $J=32D$ of AL, with $D=40C$. Use the first allocation at all $1\le j_0\le J$ in place of AL, Section 3. Section 8 below checks the other parts of AL under the stated bound.

In the first allocation the contribution with no markers uses the full-symbol derivative as in LL. For $j_0=1$ use the same telescope LL (5). We justify its recovery and the lifting step in Section 4. Thus we must supply the inputs of LL, Section 3.2, in the quotient there. We recall their structure.

* The $j_0$ original markers form one root group with level $w_0\ge1$. There are $p$ auxiliary single markers, with positive levels $w_l$ in nondecreasing order. Put $n=j_0+p\ge2$ and $w=w_0+\sum_l w_l\le W$. There are $a+1-w-n$ active sites in the quotient. The root and the groups of equal-level auxiliary markers separately have site character $\operatorname{sgn}^q$. At $n=2,p=1$ use the two characters $\operatorname{sgn}^{q+\iota}$, $\iota=0,1$, as separate bounds, taking $\iota=0$ elsewhere.
* The weight after stripping determinant factors is $\rho'-(w-1)\delta$, with $W-w$ copies of $u$. The total omissions of $A_0$ on all the sites are $B$. This includes the application at $h=s$, where the first block of letters still has size $H=s-1$.

In the second allocation keep the greatest exponent $r$ of $Z$ and apply LL, Section 4, including its first matching and the separate insertion on $p$ markers in the split family. The proof of that insertion uses only $p(a-p)\ge q$ and the cap $H+\lceil q/p\rceil<q-p$ for $2\le p\le a-2$, both true here. The old and enlarged profiles in LL (6) use all sizes greater than $s$, with no further cut needed at this step.

At each fixed family, $n,w$, take the image after this step on the entire joint tensors, including the product with the active coefficients. This operation is jointly injective into the direct sum over these groups. Indeed $w=r+2$ in the bounded family and $w=r+1$ in the split family, so $r$ is known. In the split family take the greatest profile $P^+$ from LL (6) among nonzero inputs at fixed $n,w$. It determines the old key at this $r$, with injective reading by LL, Section 4.1. In the bounded family no separate map is needed. We can therefore choose new linear sections on these images. In particular the new site in the split family will be treated as part of the old coefficient from now on.

Now $2\le n\le B+2m+3\le J+U$, $1\le w\le U$, and there are $a+2-w-n$ active sites in $A^\circ$ with no quotient. The markers form one group with character $\operatorname{sgn}^q$. There are $U-w$ copies of $u$ and the total omissions are $B$, since the separate insertion adds one site and one determinant.

In both allocations $n\le J+U$, at most $a$ old active symbols occur, and the remaining task adds $w$ determinants and $w$ sites. We give a simultaneous independence argument within each allocation. They have different target spaces.

## 3. Parameters and blocks of letters

In $V$ take disjoint coordinate spaces $F_0,F_1$ with $F=F_0\oplus F_1$ of dimensions
$$
        f_0=12h+6U+155+\lceil(a+2)/32\rceil,\qquad
        f_1=33h+21U,\qquad f=f_0+f_1 .
$$
Set
$$
 \begin{aligned}
        D_0&=\max(f+1,4J+14U+B), & K&=5U,\\
        D_*&=\max(D_0+8U+f_1,\ f+s+B+J+U), & T&=q-D_* .
 \end{aligned}                                                       \tag{1}
$$
In both applications $q\ge9D_*$. Indeed $C\ge5$ and
$$
                   f\le45h+27U+156+q/32 .
$$
At $h=H\le B/2$ we have $f\le59C+q/32$, $f_1\le21C$ and $D_*\le89C+q/32\le q/9$. At $h=s\le B$ we have $f\le77C+q/32$, $f_1\le33C$ and $D_*\le\max(5175C,1360C+q/32)\le q/9$. These estimates ensure $f<a$.

Call an active variable **high** if all its omissions are in $F$. Since $Z$ is excluded, its omitted set is nonempty. A **reserved satellite variable** is an active symbol with at most $h$ letters outside $F$. The two categories are disjoint. High variables have size at least $q-f>T$, and reserved satellites have size at most $f+h<T$.

Filter first by the greatest number of high variables. At this leading count there will be a grading by the number of reserved satellites. The following further filtration uses the greatest sum of the weights listed below.

* A high variable of omission size $d$ has weight $-d$ for even omissions contained in $F_0$, and weight $-1/2$ for even omissions contained in $F_1$. All other high variables have weight $-d-1$.
* A reserved satellite has weight equal to its number of letters in $F_0$.
* Every other variable has weight zero.

## 4. A new degeneration of the single-marker ideal

For the first allocation use the same ideal $\mathcal I$ in $A^\circ$ as in LL, with generators $T_l(I)$ for $1\le l\le W$ and $0\le |I|\le h$. These are the normalized single-marker expressions with $Z=0$, at threshold $h+1$. Put $\overline A=A^\circ/\mathcal I$. The following changes concern the proof of the associated graded descriptions in [the LL appendix](../length-lifting/Lifting.md), Section A.

At most $l$ of the $l+1$ sites of $T_l(I)$ can be high since their common intersection is $I$ and $q-f>h$. At equality the other site contains exactly $I$ and the union of the $l$ high omission sets, all disjoint by the omission formula of LL (4). Thus the last site is a reserved satellite. The weight of such terms is at most $|I\cap F_0|$ with equality just for even omissions in $F_0$ on all high variables. Indeed the satellite then compensates each high weight exactly. Every other high omission loses at least a half unit.

After these two leading operations the generators are linear equations in the reserved satellites. Their coefficient matrix, up to harmless column scalars and signed complement coordinates, is the matrix of
$$
           (\alpha_l)_{l=1}^W\longmapsto
          \left[\sum_l X_0^{\wedge l}\wedge\alpha_l\right]_{\ge h+1},
       \qquad \alpha_l\in\bigoplus_{d=0}^h\Lambda^d E .              \tag{2}
$$
Here $X_0$ is a generic sum of all positive even exterior degrees on $F_0$.

See [the rank appendix](Rank.md), Section 6, for the signs across different omission sizes. Every satellite row that occurs in (2) has at most $h$ letters outside $F$ and size below $T$. Thus the reserved restriction loses no row. Apply the one-form lemma there with parameters $h,U$ in place of $H,W$ and $t=31$. Even after restricting the input to levels through $W$, the columns are independent away from a locus of codimension greater than $a+1$. This argument uses simultaneous rank across levels and marker sizes. It also shows that the selected initial components really are nonzero.

For clarity, take the super Koszul complex on any subset of the generators through $a+1$ sites. Give a Koszul marker for $T_l(I)$ high count $l$. In the resulting graded complex give it reserved count one and weight $|I\cap F_0|$. Every first leading term has reserved count one, so that count is a grading before taking the weight filtration. At the final refinement use the same depth argument as in the LL appendix. Omit unrelated variables and fix reserved count $t'\le a+1$ including markers. The complex is finite free of length at most $t'$ over the polynomial ring in the coordinates of $X_0$, with no bound on polynomial degree imposed yet. Off the stated closed locus the linear forms are independent coordinates, separately for the two parities, so the complex is exact in positive degrees there. The depth argument at a prime minimal in the union of the positive homology supports gives the same exactness everywhere. Restore the grading by sites, and reattach unrelated variables freely.

Both filtrations are bounded at fixed site count. Lifting exactness successively from the weight and then high-count complexes gives positive exactness for the original list and all initial lists. It also identifies the successive graded quotient with the algebra modulo the final initial forms. In particular the count of reserved satellites really is a grading on the first graded quotient. On the final one the variables
$$
  x_{C'}=\epsilon(\overline C',C')\,u_{[q]\setminus C'},
         \qquad \varnothing\ne C'\subset F_1,\quad |C'|\text{ even}             \tag{3}
$$
are free commuting variables, where $\epsilon$ is the sign of listing the complement before the omitted letters in increasing order.

Treat all other high variables and the reserved satellites with their relations as one spectator algebra. All variables outside these classes are free. The construction uses only coordinate letters in the two filtrations, so one can take weight bases of the spectator algebra. In the second allocation we use the same filtrations and description in $A^\circ$ without any relations.

By the last argument of Section A and all of Section B of the LL appendix, positive exactness gives the free associated graded description for the powers of $\mathcal I$ and the surjection on joint kernels in ordinary lengths less than the site count minus one. These latter arguments use the full equivariant blocks of the original generators. No equivariance under general changes of letters is asserted for the two coordinate filtrations. Thus LL (5) recovers the same complement in ideal degree one, and the remaining tensors of its Section 3.2 are exactly of the kind recorded in Section 2 here. Finally the independent outputs that we construct in $\overline A$ lift to $A^\circ$ because their type $\rho'+\delta$ has ordinary length at most $a-1$ at $a+1$ sites.

## 5. The insertion with a parameter

For each permitted group of Section 2 filter its input space successively by the following statistics on the active coefficient, leaving out the markers.

1. Greatest high count $l$.
2. Least reserved satellite count $e_0$.
3. Greatest weight $g$ of Section 3.
4. Greatest decreasing multiset $Q$ of sizes at least $T$ on **nonhigh** variables containing $u$.

For multisets use lexicographic order with zero padding. These last variables are free. The filtrations apply to joint input spaces. We choose linear sections there and perform each insertion on the entire section. In particular a coordinate of an invariant need not separately be invariant.

There are at most $U-w$ entries in $Q$. Use the primary matching LL (7) with $D_0$ of (1). Explicitly put $Q_\le=\{t\in Q:t\le q-D_0\}$ with multiplicity and match
$$
             (\eta,Q_\le)\longmapsto Q_\le\sqcup\{q-D\},
                          \qquad q-D\notin Q_\le .                 \tag{4}
$$

For the first allocation $\eta=\iota$ and we use the first $2U-1$ integers from $D_0$ of that parity. For the second, $\eta$ distinguishes the bounded and split families by residue zero and two modulo four, using the first $2U-1$ integers of that residue from $D_0$. The graphs are separate. Always $D_0\le D<D_0+8U$. At least $U$ choices remain after avoiding the old entries, whereas a right vertex has at most $U$ predecessors by deleting a single entry, whose omission also determines $\eta$. This proves the matching by Hall's condition.

Call the site with omission $D$ the primary core. For the $w-1$ secondary cores put
$$
  (i,j)=
  \begin{cases}
       (w-w_0,w_0-1)&\text{in the first allocation},\\
       (w-1,0)&\text{in the second}.
  \end{cases}
$$
Use **all ordered lists** $(d_1,\ldots,d_{w-1})$ of positive omissions with the first $i$ congruent to two modulo four and the remaining $j$ divisible by four, subject to $d_{\rm tot}=\sum d_c\le f_1$. Include the empty list at $w=1$. For each list use the translation-invariant polynomial of LL (9) on these $w$ cores and $n$ satellites, with total omissions $L=D+d_{\rm tot}\le D_*$. The same centered direction on the satellites is used for every list in the group, as specified in Section 7. Sum the maps with multipliers
$$
          z^{d_{\rm tot}}\frac{q!}{(q-L)!\,D!\prod_c d_c!} .          \tag{5}
$$
Here $z$ is a scalar parameter. Use symmetric averaging in polarizing the $q$ minors. The common normalization of the Cartan identification can be chosen at each $w$.

As in LL, Sections 5.1–5.2, odd evaluation, site projection and multiplication with the old active coefficient give joint invariants at the required type. The projection discards sites below $h+1$. The primary core has cap $q-D$, the secondary cores have caps $q-d_c$, and every satellite has cap at most
$$
                \lceil(q-L)/n\rceil+L+h
                    \le q/2+D_*/2+h+1<T.
$$

## 6. Isolating all caps

It suffices to prove independence over $\mathbb C(z)$. A nonzero maximal minor then remains nonzero for an ordinary scalar outside a finite set. Suppose there is a relation. Clear denominators and combine the coefficients in each group and section, allowing polynomials in $z$.

Take the greatest $l+w-1$ among the surviving inputs. Neither the primary core, whose omission is at least $D_0>f$, nor any satellite can be high. Equality therefore requires all secondary cores to be high and the incoming high count $l$ to be retained. In that graded quotient take the least $e_0$. At this count no insertion may use a reserved satellite since that count cannot decrease. Now take greatest $g-(w-1)/2$. Each secondary high factor has weight at most $-1/2$, while the primary and satellites have weight zero at these counts. Equality requires all the secondary cores to use the variables (3).

Take the greatest nominal multiset
$$
                       Q^+=Q\sqcup\{q-D\}.
$$
Equality requires the incoming $Q$ and $u$ on the primary at its cap. A smaller multiset or a smaller new entry would strictly decrease the sorted union. The primary omission and $\eta$ are known from (4). The primary is distinguished from all the other old and new variables of this reading. We have yet to impose the individual secondary caps.

Separate a weight basis in the spectator algebra. In the polynomial variables (3) give $x_{C'}$ degree $|C'|$. A monomial of old degree $b_0$ in these variables at exponent $r$ of $z$ contributes under (5) at exponent $r+d_{\rm tot}$ and degree $b_0+d'$ where $d'$ is the sum of **actual** secondary omissions. We know $d'\ge d_{\rm tot}$. Consequently the greatest
$$
                           r-b_0
$$
among the old input monomials can be reached only with every secondary at its cap. There is no need for the same degree $b_0$ across the retained terms. At this difference, each output degree specifies the exponent of $z$ uniquely, and each input degree does likewise. We can drop the parameter at this point and keep the polynomial coefficients in (3).

At these leading statistics a pair $(i,j)$ fixes $w$ and also $w_0$ in the first allocation. Thus with $Q^+$ and the common output statistics fixed, the old statistics $l,e_0,g,Q$ are known at each pair. Within a grouping the retained coefficient of a nonzero section cannot cancel with a distinct section of the same leading space, since we use one linear section for the whole space. These observations concern leading coefficients only. In constructing invariants we used the entire section, as required for the joint equations.

### Signs and normalization

Let $C_0$ be a prescribed primary omitted set in $V\setminus F$, and $C_1,\ldots,C_{w-1}\subset F_1$ the secondary sets. In a nonzero reading at the caps these sets must be pairwise disjoint by LL (10). Each omitted letter acts on the satellites by exterior multiplication in the same direction. The $q$ minor factors on the common $w+1$ dimensional site space have symmetric polarization. Each specified placement of letter blocks among the $q$ factors has scalar $(q-D-d_{\rm tot})!D!\prod_c d_c!/q!$, which (5) cancels.

Here is the corresponding sign check. Initially the $q$ letter blocks each have $w$ slots, with the common direction occupying slot $c$ at letters omitted from core $c$. Reordering to $w$ contiguous slots costs $(-1)^{\binom q2\binom w2}$. Inside each slot move its omitted letters to the end with sign $\epsilon(\overline C_c,C_c)$. Moving those blocks past the later nonomitted letters costs
$$
                   (-1)^{\sum_{c<d}|C_c|(q-|C_d|)} .
$$

This last sign only uses $q,w,D$, since all secondary sizes are even. The omitted blocks now occur on the common direction in order $C_0,C_1,\ldots,C_{w-1}$. The secondary complement signs are included in $x_{C_c}$. All later symbol conversion signs depend on parities only. In particular when all secondary letters go to one padding satellite, moving those even blocks past the other words and markers contributes no sign. Use wedge multiplication on the left of the old padding component.

When all secondary letters are on the padding position, the primary complement and word placement signs can be removed by one common normalization for each output reading. Moving a given prescribed word past old marker sets to assemble the ordered labelled sites uses their parities. Those parities are fixed by the output degrees since all secondary letters together have even size and changing a word by an even increment does not change its parity. A conversion sign possibly depending on the input group or old marker degree can be absorbed in that coefficient as a nonzero scalar independent of the secondary tuple. Thus signed sums for all ordered secondary choices, with the normalized direction equal to one at the padding position, give, with the old exterior coefficient on this position denoted by $\alpha_{ij}$, the expression
$$
  X^{\wedge i}\wedge Y^{\wedge j}\wedge\alpha_{ij},\qquad
   X=\sum_{|C'|\equiv 2\bmod4}x_{C'}e_{C'},\quad
   Y=\sum_{|C'|\equiv0\bmod4}x_{C'}e_{C'},                             \tag{6}
$$
using nonempty subsets of $F_1$. Repeated or overlapping choices vanish. All disjoint ordered choices occur because their sum of sizes is at most $f_1$. Equal sizes create no factorial discrepancy, since both sides count ordered choices of the actual omitted sets.

## 7. Reading the primary words

At the surviving statistics take the greatest $n$. Fix a spectator coordinate and a monomial on all the other free variables except (3). We retain polynomial coefficients in (3). For $n\ge3$ choose a root to be the anchor in each grouping and order the chosen labelled tuple with its anchor at the first position. In the second allocation all $n$ markers are in the root. At $n=2$ take any order in the character summand.

Among the ordered nonzero coefficients at these data with this anchor convention take the **least total number of $F_1$ letters on positions other than the first**. Fix the ordered marker sets $I_i$ for $i>1$ and the set $I_1\setminus F_1$ on the first. The first position receives the padding. Its $F_1$ component will be allowed to vary.

Choose the primary omission $C_0\subset V\setminus F$ as a union of disjoint words $L_i$ avoiding all the marker letters. At positions $i>1$ take lengths with baseline
$$
                       l_i^0=3+h-|I_i\setminus F| .
$$
Take $l_1^0$ to make the total $D-2K$. This gives at least the same lower bound at position 1, since
$$
      \sum_i(3+h-|I_i\setminus F|)\le4n+B,\qquad
                       4n+B+2K\le D_0 .
$$
Indeed the letters from $A_0$ are all outside $F$, and $h\le H+1$. Use every composition
$$
               |L_i|=l_i^0+2f'_i,\qquad \sum_i f'_i=K,\quad f'_i\ge0 .
$$
Each displayed satellite now has more than $h$ letters outside $F$ and size at most $h+D+f_1<T$ even as the first $F_1$ component varies.

For each old free nonhigh factor missing $h'$ letters of $A_0$, forbid up to $h'$ of its letters outside $A_0\cup F$, taking that many if possible and including $u$ first. If three or more remain choose a triangle between three of them. As in AL, Section 3, the graph on allowed letters has at most $3a$ edges. The individual exclusions and all marker letters from $V\setminus F$ together cost at most $B+n$ letters.

There are at least $t=a-f-B-n\ge q-D_*\ge8q/9$ available vertices. Thus the independent set estimate gives at least
$$
                    t^2/(t+6a)\ge64q/567>D_* .
$$
Fix a set $C_0$ of size $D$ in such an independent set. Vary only its partition into words.

Read the matched primary core omitting $C_0$, the fixed old free monomial, the positions $I_i\cup L_i$ for $i>1$, and the position
$$
                  (I_1\setminus F_1)\cup L_1\cup J',
                         \qquad J'\subseteq F_1
$$
for every $J'$. The variables (3) remain indeterminates. All $A_0$ letters on a satellite must be old marker letters, and the secondary tags are in $F_1$. Thus an old factor used instead as an inserted satellite could receive at most two primary letters. If at least three letters remained after the exclusions, the two missed triangle vertices and the exclusions already require $h'+2$ old marker letters outside $A_0$, whereas at most $h'+1$ are available. If fewer remained, the bound is immediate.

A missing displayed satellite would therefore displace at least three primary letters per loss to at most one old recipient per loss, each able to take only two. Here we used maximality of $n$. This forces all displayed satellites, also proving they are distinct from old factors. They are distinct from each other by their words. All readings are consequently legitimate at exterior symbols as well. The marker data outside $F_1$ are forced. At this stage the secondary tags could still have been distributed among several satellites.

### 7.1. Fixing the anchor

For $n\ge3$ choose an integer $b_*>n$. On nonanchor positions give the other roots level $\alpha_i=0$, and each auxiliary marker its level $\alpha_i>0$. Take the centered direction with entries $b_*^{\alpha_i}$ there and minus their sum at the anchor. Divide every entry by the anchor entry so the anchor is one. At $n=2$ use $(1,-1)$. These directions depend only on the grouping.

Let $t_i$ be the squares of the assigned direction entries. The varied words test every homogeneous polynomial of degree $K$ in these values, by the calculation of LL (13). This holds before the secondary distribution has been forced. Transport the site permutations to the labelled inputs and directions first. For each distribution, the secondary letters and the marker sets left after removing the words make the same prescribed residual sets at each output reading. Ordering the primary words on the left therefore costs a common output sign. Further moving an even increment of a word past the markers or secondary letters has positive sign. All remaining assignment coefficients are independent of the composition, and the recovered word powers give precisely the tests in the $t_i$.

For $n\ge3$ take distinct $y,z'$ other than the padding position and use the factor
$$
       \prod_{r\in\{y,z'\}}\prod_{d=1-U}^{U-1}
                           (t_r-b_*^{2d}t_1).                       \tag{7}
$$
For a wrong anchor, one of $y,z'$ and position 1 are both nonanchors, so the factor vanishes. At the correct anchor it is nonzero because the absolute value of the unnormalized anchor is strictly between two consecutive powers of $b_*$. This holds simultaneously over all unknown levels. The degree is $4U-2$, leaving room for every monomial in the other positions of degree at most $U-1$, filling the remaining degree with $t_1$, now one.

For the retained assignments the total number of $F_1$ letters at the nonpadding satellites is the minimum selected at the start of Section 7. It can only increase under addition of secondary tags. Thus **all secondary letters go to the padding position**. The argument at $n=2$ uses the minimum over both orders without any anchor test. In that case the secondary direction power is one since the total secondary size is even. The interchange sign of the prefix at the caps is $(-1)^D$, as required by the character from (4).

### 7.2. Applying the rank lemma

For every remaining probe, use the readings at all $J'\subseteq F_1$ together. By (6) they give, over the fraction field of the polynomial variables (3),
$$
                \sum_{i,j} X^{\wedge i}\wedge Y^{\wedge j}
                               \wedge\alpha_{ij}=0 .                \tag{8}
$$

Each $\alpha_{ij}$ is the weighted sum of the corresponding old coefficients on the first marker in exterior degrees at most $h$ on $F_1$, with its other letters fixed. Contributions carry the nonzero baseline powers and the selected probe. The powers $X,Y$ are generic with disjoint coordinates by the two residue classes in (6). The two-form lemma of [the appendix](Rank.md), with no lower cutoff and including $(i,j)=(0,0)$, applies because $i+j\le U-1$. The square-matrix variant there requires exactly $33h+21U$ letters. Thus every $\alpha_{ij}$ is zero, separately for every remaining probe.

The pair now identifies the number of cores and the root level, or the number of cores in the second allocation. For $n=2$ the grouping is determined and the assignments reinforce, just as in LL, Section 7. For $n\ge3$ the nonanchor levels sum to $\ell=i$ in the first allocation and to zero in the second. Use the remaining probes of degree $\ell$ with exponent vectors $\eta'$ among the possible level vectors. Their matrix after removal of nonzero row factors is
$$
                      b_*^{2\langle\alpha,\eta'\rangle}.
$$
Normalization of the directions changes only a row factor, since $\ell$ is fixed. This matrix is strictly positive definite by the exponential series argument of LL, Section 7. Hence every ordered level vector is recovered. Assignments differing only by permutations within the remaining root positions or within the same auxiliary level reinforce by the site character. We obtain zero for the originally chosen nonzero coordinate, a contradiction.

This proves simultaneous independence in each allocation. The argument for the first allocation recovers independent joint invariants in the quotient. Lift at the **final** type as in Section 4, separating these contributions from the ideal part. The second allocation uses no full variables and thus goes into the kernel of the full-symbol derivative on $\mathcal J_2$ of LL. This proves the first application by LL, Section 2.

## 8. Odd adjacent powers

It remains to check the use of AL when $a$ is odd, $b=a+1$ and $q\ge48000C$. The parameters within this section are those of AL, with $n=4C$, $D=40C$, $K=4D$ and $J=32D=1280C$. We have $a=q-s>37J$. The missing rows imply $e=\lambda_1-q\ge a+1-B>2J+B+2$, so all lifts and the endpoint projection of AL, Section 2 hold. Its allocation at $N=a+1$ uses the second application in Section 2 of this paper, with upper marker degree $s$, including the zero-marker contribution from the full-symbol derivative.

For the promotion in AL, Section 4, the largest primary omission is at most $4J+2B+8m+2\le5130C$. The available vertices for the triangle argument number at least $a-B-J\ge9q/10$, since there are just $J$ selected positions and no secondary cores or reserved variables at this step. Thus there is room for all words since
$$
                   \frac{81q}{700}>5130C .
$$
The new position at its cap has size at least $q-5130C$, strictly larger than $s+2D+\lceil q/J\rceil$. The shifted cap $s+2D$ at this reading remains below $3D$.

The middle tests in AL, Section 5, use $J=32D$ and $K=4D$ as before. In particular $J>20(B+D)+2B$ and $J-n-B>24D$, so the two tests of the old factors and the degree estimates for the bracket differential are unchanged. At $N<2K$ we still have $j>J>B+2K$ for the test placing all old copies of $u$ above size $s+1$. The [endpoint](../adjacent-layers/Endpoint.md) only requires $a>B+2K$ and $a\ge2B+4K$ at its cutoff $s+2$. These inequalities all hold. Thus the remaining layers and their separation in AL, Section 6 apply and prove the theorem. $\square$
