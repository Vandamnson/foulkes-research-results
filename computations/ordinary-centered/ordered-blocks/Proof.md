# Ordinary multiplicities with a variable number of missing rows

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## 1. Result and outline

Take $b=a+g$ with $g\ge1$. Let $\lambda\vdash ab$ have $a-m\ge2$ positive parts, with $m\ge0$. Pad it by zeros to $a$ parts. Set
$$
         q=\lambda_2=a+s,\qquad s\ge2,\qquad
         H=s-1,\qquad W=m+1,\qquad e=\lambda_1-q.
$$
Choose an integer $J\ge2$ satisfying at least one condition in the following list, and set $M=WJ$.
$$
\begin{array}{ll}
 {\rm(i)}&\displaystyle\sum_{i=2}^{J+2}\lambda_i<(J+1)(a+1),\\
 {\rm(ii)}&\displaystyle a+1\text{ is odd},\qquad
            S=\sum_{i=2}^a(\lambda_i-a-1)_+<J,\\
 {\rm(iii)}&\displaystyle J\ge s+\sum_{i=2}^a(\lambda_i-a)_+.
\end{array}
$$

**Theorem (proposed).** Assume
$$
       q\ge 2^{12}(W+1)^2\lceil\log_2(2W+2)\rceil M H.                \tag{1}
$$
If $e\ge(m+g)a$, then the ordinary Foulkes inequality holds for this partition,
$$
                 [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
At fixed $m$ the condition on $e$ can be dropped if $a\ge3P_{m+1}(g)$, using [Polynomial row thresholds, Theorem A](../fixed-rank-polynomials/Proof.md#the-result). The polynomial there is nonexplicit. This second sufficient condition relies on that separate theorem. The condition with $e$ is explicit, including when $m$ and $g$ vary.

The growth required by (1) is linear in $J(s-1)$ for fixed $m$. For instance, with $s=2$ and $\lambda_3\le a$ we can take $J=2$ by (i), giving
$$
           a+2\ge8192(m+2)^2(m+1)\lceil\log_2(2m+4)\rceil .
$$
The constants are large. To exhibit simultaneous variation of the parameters, take integers $h\ge1$, $s\ge2$, $m\ge0$, $g\ge1$ and $a$ satisfying (1) with $J=(h+1)s$. Then
$$
   \lambda=\left((m+g+1)a+s,\ (a+s)^h,\ a^{a-m-2h-2},\ (a-s)^{h+1}\right)
$$
has length $a-m$, size $ab$, $e=(m+g)a$ and $\sum_{i=2}^a(\lambda_i-a)_+=hs$. Here exponents denote repetition. The theorem applies by (iii), and for fixed $s,h$ permits $m$ of order $(a/\log a)^{1/3}$ with a sufficiently small constant. The theorem compares multiplicities. It makes no assertion on the rank of the canonical map. The unrestricted conjecture remains open here.

The [companion argument](Direct-blocks.md), abbreviated DB, proves the same comparison under a different width estimate which can be smaller for particular parameters. We use its complement construction and its conversion of a regular sequence calculation to the required comparison. Sections 2–7 below replace the regularity calculation. In DB the width cost at fixed $m$ can be taken of order $JH\log(2J)$. Here we remove the logarithm in $J$.

For $H\ge2$, when $J$ is proportional to $q$, the number of generators can be superexponential in $q$. A scalar specialization of all small variables would then have too few large-site monomials available. We will instead reach a system homogeneous in a grading by **whole data sets** $B\subseteq [q]$ of size $0$ through $H$. In an individual grading through $a+1$ sites there are at most $a+1$ data values to test.

Each small variable used in a test contains two words in different blocks, and its data set. At position $i$ in the ordering of a test, use block indices $u_i$ and $u_i+i$ with $u_i$ strictly increasing. Their difference records the position itself. A cost using the two block indices forces the original letter assignment at every satellite and selects a preferred order independent of the choice of the increasing $u_i$. We can then vary the $u_i$ for interpolation.

Use
$$
 P=128(W+1)H,\qquad L=P/2,\qquad
 n=\left\lfloor\frac q{32P}\right\rfloor,\qquad
 R=\left\lfloor\frac q{16(W+1)}\right\rfloor,\qquad F_0=MP .
$$
Consequently
$$
 n\ge (W+1)\lceil\log_2(2W+2)\rceil M\ge4M,\qquad
 R\ge q/(20(W+1))>3F_0.
$$
Use DB, Sections 2 and 3, including the original single-marker generators and the same tree list. The ideal in the comparison will still have exactly those abstract generator spaces, with a changed insertion at $j\ge2$.

## 2. A change of marker coordinates

For a tree of level $w$ with $j\ge2$, retain the grouping of DB, Section 4. It gives a reserved position and $j-1$ satellites, of which the first nonempty group is a singleton. Call that satellite $D$. In the input labelled exterior algebra introduce the following invertible linear change of coordinates, separately at every letter.
* Send the reserved position to $m_0$.
* Send position $D$ to $x_D$.
* Send every other position $i$ to $z_i+m_0$.

The original simultaneous contractions now act on $m_0,x_D$ only. The other satellite degrees $d_i$ in the variables $z_i$ are at most $H$, and the $x_D$ degree $\beta$ is at most $H$. The reserved letter set $I$ in $m_0$ is now allowed to have size up to $jH$, subject to
$$
                        |I|+\beta+\sum_{i\ne D} d_i\le jH .
$$
Keep only the imposed site character within each satellite group. Inside each group choose a sorted representative of the $z$-degrees, keeping the character on each equal-degree subgroup. This is faithful, since permuting positions recovers every other degree pattern. It commutes with the contractions on $m_0,x_D$. We use the enlarged space with arbitrary such degrees and letters, requiring only this subgroup character. It contains the original space injectively and equivariantly, with its differential. Site character conversions to and from symbols are as in DB, Sections 3 and 4.

Again take $w+1$ core sites. At output send $m_0$ to the core mean, $x_D$ to the literal letter at satellite $D$, and $z_i$ to the letter at satellite $i$ minus the core mean. Multiply the marker on the left by the following odd-evaluated prefix, then project as in Direct-blocks.md. Write $b_i$ for the group number from Section 4 there, and $\epsilon_q\in\{0,1\}$ for the residue of $q$ modulo 2. For $i\ne D$ take
$$
             p_i=L+4(H+1)b_i+2d_i+\epsilon_q,\qquad l_i=p_i-d_i .
$$
Choose
$$
             l_D=L+4(H+1)b_D+\eta,\qquad \eta\in\{0,1\},
             \qquad \sum_i l_i\ \text{even}.
$$
This choice depends only on the $z$-degrees. Put $d_D=\beta$ and let $p_D$ be the unique member of $\{l_D+\beta-1,l_D+\beta\}$ congruent to $q$ modulo 2.

With the affine minors $\Delta,\Delta_{i,c}$ of DB, Section 4, put $K_0=2H+2$, $r_i=l_i-(w+1)K_0>0$, and use
$$
 \Delta^{q-\sum_i l_i}\,
 \prod_{i,c}\Delta_{i,c}^{K_0}\,
 \left(\sum_{c=0}^{w}\prod_i
               \left(\Delta_{i,c}-\frac{\Delta}{w+1}\right)^{r_i}\right).  \tag{2}
$$
The prefix in (2) is placed to the left of the marker factors. It is translation-invariant, of type $(q^w)$, symmetric in each equal-degree satellite group, and of the required character on the core. At each core site $(j-1)K_0> jH$ factors omit that site. Hence no site becomes full even after all marker multiplications. Satellite degrees are at most $7P/8$ since $b_i\le5w+1$ and $4(H+1)(5w+1)+2H+1\le40(W+1)H$, and $\sum_i l_i<F_0$. The maps on the enlarged spaces intertwine contractions, since (2) does not depend on the reserved degree or the literal degree $\beta$. The contraction and symbol signs are those of Direct-blocks.md, equation (5). This proves the assertions about the maps on the original generators by restriction.

It suffices to prove the regularity statement of DB, Section 8, on all subsets of a homogeneous basis of the enlarged spaces. In fact the associated graded is then free over the abstract supercommutative generator algebra through $a+1$ sites, by the Hilbert series argument there, which is independent of the differential. Lifting a homogeneous basis of the quotient by the generator ideal gives the same freeness for multiplication in the original algebra, by the bounded ideal filtration. After these steps extend a homogeneous basis of the original subspaces to one of the enlarged spaces, preserving site degree and parity. This adapted basis need not preserve the auxiliary grading used below on the labelled orbit basis. The free supercommutative algebra is free over the algebra of any subset of that basis. This proves the required truncated freeness and regularity for the actual generators.

## 3. Taking largest satellite sizes

Call variables of size greater than $P$ large and the others small, as in DB with the new $P$ above. Use the three initial filtrations of DB, Section 8. Thus there are exactly $w+1$ large variables, all small variables are polynomial, and only odd generators have an exterior large variable, exactly one. In the enlarged basis fix the tree, $I$, $\beta$ and the other $d_i$ per representative as in Section 2. Take an additional leading part by maximizing the sum of sizes of the small variables, assigning its Koszul marker the bound $\sum_i p_i$. At $j=1$ use zero. In any retained term the large variables must come from the core. Every small size is at most $p_i$ by parity. Equality for $i\ne D$ forces every $z_i$ letter to be at its satellite and every prefix there to have degree $l_i$. At $D$ the old marker is literal and the prefix degree is $p_D-\beta$. The only old letters on the core are exactly $I$.

We need a labelled prefix test at these sizes. For any pairwise disjoint sets $C_i$ of size $p_i-d_i$, all disjoint from $I$, the prefix multiplied by the reserved mean has a nonzero labelled coefficient with exactly $C_i$ at each satellite. It has $w+1$ large core variables of the desired parities and weight
$$
                   w\delta+1_I-1_U,\qquad U=\bigcup_i C_i .          \tag{3}
$$
At least $6R$ letters for each core position occur just on the other $w$ core positions, outside $I,U$.

Here are the details adapting DB, Sections 5.1–5.3. In the Cartan test contract just the $|I|$ reserved positions by the signed core cofactor, the coefficient after multiplication by the mean. On the rank-one line there the leading direction term of (2) becomes
$$
   \text{constant}\cdot (1+t)^{q-\sum_i l_i}\prod_i (z_i'-1)^{l_i},
$$
where $z_i'$ are the scalar column parameters of that argument. The constant contains $\prod_c\nu_c^{K_0(j-1)}\sum_c\nu_c^{\sum_i r_i}$, nonzero for generic real centered directions since $\sum_i r_i$ is even. Thus the coefficient of $t^{|I|}$ and of the chosen satellite powers is nonzero. The divisibility and grid argument there applies with $E_0=R$, $n$ there equal to $|I|$, since $\sum_i l_i+(w-1)|I|<R$ and $(W+1)(12R+2)+R+|I|<q$. It supplies the stated parities and omissions, using proportional satellite columns so each letter uses at most one satellite. Permuting letters outside $I$ now gives any desired $C_i$. This test concerns the prefix and mean alone, before multiplying the other marker letters. At $j=1$ the same assertion with $U$ empty follows from DB, Section 5, with its single marker as $I$, since $(q-H)/(W+1)-2>6R$.

## 4. Word pairs and rows

Use disjoint blocks $A_1,\ldots,A_n$ and $B_1,\ldots,B_{2n}$ of $8P$ letters each. Reserve also an array of $R$ rows of $W+1$ letters each, outside these blocks. There are enough letters since $24Pn+R(W+1)<q$. Put
$$
                              Q=2^{10}P .
$$

Index each block locally by $[8P]$. In each block choose one word for every triple $(p,d,v)$ with $L-1\le p\le 7P/8$, $p\equiv q\bmod2$, $0\le d\le H$, and
$$
        v=(b,c,F_A,F_B,f),\quad
        0\le b\le H,\qquad 0\le c<Q,\qquad 1\le f\le Q ,
$$
where the $F$ are subsets of $[8P]$ of size at most $2H$. The word has size $\lfloor(p-d)/2\rfloor$ and avoids $F_A$ in an $A$ block, and size $\lceil(p-d)/2\rceil$ and avoids $F_B$ in a $B$ block. In each block any two distinct choices must have both directed set differences greater than $2H$.

For existence use greedy selection. There are at most
$$
                     P(H+1)^2 Q^2\binom{8P+2H}{2H}^2
$$
choices per block. Write $Z_0=W+1$. The base-two logarithm of this count is at most $H(101+7\log_2 Z_0)<P/2$ by $P=128 Z_0H$, $Q=1024P$, $\log_2(H+1)\le H$ and $\binom{8P+2H}{2H}\le(27P/H)^{2H}$. Lengths lie between $P/5$ and $P/2$. There are at least $8P-2H$ permitted letters for the new word, so the ratio of either length to the number of permitted letters is below $1/15$. Testing subsets of an old word and specified draw positions of the new word as in DB, Section 6, gives each failure probability at most
$$
               2^l\,15^{-(l-2H)} \le 2^{-2.9P/5+8H}<2^{-0.54P},\qquad l\ge P/5.
$$
The union bound is below one.

For $1\le i\le M$, $1\le u\le n$, a paired word $C$ consists of the two words with the same triple at
$$
                                  A_u,\quad B_{u+i}.
$$
Both $u$ and the position $i$ are read off these indices. For a data set $S\subseteq[q]$ write $b(S)$ for the number of its letters in $B$ blocks. Keep the small variables
$$
                 x_{C,S},\qquad |S|=d,\qquad S\cap C=\varnothing,
                 \qquad b(S)=b\ \text{in }v .                        \tag{4}
$$
This denotes the actual variable at $C\cup S$, of size $p$. Its index is unambiguous by the difference property and $d\le H$. Use a filtration retaining only these small variables. Such restrictions use bounded filtrations at each site count, retaining terms with the fewest unused variables and assigning zero unused variables to each Koszul marker. Variables not used in the retained differential factor out freely.

A test row specifies a tree with the enlarged degree data and $I$ of Section 3. For $j\ge2$ order the satellites in any sequence indexed by $1,\ldots,j-1$ and choose
$$
                       1\le u_1<\cdots<u_{j-1}\le n .
$$
At position $i$ choose a paired word $C_i$ in $A_{u_i},B_{u_i+i}$ with triple $(p_i,d_i,v_i)$, avoiding $I$. Here and below subscripts on the satellite data are transferred to this new order. Distinguish only the order of the pairs $(p_i,d_i)$, since equal pairs are in one symmetric or alternating group. There is no choice of $S$ in a row. For $j=1$ use just the single marker and its level. For every row take $a+2$ copies, and in each copy choose a core test of Section 3.

### 4.1. Separating core variables

We can arrange that any two core variables from different row copies, even of different levels or from two copies of the same row, have more than $MH$ array letters omitted in common. This will keep the different products disjoint and prevent interference among mixed products. In the array of $R$ rows skip in each copy all the rows touching its $I$, at most $MH$ of them. At every remaining array row take an independent uniform permutation of its $W+1$ letters, and assign its first $w+1$ letters as omissions, one at each core position. Such simultaneous assignments are possible. Each core has at least $6R$ ordinary omissions available and a permutation of letters outside $U,I$ makes the prescribed assignments. For any two positions of different copies their number of common prescribed omissions on the jointly used rows is binomial with at least $R-2MH$ trials and success probability $1/(W+1)$. Let $X$ be this count and $\mu$ its mean. We have
$$
 \mu\ge (R-2MH)/Z_0\ge q/(20Z_0^2)\ge400MH .
$$
Indeed $R\ge q/(16Z_0)-1$, and (1) gives $q/(80Z_0)>1+2MH$. Therefore
$$
 \Pr(X\le MH)\le 16^{MH}\mathbb E[16^{-X}]
      \le \exp((\log 16)MH-15\mu/16)\le \exp(-0.9\mu),
$$
where $\log$ denotes natural logarithm.

For clarity, put $Z_0=W+1$, $l_0=\lceil\log_2(2Z_0)\rceil$, $x=q/(MH)$. The number $N$ of positions counting copies is at most
$$
    Z_0(a+2)WM(8J)^W(H+1)^M
             \binom{q+MH}{MH}\binom{n+M}M\,A_0^M,
    \quad A_0=P(H+1)^2 Q^2\binom{8P+2H}{2H}^2.
$$
The two binomials bound the choices of $I$ and the increasing set of $u_i$. At each index one chooses a single triple, recovering the pair of word halves and their sizes. The intervals in Section 2 determine the satellite groups from the sizes, and equal-degree positions have already been ordered.

An upper bound for the base-two logarithm of the position count is
$$
                  \log_2 N\le MH(124+7\log_2 Z_0+3\log_2 x).
$$
Indeed $\binom{q+MH}{MH}\le (6x)^{MH}$ and $\binom{n+M}M\le (6x)^M$ as $n\le xM$. The factors before the binomials cost at most $\log_2 x+8MH$ in the logarithm, using $Z_0\le M$, $a+2\le q$, $W\log_2(8J)\le2M$ and $\log_2(H+1)\le H$. For $A_0$ use the word count above.

At $x=2^{12}Z_0^2 l_0$ we have $\log_2 x\le12+3l_0$ and $\log_2 Z_0\le l_0$. Thus
$$
      2\log N\le (2\log 2)(160+16l_0)MH
                 <0.9\,xMH/(20Z_0^2)
$$
since $l_0\ge2$. For larger $x$ the final bound grows faster than $2(\log 2) MH(124+7\log_2 Z_0+3\log_2 x)$ by differentiation. Hence $N^2\Pr(X\le MH)<1$, as needed.

The large variables are all distinct. Ordinary omissions distinguish different positions of a copy. If a position of one copy coincided with a position from another, choose a different position from the first copy. Its common omissions with the first position are confined to $U$, by (3), hence outside the array. This contradicts the common-omission condition across copies.

Keep just these large variables by the corresponding filtration. Each retained term uses a tuple from a single row copy. Indeed the weight on every letter must be at least $w$, and the small variables use at most $MH$ array letters, since their paired words are outside the array. A repeated position or two positions from different copies would have too many common omissions. If a term of level $w$ tries to use $w+1$ different positions from one copy of level $w'$, this gives $w\le w'$. For $w<w'$ at least one position of that copy is unused. Its at least $6R$ ordinary omissions then occur at all $w+1$ utilized positions, requiring at least $6R$ old letters on the core. But at most $MH$ are there. Hence $w=w'$, and all positions are used.

### 4.2. Recovering the pairs

For a generator with reserved set $I'$ to contribute at a given copy with prescribed $I,U$, (3) implies $I\subseteq I'$. Indeed all letters appearing $w+1$ times on the core must be in the reserved set. Assign to the copy's product of large variables the weight $|I|$, split equally over its $w+1$ variables, and to each Koszul marker its own $|I'|$. Retain equality by a filtration. We now have $I'=I$, so the full prefix on the satellites has weight precisely $1_U$.

Every word half in every contributing small variable must be one of the prescribed halves in $U$, since at most $H$ letters of that variable can come from the old marker. No half can repeat because the prefix uses each letter only once, and lengths exceed $2H$. Consequently the number $k$ of pairs actually used is at most the prescribed $j-1$. To force equality assign one unit of weight to each small variable and assign weight $-(j-1)$ to the product for the prescribed copy, split equally over its large variables. Give every Koszul marker weight zero. As $k\le j-1$, retaining equality forces exactly $j-1$ pairs. This also separates the single-marker cases.

Next assign a small variable with block indices $a',b'$ weight $a'b'$, and the copy product minus the sum of these weights for the intended pairing, again split equally. Give the Koszul markers zero weight. By the strict rearrangement inequality for the two lists of different block indices, equality at the maximum requires the intended pairing. This forces the prescribed positions, ranks and triples.

Since all sizes $p_i$ agree with those of the tested row, their intervals determine the groups, hence the entire tree and the position of $D$. At $i\ne D$ they determine the $d_i$. Then $\beta$ is forced too. Indeed the output letter degree is now fixed by the sizes and core product and equals $wq+|I|+\beta+\sum_{i\ne D}d_i$. Thus only generators with exactly the stated degree pattern and reserved set can contribute at this row.

### 4.3. A cost that excludes all exchanges

For each letter $x$ put $h(x)=r$ if $x$ is in $A_r$ or $B_r$, and zero outside the blocks. For data sets put $h(S)=\sum_{x\in S}h(x)$. Define the cost at position $i$ by
$$
                          c_i(S)=2i h(S)-i^2 b(S).
$$
Give $x_{C,S}$ weight $c_i(S)$, where its paired word recovers $i$. Give every large variable weight zero. On the generator side use as weight the maximum of $\sum_i c_i(S_i)$ over all orders of its old satellite data, regardless of the groups. Here we use the usual monomial basis in the enlarged marker space. In particular the multiset of its old data is well defined.

Indeed a competing term has some true old data sets $T_i$ of prescribed sizes on the satellites, and uses the variables $x_{C_i,S_i}$. At this stage the prefix uses $U$ exactly once in total. Each letter in $C_k$ used by the prefix at a different site $i$ belongs to $S_i$ and to $T_k$, with the latter representing the old occurrence of that letter in the word at $k$. This contributes a directed edge $i\to k$. Every such edge records a change from the displayed $S$ to the actual $T$, and together they account for all changes. The numbers of edges in and out at each site are equal since $|T_i|=|S_i|$. This description permits repeated data letters at different sites.

For the transferred letter $x\in C_k$ the change in cost is
$$
 c_k(\{x\})-c_i(\{x\})=2(k-i)u_k+
       \begin{cases}0 & x\in A_{u_k},\\ (k-i)^2 & x\in B_{u_k+k}.\end{cases}    \tag{5}
$$
On summing over the edges, $\sum (k-i)u_k$ is strictly positive if there is any edge. Indeed the two lists of tails $i$ and heads $k$ have the same multiset, and $u_k$ increases strictly with $k$, so the maximum pairing with $u_k$ matches each $k$ to itself. Hence
$$
                   \sum_i c_i(S_i)\le \sum_i c_i(T_i)
$$
with equality only for no exchanges. The indicated weight is therefore a filtration, and keeping equality forces exact old data at every satellite, ordered to maximize the cost.

### 4.4. A unique order

Choose a total order on all data sets first by increasing $h(S)$, breaking ties by any fixed ordering of the sets. Give pairs $(S,p)$ a total order using this set order first and then $p$. As one last filtration use the lexicographic weight of the sequence of these pairs, reading from last position to first and maximizing. Concretely assign $x_{C,S}$ its pair's serial number times $B_0^i$ for a base $B_0$ larger than all serial numbers, and give a Koszul marker the largest possible such weight over cost-maximizing orders of its own satellite pairs. The sizes $p$ are fixed for every old group and degree by Section 3, so this is again a valid filtration. The order of pairs for each generator is now unique up to identical pairs.

On the subsequence with a fixed value of $b(S)$, data sets are nondecreasing in the chosen set order. Indeed two sets of equal $b$ out of order by $h$ can be swapped to increase the cost, and an inversion at equal $h$ violates the last filtration. This property will be used to choose increasing ranks for interpolation.

## 5. The retained system

For each generator column its ordered sequence of pairs $(S_i,p_i)$ from Section 4.4 is fixed. At a given row it can occur only at these sizes and $b$ values in this order, with $S_i$ disjoint from $C_i$. Its coefficient on the product of large variables in each copy of that row is a nonzero scalar times
$$
                               \prod_i x_{C_i,S_i}.                   \tag{6}
$$
The scalar can be factored into a row-copy scalar and a nonzero scalar depending on the row and column but independent of the copy. At $j=1$ the product is empty.

To justify this assertion, work first on labelled positions. The prefix and reserved mean have the nonzero coefficient from Section 3, which is independent of the satellite data and supplies the row-copy scalar. All other reordering signs depend only on the site degrees, except for ordering $C_i,S_i$ within each site. Copies are made by permutations outside $I,U$ on the prefix and mean alone and preserve each degree. Thus the signs involving data are independent of the copy. After the last filtration the ordered data specify a single labelled component of the old marker monomial, with nonzero coefficient. Projection to all sites reinforces it since all admissible permutations preserve the core and the equal-degree groups, and the prescribed character is already present on each such group. If there are repeated old symbols their normalization is included in the faithful labelled embedding.

In particular give $x_{C,S}$ the grading of one occurrence of the data set $S$, and the large variables degree zero in this grading. Give a Koszul marker the multiset of its satellite data sets, including $D$ if present. The retained complex on the variables used is homogeneous in this grading. At site counts through $a+1$ there are at most $a+1$ occurrences. Fix such a multiset $\mathcal L$ and use all generators whose satellite multisets are contained in $\mathcal L$, or any subset of these. It suffices to prove positive exactness through large-variable count $a+1$ for this list with unrestricted small-variable coefficients, then take the component graded by $\mathcal L$. The other variables discarded by earlier restrictions factor out and can only decrease the remaining site count.

## 6. Interpolating within one data multiset

Use the coefficient matrix of (6), factoring out the nonzero copy scalars. We claim that its rank is the full number of generator columns outside a closed cone of codimension at least $a+2$ in the small polynomial variables. The rows separate column groups by tree, $I$, degrees, and the ordered list of $p_i,b(S_i)$. At a single marker full rank is automatic. We work with any of the other groups.

For each $b$ order the distinct sets of $\mathcal L$ with $b(S)=b$ as in Section 4.4. Let $\lambda(S)$ be the zero-based index in its list. Put
$$
            k(S)=\lfloor\lambda(S)/Q\rfloor,\qquad
            c(S)=\lambda(S)\bmod Q .
$$
The sum of the list sizes is at most $a+1\le q$. Fix distinct nonzero scalars $\alpha_C$ for every paired word and put
$$
       y_C=\sum_{r=0}^{a+1} y_r\alpha_C^r .
$$
At nonzero parameters $y$ at most $a+1$ words are erased, meaning $y_C=0$. In (4), for $S$ in the lists, use the linear substitution
$$
                  x_{C,S}=y_C\,T_i^{(Q u+c)\lambda(S)}               \tag{7}
$$
where the position $i$, rank $u$ and variant digit $c$ come from $C$. We will choose the nonzero $T_i$ later. Variables for other sets can be given the value $y_C$. This parameter space has dimension $a+2$ because there are at least $a+2$ distinct paired words giving variables already for $d=0,b=0$ and $S=\varnothing$.

For fixed nonzero $y$, call $(u,i)$ bad if at least $Q$ paired words at these indices are erased, or if either $A_u$ or $B_{u+i}$ contains more than $H$ letters of $I$. There are at most $q/Q$ pairs bad by erasures. At most $M$ individual blocks of either family contain too many letters of $I$. For every nonbad pair, every allowed $p,d,b$, any prescribed digit $c$, and any desired $S$ of size $d$ with $b(S)=b$, there is a nonerased variant with $C$ disjoint from $I\cup S$. Indeed the two forbidden sets can contain the intersections in those blocks, of sizes at most $2H$, and $f$ then gives $Q$ choices.

### 6.1. Increasing ranks

For each generator column we choose one row. Follow its sequence of data $S_i$ from the first position onward, starting at $u_0=0$. At position $i$ let $k_{\rm old}$ be $k$ at the last earlier occurrence of the same $b$, or zero when absent. The inequality $k(S_i)\ge k_{\rm old}$ holds by Section 4.4. Starting just above $u_{i-1}$, use the
$$
                    1+k(S_i)-k_{\rm old}
$$
th nonbad integer $u$ at position $i$ as $u_i$. This procedure fits inside $[1,n]$. The numbers demanded in the selections sum to at most $M+q/Q$, since the differences telescope separately for each $b$. Every trial, successful or not, uses a strictly larger $u$ and a strictly larger $u+i$ than any previous trial. Hence there are at most $2M+q/Q$ bad skips in the entire procedure. Now $3M+2q/Q\le3n/4+(n+1)/16<n$. At each chosen position take a nonerased variant avoiding $I,S_i$ with digit $c(S_i)$. These choices give a row with a nonzero diagonal entry.

The following is important. Among columns with the same preceding sequence and a fixed list of $p_i,b(S_i)$, the integer
$$
                           Q u_i+c(S_i)
$$
is a strictly increasing function of $\lambda(S_i)$ at the current position. In fact all information about erasures and $I$ is fixed for the group, and the rule selects successive nonbad integers as the bucket $k(S_i)$ increases.

### 6.2. A nonsingular minor

Use these chosen rows with their corresponding columns. Divide each row by the product of its nonzero $y_C$ factors. Look at the determinant as a polynomial in $T_1,\ldots,T_{j-1}$, maximizing the exponent at the first position, then the second, and so on. At the first position, rearrangement shows that the maximal sum pairs the same $\lambda(S_1)$ at every row and column by the strict increase just proved. Thus only permutations preserving the first set can attain the diagonal exponent there. Within each class fixed so far, the same argument applies at the next position. Zeros in the matrix cannot raise any of these upper bounds. Induction shows that attaining the full diagonal exponent requires identical ordered data at every position. Since the group fixes $p_i$, the ordered pairs determine the original column uniquely, by the group and degree recovery in Section 4.2. Thus exactly the diagonal contributes and its coefficient is nonzero, proving also that the chosen rows were distinct.

There are only finitely many possible sets of erased words, groups and row choices for the fixed parameters of the theorem. After the divisions the minors do not depend on the nonzero $y_C$. Thus a single choice of nonzero $T_i$ works simultaneously. The coefficient matrix has full column rank for every nonzero $y$. Its rank-drop locus in the full small space is a closed cone since each column is homogeneous of degree $j-1$. The intersection with the linear subspace (7) is contained in the origin. The linear-section inequality gives codimension at least $a+2$, as claimed.

## 7. Exactness and comparison

At a small point of full rank, the retained generators within every fixed level and parity are independent scalar linear combinations of the row polynomials
$$
               Y_{\rm row}=\sum_{\tau=1}^{a+2}
                       c_{{\rm row},\tau}\prod_{i=0}^{w} y_{{\rm row},\tau,i},
                  \qquad c_{{\rm row},\tau}\ne0.
$$
The $y$ are the pairwise disjoint large variables from Section 4.1, with one exterior factor in each product for an odd row, otherwise none. The coefficients include the prefix scalars from Section 5. The even row polynomials form a regular sequence because they are nonzero in pairwise disjoint polynomial variable sets. Hence the independent combinations of even rows form a regular sequence too. For example, the polynomial ring is free over the polynomial algebra on these rows, by choosing a graded lift of the quotient basis for each individual homogeneous equation and tensoring. A change of basis preserving level preserves this statement. The quotient by the even combinations is Cohen–Macaulay. Each odd row has entries which are nonzero multiples of $a+2$ monomials on pairwise disjoint polynomial variables, disjoint also from all variables in even rows. Off a locus of codimension at least $a+2$ in this quotient every odd row has a nonzero entry, and they have disjoint supports in the exterior variables. Thus their independent combinations have full row rank there.

The first depth argument of DB, Section 8, now proves exactness through large-variable count $a+1$ on each such fiber, and the second proves it over the full small ring by Section 6. Taking the prescribed data multiset, restoring the other homogeneous counts, and undoing the bounded filtrations proves positive Koszul exactness on the enlarged list and any subset through the required site counts. Section 2 then gives the assertion on the original generators. Their differential rules are unchanged, so Sections 9 and 10 of Direct-blocks.md prove the comparison and the first-row alternative, since (1) gives $3(J+1)H<a$ as used there. $\square$



## 8. Checks

[Ordered-blocks-check.py](Ordered-blocks-check.py) uses the polynomial arithmetic of [Cartan-check.py](Cartan-check.py) to compare the paired prefix with direct alternating differentiation in 24 small cases. It checks 95,928 exchange costs, 455 optimal orders, 504,000 terms of interpolation determinants and 336 sets of parameter bounds. The output is recorded in [Ordered-blocks-check.txt](Ordered-blocks-check.txt). These checks concern ingredients and do not verify the infinite range of the theorem.
