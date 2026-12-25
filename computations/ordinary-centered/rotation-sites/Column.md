# Reserving a vertical strip from the transposed label

Companion to [the quadratic comparison](Proof.md). We start with the free binary dimension $N$ of Section 2 there. The first column of the prescribed type $\tau$ has length $L\ge\ell a$, with $0<\ell\le1/2$ fixed. We have $J=|\tau|\le2a$, $E=o(a)$, and $p=2+i-j$ old core coordinates at type $(i,j)$. The nonnegative numbers $i,j$ count row and deficit letters. We always omit types $(0,0),(0,1)$ on the source.

## 1. What we will keep

Write $[M]_{\tau,\beta}$ for the dimension of the prescribed highest space in an alphabet representation $M$. Let $\mathcal F$ be the free ternary residual algebra omitting all pure linear sites as well as empty sites and type $(0,1)$. Use only types with $p\ge1$ and
$$
                 i\le\max(B_*,2E),\qquad
                 i\le B_* \text{ if }j=0,\qquad
                      B_*=\lceil a^{3/4}\rceil .
$$
For a fixed small $\epsilon>0$ we will use core submodules $U_{n,s}$ inside $\mathcal F$ on $n$ sites, of row degree $J-s$ and deficit degree $E$. They have spread at most $\epsilon a$ and $n\le (J-s)/2+E$. Write $\mathcal R_0$ for restriction setting to zero the pure core powers $x_j^{2+i}$ on pure sites, and the coordinate $x_1^2$ at type $(1,1)$, leaving the two alphabets free. This restriction commutes with both alphabet actions.

**Lemma.** There is a constant $\delta>0$, depending on $\ell$, such that for the integers $t$ in
$$
                   \delta a\le t\le\ell a/2000                     \tag{1}
$$
and tuples $\mathbf h=(h_1,\ldots,h_4)$ with $0\le h_i<k=64$, we have
$$
 \sum_{t,\mathbf h,n}
   \left[(\mathcal R_0 U_{n,s})\otimes D_{t,\mathbf h}(Y)\right]_{\tau,\beta}
                         \ge c_{\ell,\epsilon} N,\qquad
     s=t+\sum_i h_i,\qquad
     D_{t,\mathbf h}(Y)=\bigwedge^t Y\otimes\bigotimes_i\bigwedge^{h_i}Y .
                                                                    \tag{2}
$$
Here the $U_{n,s}$ may be the entire indicated small-spread spaces. Constants are positive and the assertion is for sufficiently large $a$. The auxiliary core tensor is omitted.

## 2. Finding the strip

Use a basis on each old core space, calling its elements colors. For each type and color with $n_{ijc}$ sites use the symmetric or exterior power of $Z_{ij}=\operatorname{Sym}^j W\otimes\bigwedge^iY$ according as $i$ is even or odd. Decompose into these profiles. Within each profile use the canonical section into ordered slots by signed averaging between sites, ordinary averaging of deficit slots within sites and alternation of row slots within sites.

Every nonzero vector of row type $\tau$ in this ordered tensor realization has a set of $L$ row positions on which total alternation is nonzero. Indeed in the $\tau$-isotypic tensor power a column alternator of length $L$ acts nontrivially on the Specht factor by the column criterion. The common kernel over all such sets is stable under the whole symmetric group and hence zero there by irreducibility. This applies with all other factors as coefficients. Alternation on every subset of the chosen set is then also nonzero, since composing with the larger normalized alternation gives the latter.

In some selected sites of the same type and color remove $k_i$ of these positions per site, with $1\le k_i\le i$. Use **one** total exterior power $\bigwedge^tY$ on all the removed slots, where $t$ is their number. Each remaining site has type $(i-k_i,j)$. At identical selected sites the interchange sign on the remaining factors is
$$
                             (-1)^i(-1)^{k_i}=(-1)^{i-k_i}.
$$
Indeed interchanging the two groups of removed letters inside the total exterior power contributes $(-1)^{k_i^2}$. Thus the image lies in the correct free product for the remaining sites once their colors are recorded separately. Alternating the selected slots and then taking this product loses no information about that alternating image: the tensors are already in the specified symmetry spaces, on which the corresponding quotient maps are isomorphisms in characteristic zero. A selected $(1,0)$ site with no letters left gives just the scalar factor. With the number of selected sites in each class fixed, permutations within each site and between equal sites carry all choices of positions to one another up to sign and relabelling. Thus one canonical map per set of class counts suffices.

We give the selection rule, including its cost. Take $\xi=\ell/10^5$, and fix $I$ so large that $I\ge 512$ and $\xi I\ge4$. In the nonzero alternation of length $L$, the positions on sites with $j>i/2$ are at most $2E$. Those at $i<I$ with any deficit are at most $IE$. Discard these $o(a)$ positions from consideration.

### Bounded row degrees

If at least $\ell a/3$ of the original positions are on pure sites with $1\le i<I$, some one of the $C=\sum_{i=1}^{I-1}(i+2)$ classes of given type and color contains at least $\ell a/(3C)$ positions, lying on at least $\ell a/(3CI)$ sites. Take one per site on exactly $t_0=\lfloor\ell a/(10^4 CI)\rfloor$ of those sites. Use a separate map for each possible class. For $i>1$ this requires only one extra color at $(i-1,0)$ beyond the original ones. Counts of selected and unselected sites are recorded separately. For $i=1$ the selected sites disappear, but their number is fixed by $t_0$.

### Large row degrees

Otherwise at least $\ell a/2$ positions are on sites with $i\ge I$, $j\le i/2$. Use $k_i=\lfloor\xi i\rfloor$. Sites with fewer than $k_i$ of the chosen positions contain fewer than $\xi J\le2\xi a$ of them in total. From every other eligible site take $k_i$ positions. Thus
$$
             t\ge(\xi/2)(\ell a/2-2\xi a),\qquad
             t\le\xi J\le2\xi a .
$$
Both selections obey (1) for some $\delta>0$. A selected site now has $i'=i-\lfloor\xi i\rfloor\ge128$ and $j\le3i'/4$. At a given output type $(i',j)$ there are at most two possible values of $i$ since $i'=\lceil(1-\xi)i\rceil$. For each such value the old color count $2+i-j$ is at most $2(2+i'-j)$. Thus in addition to all unselected colors at that output type, four times the old dimension there suffices to tag the original type and color of every selected site.

### Counting all choices

For the bounded rule there are only $C$ maps, with zero used for unavailable counts. Within each map use disjoint colors for the new and old classes. For the large rule use all choices of numbers selected per class with $t$ in (1), as a direct sum of maps. **There is no factor for the number of choices in the dimension upper bound.** For fixed $t$ the output color occupations determine the original profile and all selected counts since the new tags distinguish the original types and colors from each other and from unselected sites. Hence their images are in disjoint profile spaces. The bounded maps can be counted separately, losing a fixed factor at most $C+1$. Within each bounded map the same recoverability holds, also for the disappearing class of known size.

These maps, taken together, are injective on the required highest spaces. For a nonzero vector take a nonzero profile component and apply the alternation test. One of the maps is nonzero on it and other profiles cannot cancel that component. This proves the upper bound on $N$ by a fixed constant times the sum over $t$ of the prescribed multiplicities in $\bigwedge^t Y$ times the enlarged free spaces of row degree $J-t$ and deficit degree $E$. We may enlarge these spaces further using the following counts on all occurring types with $p\ge1$.

* Allow $p+1$ colors at pure types, including four at $(1,0)$, and $p$ at the other types.
* At $i\ge128$ and $j\le3i/4$ allow $5p$ colors instead.

There is no type $(0,1)$ introduced. All the maps act on the full alphabet representations, and no choice of a highest vector basis on $Y$ is needed.

## 3. Passing to ternary coordinates with no pure linear sites

We adapt [the free counting argument](../packed-rows/Counts.md). We detail the changes for the dimension, the extra colors and the small exterior factors in (2).

The ternary dimension is $D=\binom{p+2}2$. On pure types $i\ge2$ use initially at most $\lfloor D/3\rfloor$ mixed core monomials. This contains $p+1$ since $p\ge4$ and $D/3\ge p+1$. It also contains $5p$ for $p\ge128$. On the other types in the second bullet $p\ge34$ so the full space contains $5p$. At $(1,1)$ there are five available coordinates after the deletion, more than the two old ones. All remaining nonpure types use their full spaces.

For fixed $t$ separate the pure linear sites and use exterior Cauchy with four colors. The labels $\nu=(u_1,u_2,u_3,u_4)$ contribute $\mathbb S_{\nu'}Y$ with multiplicity at most $\prod_i(1+u_i)^4$. Embed this $Y$ module into $\bigotimes_i\bigwedge^{u_i}Y$. Put $u_i=kq_i+h_i$ with $0\le h_i<k$. By [even regrouping](../packed-rows/Counts.md#2-recording-many-linear-sites) there is an inclusion
$$
          \bigwedge^{u_i}Y\ \hookrightarrow\
            \operatorname{Sym}^{q_i}(\bigwedge^kY)
                                      \otimes\bigwedge^{h_i}Y .
$$
The last factor joins the distinguished $\bigwedge^tY$ in (2). For the first use eight new colors for each index $i$ at the pure type $k=64$. Indeed $\lfloor\binom{68}2/3\rfloor\ge67+32$. By Cauchy these give multiplicity $\binom{q_i+7}7\ge c(1+u_i)^7$. Consequently the sum over the four $u_i$ costs only a constant since $\sum_{u\ge0}(1+u)^{-3}<\infty$. There are no pure linear sites inside $\mathcal F$.

For the sites with $i>B_*,\ j\le i/2$, use [splitting into separately colored pieces](../packed-rows/Counts.md#3-splitting-a-large-exterior-power) with $K=48$. The old core dimensions, even enlarged, are at most $C a$. Each list of $m$ such sites has at least $48$ pieces per site with $i'-j'\ge B_*/432$, $i'\le B_*$. There are $O(a^{1/4})$ pieces in all. Per piece take $a$ separate colors. The available dimension is at least a constant times $B_*^2$, even with the one-third cap on pure types. The old enlarged coordinates at a given piece type use only $O(B_*)$ colors. Thus the $O(a^{5/4})$ reserve fits for large $a$. This gains at least $a^{5m}$ compared with the old dimensions. There are at most $(C'a^2)^m$ lists. The sum of the reciprocal gains times the number of lists is bounded. All unchanged sites with $i>B_*$ have $i<2E$ and are nonpure.

These arguments transfer the dimension bound of Section 2 to (2) with the restricted free coordinate counts, before the spread condition. In more detail, at any fixed $\nu$ and list, disjoint color sets separate the recorded pieces from the unchanged algebra and from each other. The entire representation includes the indicated multiples of the old spaces with the same two alphabet actions, including the external exterior factors. Different $\nu$ and lists need no common injection, by the summable reciprocal bounds. Every site inside $\mathcal F$ uses either at least two row letters or at least one deficit letter, giving $n\le(J-s)/2+E$.

## 4. Restricting the spread

Apply [the fixed-dimensional rank argument](../packed-rows/Counts.md#5-small-spread-before-restriction) with $d=3$ on the factors internal to $\mathcal F$. The two alphabet multiplicities can throughout include $D_{t,\mathbf h}(Y)$. In the high-degree part the [compressed trace estimate](../full-rows/Spread.md#1-a-trace-estimate-with-a-restriction) uses $\sum n_{ij}p=O(a)$, $\max p\le 2+\max(B_*,2E)=o(a)$ and at least $D-3$ surviving coordinates. For $p\ge I'$ with large constant $I'$ the mean Casimir is $o(a^2)+O(a^2/(I')^2)$. Thus at spread $\epsilon a/3$ at least half this part of the restricted dimension is retained for suitable $I'$. The nonpure types below $I'$ cost degree $O(I'E)=o(a)$.

For a remaining pure type, $p\ge4$. The bounded-degree argument needs for each $h\le\lfloor D/3\rfloor$ a balanced $h$-plane on the mixed ternary monomials of degree $p$. Rotate the three core letters. At most one mixed monomial is periodic with shorter period, so there are at least $D-4$ mixed monomials in full orbits. Reserve the orbit of $(p-2,2,0)$, whose distinct members differ by more than one replacement even at $p=4$. Write $h=3v+w$, $1\le w\le3$. Take $v$ other full orbits and $w$ Fourier combinations on the reserved one. This gives the balanced plane in the surviving coordinates by the diagonal and off-diagonal trace test. Thus the rectangular invariants used in [the bounded-degree proof](../packed-rows/Counts.md#5-small-spread-before-restriction) remain nonzero after restriction. Removing a fixed large fraction of the columns of each label, rounding down to invariant steps and multiplying back, gives spread at most $\epsilon a/3$ on their combined product with a positive constant fraction of the restricted dimension by Weyl dimension. There are only finitely many types below $I'$.

The spread selection is in the full core spaces and the rank is after the coordinate deletions, so it applies to $\mathcal R_0 U_{n,s}$ exactly as in (2). This proves the lemma. $\square$
