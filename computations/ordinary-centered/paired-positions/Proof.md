# Paired occurrences and growth of the number of high degrees

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Tests on nine labels

Take $b=a+1$ and a sequence of ordinary failures
$$
                   [s_\lambda]h_a[h_b]>[s_\lambda]h_b[h_a],
                                      \qquad a\longrightarrow\infty .
$$
Let $F$ on $a$ vector arguments of dimension $a$ be any nonzero letter highest vector of type $\lambda$ in the kernel of
$$
              M=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj},
                       \qquad E_{ij}=z_i\cdot\partial_{z_j}.
$$
The input is symmetric of degree $b$ in each argument and $u$ is new. Such a vector exists by matrix Cauchy and equivariance. For omission rank $r$ a bracket $[I]$ on $r$ ordered labels means the determinant differential on the first $a-r$ letter rows at the remaining slots in increasing order, signed by listing $I$ first. Products act without projection and satisfy the identities of $r$-row brackets by exterior duality.

The order of a monomial is its number of factors, and the degree of a label counts its occurrences in the lists $I$. Positive-degree labels form the support. A product with as many labels as factors is balanced. A fixed monomial repeats if, for every fixed $n$, $n$ copies on mutually disjoint label sets act nontrivially on $F$ infinitely often. Relabeling preserves nonvanishing by symmetry of $F$, up to the bracket orientation signs.

At $r=3$ consider
$$
 \begin{aligned}
 T&=[123][124][134][234],\\
 D_m(c)&=\prod_{\nu=1}^m [c\,x_\nu\,y_\nu]^2 .
 \end{aligned}
$$
All displayed labels are distinct apart from the repetitions indicated. Call $T$ the tetrahedron.

**Theorem 1.** In rank three the following conditions are equivalent.

1. For every fixed $n$, a product of $n$ disjoint nonempty balanced monomials acts nontrivially on $F$ infinitely often.
2. The tetrahedron $T$ repeats.
3. The nine-label product $T D_2(c)$ repeats.

In particular, if balanced products recur then one can also require arbitrarily many disjoint groups of two squared brackets sharing one label, together with any fixed number of additional disjoint tetrahedra.

The proof has two parts. The first is an interpolation formula which preserves the chosen repeated labels. The second grows the number of labels of degree at least $r+1$ in every rank admitting a repeating regular product. It also controls the number of additional labels used in that growth.

## 2. Interpolation on a frame

Use $r+1$ formal columns $v_1,\ldots,v_{r+1}$ in dimension $r$, and put
$$
 B_i=[1\,\cdots\,\widehat i\,\cdots\, r+1],
                       \qquad \Phi=\prod_i B_i .
$$
For $p<q$ let $I_{pq}$ list the complement of $p,q$ increasingly. If $Q$ is a quadratic with symmetric bilinear polarization $\widetilde Q$ normalized by $\widetilde Q(c,c)=Q(c)$, then
$$
 \boxed{\displaystyle
    \Phi Q(c)=\sum_{p<q}(-1)^{p+q-3}
       \left(\prod_{i\in I_{pq}} B_i\right)
       [c\,I_{pq}]^2\,\widetilde Q(v_p,v_q) .}                         \tag{1}
$$
Here $c$ is another column. The identity also holds with coefficients polynomial in independent further columns.

Indeed take $\Phi\ne0$. Test the quadratics $[c\,I_{pq}]^2$ by polarized evaluation on all unordered pairs of distinct frame columns. The evaluation is zero except at the complementary pair $p,q$, where it is
$$
           [p\,I_{pq}][q\,I_{pq}]=(-1)^{p+q-3}B_p B_q .
$$
There are $\binom{r+1}{2}$ pairs, exactly the dimension of the space of quadratics. The evaluation matrix is invertible and its diagonal gives (1). Polynomiality removes the general-position assumption. For $r=3$ the frame product is $T$.

**Lemma 2.** Let $B,G$ be fixed bracket monomials and prescribe integers $m_c\ge0$ at distinct chosen labels, with $2m_c\le\deg_c G$. Put $m=\sum_c m_c$. Adjoin $m$ disjoint fresh copies of $\Phi$ to $BG$. The product is a sum of bracket multiples of
$$
                           B\prod_c\prod_{\nu=1}^{m_c}[c\,I_{c,\nu}]^2, \tag{2}
$$
where the $(r-1)$-sets $I_{c,\nu}$ are mutually disjoint and outside $B,G$. The label choices in (2) may differ across terms. The selected $c$ themselves may be in $B$.

Take two factors of $G$ containing the chosen label and orient them as $[c A][c A']$. In (1) use this product as $Q(c)$. Its polar value is
$$
              \tfrac12\big([p A][q A']+[q A][p A']\big).
$$
Set aside the resulting square and the factors $B_i$ from this frame. In each remaining term the degree at the current label has fallen by two and the degrees at all other selected labels are unchanged. This works even if another selected label occurs in both chosen factors. Use a different frame at each step, leaving $B$ untouched, and proceed by induction. The identities preserve every column degree. $\square$

Say that a fixed monomial is persistent relative to a repeating pattern if it remains nonzero infinitely often after adjoining any fixed number of disjoint fresh copies of that pattern. For a repeating frame $\Phi$, Lemma 2 gives the following equivalence, including when further fixed monomials $B$ have already been imposed.

* Some $BG$ persists and $G$ supplies at least $2m_c$ incidences at each specified $c$.
* The product (2) persists with private sets outside $B$ and the selected labels.

In the forward direction retain an arbitrary reserve in addition to the $m$ frames used in (1). Some summand survives, and the multipliers may be dropped by commutation. The outcomes for (2) are equivalent by relabeling. The reverse direction uses the displayed squared brackets themselves as $G$. In rank three this identifies the entire question about simultaneous degree lower bounds of even size with tests by $D_m$'s at specified positions.

## 3. Growing the number of high degrees

In any fixed rank $r\ge2$ call a monomial regular if every positive degree is $r$, and call a label heavy if its degree is at least $r+1$. Put
$$
             s(G)=|\operatorname{supp}G|-\operatorname{ord}G,
                      \qquad H(G)=\#\{i:\deg_i G\ge r+1\}.
$$
Fix a nonempty repeating regular monomial $Q_0$ and use persistence relative to it. A regular monomial is balanced.

**Proposition 3.** Suppose $G$ persists, $s(G)=s\ge0$, and all positive degrees are at least $r-1$. There is a persistent $G'$ such that
$$
 \begin{aligned}
          s(G')&\in\{s,s+1\}, & H(G')&\ge H(G)+1,\\
   r-1&\le\deg_iG'\le 1+\max(r,\max_j\deg_jG)
                 &&(i\in\operatorname{supp}G').
 \end{aligned}                                                         \tag{3}
$$
The maximum over an empty set is taken as zero. Consequently for each $t\ge1$ there is a persistent product with at least $t$ heavy labels, using at most $t$ more labels than factors, all positive degrees in $[r-1,r+t]$.

This refines the [marked receiver argument](../receiver-jets/Proof.md#1-a-consequence-for-the-adjacent-transfer) by choosing exactly the required number of unmarked regular positions. The product producing the next high degree can change the original factors.

### 3.1. Choosing the output polynomial

Let $k$ be the order of $G$, so its support has size $k+s$. Put $h=r+1$. Add regular copies of $Q_0$ contributing $p_0\ge h+s$ labels, with $p_0$ any sufficiently large multiple of the order of $Q_0$. On this auxiliary list of $k+s+p_0$ labels mark all of $G$ and all but exactly $h+s$ of the added regular positions. Thus for $p=k+p_0$ the number of marks on the auxiliary list is $p-h$. In particular there are no auxiliary positions of old degree zero.

With $N$ more regular labels (the main list) supplying disjoint copies of $Q_0$, apply [Theorem 2 on simultaneous coefficients](../receiver-jets/Proof.md#2-simultaneous-coefficient-statement) for sufficiently large $N$ a multiple of the same order. Take $C$ there to be the heavy labels of $G$, all marked. We recall precisely the needed data.

The output polynomial has $K_0=N+p$ brackets in $r+1$ rows with extra row $x$. The main labels and $u$ have degree $h$. Each auxiliary label has its old degree plus its mark indicator. The coefficient at full exponent $h$ on $u$, exponent one at all main positions, and the chosen marks on the auxiliary list is the prescribed product of $G$ and all these copies of $Q_0$. We can require zero for all the following alternatives.

| Main exponents | Other conditions |
| --- | --- |
| All one | Full at $u$, any other auxiliary pattern |
| All one | One at $u$ |
| All one | Zero at $u$ and full at some member of $C$ |
| All one except a single zero | One at $u$ and full at some member of $C$ |
| All one except a single $h$ | One at $u$ |

Add as many separate reserve groups as necessary. Each has as many output brackets as labels and supplies a sufficiently large even number of copies of $Q_0$ when every label is marked, by the [bounded coefficient theorem](../bounded-pieri/Proof.md#1-results). They are disjoint from the first polynomial and from each other.

### 3.2. Competing receivers

Use the [output rule](../bounded-pieri/Proof.md#7-three-disjoint-sets) on $MF=0$. For each receiver $w$ set its column to the extra basis vector and retain exponents at most one in $x$ elsewhere. An exponent one marks a position. Take each resulting coefficient as an old bracket polynomial acting on $F$ before transferring once from every unmarked old position to $w$. The sum over receivers with orientation signs is zero. The coefficient calculation at a fixed receiver and multidegree has one common sign. At most one reserve group can be hit, and all the others supply the indicated copies by the forced marks.

Consider the first polynomial alone. Every one of its $K_0+s+1$ positions has output degree at least $r$. At an internal receiver, the old coefficient has support exactly $K_0+s$ if nonzero. At an external receiver, including a receiver in a reserve group, the support is $K_0+s+1$. Indeed each nonreceiver loses at most one degree. The two degree bounds in (3) hold in either case.

Every old heavy position except the receiver remains heavy. Each nonreceiver in the main list missing its mark becomes heavy. So does $u$ when it is neither the receiver nor marked. We show that apart from the prescribed coefficient at $u$, every nonzero alternative has at least one more heavy position than $G$.

* At $u$, if no main label misses a mark the first line of the table requires the prescribed coefficient.
* For a receiver outside $C$, the main list and $u$, avoiding an additional heavy position requires every main mark and a mark at $u$, excluded by the second line.
* For a main receiver, avoiding an additional heavy position requires all other main marks and a mark at $u$, excluded by the last line.
* For a receiver in $C$, one heavy position is lost. If $u$ is unmarked, only the pattern with all main marks could avoid a net gain. The third line excludes it. If $u$ is marked, at most one main mark could be missing, excluded by the second and fourth lines.

Suppose there is no persistent product satisfying (3). Expand the alternative coefficients of the first polynomial into old monomials. Each is nonpersistent, and there are finitely many up to relabeling. By negating persistence, sufficiently many untouched reserve groups make all of them vanish eventually. This applies also with a further multiplier from a hit group, by commutation.

### 3.3. The surviving transfers

Let $K$ be the total order including the fixed reserve, $D=b-K$, and let $g$ be the prescribed old product including that reserve acting on $F$. Persistence gives $g\ne0$ infinitely often. The only remaining contribution transfers from all $D-1-s$ old positions outside the support, then from the $h+s$ selected unmarked regular positions. Indeed the old support has size $K+s$ and $a=b-1$. On the first set the slot degrees are $D$, on the second $D+r$. The receiver starts at zero and ends at
$$
                           D-1-s+h+s=D+r .
$$
Every step is strict, so injective by the factorial norm identity
$$
        \|E_{ui}v\|^2-\|E_{iu}v\|^2
                         =(\deg_i v-\deg_u v)\|v\|^2.
$$
All counts are nonnegative for large $a$. The transfer equation forces $g=0$ eventually, a contradiction. This proves (3). Iterate starting with the empty product for the last assertion of Proposition 3. $\square$

## 4. Application in rank three

Conditions 1 and 2 of Theorem 1 are equivalent by the [four-label theorem](../ternary-tetrahedron/Proof.md#1-main-statement). Assume condition 2. Apply Proposition 3 with $r=3$, $Q_0=T$ and $t=n$. This gives a persistent product with $n$ chosen distinct labels of degree at least four. Apply (1) twice at each, using $2n$ fresh tetrahedra, and keep $n$ additional fresh tetrahedra as reserve. Formula (2) supplies the $n$ disjoint copies of $D_2$ simultaneously. They and the reserve act nontrivially infinitely often. This proves condition 3, which implies condition 2 by dropping the squared brackets. $\square$

Two distinctions are useful. Proposition 3 keeps the excess of labels bounded by the number of steps. Interpolation then gives the exact pattern in Theorem 1, while the intermediate product can have other multidegrees. Also, the theorem supplies arbitrarily many distinct labels of degree four in tests with a reserve. It leaves open whether one label can occur arbitrarily often. With that reserve, unbounded degree at a specified additional label is equivalent by (1) to persistence of $D_m$ there for every $m$. The unrestricted ordinary comparison remains open.
