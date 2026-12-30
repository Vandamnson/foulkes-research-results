# Adjacent powers with unrestricted rows of length $a+1$

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## 1. Result

Let $b=a+1$ and $\lambda\vdash ab$ have $a$ positive parts. Put
$$
 q=\lambda_2=a+s,\quad s\ge2,\quad H=s-1,\qquad
 S=\sum_{i=2}^a(\lambda_i-a-1)_+,\quad B=H+S .
$$
**Theorem (proposed).** The ordinary Foulkes comparison
$$
                   [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
holds in either of the following ranges.
$$
 \begin{array}{ll}
  a\text{ odd},  & a\ge4S+18,\\
  a\text{ even}, & a\ge\max\{2B+1,B+15\}.
 \end{array}                                                       \tag{1}
$$
In particular $a\ge4S+18$ suffices in both parities. There is no bound on the number of rows of length $a+1$, and no condition on $\lambda_1-\lambda_2$.

For example at odd $a$ and $\lambda_3\le a+1$ the comparison holds through $\lambda_2=a+1+\lfloor(a-18)/4\rfloor$. A row of length $a+1$ contributes zero to $S$, so the excess over column $a$ can still be large. The unrestricted conjecture remains open here.

The proof uses two coefficient tests. The first is the usual multiplication with one extra letter on each low site. A chain of two-letter minors bounds every failure at two or more low sites by $S$. For the second test we reserve letters in the old sites so that certain enlarged sites in an output can be identified uniquely. This detects the remaining inputs while avoiding interference with the first test.

## 2. The leading map

Use [One excess box](../one-over/Proof.md), abbreviated OE, [Adjacent powers at a tail excess of a](../adjacent-tail-a/Proof.md), abbreviated AT, and [Two low sites](../adjacent-tail-plus-one/Proof.md), abbreviated TP. We may assume $\lambda_a=1$ by the [two-column theorem](../four-slot-transfer/Four.md#1-statements). At odd $a$ take $\lambda_{a-1}\le21$ by the [even-width result](../capelli-transfer/Proof.md#1-results), and at even $a$ take $\lambda_{a-1}\le16$ by the [odd-width result](../odd-adjacent/Proof.md). Write
$$
 e=\lambda_1-q=\sum_{i=2}^a(a+1-\lambda_i)_+-B .
$$
Thus at even $a$ we have $e\ge2a-15-B\ge a$. At odd $a$ we have
$$
                        e\ge2a-20-B\ge a+B-2
$$
since $H\le S$. We may further assume $T=\#\{i\ge2:\lambda_i\le a\}\le B$ by [Many short rows](../many-short-rows/Proof.md).

Use AT §1 with the low sites, called markers, of size $H$. There are $j$ of them and $k=a-j$ active sites of sizes at least $s$. A site of size exactly $s$ is called small. In the odd site algebra on $E=H_0\oplus\mathbb C u$, $\dim E=q$, the active algebra on $H_0$ has parity $q+$ size on each symbol. The marker algebra uses the same convention. Write $\rho=(q-\lambda_a,\ldots,q-\lambda_2)$, transposing by a prime. Each positive leading input has total highest type $\rho'$ and uses only the old letters of $H_0$. The active coefficients are killed by the simultaneous contractions at threshold $s$, and have surplus $e-a+j>0$ over $ks$. The label on the active part in ordinary letters has length at most $k-1$, and hence
$$
                k\ge 1+\left\lceil(e+s-1)/a\right\rceil\ge3.        \tag{2}
$$
As in AT, the target has type $\rho'+(1^q)$ on $a+1$ threshold-$s$ sites. We supply the positive inputs jointly in the kernel of the full-symbol derivative. The zero-marker bound is supplied in its image by OE §D. The full-site integration there works at threshold $s$ since $|\rho|=as+e-a\ge as$ and $\ell(\rho)<a$.

Split the old alphabet $H_0=A\oplus V$, with $A$ the first $H$ letters and $\dim V=a$. At the total old weight the number of omitted letters of $A$ on the $a$ sites, counting omissions on each site, is $B$, since $\sum_{i\le H}\rho'_i=H(a-1)-S$. This holds for any expansion in symbols of the indicated total weight. The count is nonnegative separately on each group of sites, including markers of any size at most $H$.

At each $j\ge1$ choose the leading insertion of AT, Section 2, using TP, Section 1, when the ordinary marker label has first part above $q-j$. In the latter argument $j\ge2$ and the only numerical requirement of the mixed-power test is $k\ge2$. The derivative corrections need just the positive active surplus in (2). At $j=1$ use AT directly. Thus the largest size of the site carrying the unique $u$ is at most $q-j$. At that size the map is literal exterior multiplication followed by the site product. Via the determinant complement, apply an alternating $j$-tuple of old letters, one to each marker. This turns the markers into small sites and multiplies them with all active sites.

Use these outputs on a complement to the kernel at each $j\ge1$, called the regular part. Call an input in the kernel exceptional.

## 3. Freezing the first $H$ letters

Restrict the test to letters in $V$. Fix the old monomial of $w$ large active symbols, meaning those of size strictly greater than $s$. On the remaining $N=a-w$ positions fix the multiset of intersections with $A$. Both are unchanged. Let $t_+$ count positions missing at least one $A$ letter and write $h_i\ge1$ for their omission counts. Put
$$
                 f=\sum_{i=1}^{t_+} h_i,\qquad N_0=N-t_+ .
$$
Before tagging, the $V$ degree at a position with omission count $h$ is $h$ for a marker and $h+1$ for a small active site. After tagging it is always $h+1$. Here $h=0$ is allowed.

Work on an irreducible old $V$-type and its multiplicity space, as the map after currying the tag input is $GL(V)$-equivariant. Transposing the polarized $V$ positions, including the $j$ tags, takes the exterior coproduct to the symmetric coproduct and exterior multiplication to ordinary multiplication. Within each fixed intersection the site characters on markers and small sites are respectively $\operatorname{sgn}^{a-1}$ and $\operatorname{sgn}^{a}$. Transposition contributes block signs with exponents $h$ and $h+1$ respectively. Thus both old characters agree with the new character $\operatorname{sgn}^{a-1+h}$ there. Ordering the fixed $A$ factors contributes only fixed signs on each prescribed marker assignment.

As in AT, Section 3, evaluate the transposed tag factor on $x^j$ for a fresh letter $x$ and the old type on lower letters $Y$ in stable dimension. The resulting ordinary polynomial $F(x,Y)$ is nonzero on every nonzero old multiplicity vector. The positions of $x$ identify the old markers, and on their stabilizer the characters agree. This also separates different marker counts in the equal-intersection groups. If the original test vanishes, $F$ has only full letter types of first part at least $a+1$. Indeed on each ordinary label of first part at most $a$ the transposed multiplicity map survives unchanged upon return to the $a$-dimensional odd alphabet $V$, by Schur–Weyl duality. Vanishing kills that map on the whole selected old irreducible times the tags, hence also on the evaluation just made.

**Even $a$.** The $N_0$ singleton positions with $h=0$ have the alternating character on ordinary letters. Their full type is a column, with first part at most one. The other positions have total degree $t_++f$. The first part is at most $1+t_++f\le1+2B\le a$. Thus there is no exceptional input, also for $j=1$. The full-symbol derivative followed by regular tests in increasing $j$ gives the comparison at even $a$.

**Odd $a$.** The singleton positions have trivial character. Combine them by symmetric multiplication into one position $0$ of degree $N_0$, without loss. The other positions have degrees $u_i=h_i+1\ge2$ and at most one $x$ each. The total degree is $N+f=a+L$, where $L=f-w$. Vanishing requires $L\ge1$.

## 4. A chain of two-letter minors

Continue with odd $a$ in Section 3. We claim that every exceptional term as there requires
$$
                                j\le L=f-w .                        \tag{3}
$$
Suppose $j\ge L+1$. Choose a monomial of $F$ maximizing the number $p$ of positive positions carrying $x$. Each such position has exactly one $x$ and at least one lower letter. There are at least $\sum_{i>0}(u_i-1)=f\ge L$ lower letters at positive positions.

Put $r=\min(L,\max(0,p-1))$. If $r>0$ choose $r+1$ different positive positions carrying $x$ and arrange them in a directed chain of $r$ edges. For each edge $i\to k$ use one $x_i$ and one lower letter $y_k$ at its destination. For the remaining $L-r$ pairs use $x_0$ with any unused lower letters at positive positions. There are enough $x_0$ factors, since if $r<L$ then $j-p\ge L-r$. Replace each of the $L$ pairs by a bracket
$$
                         x_i y_k-x_k y_i ,
$$
using its own lower letter $y$. The resulting polynomial belongs to first parts at most $a$ by vertical Pieri, since it has degree $a+L$ and includes $L$ exterior pairs.

In the expansion, any term switching a pair based at zero has more $x$ letters at positive positions than the chosen monomial, so it is absent from $F$. If only chain pairs switch, take the last switched edge in chain order. Its destination has gained a second $x$, again impossible in $F$. Thus the original monomial occurs once and gives a nonzero factorial pairing with $F$, contradicting the first-part restriction in Section 3. This proves (3).

## 5. How large can an exceptional input be?

Continue with odd $a$ and $j\ge2$. In a nonzero exceptional input take the greatest number $w$ of large active sites. Their total size is $ws+e-a+j$. At this count the large factors are joint invariants for contractions with threshold $s+1$, since descending to size $s$ would lower the count. We have $w>0$. If the large surplus $e-a+j-w$ is zero, then $w=e-a+j\ge B$. This would force $f-w\le0$ in Section 3. Hence the large surplus is positive.

By OE, Section B, the ordinary label on the large factors has length at most $w-1$. Thus $w\ge2$ and each letter occurs at most $w-1$ times on those factors. At least $H$ omissions of $A$ are thereby used, leaving
$$
                     t_+\le f\le B-H=S .
$$
Now (3) gives
$$
                          2\le j,\qquad 2\le w,\qquad j+w\le S .     \tag{4}
$$

Filter the exceptional input at each $j$ by greatest large count and choose linear complements between successive steps. We will supply independent outputs for these complements indexed by $(j,w)$. For a nonzero vector of such a complement its greatest large count is exactly $w$.

## 6. The second insertion

At a pair $(j,w)$ as in (4), put
$$
 U=S-w+2,\qquad D=\min\{2U,\ 2j+2\lceil U/2\rceil\},\qquad l=q-D .
                                                                    \tag{5}
$$
Here $U\ge j+2$, $U\le S$ and $D$ is even. We will use the inequalities
$$
              B+w+D\le a,\qquad s+B<l,\qquad
                            \lceil l/j\rceil+D+H<l .                 \tag{6}
$$
The first follows from $B+w+2U\le4S+2$ and the second from $a-D\ge2S+18$. The third is equivalent to
$$
                    a\ge 2D+\frac{D+H+1}{j-1}.
$$
If $j\ge S/2$ the right side is at most $4S+(3S+1)/(S/2-1)\le4S+13$ since $S\ge4$. For $2\le j\le S/2$ use $D\le S+2j+1$. The resulting bound $2S+4j+4+(2S+4)/(j-1)$ is convex in $j$ and is at most $4S+16$ at the endpoints.

Use the real direction
$$
                    (c_1,\ldots,c_j)=(j-1,-1,\ldots,-1).
$$
Its sum is zero and no coordinate vanishes. It has only $j$ distinct permutations. Write $c_{\sigma(i)}$ as usual for the coordinates in a permutation.

In the ordinary scalar variables $z_0,\ldots,z_j$ use a translation-invariant prefix of degree $q$,
$$
   \left(\underset{\pi\in S_j}{\operatorname{avg}}
               \prod_{i=1}^j(z_0-z_i)^{r_{\pi(i)}}\right)
      \left(\sum_{\sigma\in S_j}
                   \left(\sum_{i=1}^j c_{\sigma(i)} z_i\right)^D\right),       \tag{7}
$$
where the $r_i$ are as equal as possible with sum $l$. Transpose to the odd determinant tensor on the $j+1$ sites, using OE §C. Concretely for a power $(\sum b_i z_i)^q$ the corresponding tensor in labelled exterior variables is $\prod_{x=1}^q(\sum b_i e_{x,i})$, with $e_{x,i}$ the letter $x$ at site $i$. Polarize for products. The prefix is killed by simultaneous contractions, since (7) is a polynomial in differences. It is symmetric on the last $j$ sites.

Place the old marker tensor on the last $j$ sites, multiply with the prefix on the left, project to site character $\operatorname{sgn}^q$ on all sites and to threshold $s$, and pass to symbols. The resulting generator maps on all marker degrees at most $H$ intertwine the contractions, by the same sign convention as in [Direct blocks](../ordered-blocks/Direct-blocks.md) §4. First complete the old leading inputs to tensors
$$
              F_j=\sum_{d=0}^{jH} F_{j,d}                            \tag{8}
$$
on $j$ markers of total degree $d$, each of size at most $H$, and $a-j$ active factors. The top degree is the original input. Use full marker contractions down to zero and the threshold-$s$ active contractions. Solve downward in $d$ for the active contraction equal to minus the previous marker contraction with the tensor signs. The cochains are closed by anticommutation. The active degree including a cochain marker is at least $ks+e-a+j+1>ks+1$, so OE §B gives the primitives. Use highest linear sections at each step. Thus each $F_{j,d}$ is highest of type $\rho'$ with no $u$. Apply the above generators and multiply by the active factors. These outputs are joint invariants of the required highest type.

Site zero in the generator has degree at most $l$, and every other site has degree at most $\lceil l/j\rceil+D+H<l$. Thus $u$ occurs at size at most $l$. In reading it at size $l$ the entire first factor of (7) must supply $z_0^l$. Write $J_0\subseteq H_0$ for the omitted set of size $D$ at this site. Up to a nonzero scalar and the ordering sign of the determinant split, the remaining marked-site coefficient is obtained from the old markers by the operation
$$
     \mathcal R_{J_0}(F)=
        \sum_{\sigma\in S_j}\left[
          \prod_{x\in J_0}\left(\sum_{i=1}^j c_{\sigma(i)}e_{x,i}\right)
                           \right]F.                              \tag{9}
$$
The product uses a fixed order of the letters. Reordering $J_0$ contributes its ordinary permutation sign, independent of $\sigma$ and of the data in (8). Then project the $j$ labelled positions to threshold $s$, pass to symbols and multiply by the active coefficient. To see (9), polarize the pure $D$th powers in the second factor of (7) at the omitted letters. The remaining letters give the volume at zero divided by the same binomial normalization for every ordering. Permutations of the remaining positions already give the required character after the symmetric sum. The other cosets of the site projection give the same expression when the unique size-$l$ site is placed at the distinguished position. Overall scalar factors depending on $j,d$ may be absorbed in (8). These readings concern (8) after that fixed normalization, which does not affect their separate highest types or the top terms.

## 7. Choosing some compulsory omissions

We prove a rank assertion at a fixed $D$. In a relation at size $l=q-D$ consider the leading outputs from Section 6 with that $D$, and allow also the regular leading terms of index $D$ from Section 2. We will show that all the Section 6 inputs here vanish.

Suppose otherwise and choose the greatest $j$ with a nonzero input from Section 6. At this $j,D$ combine all the inputs from the different $w$ with this $D$. Take $w$ greatest among them. The combination has greatest large count $w$ by the complementary choices and is mapped by the same prefix (7). Use the same linear choices of completion for fixed $j,D$ throughout. Denote by $G$ its top marker-degree input at exactly $w$ large factors. It is nonzero and highest, since site sizes are preserved by the letter action.

### The partial exterior product

For $J\subseteq V$, using the coordinate subspace on the same letters, put
$$
               P_JG=\left[\prod_{x\in J}\left(\sum_{i=1}^j e_{x,i}\right)\right]G
$$
on labelled marker positions, with no threshold or site projection yet. The following observation will ensure that some nonzero coefficient remains after this operation.

We give a useful fact on $j$ labelled exterior sites and a subalphabet $J$. Suppose a tensor $G$ has fixed degree at each site, and as a tensor on the $J$ letters is supported in $GL(J)$ labels of first part strictly less than $j$. Then
$$
                \left(\prod_{x\in J}\sum_i c_i e_{x,i}\right)G=0
                         \quad\Longrightarrow\quad G=0             \tag{10}
$$
for any direction with all $c_i\ne0$.

Indeed the diagonal scalings of the sites preserve $G$ up to scalar. Thus the product vanishes with $c$ replaced by every direction with nonzero coordinates and then by every direction. The common kernel is a $GL_j$ submodule, acting on the sites, and also a $GL(J)$ submodule. Separate the letters outside $J$ as spectators. On the exterior algebra $\Lambda(J\otimes\mathbb C^j)$ multiplication by the top product in one direction is zero precisely when restriction to the quotient by that direction is zero. By exterior Cauchy, the summand of $GL(J)$ label $\eta$ has $GL_j$ label $\eta'$. It survives restriction to dimension $j-1$ if $\eta_1<j$. Hence the common kernel on any such summand is zero. Spectator monomials can be separated before using the common-kernel assertion since all directions are already available.

In $G$ choose the component of greatest marker $A$ degree. It is killed by every replacement from $V$ to $A$ acting on the markers alone. Indeed the result would have strictly higher marker $A$ degree, so no active replacement could cancel it. In each marker type $\nu$ on $H_0$ the common kernel of these replacements has $V$-label $(\nu_{H+1},\ldots)$. To see this, take highest vectors on $A$ and $V$ separately in that kernel. The remaining highest equations hold by definition, making such vectors fully highest. Since $|\nu|=jH$, one has $\nu_{H+1}<j$. This bound on the first part persists on restriction to any coordinate space $J$ in $V$ by branching.

Choose a monomial of the active sites with nonzero marker coefficient in this component. Denote its small part by $M$ and its large part by $L_0$, of counts $a-j-w$ and $w$. Formula (10) applies to the marker coefficient since marker degrees are individually $H$. It follows that for **any** choice of $J\subseteq V$ the coefficient of $M L_0$ in $P_JG$ is nonzero. Applying $P_J$ preserves marker $A$ degree, so terms of smaller $A$ degree cannot affect this conclusion.

### A set that misses the regular test

For each site $b$ in $M$ let $h_b$ be the number of $A$ letters missing and $X_b$ its set of $V$ letters. Thus $|X_b|=h_b+1$. We choose $J\subseteq V$ with
$$
       1\le h=|J|\le S-j-w+2=U-j,\qquad
       \#\{b\in M:X_b\cap J\ne\varnothing\}<h .                     \tag{11}
$$
If some letter is absent from $M$, use it alone. Otherwise form the bipartite graph between the letters of $V$ and the sites of $M$ by incidence.

It has a component with more letters than sites since $a>|M|$. If this component has $b_*$ sites, it has at least $b_*-1$ edges in excess of its letter count, by connectedness. Every component has nonnegative excess since no letter is isolated. The total excess is
$$
           \sum_{b\in M}(h_b+1)-a\le S-j-w
$$
by Section 5. Choose any $b_*+1$ letters of the component. This proves (11).

In the reading at $l$ we require $J_0\supseteq J$ and will keep exactly $M$ as the small part. No regular leading term at index $D$ can then contribute. It would have to wedge the $D$ letters of $J_0$ into separate small sites. The $h$ letters of $J$ alone would require $h$ such sites incident to them, contradicting (11).

## 8. Identifying the inserted sites

Choose a nonzero labelled coefficient at $R_1,\ldots,R_j$ in the marker tensor of $P_JG$ at $ML_0$. Write
$$
                  t_i=|R_i|-H\ge0,\qquad \sum_i t_i=h .
$$
In particular every assignment giving this coefficient places exactly $t_i$ letters of $J$ at site $i$. Choose integers $n_i$ with
$$
           n_i\ge2,\qquad n_i+t_i\text{ even},\qquad
                            \sum_i n_i=D-h .                        \tag{12}
$$
Indeed the least choices cost $2j+\#\{i:t_i\text{ odd}\}$. Adding $h$, the result is even and at most both $2j+2h\le2U$ and $3j+h\le2j+U$. Formula (5) leaves a nonnegative even amount to distribute.

Choose disjoint sets $C_i\subset V\setminus J$ of sizes $n_i$, with union $C$, subject to the following exclusions.

* Avoid all the $R_i$.
* For each site $b$ in $M$ avoid $h_b$ letters of $X_b\setminus J$, or all of them if fewer are present.
* At a large site $b$ of $L_0$ use the same notation for its omissions and $V$ letters, and avoid $h_b+1$ letters of $X_b\setminus J$, or all of them if fewer are present.

These choices exist. Outside $A$ and $J$, each $R_i$ has at most $H-|R_i\cap A|$ letters, since its underlying marker has size $H$. These omissions together with all the active omissions sum to $B$. Thus at most $B+w$ letters outside $J$ are excluded. The first inequality of (6) leaves room for all $D-h$ letters of $C$.

Take $J_0=J\sqcup C$. Consider the output on the unmarked sites
$$
                      ML_0\prod_{i=1}^j u_{R_i\cup C_i}.             \tag{13}
$$
The $j$ indicated new sites are large since their sizes are $H+t_i+n_i\ge s+1$. They are pairwise different since all $R_i$ avoid $C$.

In any contribution at this omission set to (13), a site of $ML_0$ used as an inserted site can absorb at most **one** letter of $C$ from the prefix. Indeed every $A$ letter on the site comes from its underlying marker, of size at most $H$ even during the corrections (8). That marker can hold at most $h_b$ letters of $V$. At a small site the exclusions leave at most one possible letter of $C$. At a large site either no letter of $C$ occurs, or $h_b+1$ letters outside $J_0$ would have to come from that marker. The latter is impossible.

In particular none of the $j$ prescribed sites equals an active symbol of $ML_0$, since each prescribed site admits an insertion using at least two letters of $C$. Thus (13) is nonzero also in the presence of exterior factors.

By the choice of $j$ all contributing outputs of Section 6 at this size have at most $j$ inserted sites apart from the distinguished one carrying $u$. If $p$ prescribed sites are absent from these insertions, the corresponding $C_i$ supply at least $2p$ letters. None can go to the other prescribed sites, whose data avoid them. There are at most $p$ positions from $ML_0$ available, each able to absorb at most one. Hence $p=0$, exactly $j$ sites are inserted and $ML_0$ is unchanged. Their total degree is $jH+D$, so the old marker degree is $jH$. In particular no correction of smaller marker degree contributes.

Each $C_i$ must be supplied entirely to its indicated site. In (9) order the $J$ letters first in application, changing at most a common sign. At the chosen $R_i$ exactly $t_i$ of these letters are assigned to position $i$. Consequently the labelled coefficient is a nonzero fixed scalar times the chosen coefficient of $P_J G$ times
$$
                    \sum_{\sigma\in S_j}
                         \prod_{i=1}^j c_{\sigma(i)}^{n_i+t_i}.      \tag{14}
$$
The sign for adjoining the $C_i$ depends only on their order and the $R_i$, independently of $\sigma$ or the assignment of the $J$ letters inside $P_J$. The sum is strictly positive by (12). Upon passing to symbols the assignments differing by a permutation of the $j$ sites reinforce, since the prefix is symmetric on those sites and the labelled marker has the required character. We have proved the rank assertion of Section 7 by exhibiting a nonzero coefficient in the supposed relation.

## 9. The one-marker contribution and separation

Continue with odd $a$. For $j=1$ the regular part came from Section 2. Use [Marked transfers, Section 8](../marked-transfers/Proof.md#8-how-far-the-same-argument-extends) for the exceptional rank. Put $P=\sum_{i=2}^a(\lambda_i-a)_+$, $t=\#\{i\ge2:\lambda_i=1\}$ and $B_1=e-a+1$. We have
$$
         P=a-1-T+S,\qquad s+P-a=B-T,\qquad B_1\ge B-1 .
$$
Since $B\ge2$ and $T\ge1$, the numerical primitive test $B_1(B_1+1)>s+P-a$ holds. Also $P\le2a-t-2$ since $T\ge t$ and $S\le a-1$. Thus $t\le\lceil(e+s-1)/a\rceil$ by the same section. The final observation there also gives $t\le B_1$ directly from the numerical primitive test, so taking all marked sizes through $s+t$ meets the insertion condition. The exceptional outputs have $u$ at size at most $s+t\le s+B$, below every size $l$ in Section 6 by (6), and strictly below every regular leading size by (2).

In any relation first use the full-symbol derivative for the zero-marker contribution. Then read the greatest remaining leading size of the $u$ site among regular and Section 6 outputs. At any shared size the argument of Sections 7–8 first removes all the Section 6 inputs and the ordinary leading reading then removes the regular part. Continue in decreasing size. Each completion in (8) was linear in its initial input, so the entire output is removed at each step. The one-marker construction supplies the remaining dimension. This proves (1). $\square$
