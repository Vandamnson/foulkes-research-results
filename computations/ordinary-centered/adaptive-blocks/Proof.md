# Variable block sizes and a total marker bound

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending. This extends [Ordered blocks](../ordered-blocks/Proof.md), abbreviated OB, and its [companion](../ordered-blocks/Direct-blocks.md), abbreviated DB.

## 1. Statement

Take $b=a+g$, $g\ge1$, and $\lambda\vdash ab$ with $a-m\ge2$ positive parts, $m\ge0$. Continue the partition by zeros. Put
$$
 q=\lambda_2=a+s,\quad s\ge2,\quad H=s-1,\quad e=\lambda_1-q,\quad W=m+1,
 \qquad S=\sum_{i=2}^a(\lambda_i-a-1)_+ .
$$
Use any integer $J\ge2$ satisfying at least one of the conditions from OB,
$$
\begin{array}{ll}
 {\rm(i)}&\displaystyle\sum_{i=2}^{J+2}\lambda_i<(J+1)(a+1),\\
 {\rm(ii)}&\displaystyle a\text{ even},\qquad S<J,\\
 {\rm(iii)}&\displaystyle J\ge s+\sum_{i=2}^a(\lambda_i-a)_+ .
\end{array}
$$
Define
$$
 \begin{aligned}
 Z_0&=W+1,\qquad M=J+W-1,\qquad B=H+S,\qquad B_*=B+W+2,\\
 L&=B_*+M,\qquad M_0=
 \begin{cases}
      J &\text{if (i) or (iii) holds},\\
      M &\text{otherwise}.
 \end{cases}
 \end{aligned}
$$
**Theorem (proposed).** Suppose $e\ge(m+g)a$. Then the ordinary comparison
$$
        [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
holds if
$$
   q\ge Z_0^2\lceil\log_2(2Z_0)\rceil
                      \min\{2^{18}L,\ 2^{12}M_0 H\}.                \tag{1}
$$
At fixed $m$ the first-row condition can be replaced by $a\ge3P_{m+1}(g)$ from [Polynomial row thresholds](../fixed-rank-polynomials/Proof.md). This alternative is nonexplicit. Indeed the penultimate positive part estimate of DB, Section 10, uses only $H+S$, bounded here by $L$ and also by $(J+1)H$ as in DB.

The two bounds in (1) have different uses. The first grows linearly in $J+H+S$ at fixed $m$, allowing a large range of second parts. The second uses the total number of markers in a contributing tree. Under (i) or (iii) it saves a factor of $W$ in the OB bound. For instance, take
$$
   \lambda=\big((m+g+1)a+s,\ a+s,\ a^{a-m-4},\ (a-s)^2\big),
        \qquad 2\le s<a,\qquad m\le a-4 .
$$
The size is $ab$ and $e=(m+g)a$. Condition (i) holds at $J=s$ and $S=H$. Thus for fixed $m$ the first bound permits $s$ proportional to $a$, and for fixed $s$ the second permits $m$ proportional to $\sqrt{a/\log a}$, with sufficiently small constants and arbitrary gap. The constants in (1) are large. The unrestricted conjecture remains open here.

In Sections 2–9 we assume $q\ge2^{18}Z_0^2\lceil\log_2(2Z_0)\rceil L$ and $e\ge(m+g)a$ to prove the first bound. Section 10 applies the total marker argument of Section 9.1 directly to OB to prove the second.

The use of variable block sizes rests on the fact that the first $H$ letters are present in almost all sites in the relevant weights. If a marker has $s-n$ such letters, there are at most $n-1$ further letters in it. The auxiliary set of letters for an ordinary satellite will have size comparable to $n$, independently of the sizes of the other markers. Both the equivariance of an insertion with this property and the use of a single supply of letters at many scales need proof.

## 2. The weights to be tested

Work in the notation of DB §§2–3, with the generators indexed by ordered trees of total level $w\le W$, retaining only trees having at most $M$ markers in total. Each vertex still has count at most $J$. We justify this additional restriction in §9.1. Denote the first $H$ letters by $A$. For a weight $\nu$ at $k$ sites put
$$
 d_A(k,\nu)=kH-\sum_{i\in A}\nu_i.
$$
This statistic is additive and nonnegative on site variables. For $\rho'$ at $a$ sites, or $\rho'+\delta$ at $a+1$ sites, it is $B$. Indeed $\sum_{i\le H}\rho'_i=H(a-1)-S$. A determinant assigned one site does not change the statistic. A marker product with $d_A\le B_*$ has at most $B_*$ letters outside $A$, counting repetitions, since each marker has size at most $H$. In particular its total size need not be small.

We will prove the positive Koszul exactness and associated graded identity of DB §8 through $a+1$ sites in all weights with $d_A\le B_*$. This is an additive region, in the sense that every factor of any monomial in the region is in the region. The generator maps intertwine contractions in the same region. We explain in §9 why this restricted statement suffices.

## 3. A family of equivariant insertions

Keep the single-marker generators of DB §3. For $j\ge2$ use exactly the groups and coordinates of OB §2. After the coordinate change use $I$ for the set in the reserved mean, $\beta$ for the literal degree of site $D$, and $d_i$ for each other satellite degree in its centered coordinate. Use the enlarged degree spaces of OB §2, retaining only $|I|\le 2L$. Restriction of the original marker space is still injective in the required region. In fact its entire transformed expansion there has $|I|\le H+B_*\le2L$, because the total weight on letters outside $A$ did not change. The degree projection defining the enlargement is equivariant even on weights outside our region.

Put
$$
 K=128Z_0,\qquad P=10KL,\qquad \kappa\in\{0,1\},\quad
                         \kappa\equiv q-s\pmod2 .
$$
Order the satellites initially by their groups. Let $g_i$ be the group number in DB §4. For $i\ne D$ put $t_i=s-d_i$. Choose all profiles of positive integers $\ell_i$ with the following properties.
* For $i\ne D$, $p_i=d_i+\ell_i\ge s$ has parity $q$.
* $\ell_D=4KL+2g_D+\eta$ where $\eta\in\{0,1\}$ gives even $\sum_i\ell_i$, and $\sum_i\ell_i\le9KL$. This records the group of the distinguished singleton even when it is the only satellite.

A profile does not depend on $I$ or $\beta$. For the test only, let $p_D$ be the member of $\{\beta+\ell_D-1,\beta+\ell_D\}$ of parity $q$ and put $d_D=\beta$. Use the prefix
$$
 \Delta^{q-\sum_i\ell_i}
 \prod_{c=0}^w\Delta_{D,c}^{\,2L+2}
 \left(\sum_{c=0}^w\prod_i
             \left(\Delta_{i,c}-\frac{\Delta}{w+1}\right)^{r_i}\right),
 \qquad
 r_i=\ell_i-(w+1)(2L+2)\mathbf{1}_{i=D}.                            \tag{2}
$$
Here $r_D>0$ and $\sum_i r_i$ is even. In the ordinary notation for minors, this is the variant of OB (2) that concentrates the compulsory omissions at $D$. Each core site is omitted in at least $2L+2$ factors. The prefix is translation invariant and has character $\operatorname{sgn}^q$ on the core. The insertion, projection and symbol conventions are exactly those of OB §2.

Take a sum over the labelled profiles, giving each the scalar
$$
 u^{-\sum_i\ell_i}\ v^{\sum_{i\ne D}2p_i(Kt_i+2g_i)}               \tag{3}
$$
for two common nonzero parameters $u,v$. This sum respects all equal-degree group permutations, by reindexing profiles. It is equivariant on letters. The parameters will be chosen generically. There is no dependence in the definition on which letters are in $A$.

At an ordinary satellite the actual degree is at most $d_i+\ell_i$, and the literal satellite has degree at most $\beta+\ell_D$, all at most $P$. At the core the marker contribution may include centered satellite letters shifted to the mean in addition to $I$. We therefore specify how the full-site symbol is handled. First perform this construction in the algebra allowing that symbol and then set the symbol to zero. On the original marker space in our region the full symbol is absent even before setting it to zero. Indeed every marker letter reaching a core position is from the original marker weight. There are at most $H+B_*<2L+2$ distinct such letters. This is fewer than the number of compulsory omissions at the position. The same observation applies after any further contractions that remain in the region. Thus on the original spaces the construction commutes with contractions as in DB (5) throughout the region. For the enlarged spaces we require only Koszul exactness. There we have already projected away every full symbol, and in the terms tested below the only added core letters are precisely $I$.

## 4. Forcing the length of each word

Throughout a fixed Koszul complex the initial filtrations of OB §3 retain $w+1$ large sites of size $>P$, only polynomial small variables, and the prescribed minimal number of exterior large variables. The core supplies all large sites. At the next step use largest small degrees, including the power of $u$ in (3) and taking $u$ large. The total small degree minus $\sum_i\ell_i$ is at most $\sum_i d_i-\varepsilon$ where $\varepsilon\in\{0,1\}$ is the forced parity loss at $D$. It is fixed for each generator, because $\sum_i\ell_i$ is even and all $p_i$ have parity $q$. Equality requires the sizes $p_i$ on every satellite, with all centered marker letters remaining at their satellites. Only $I$ is added to the core.

Maximize next the total number of $A$ letters on the core, using bound $wH+|I\cap A|$ on each Koszul marker. Equality forces the prefix to use no $A$ letter on any satellite. The $A$ intersections of each satellite and its own marker are consequently equal. Write
$$
             n_i=s-|T_i\cap A|,\qquad 1\le t_i\le n_i\le s,
$$
where $T_i$ is the actual old set at the satellite, with $t_D=s-\beta$. Thus the output variable at that satellite also determines $n_i$. The outside data use $n_i-t_i$ letters.

The desired sizes are
$$
 p_i^*=s+\kappa+Kn_i+Kt_i+2g_i\quad(i\ne D),\qquad
 p_D^*=\beta+4KL+2g_D+\eta-\varepsilon.                                               \tag{4}
$$
For all the enlarged basis vectors in the region, $\sum_i n_i\le M+B_*=L$ since $n_i-1=H-|T_i\cap A|$. These sizes are available. The ordinary satellites require $\ell_i=p_i^*-d_i$ between $Kn_i$ and $3Kn_i$. The distinguished power $\ell_D$ is then fixed as in §3, independently of $\beta$ and $I$. It lies between $4KL$ and $5KL$, giving the remaining profile bounds.

We can force (4) without using letter-dependent coefficients in the GL-equivariant insertion. For a small variable of size $p$ and $A$ intersection of size $s-n$, give it weight
$$
                    -p^2+2p(s+\kappa+Kn).
$$
At sizes in the literal range $p\ge 3KL-1$ instead give it weight zero. To ensure this distinction for every contributing profile we impose the additional profile condition
$$
                      p_i<3KL-1\qquad(i\ne D).                       \tag{5}
$$
This is independent of $I,\beta$ and holds for (4), since $n_i\le s$ and $L\ge s+W+2$ and $2g_i\le10W+2<K$. Take $v$ large and include its exponent in (3). Subtract on each Koszul marker the sum of $(p_i^*)^2$ for its own old data over $i\ne D$ only. This quantity is well defined even within permuted equal-degree groups. The resulting adjusted weight of a differential entry is
$$
                          -\sum_{i\ne D}(p_i-p_i^*)^2\le0.
$$
The retained terms have exactly (4), since fixing the ordinary satellite sizes determines $\eta$ and the literal size was already maximal at the first step. At each ordinary satellite, the size and $n_i$ now recover $t_i,g_i$, since $2g_i<K$. The size at $D$ records that it is the distinguished satellite.

The uses of $u,v$ are ordinary diagonal degenerations of finite complexes. Scale the ring variables and the Koszul markers by the indicated powers of the corresponding parameter in the basis change, retaining its constant term at infinity after the nonpositive adjusted weights. At every other filtration one may introduce a separate parameter in the same way. If the final complex is exact in positive degrees, nonvanishing minors give exactness before taking each limit in reverse order. Equivalently work over the rational function field in the remaining parameters at each step. There are finitely many degrees, sectors and subsets at the prescribed site bound, so one common choice of $u,v$ works.

## 5. Words at several scales

Write
$$
 N_0=\left\lfloor\frac{q}{256K}\right\rfloor,\qquad
 R=\left\lfloor\frac{q}{16 Z_0}\right\rfloor .
$$
Outside $A$ use banks of $N_0$ blocks $U_1,\ldots,U_{N_0}$ and $2N_0$ blocks $V_1,\ldots,V_{2N_0}$, each of size $64K$. Outside them and $A$ also reserve an array of $R$ rows of $Z_0$ letters. The banks use at most $3q/4$ letters and the array at most $q/16$. In particular all these choices fit. An aligned interval of scale $r$, a power of two, consists of $r$ consecutive blocks in one bank starting at $u\equiv1\bmod r$. Intersecting aligned intervals are nested. Use all scales through the first power of two at least $L$.

At an ordinary satellite take $r$ to be the first power of two at least $n_i$. At $D$ use the first power of two at least $L$. Then
$$
             \sum_i r_i^{\rm sc}\le4L,                             \tag{6}
$$
where here $r_i^{\rm sc}$ means the scale, distinct from the prefix exponent in (2). At each aligned interval of scale $r$ choose one word for every admissible tuple
$$
 (p,d,b,c,F_U,F_V,f,\tau),\qquad
 0\le b\le r,\quad 0\le c<Q_r,\quad 1\le f\le Q_r,\quad
 0\le\tau<r,\qquad Q_r=2^{16} K r .
$$
The two sets $F_U,F_V$ are subsets of $[64Kr]$ of size at most $2r$. The sizes $p,d$ are any pair allowed by (4) at scale $r$, including $D$ at its designated scale. Thus $0\le p-s\le 6Kr$, $s-r\le d\le H$. Take the word length to be $\lfloor(p-d)/2\rfloor$ in the $U$ bank and $\lceil(p-d)/2\rceil$ in the $V$ bank. Both lengths are in $[Kr/4,3Kr]$ by (4). The word must avoid $F_U$ or $F_V$ respectively in local coordinates on the interval.

We require the following separation. For any one word $C$ of scale $r$ and any collection of words on pairwise disjoint aligned intervals in the same bank,
$$
            \left|C\setminus\bigcup C'\right|>2r                   \tag{7}
$$
unless $C$ itself, with the same tuple and interval, is in the collection. This includes a collection made of just one word.

### 5.1. Existence of the words

Construct in increasing scale and in any order within a scale. Always use at most $4K$ letters per individual block. The number of tuples at one interval is at most
$$
 (6Kr+1)(r+1)^2 r Q_r^2 \binom{64Kr+2r}{2r}^2\le 2^{C_K r},
 \qquad C_K=69+7\log_2 K .
$$
For instance use $\binom{64Kr+2r}{2r}\le(100K)^{2r}$ and $\log_2(r+1)\le r$. The base-two logarithm of the count is at most $(65+7\log_2 K)r+4\log_2 r$.

To choose a new word discard the blocks for which the forbidden set leaves fewer than $48K$ letters. There are at most $2r/(16K)$ such blocks. Distribute the required length over the other blocks as evenly as possible, so each quota is at most $4K$. Draw independently between blocks, uniformly without replacement from permitted letters within each block at its quota.

For a fixed family of earlier words on disjoint intervals inside the new interval (including equality), the occupied subset uses at most $4K$ letters per block. The probability that all but $2r$ letters of the new word of length $l$ land on it is at most
$$
                2^l 12^{-(l-2r)}\le 2^{-(0.6K-8)r}.
$$
Indeed one tests specified draw positions. The same bound with $r'$ applies to the probability that all but $2r'$ letters of an earlier word of scale $r'$ inside this interval are covered by the new word, by testing subsets of that earlier word. There are at most $2^{(C_K+2)r}$ families for the first test. An aligned interval of scale $r$ has $2r-1$ dyadic subintervals counting itself, and disjoint ones have sum of scales at most $r$.

For the second test require success at every dyadic subinterval, including equality. On one subinterval of scale $r'$ the probability that some earlier word violates it is at most $2^{-(0.6K-8-C_K)r'}$. Even after conditioning on success on all proper dyadic subintervals the probability of failure here is at most $1/2$. To see this, induct by increasing scale. The events in the two child intervals are independent because the draws in distinct blocks are independent. By induction all proper tests together have probability at least $2^{-(2r'-2)}$, and dividing the preceding failure bound by this number suffices since $K\ge256$. The probability of all second tests together is thus at least $2^{-(2r-1)}$. This exceeds the first test failure bound $2^{-(0.6K-10-C_K)r}$. Both requirements can be met.

Nestedness now proves (7) at completion. If a collection contains a strictly larger interval meeting the tested one, it contains no other meeting interval, and the second test at construction of the larger word applies. Otherwise the first test on the tested word suffices, with the second test for a later word on the very same interval.

### 5.2. Paired words and variables

At position $i\in[1,M]$ choose an aligned $U$ interval of scale $r$ starting at $u$ and a $V$ interval starting at
$$
                  u+r\lfloor i/r\rfloor .
$$
Use the same tuple in them, with $\tau=i\bmod r$. Their two words together form a paired word $C$. The intervals and tuple recover $u$ and $i$. Write $b(S)$ for the number of letters of $S$ in $V$ blocks. Keep only small variables of the form
$$
                  x_{C,S}=u_{C\cup S},\qquad
  |S|=d,\quad S\cap C=\varnothing,\quad b(S)=b,\quad
                    n=s-|A\cap S|,                               \tag{8}
$$
requiring that $p,d,n$ and the scale agree with (4) for some ordinary group, or with the literal rule. In particular $|S\setminus A|\le r$. Every variable uniquely determines its description. Its size and $A$ intersection give the scale, then (7) identifies the halves using the outside-data bound. Once $C$ is recovered so is $S$. As in OB §4 this is implemented by a filtration counting unused variables.

## 6. Row tests

A test specifies a tree, an enlarged degree pattern and $I$, together with an ordered list of satellite sizes, scales and paired words of the preceding type. It suffices to include the compatible possibilities, with $n_i$ specified at ordinary satellites and any admissible $n_D$ at the literal one. Identical choices differing only in $n_D$ at fixed paired word and other data are a single row. The paired words avoid $I$ and their starts satisfy
$$
           u_i\ge u_{i-1}+2(r_{i-1}^{\rm sc}+r_i^{\rm sc}),\qquad
                              u_0=r_0^{\rm sc}=0.                  \tag{9}
$$
The intervals in each bank are therefore pairwise disjoint and strictly increasing, also after the rounded shifts in the second bank. The ranking argument of §8 will produce such rows. No assignment of actual old $S_i$ is part of a row. At $j=1$ use simply the level and reserved set as in OB.

### 6.1. A labelled coefficient

Put $U_{\rm all}=\bigcup_i C_i$. As in OB §3 the prefix and the $I$ letters at the mean have a nonzero labelled coefficient with exactly the $C_i$ on the satellites, core weight
$$
                        w\delta+1_I-1_{U_{\rm all}},                \tag{10}
$$
and at least $6R$ ordinary omissions per core position outside $I,U_{\rm all}$. These are letters occurring only on the other $w$ core positions. The large core parities are the prescribed minimal ones.

Indeed the profile at each position in this coefficient is unique. At $D$ its possible two prefix powers are distinguished by the required parity of the total $\sum_i\ell_i$. On the rank-one line of DB §5.2 the leading coefficient in the direction parameter is, up to nonzero constants,
$$
  \prod_c\nu_c^{\,2L+2}
  \left(\sum_c\nu_c^{\sum_i r_i}\right)
  (1+t)^{q-\sum_i\ell_i}\prod_i(z_i-1)^{\ell_i}.
$$
This is nonzero by the even exponent and generic real directions. Taking the coefficient of $t^{|I|}$ and the specified powers at satellites preserves nonvanishing. The divisibility and grid test of DB §5.3 applies with $E_0=R$ and $n=|I|$ because
$$
 \sum_i\ell_i+(w-1)|I|<R,\qquad
               Z_0(12R+2)+R+|I|<q .
$$
These follow from $|I|\le2L$, $\sum_i\ell_i\le9KL$ and (1). As in OB §3, proportional satellite columns ensure distinct letters across satellites. Permuting outside $I$ then gives the specified $C_i$. Only the prefix and mean, before multiplication by the satellite data, are being tested. The single-marker test is unchanged since $(q-H)/Z_0-2>6R$.

### 6.2. Separating the large coordinates

For each row choose $a+2$ copies of the core test, with common array omissions greater than $L$ between any positions of different copies. Use the independent permutations of OB §4.1. Skip the rows of the array meeting $I$ for each copy. For a fixed pair of positions from distinct copies the number $X$ of common assigned omissions has binomial mean
$$
        \mu\ge(R-4L)/Z_0\ge q/(20Z_0^2)\ge400L .
$$
The $6R$ omissions per core position suffice for the assigned permutations. As before $\Pr(X\le L)\le\exp(-0.9\mu)$.

For details of the simultaneous count put $x=q/L$. The number $N$ of positions in all copies satisfies
$$
          \log_2 N\le L(1000+60\log_2 Z_0+5\log_2 x).
$$
Indeed the scale sequences with sum at most $4L$ number at most $2^{4L}$ by compositions. Their tuples together cost at most $4C_K L$ bits. The starts have at most $\binom{q+L}L$ choices and $I$ has at most $\binom{q+2L}{2L}$ choices. The tree, level, count, degree pattern and copies cost at most the logarithm of
$$
                Z_0(a+2)WM 2^{4M}(H+1).
$$
Here every satellite degree and group except possibly $D$ is read from its tuple and size relation (4), as the group code is the residue modulo $K$ of $p-s-\kappa$. At $D$ the tuple also gives $d_D$. The displayed factors allow redundant choices. The tree count uses at most $4^{v-1}$ ordered shapes at $v$ vertices, $\binom Wv$ assignments of positive levels of total at most $W$ and $\binom Mv$ assignments of positive counts of total at most $M$. Their sum over $v$ is at most $2^{4M}$ since $W\le M$. We also used $\binom{q+c}c\le(3(q+c)/c)^c$ and $H,M,W\le L$. At $x_0=2^{18} Z_0^2\lceil\log_2(2Z_0)\rceil$ the stated logarithmic bound gives $2\log N<0.9x_0 L/(20 Z_0^2)$, where $\log$ means natural logarithm. This continues to hold for $x\ge x_0$ by differentiation of the two bounds. Consequently the union bound gives the desired copies.

All large variables are now distinct by (10) and the same argument as OB §4.1. Retain only these large variables. In a retained term all large sites come from one copy, without repeats. Indeed any two repeated or mixed positions would omit together more than $L$ array letters, and the determinant weight needs at least $w$ of each. The small terms can supply at most $L$ array occurrences. The words avoid the array, and the number of letters outside $A$ in the small data is at most $\sum_i(n_i-1)\le B_*$. If the level of the copy were larger than the actual level, an unused position would force $6R$ letters occurring on all the utilized positions. They would have to be in the actual reserved set, of size at most $2L$. Hence levels agree and each position occurs once.

## 7. Reading the actual old data

First use the three filtrations of OB §4.2. We include the details relevant to variable sizes. By (10) every contributing generator's reserved set contains $I$, as these letters occur at all core positions. Give the large product weight $|I|$, split equally between its factors, and each Koszul marker the size of its own reserved set. Retain equality, forcing the same $I$. The prefix on the satellites now uses $U_{\rm all}$ exactly once.

A word half in any contributing variable must consequently be one of the prescribed halves. Indeed at that satellite the true old set $T$ has $n=s-|A\cap T|$ determined by the output intersection with $A$. At an ordinary satellite its size $d$ is read from (4). At the literal satellite $n\le s\le L$. Thus in either case this word half of scale $r$ is covered by the prescribed union except for at most $r$ old letters, and (7) applies. No half can repeat, since its length exceeds $2r$ and the prefix uses each letter only once. In particular there are at most as many contributing pairs as prescribed. Give each small variable one unit of weight and the large product minus the number of prescribed pairs, again divided equally between its factors. Equality forces all pairs to be used. Then give each small variable the product of its two interval starts as weight, and give the large product minus the prescribed sum of such products. The strict rearrangement inequality forces exactly the prescribed pairing, as the starts in each bank are strictly increasing. These last two filtrations use zero weight at the Koszul markers.

The prescribed tuples and sizes now fix the ordinary satellite groups and degrees by (4), using the $A$ intersection at each position. Equivalently, the ordinary degree at that position is the one in the prescribed tuple since the variable in (8) is required to satisfy (4) with its own $n$. The literal degree $\beta$ is then forced by the total size $wq+|I|+\beta+\sum_{i\ne D}d_i$, as the core and all satellite sizes are fixed. This also determines the parity loss $\varepsilon$. We recover
$$
      \ell_D=p_D-\beta+\varepsilon,\qquad
      g_D=\left\lfloor\frac{\ell_D-4KL}{2}\right\rfloor .
$$
Thus the entire group list and the tree are known as in DB §4. This last step distinguishes different level splits in a tree with just one satellite. In particular at every position $i$, for the true old set $T_i$ and the displayed $S_i$ of (8) we have
$$
                  |T_i|=|S_i|,\qquad T_i\cap A=S_i\cap A .
$$

### 7.1. Preventing transfers between positions

For letters in either bank let $h$ be the physical block index, zero elsewhere. Use $h(S)=\sum_{x\in S}h(x)$. Give a retained small variable at position $i$ the cost
$$
                       c_i(S)=2i h(S)-i^2 b(S).
$$
The interval starts and $\tau$ determine $i$. Give the large variables zero and the Koszul marker the maximal sum of costs over the orders of its old satellite sets. A discrepancy between $S_i$ and $T_i$ is exactly a transfer of the kind described in OB §4.3. A letter $x\in C_k$ used as prefix at $i\ne k$ lies in $S_i$ and in $T_k$, recording an edge $i\to k$. Such edges account for all changes and give equal in-degree and out-degree at every position.

For a letter $x$ of $C_k$ write
$$
                h(x)=u_k+k\mathbf{1}_{x\in V\ \mathrm{bank}}+\delta_x,
                           \qquad |\delta_x|\le r_k^{\rm sc}.
$$
This follows from the shift rounded down in §5.2. Its change in cost from the displayed to the true data is
$$
 c_k(\{x\})-c_i(\{x\})=
         2(k-i)(u_k+\delta_x)+(k-i)^2\mathbf{1}_{x\in V\ \mathrm{bank}} .
$$
All numbers $u_k+\delta_x$ at one position are strictly smaller than those at the next, by (9). The rearrangement argument on the lists of edges therefore gives strictly positive total change if any transfer occurs. Ties among the values within a single head index do not affect strictness between distinct indices. Thus keeping the maximum forces no transfers and an optimal order of the true data. Break ties by the final lexicographic filtration of OB §4.4, using $h$ for the first key in the set order and $(S,p)$ for the pair. There is a unique order up to identical pairs. For each fixed $b(S)$, the subsequence of sets is increasing weakly in the chosen total order.

### 7.2. The coefficient matrix

At a row the coefficient of the large product in each copy is now a nonzero scalar times
$$
                              \prod_i x_{C_i,S_i}                  \tag{11}
$$
for each compatible column with $S_i$ disjoint from $C_i$ in its preferred order. Other entries vanish. As in OB §5 the scalar is the product of a row-copy scalar and a nonzero scalar depending on row and column but independent of the copy. The retained profile is uniquely determined by the data, including the literal parity choice. Permuting equal-degree positions permutes the profile list, with unchanged coefficients in (3). In particular there is no cancellation when the site character is taken. Labelled positions contribute the core coefficient of §6.1 and the signs of ordering the words with the old letters. The latter, and all reordering signs involving data, are independent of the copy.

Give (11) the additional grading by whole data sets $S_i$ as in OB §5. Give the large variables degree zero and each Koszul marker its multiset of satellite data. The retained differential is homogeneous for this grading. At a fixed site count through $a+1$ the multiset $\mathcal L$ has size at most $a+1$. For the rank test use all generator columns in the defect bound whose satellite multisets lie in $\mathcal L$, or any subset. In extracting that graded component afterwards keep also the original letter weights and site counts. All retained terms are homogeneous in these counts.

## 8. Choosing ranks at variable scales

Group the columns by their tree, $I$, degrees, and ordered $p_i,r_i^{\rm sc},b(S_i)$. Rows separate these groups by the preceding recovery and the tuple data. At each pair $r,b$ order the distinct sets used at those values in the group as in §7.1. Include the literal and ordinary possibilities in the same list for those values. Write $\lambda(S)$ for the zero-based index in its list and put
$$
                  k(S)=\lfloor\lambda(S)/Q_r\rfloor,\qquad
                  c(S)=\lambda(S)\bmod Q_r .
$$
All ordinary appearances of one set have the same scale, determined by its $A$ intersection. There can also be a literal appearance. Hence the total of list sizes is at most $2(a+1)\le2q$, and the same bound holds if the lists are formed simultaneously for all groups at the given multiset.

Use distinct nonzero $\alpha_C$ on all paired words and put $y_C=\sum_{j=0}^{a+1}\alpha_C^j y_j$. Make the linear substitution
$$
                x_{C,S}=y_C T_i^{(Q_r u+c)\lambda(S)},             \tag{12}
$$
where $r,i,u,c$ come from the paired word. Use the simultaneous lists just described, so this is consistent for all groups. Other small variables can be given value $y_C$ if they are of type (8), zero otherwise. The parameter subspace has dimension $a+2$ since already at one ordinary choice $n=1,d=H,S=A$, varying $u,c,f$ gives at least $a+2$ distinct paired words and hence independent evaluations up to that dimension. For clarity these are allowed choices of the variables (8) even if that group happens not to occur in the fixed column list. At nonzero $y$ at most $a+1\le q$ words are erased by $y_C=0$.

For a fixed group choose a row for each column as follows. In the prescribed order of its sets, at position $i$ and scale $r$ use the aligned starts satisfying (9) in increasing order. Call a trial bad if either interval meets $I$ in more than $r$ letters or at least $Q_r$ paired words at that start, position and scale are erased. Let $k_{\rm old}$ denote the last $k$ in the same $r,b$ list, zero if absent. Use the
$$
                          1+k(S_i)-k_{\rm old}
$$
th nonbad start as $u_i$. The number is positive by the subsequence ordering. At the selected start one can choose a nonerased tuple of the prescribed sizes, digit $c(S_i)$ and residue $\tau$, avoiding $I\cup S_i$. The two forbidden sets need at most $2r$ letters in each interval, and varying $f$ then gives $Q_r$ possibilities.

Here are the bounds showing that all starts are available. In choosing the first aligned candidate at successive positions the total increase in $u$ is at most $5\sum_i r_i^{\rm sc}\le20L$ by (9). Each additional trial at a position costs $r$. The sum of these costs for the nonbad candidates skipped is at most $2q/(2^{16}K)$ by telescoping within the lists. All trial intervals in each bank are disjoint, since consecutive trials at one position advance by $r$ and the first trial of the next position satisfies (9) with the last successful one. Consequently the bad trials caused by $I$ cost at most $2|I|\le4L$. Those caused by erased words cost at most $q/(2^{16}K)$ because distinct trials concern different paired words. The end of the final first-bank interval is thus no greater than
$$
                   26 L+3q/(2^{16}K)< N_0 .
$$
The latter inequality follows from (1), $K=128 Z_0$, and $N_0=\lfloor q/(256K)\rfloor$. The second bank fits since the extra shift is at most $M<N_0$. One can equivalently apply these estimates to the first prospective overflowing trial.

For fixed preceding data in a column group the test exponent multiplier $Q_r u_i+c(S_i)$ increases strictly with $\lambda(S_i)$. Initial starts, bad trials and $k_{\rm old}$ are the same for that comparison, and larger buckets select strictly later nonbad starts. Exactly as in OB §6.2, divide each chosen row by its nonzero $y_C$ factors and maximize the successive $T_i$ exponents of the determinant. Strict rearrangement forces the same sets successively, hence only the diagonal. It is nonzero by (11). There are finitely many erasure sets and choices, so one set of nonzero $T_i$ works for all nonzero $y$. The rank-drop locus is a closed cone, disjoint from nonzero points of (12). It has codimension at least $a+2$.

The fiber and depth argument of OB §7 now applies without any parameter change. In each row use its $a+2$ copies of disjoint large variables. On the good small fibers the even rows form a regular sequence and the odd coefficient vectors are independent away from a locus of codimension at least $a+2$ in their even quotient. Apply the two depth arguments of DB §8 through large-variable count $a+1$. Then take the prescribed whole-set multiset, letter weights and site counts, restoring unused variables and undoing the bounded filtrations. In the original weight region every marker which can occur in a monomial was included, by nonnegativity of the defect on the other factors. This proves positive Koszul exactness there on the enlarged spaces for every subset of their given basis.

## 9. Returning to the required highest weights

First, the proof of DB (9) and OB §2 applies in the weight region $d_A\le B_*$ for the enlarged generators. Every relevant coefficient of a relation has defect bounded by that of the relation, and the Hilbert series calculation can be made separately at each weight and site count. Lifting a homogeneous basis of the quotient by the enlarged generator ideal gives freeness through the specified degrees in this region. Choose weight bases adapted to the images of the actual marker spaces in the enlarged spaces. The change of coordinates of OB §2 followed by our degree projection is injective there, as noted in §3. Freeness over the enlarged abstract generator algebra through these degrees gives freeness in the same range over the actual generator algebra, because the latter uses a subset of the adapted basis. This proves the multiplication assertion for each initial list and DB (9) for the actual spaces in this range. Even outside the weight region the generator maps are GL-equivariant, so the full ideal, its powers and their ordinary graded quotients are GL-modules. In particular the natural map in DB (9) is equivariant and can be used on highest spaces at weights in the region. An equivariant linear map that is an isomorphism at a weight gives an isomorphism on highest vectors of that weight, by complete reducibility.

Second, in DB §9 let $\mu$ denote the total last-letter weight including commuting cochain markers. Put $\mathfrak d=d_A(k,\nu)$ using the same total weight $\nu$, at $k$ actual sites. We use DB (10) and its degree-zero lifting assertion at cochain degree $p$ only when
$$
                         \mathfrak d+p+\mu\le B+W .                \tag{13}
$$
Indeed the actual coefficient of a degree $p'$ cochain in that calculation has defect at most $\mathfrak d+p'$. Terms through $p+2$ therefore lie in the region $d_A\le B_*$. Contractions preserve the generator equations there and the initial lists are derivative stable for every arrow used in the calculation. If a generator times a coefficient occurs in this region, both factors have defect at most that of the product. The derivative on either factor changes defect by at most one, and its equations hold whenever both source and target are in the region. The cohomology calculation through degree $p+1$ uses only arrows through degree $p+2$.

When shifting by a generator to the kernel at a quotient step, its contribution to defect is nonnegative. Its last-letter count is at least its positive level, so the remaining $\mu$ decreases by at least one. Consequently (13) persists at degree $p+1$ for the shifted kernel. The proof by induction in DB §9, including its degree and surplus inequalities, therefore gives (10) and lifting exactly where required. This use of long exact sequences can also be made by truncating the fixed-weight complexes after degree $p+2$ at each step. No equation outside the indicated region is needed.

We spell out highest spaces since the weight test used a coordinate subspace. In a GL-equivariant quotient of the ambient algebras the induced derivative at any total weight used above is independent of the chosen representative. It is the ambient equivariant derivative followed by projection. Complete reducibility gives an equivariant section of the quotient before taking derivatives. Using such a section shows that the induced derivative at this total weight commutes with the projector onto the highest subspace of that weight. For example one can use the isotypic projector for the specified dominant weight, restricted to that weight space. It commutes with every equivariant map. This argument also works after tensoring with any fixed auxiliary marker spaces whenever all weight components used in the tensor lie in range. It does not assert that an individual initial list is a GL-submodule. Only the final quotient and the full generator spaces need this highest-space assertion.

Finally, all applications in DB §10 obey the required bounds. Before adding a determinant the weight on a tree input is $\sigma_w=\rho'-(w-1)\delta$ at $a+1-w$ sites, of defect $B$ and last-letter weight $W-w$. Each contributing coefficient after removing its marker factors has defect at most $B$ and last-letter weight at most $W-w$. This applies to cochain weights in the descending marker corrections as well, counting the transferred letter in the cochain marker. The initial lifting uses $p=0$, and the corrections use $p=1$, so (13) holds. The single-marker integration on the full algebra uses DB (2) as before. A full-site derivative removes a determinant and a site, leaving the defect unchanged. Products in the coefficient ideal are read using DB (9) in this same range. The total degree and surplus inequalities of DB §§9–10 still hold since each level $w$ generator has degree at most $wq+jH$ and each marker count is positive. The tree level is read in the filtration by its generator copy and determinant contribution. In particular one needs no global bound on $jH$ for a marker space. In any relevant highest type the marker degree on letters outside $A$ is at most $B_*$, so it cannot have a full determinant factor, since $q-H>B_*$. The bound on the sum of levels follows already from the last-letter count.

### 9.1. A cutoff on the total marker count

In DB §10.3 attaching the ordered trees arising in a product in the coefficient ideal could formally give more than $M$ total markers. We show that such contributions are zero. This argument uses the cutoff on the original source in DB §2 but also permits several vertex groups with independent site characters.

After stripping all generator determinants the combined highest type is $\sigma_w$ on $a+1-w$ sites. Since $w-1\le m$, its ordinary transpose is
$$
             (q-\lambda_{a+1-w},\ldots,q-\lambda_2).
$$
There remain $k=a+1-w-j$ active sites and a product of marker groups of total count $j$, one group at each of $v\le w$ vertices including the root. The active quotient coefficient lifts to an invariant in the original algebra by the preceding argument and the positive surplus in DB (11). This uses only the contributions of the separate factors and their nonnegative defects. In particular $k=0$ is impossible. The active ordinary label has length at most $k-1$ by DB §2. Thus every contributing combined ordinary marker label $\gamma$ satisfies
$$
        \gamma_i\ge q-\lambda_{j+2-i}\qquad(1\le i\le j)
$$
by the same Littlewood–Richardson estimate as DB §2. Condition (i) of OB excludes $j>J$ on summing. Under condition (iii) count missing letters among the first $s$ as in DB §2. Removing $w-1$ determinants and sites together preserves that budget, so again $j\le J$.

Under condition (ii) the twist by $\det^{-H}$ in DB §2 requires the sign character separately on each vertex group. In the tensor description there, a tensor of nonpositive weight uses no index absent from its dual factors. Two unused indices in any one group kill its projection to the required character. Thus at most $v$ indices can be unused, and
$$
              j-v\le\sum_i(H-\gamma_i)_+\le S<J .
$$
In all cases $j\le J+W-1=M$. Therefore all potentially contributing products have their required generator copies in the truncated tree list. Contractions require no discarded tree since they do not increase the marker count.

Applying DB, Sections 10.1–10.3, now gives the independent outputs in the kernel of the full-site derivative. The zero-marker contribution and final integration are those of DB §2. This proves the ordinary comparison under the first bound in (1). $\square$

## 10. The second width bound

Use OB with $M_0$ in place of its $WJ$ everywhere, retaining just the ordered trees with at most $M_0$ total markers and at most $J$ markers at each vertex. In this section the parameters $P,L,n,R,Q$ are those of OB with that substitution. In particular
$$
          P=128Z_0 H,\qquad L=P/2,\qquad n=\lfloor q/(32P)\rfloor .
$$
Assume $q\ge 2^{12}Z_0^2\lceil\log_2(2Z_0)\rceil M_0H$. Then $n\ge4M_0$, $R>3M_0P$ and the other size requirements of OB, Sections 1–4, hold unchanged. The level is still at most $W$ and the groups are still indexed among $5w+1$ at level $w$. Only the number of satellites in one test has decreased. In particular $|I|\le M_0 H$, the total word length is below $M_0P$, and the grid estimate uses
$$
             \sum_i l_i+(w-1)|I|<M_0P+W M_0H<R .
$$

The count of core tests needs an adjustment because $M_0$ can now be smaller than $W$. For $v$ vertices there are at most $4^{v-1}$ ordered shapes, $\binom Wv$ choices of positive levels summing to at most $W$ and $\binom{M_0}v$ choices of positive counts summing to at most $M_0$. Summing the product and using $\binom Wv\le W^v$ gives at most $(4W+1)^{M_0}$ trees. Thus the bound in OB, Section 4.1, on the number $N$ of core positions including copies may be replaced by
$$
      Z_0(a+2)WM_0(4W+1)^{M_0}(H+1)^{M_0}
                 \binom{q+M_0H}{M_0H}\binom{n+M_0}{M_0} A_0^{M_0},
$$
where $A_0$ counts the block choices of OB.

Put $y=M_0H$, $x=q/y$ and $\ell=\lceil\log_2(2Z_0)\rceil$. The factors before the binomials cost at most
$$
              \log_2 x+y(5+2\log_2 Z_0)
$$
bits, since $a+2\le q$, $y\ge2$, $4W+1\le4Z_0$ and $\log_2(H+1)\le H$. The binomials together cost at most $2y\log_2(6x)$ bits and $\log_2 A_0\le H(101+7\log_2 Z_0)$ as in OB. In particular
$$
                   \log_2 N\le y(130+12\log_2 Z_0+3\log_2 x).
$$
At $x_0=2^{12}Z_0^2\ell$ this upper estimate times $2\log 2$ is at most
$$
       2(\log 2)(166+21\ell)y < \frac{0.9x_0 y}{20Z_0^2}
$$
since $\ell\ge2$. The right side grows faster thereafter, so the common-omission argument still applies. The remaining tests in OB use $M_0$ only to bound the number of positions, the forbidden blocks and the number of interpolation steps. In particular $3M_0+2q/Q<n$ as before.

This supplies the unrestricted Koszul exactness of OB for this shorter list. In the return to the ordinary comparison one uses DB, Sections 9–10, with the same derivative-stable list including every single-marker level. Products in the coefficient ideal are covered by Section 9.1 above, now without a weight restriction in the lifting argument. Under (i) or (iii) that proof gives $j\le J$, and under (ii) it gives $j\le J+W-1$. Thus no tree supporting a required output was discarded. This proves the second bound in (1). $\square$

## 11. Finite checks

[Adaptive-check.py](Adaptive-check.py) uses [the earlier determinant arithmetic](../ordered-blocks/Cartan-check.py) to test polarizations of (2), recovery of the distinguished group, size weights, exchange costs, preferred orders and interpolation. Its [output](Adaptive-check.txt) also includes parameter tests. [total.py](total.py) checks the tree bound and numerical inequalities in Section 10. Its [output](total.txt) includes the family in Section 1 at $s=2$. The arguments over infinite families require the proofs above.
