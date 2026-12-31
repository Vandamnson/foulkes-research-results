# A weight comparison with growing rank and prescribed permutation character

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. We use [the earlier weight lemma](../fixed-excess-ties/Lemma.md) (WL) for matrix Cauchy, dominance and the two-coordinate weight transfers. The argument here gives explicit uniform powers. Section 5 chooses the weights used in the [ordinary comparison](Proof.md).

## 1. Statement

Write $K_{\lambda,\alpha}$ for a weight multiplicity in $\mathbf S_\lambda\mathbb C^n$ and $K^\chi_{\lambda,\beta}$ for the multiplicity of a fixed linear character $\chi$ of a subgroup $G$ of the permutation matrices stabilizing the weight $\beta$. The notation $x^\downarrow$ denotes decreasing rearrangement.

**Lemma (proposed).** Suppose $a>0$, $n=m+r$ and
$$
       m\ge10000,\qquad r\ge2,\qquad n\le4m,\qquad n\le a^{.0405}.
$$
Let $\alpha,\beta$ be nonnegative integer lists of length $n$ of equal total, $v=\max\alpha_i\ge a^{.49}/2$. Let at least $m$ entries of $\alpha$ be at most an integer $s_*\in[0,n]$. Suppose $K_{\lambda,\alpha}>0$,
$$
     \lambda_2\ge a^{.38},\qquad
     \sum_{i=1}^j(\alpha_i^\downarrow-\beta_i^\downarrow)
                      \ \ge\ v/n^3 \qquad(1\le j<n).
$$
Then uniformly in all these data,
$$
              K^\chi_{\lambda,\beta}
                    \ \ge\ a^{m/200} K_{\lambda,\alpha}.             \tag{1}
$$

The margin is from the input **weight**. The earlier fixed-rank estimate uses a margin from the highest weight. We use an interpolation on the moment curve to control the permutation character. The multiplicity growth comes from modifying interlacing patterns, storing the original short steps as residues.

## 2. A polynomial-size rectangular shift

Here assume $n\ge5$. For $2\le p\le n-2$ there are integers $D\le2n^6$ and $w=pD/n$ such that
$$
       K^\chi_{\lambda,\beta}\ge |G|^{-1}K_{\lambda-(D^p),\,\beta-w\mathbf1}
             \quad \text{if}\quad
       \lambda_p-\lambda_{p+1}\ge D,\quad \min_i\beta_i\ge w.             \tag{2}
$$
In this section no growth hypothesis is needed.

Use the first $p$ rows of a matrix of generators as in WL §3. For an ordered four-tuple $Q=(i,j,k,l)$ of distinct columns take a set $T$ of $p-2$ other columns in a fixed order. With ordered column indices on each minor, put
$$
         R_Q=\frac{\Delta_{Tij}\Delta_{Tkl}}{\Delta_{Tik}\Delta_{Tjl}}.
$$
For each of the $n-3$ tuples $(1,2,3,l)$ with $4\le l\le n$, fix any such $T$, separately for the different tuples. The ratios have weight zero in the columns.

Specialize column $i$ in these rows to $(1,z_i,\ldots,z_i^{p-1})^{\mathsf T}$ with algebraically independent $z_i$. By the Vandermonde determinant, every denominator is nonzero. In every permuted copy of each chosen tuple the ratio becomes
$$
             \frac{(z_j-z_i)(z_l-z_k)}{(z_k-z_i)(z_l-z_j)}              \tag{3}
$$
at the permuted indices, since all factors involving a column of $T$ cancel. In particular each ratio takes at most $n^4$ distinct values over all permutations.

The tuple of these values distinguishes all $n!$ permutations. Indeed, a permutation fixing all the values must preserve the four-set of every chosen tuple, since the irreducible factors of its ratio involve exactly that four-set. The intersection of the four-sets is $\{1,2,3\}$ since $n\ge5$. Thus every $l\ge4$ is fixed. In the tuple $(1,2,3,4)$ the factors involving $4$ in the numerator and denominator force $3,2$ to be fixed respectively, so the permutation is the identity. Applying a relabelling gives the assertion for any two permutations.

For each chosen ratio permit exponents $0,\ldots,n^4-1$ in monomials of the ratios. The matrix of these monomials at the permuted specializations has row rank $n!$ over $\mathbb C(z_1,\ldots,z_n)$. Indeed for each point, multiply the separate univariate Lagrange polynomials for its individual coordinates. This gives its indicator on the finite set of tuples. The interpolation coefficients are needed only to prove the rank assertion.

To clear denominators, take the product of the denominators of the $n-3$ chosen ratios, each raised to $n^4-1$. Multiply together the $n$ cyclic shifts of this product, including the identity shift, and denote the result by $B_0$. It is a product of
$$
                      D=2n(n-3)(n^4-1)
$$
minors with equal column weights $w=pD/n$. Multiplying each monomial by $B_0$ yields polynomials of row highest type $(D^p)$ and column weight $w\mathbf1$. They have full evaluation rank, because the row scalings by the permuted specializations of $B_0$ are nonzero.

Select $|G|$ polynomials $C_j$ with invertible evaluation matrix on the rows indexed by $G$. The matrix $(\pi C_j)_{\pi\in G,j}$ is invertible over the rational function field of the generic matrix, by its nonzero specialized determinant. For any polynomial $f$ in the weight space on the right in (2), take the $|G|$ projections
$$
                 |G|^{-1}\sum_{\pi\in G}\chi(\pi)^{-1}\pi(C_j f).
$$
These belong to the weight space and character on the left. Joint vanishing gives $\pi f=0$ for every $\pi$ by matrix invertibility. This proves (2).

## 3. An interval free of entries

Arrange $\alpha$ with the $m$ chosen small entries last. Input dominance gives $\sum_{i>r}\lambda_i\le m s_*$. Choose $2\le p\le r$ with
$$
  \Delta=\lambda_p-\lambda_{p+1}\ \ge\
           \frac{\lambda_2-ms_*}{r-1}\ge \frac{a^{.38}}{2n}.
$$
This follows by summing the gaps from $2$ through $r$. Denote the two integers $D,w$ in §2 at this $p$ by $D_0,w$. Define
$$
   J=\lceil a^{.17}\rceil,\qquad L=2J(s_*+1),\quad h=2\lfloor m/2\rfloor,
      \qquad D=hL/2,\qquad H=D_0+D .
$$
We have, uniformly,
$$
       \Delta-ms_*-1\ge 2r^2 H,\qquad
                  v/n^3\ge pD_0+2D.                                \tag{4}
$$
Here are numerical details. We have $a>2^{320}$ from $10000\le n\le a^{.0405}$. Since $r^2m\le4n^3/27$, $D\le4ma^{.17}n$ and $D_0\le2n^6$,
$$
   2r^2H+ms_*+1\le 4a^{.324}+\tfrac{32}{27}a^{.332}+2a^{.081}
                   <a^{.3395}/2 .
$$
Also $pD_0+2D\le10a^{.2835}<a^{.3685}/2\le v/n^3$. These prove (4). The margin at $n-1$ bounds $\min_i\beta_i$ from below by $v/n^3$. Thus (2) applies.

Represent $K_{\lambda,\alpha}$ by Gelfand–Tsetlin patterns, that is, chains of interlacing partitions $\rho^i$ of length at most $i$, top $\rho^n=\lambda$, step sizes $|\rho^i|-|\rho^{i-1}|=\alpha_i$. This is repeated branching by one letter. At level $r$ write $\mu=\rho^r$. For every input $\mu_p\ge\lambda_p-ms_*$, $\mu_{p+1}\le\lambda_{p+1}$ with zero padding. In the common open interval $(\lambda_{p+1},\lambda_p-ms_*)$ take $2r^2$ disjoint consecutive integer blocks of size $H$. Each pattern meets at most $r(r+1)/2$ such blocks in levels $1,\ldots,r$. Thus some single block $\{c+1,\ldots,c+H\}$ misses at least half the patterns. Retain those patterns.

In all levels through $r$ subtract $H$ from entries above the block. The map is strictly increasing on the allowed integers and hence injective on these partial patterns. Interlacing shows that the number of shifted entries increases by zero or one from one level to the next, ending at $p$ shifted entries at level $r$. Thus $\alpha_i$ for $i\le r$ has been reduced by $H$ on a subset $S$ of size $p$. Restrict to one $S$ retaining at least a fraction $1/\binom rp$ of the retained patterns. Choose any subset $S'\subset S$ of size $p-2$. Add $D$ to the first $|S'\cap[1,i]|$ entries at each level $i\le r$. This adds an interlacing pattern of top $(D^{p-2})$ and weight $D$ on $S'$ only. We have obtained the intermediate level
$$
      \mu'=\mu-(D_0^p)-D(\mathbf e_{p-1}+\mathbf e_p).
$$

## 4. Many interlacing chains with the same new weight

At levels from $n$ down to $r$ change each partition by subtracting $(D_0^p)$ and then subtracting cumulative quantities $A,B$ from rows $p-1,p$. Start $A=B=0$. Use the first $h$ downward steps, giving no further increments on the final step if $m$ is odd.

* The first increment of $(A,B)$ is $(0,L)$.
* In the $h-2$ interior steps, choose increments $(x,L-x)$ with $x\in\{0,s_*+1,\ldots,L\}$ a multiple of $s_*+1$. Require $\sum x=(h-2)L/2$ and every partial sum of the interior differences $L-2x$ to be nonnegative.
* The last active step has increment $(L,0)$.

The final values are $A=B=D$, meeting the modified lower pattern. For $b'=h-2$, the number of choices is at least
$$
                    \frac{(2J+1)^{b'}}{b'(Jb'+1)}.                \tag{5}
$$
Indeed, writing $b'=2t$ and $c_i=[z^i](1+\cdots+z^{2J})^t$, symmetry and Cauchy–Schwarz give the number satisfying just the total constraint as
$$
            \sum_{i=0}^{2Jt}c_i^2\ \ge\ (2J+1)^{b'}/(Jb'+1).
$$
Each sequence of differences with sum zero can be cyclically shifted just after a minimum partial sum to make every partial sum nonnegative. An orbit contains at most $b'$ sequences, even in the periodic case. This proves (5).

The following interlacing checks include the transitions at level $r$. For each downward step the new cumulative $A$ is at most the previous $B$. This holds at the first step, and before each interior step the lead $B-A$ is at least $L$. Before the last active step the lead is $L$, and afterwards both totals are equal. Thus row $p-1$ of the lower level remains at least row $p$ of the preceding level. For row $p$ compared with row $p+1$, the original difference between levels is at least $\Delta-ms_*$ and the total reduction is at most $H$. All other inequalities follow since the reductions on a fixed row never decrease downwards and at rows above $p-1$ they stay at $D_0$. The entries remain nonnegative since $\lambda_p-ms_*\ge H$.

At each of the $m$ upper steps the old row decrements were between $0$ and $s_*$. Thus the new decrements on rows $p-1,p$ modulo $s_*+1$ recover the old ones, and their differences recover the choices. The new top is $\lambda'=\lambda-(D_0^p)$. In the lower pattern undo the fixed addition from $S'$, then invert the common block collapse. We have a joint injection on the retained patterns and the choices (5).

All resulting patterns have the same weight $\alpha'$. Among the first $r$ letters the decreases are $D_0$ on $S'$ and $H$ on $S\setminus S'$, with no other changes. Each active upper letter increases by $L$. The total negative change is exactly $pD_0+2D$. Thus the sum of the largest $j$ entries decreases by at most this number, for every $j$. It follows from (4) and the input margin that $\alpha'$ dominates $\beta'=\beta-w\mathbf1$, since the totals agree. Two-coordinate transfers give $K_{\lambda',\beta'}\ge K_{\lambda',\alpha'}$.

Combining with (2) we obtain
$$
       \frac{K^\chi_{\lambda,\beta}}{K_{\lambda,\alpha}}
            \ \ge\ \frac{(2J+1)^{b'}}
             {2\binom rp |G|\, b'(Jb'+1)} .                         \tag{6}
$$
By AM–GM and $r=n-m$,
$$
     2\binom rp |G|\le 2^{r+1} n!
      \le 2^{r+1}\big((n+1)/2\big)^n
      \le 2e\,2^{-m}n^n\le n^n\le a^{.162m}.
$$
Also $b'\ge m-3$ and $b'(Jb'+1)\le3a^{.251}\le a^{.26}$. As $J\ge a^{.17}$, the exponent of $a$ on the right is at least $.008m-.77\ge m/200$ for $m\ge10000$. This proves (1). $\square$

## 5. Balancing with a linear bound on the number of coincident sites

This gives an application in which $n\le4m$. Take a changed list $y$ of length $h\ge m+2$, maximum $v$, and $m$ entries at most $s_*$, with $h\le1.05m$ and $0\le s_*\le h$. Suppose $m\ge10000$, $4m\le a^{.0405}$, $v\ge a^{.49}/2$ and $a>0$. These hypotheses imply $v\ge1000h^2$. Assume at most $1.05v$ other old positions can have degrees in the interval $[v/(10h),(1-1/(10h))v]$. Other positions are unrestricted. Then one can choose $h$ replacement entries with the same sum, using at most three distinct values, so that the following hold.

* Each replacement entry lies in that interval.
* On adjoining every old position at these new values, the total size $n$ of the enlarged list is at most $4m$.
* Write $\alpha$ for the enlarged input list and $\beta$ for the enlarged output. At every proper prefix, $\alpha^\downarrow$ has surplus at least $v/n^3$ over $\beta^\downarrow$.

Thus (1) applies to every input constituent with $\lambda_2\ge a^{.38}$, and one may impose the full character conditions among all coincident degrees in the enlarged list.

To prove the assertions, put $H=\lfloor h/2\rfloor$, $J=h-H$, and let $\bar y$ be the mean. For every integer $p$ within $0.8v/h$ of $\bar y$, take $H$ entries $p$ and the remaining $J$ entries as balanced as possible at mean $p'=(h\bar y-Hp)/J$. Each new entry is within $0.8v/h+1$ of $\bar y$. Since the old list contains $v$ and an entry at most $s_*$, all new entries are in the required interval. Each other old degree can occur as $p$ for one choice, and as a floor or ceiling of $p'$ for at most three choices. Indeed $|p'-x|<1$ restricts $p$ to an open interval of length $2J/H\le3$. Over at least $1.6v/h-1$ choices of $p$, the average number of old entries in the new groups is at most
$$
                   \frac{4\cdot1.05v}{1.6v/h-1}\le 2.65h .
$$
Choose $p$ attaining at most this bound. Then $n\le3.65h\le4m$.

For a proper nonempty prefix using $0<j<h$ new entries, replace those by the largest $j$ original entries. The surplus estimate of WL §6 gives an increase of at least
$$
             \min(j,h-j)\left((v-s_*)/h-0.8v/h-1\right)\ge v/(10h).
$$
For a prefix using no new entries exchange one old entry for $v$. For a prefix using all the new entries restore the original list and exchange its smallest degree for one omitted unchanged entry. These operations give an increase of at least $v/(10h)-s_*\ge v/(20h)\ge v/n^3$, proving the margin.

At fixed $h,v$ the three degrees and their counts require at most $(v+1)^3(h+1)^3$ choices.
