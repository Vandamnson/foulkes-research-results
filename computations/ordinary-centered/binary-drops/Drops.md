# Ordinary Foulkes multiplicities with arbitrarily many changes of row length

Research draft of 23 December 2026. Work over $\mathbb C$. Independent review of the proof and its earlier inputs is pending. The unrestricted ordinary conjecture remains open.

## 1. Main results

Let $b>a$, $\lambda=(A,B,\nu)\vdash ab$, $4\le L=\ell(\lambda)\le a$, $p=|\nu|$, $q=\nu_1\ge3$. Assume
$$
                        2B\le L(L-2q).                                         \tag{1}
$$
Write $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. Consider only the drops **inside** $\nu$,
$$
                      g_v=\nu_v-\nu_{v+1},\qquad 1\le v<L-2 .
$$
There is no condition on the drop from $B$ to $q$ or from the last row to zero.

**Theorem 1.** If all $g_v\le1$, then $T\ge S$. More generally the same holds under the following three local conditions together.
$$
 \begin{aligned}
  g_v&\le3,\\
  g_v+g_{v+1}&\le2 &&\text{if both are positive},\\
  g_v+g_{v+1}+g_{v+2}&\le4 &&\text{if }g_v,g_{v+2}>0 .
 \end{aligned}                                                               \tag{2}
$$
Only indices in the specified range are tested. In particular any number of drops of sizes up to three are permitted when successive positive drops have indices at least three apart. Drops of size two can occur every other step.

For the more precise criterion use the internal pairs from [the tableau comparison](../binary-tableaux/Tableaux.md#2-the-precise-test-and-lower-bound), denoted by C. For each $v$ let $I_v$ consist of the integers $\nu_{v+1}\le h\le\nu_v-1$ such that
$$
 \begin{gathered}
      \rho_{v,h}=(\nu_1-1,\ldots,\nu_v-1,h,\nu_{v+1},\ldots,\nu_{L-2}),\\
                       |\rho_{v,h}|\ge2(L-1)+f(\rho_{v,h}),
 \end{gathered}
$$
where $f$ counts the ones. This is an interval or empty since increasing $h$ increases the size and cannot increase the number of ones.

**Theorem 2.** Under (1), suppose $|I_v|\le3$ for all $v$ and for every $v'<v$ with both intervals nonempty,
$$
           \boxed{\qquad \max I_{v'}-\min I_v\ \le\ \binom{v-v'+1}{2}.\qquad}   \tag{3}
$$
Then $T\ge S$. There is no bound on the number of nonempty intervals.

**Derivation of Theorem 1.** Put $l=v-v'+1\ge2$. The left side of (3) is at most $\sum_{j=v'}^v g_j-1$. For $l=2,3$ use (2) and positivity of the two endpoint drops. For larger $l$, group consecutive drops into disjoint pairs. Each pair sums to at most three, including when one member is zero. Thus the sum is at most $3\lceil l/2\rceil\le1+\binom l2$ for $l\ge4$. This proves (3). If all drops are at most one, (2) holds directly. $\square$

The key issue is that a differential between two different shear degrees can affect negative cohomology. We show that any such map would already be detected at the smallest site count of some target family. At this count the source would need too much binary weight. The obstruction grows quadratically with the distance between the degrees.

## 2. Taking the two cohomologies in order

For $q=3$ the conclusion already follows from C, Theorem 1. Hence take $q\ge4$, so $L\ge9$. We use [the three-correction argument](../binary-triples/Triples.md), denoted by R. Recall its [reduction to negative cohomology](../binary-triples/Triples.md#4-the-filtered-outer-cohomology). With $s$ total sites and site degree $c\ge a$, take the complex of shears adding two binary letters to transverse letters, retaining transverse type $\nu$. Take the quotient by the subcomplex of shear invariants. In addition one has the outer Koszul differential multiplying an exterior binary site into the symmetric sites. The resulting double complex, with incidence also applied when $L\le s\le a$, supplies the lower bound R (5) for $T-S$. Only its cohomology in strictly negative total degrees matters. The comparison functionals are nonnegative on genuine characters and only see the intervals specified there.

First take the good truncation through shear degree $L-3$, before incidence. The higher quotient consists in shear cohomology of degrees at least $L-2$. For a negative total degree an outer order $J\ge v+1$ is necessary at shear degree $v$. For these orders the estimate [C (12)](../binary-tableaux/Tableaux.md#4-reducing-the-obstruction-to-one-shear-degree) and (1) exclude the higher quotient at the required weights, also after incidence. In particular no higher shear degree can change the strictly negative cohomology in the bound. This applies the long exact sequence to the inclusion of the truncation. We impose no further truncation by shear degree.

Work now with this truncated double complex **before incidence**, for all $s\ge0$, $c\ge a$. Filter by outer position $-J$, so the first page after taking shear cohomology is
$$
       E_1^{-J,v}=\bigwedge^J U_c\otimes H_\nu^v(s-J,c),
              \qquad 1\le v<L-2,\quad U_c=\operatorname{Sym}^c\mathbb C^2.     \tag{4}
$$
Its first differential is outer multiplication. The binary filtration on $H_\nu^v$ uses precisely the offsets $h-v$ with $h\in I_v$, allowing zero multiplicities, by C, Section 4. The size test excludes all other internal contributions for all site counts.

At fixed $v$ we may therefore apply the outer cohomology calculation of R, Sections 2–5. That calculation takes as input just the single row (4) as $J$ varies. For one offset it gives R (7) directly. For two use R (8)–(9), and for three include R (10)–(13). In particular the second page of the **outer-position** filtration, with $m=s-J$ kept fixed as $s$ varies, has a filtration by families
$$
 \begin{gathered}
 \mathcal L_K(M,w)_{s,c}
 =U_{Mc-p-2w-KJ'}\otimes\bigwedge^{J'} U_{c-K},
             \qquad M=m+t,\quad J'=s-M,\quad w=h-v+\sigma,\\
 m\ge L,\qquad h\in I_v,\qquad
 (t,\sigma)\in\{(0,0),(1,1),(1,2),(2,3),(2,4),(2,5)\},
                  \qquad 1\le K\le4.                                         \tag{5}
 \end{gathered}
$$
As usual the family vanishes when $J'<0$ or $J'>c-K+1$. Its total degree is $v-J=v-t-J'$. Its constant multiplicities and filtration are compatible with the coefficient action and with contraction in the exterior arguments. The latter is crucial below. The second differential *within a row* treated in R is already included in (5). It is distinct from the higher differentials of (4).

We will also use a weight bound before the within-row maps. For any nonzero $E_2^{-J,v}$ the largest binary weight is at most
$$
                      sc-p-2\left(\min I_v-v+\binom{J+1}2\right).              \tag{6}
$$
Indeed take the filtration by the offsets of the single row as in R. Its page after outer cohomology, before any maps between offsets, consists of $\mathcal L_1(m,h-v)$ in this position. Its largest weight is (6) with $h$ in place of $\min I_v$, by the exterior weight formula. Passage to the limiting page takes subquotients and extensions at that position. This proves (6), including when not all increments are present.

## 3. Excluding maps between the rows

For $l\ge2$ the differential in (4) on page $l$ would have the form
$$
              E_l^{-J,v}\longrightarrow E_l^{-J+l,v-l+1}.                     \tag{7}
$$
Suppose inductively the earlier differentials from page two on vanish for all $s,c$. Thus both entries are their second-page values. Write $v'=v-l+1$ and assume both intervals nonempty. If the target lies outside the retained rows the claim is immediate.

Fix $c,m$ and let $s$ vary with $J=s-m$. At the target the number of symmetric sites is $m+l$. Contraction by any $\alpha\in U_c^\vee$ gives a map of the original complexes lowering $s$ and $J$ by one simultaneously, up to the degree sign. It commutes with the shear operations, respects the good truncation and anticommutes with the outer differential in the Koszul convention. It shifts the outer filtration uniformly by one. Thus (7) respects contractions on the families, up to signs. Equivalently one may reindex the contraction target filtration by this one-step shift. The same argument without a shift applies to the action raising $c$.

Project (7) onto the last quotient of the target filtration (5). If that quotient is
$\mathcal L_{K'}(m+l+t',h'-v'+\sigma')$, its first possible index is
$$
                      s_0=m+l+t',\qquad J=l+t'.                               \tag{8}
$$
At that index it is a direct sum of copies of the binary irreducible of highest weight $s_0 c-p-2(h'-v'+\sigma')$. To reach it, equivariance and (6) require
$$
                h'-\min I_v+l-1+\sigma'\ \ge\ \binom{l+t'+1}2 .                \tag{9}
$$
But (3) implies
$$
                 h'-\min I_v+l-1\le\binom{l+1}2-1.
$$
For each of the pairs in (5) one has
$$
                \sigma'\le\binom{l+t'+1}2-\binom{l+1}2 .
$$
The difference for $t'=0,1,2$ is respectively $0,l+1,2l+3$, while the largest shifts are $0,2,5$. This contradicts (9).

Above $s_0$ every nonzero vector in this target family is detected by some contraction, as in [R, Lemma 3](../binary-triples/Triples.md#3-restrictions-on-maps). By induction on $s$, vanishing at $s_0$ therefore implies vanishing for every $s$. This uses no surjectivity assertion on the source. The image of (7) is now in the preceding target subobject. Repeating the same argument on each quotient shows that the entire differential vanishes. The filtration has finite length for fixed $m,l,v'$ independently of $s$.

This proves by induction on $l$ that (4) degenerates at its second page.

## 4. Returning to multiplicities

For fixed $s,c$ the complex is bounded. Degeneration and (5) give a filtration of its total cohomology before incidence by the same families in degrees $v-t-J'$. This is a filtration of coefficient modules as $c$ varies, since all the filtrations and differentials used for this claim commute with coefficient multiplication. The multiplicities from the second page apply uniformly in $s,c$.

Now use [R, Sections 6 and 7](../binary-triples/Triples.md#6-incidence-after-the-outer-calculation). The [simultaneous incidence vanishing](../binary-incidence/Incidence.md#2-a-vanishing-theorem-for-higher-orders-of-divisibility) holds on every factor (5), and hence on their extensions, in degrees at least two on the required weight interval. Thus the incidence spectral sequence leaves only degrees zero and one there. As in R (14), the lower bound can be computed from the incidence Euler characters of the negative total cohomology before incidence. The omitted contribution from incidence degree one on total degree $-1$ has positive sign. For $s>a$ use the negative cohomology directly.

Explicitly, let $G$ count partitions in a rectangle by area, with value zero for a negative side. Let $F_{R,K}$ be the corresponding count with weight $\binom{c_K-1}{R-1}$, including only partitions with at least $R$ distinct parts of size at least $K$, whose number is $c_K$. For each copy in (5) write $R=v+1-t\ge0$. Its contribution to the lower bound is
$$
 [x^{B-w}]
 \begin{cases}
    F_{R,K}(b-M,a)-F_{R,K}(a-M,b),& R\ge1,\\
    G(K-1,b-M)-G(K-1,a-M),& R=0 .
 \end{cases}                                                                 \tag{10}
$$
The first difference is nonnegative by [the marked-part theorem](../binary-jets/Jets.md#5-the-alternating-sums-in-the-ordinary-comparison), since $M\ge K-1$. The second follows by inclusion of rectangles. All copies contribute nonnegatively. This proves Theorem 2. $\square$

For the particular case in which every $g_v\le1$, (10) has only $K=1,t=\sigma=0$. The sum of the tableau expressions in C (6), one for each retained pair, is then a valid lower bound, with no restriction on the number of pairs. This addition uses the argument of Section 3. The [example with a drop of three](../binary-interaction/Interaction.md) explains why just adding arbitrary pairs would be invalid.

## 5. An infinite family with strict inequality

Let $N\ge2$ and take
$$
 \begin{gathered}
       L=12N,\qquad a=14N+1,\qquad b=B=14N+2,\qquad q=2N+1,\\
       \nu=(2N+1,(2N)^2,(2N-2)^2,\ldots,4^2,2^{10N-1}),\\
       A=ab-B-|\nu|.
 \end{gathered}
$$
The intermediate sizes run from $2N$ down to $4$ by twos. Then $T>S>0$. Indeed $|\nu|=2N^2+24N-5$, $A\ge B$, and $2B\le12N(8N-2)$. There are $N$ positive drops, with sizes $1,2,\ldots,2$ and indices $1,3,\ldots,2N-1$. Condition (2) holds. The number of missing rows is $2N+1$.

For source positivity let $[I]$ be the determinant of the first $|I|$ rows of the indicated ordered columns and let $X_i$ be the first coordinate at site $i$. Define symmetric highest polynomials on $a$ sites by
$$
 \begin{aligned}
 H_t&=\sum_{|I|=t}[I]^2\prod_{l\notin I}X_l^2,\\
 J&=\sum_{i<j<k}[i,j,k][i,j][i,k][j,k]\prod_{l\notin\{i,j,k\}}X_l^3.
 \end{aligned}
$$
Both are symmetric since the two sign factors in the summand of $J$ cancel. At distinct real moment-curve points with coordinates $(1,y,\ldots,y^{L-1})$ their summands are positive by the Vandermonde identity. Put $c_j=2+\#\{i:\nu_i\ge2j\}$ for $1\le j\le N$. Then
$$
            J\,H_2^{6N-1}\left(\prod_{j=1}^N H_{c_j}\right)\prod_{l=1}^a X_l
$$
is nonzero and has degree $3+2(6N-1)+2N+1=b$ at every site. Its second part is $4+2(6N-1)+2N=B$. The paired columns supply the even parts of $\nu$ rounded down, and $J$ adds one to the top of that tail. Hence $S>0$.

For strictness use only $v=1$, $h=2N$. The shape $\rho_{1,h}$ equals $(2N,2N,\nu_2,\ldots,\nu_{L-2})$. It has $L-1$ positive even parts. At $m=L$ its centered increment is positive. Indeed, for $L$ centered points in $L-1$ letters form their matrix of quadratic sums. It can be nonsingular since the sum-zero space is nondegenerate. In real coordinates one may take its rows to be an orthonormal basis of that space. Products of leading principal minors with exponents $(\rho_i-\rho_{i+1})/2$ give a nonzero symmetric highest polynomial of type $\rho$, with the missing last part zero. At $L-1$ sites the representation has too few dimensions.

This pair is alone at its shear degree. Its positive increment contributes the tableau polynomial in [C (5)](../binary-tableaux/Tableaux.md#2-the-precise-test-and-lower-bound) for the adjacent gap, at shape $(a-1,a-L,1)$ and major index $B-(2N-1)=12N+3$. Set $k_0=5N+1$. The row word
$$
                         1^{k_0}\,2^{a-L}\,3\,1^{a-1-k_0}
$$
is a standard tableau because $k_0\ge a-L\ge1$. Its two descents have indices $k_0$ and $k_0+a-L$, summing to $12N+3$. Thus at least one positive term survives in (10), proving strictness.

The proof permits arbitrarily many changes of length. It does not resolve larger drops, interactions when (3) fails, or the general comparison beyond (1).
