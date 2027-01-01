# Recovering the deficient labels with two projections

Use [the main notation](Proof.md) and [the two-row argument](../transverse-weights/Direct.md), called Direct below. We use its two anchors, actual source caps, first-row decomposition and binary constructions. The symmetric covariants and variance estimates are from [Center](../carrying-exponents/Center.md).

In the notation of Direct suppose
$$
  a\longrightarrow\infty,\quad g=b-a\ge1,\quad
  \operatorname{median}(\nu)\sim a,\quad k=o(a),\quad
  M+g=O(\log a),\quad \log a=o(k).
$$
Then eventually the ordinary comparison holds. There is no upper
bound on $q$ beyond the hypotheses, which imply
$q=O(a\log a)=o(K)$. In particular a single $g=1$ is allowed
even when $q/a\to\infty$.

For $k>(\log a)^5$ this follows from [the earlier low-variation bound](../transverse-weights/Proof.md#1-statements). Assume in the remainder that
$k\le(\log a)^5$, and use the integer
$$
 T=\lfloor\sqrt{k\log a}\rfloor,\qquad
          \log a=o(T),\qquad T=o(k).
$$

## 1. The retained weights

Write $m_0=a-2$, $e=a-q$, $h=g+2$, $\Delta=A-B$.
The two anchors $z_1,z_2$ and $g$ further directions $y_j$
are the $h$ ordered marks. In the sign twist of $S_\beta$
on the $b-2$ nonanchor coordinate covectors write $w_i$
for the weight at a nonanchor and $D_i=e+w_i$.
In taking the sum of spaces for the middle dimension in Direct,
retain a subset $I$ of the ordinary labels as part of the indexing
data. Call these labels deficient. Use a direct sum over all such
subsets together with the weights, the ordinary symmetric group
permuting both. We impose
$$
 \begin{array}{ll}
   D_{y_j}\ge0.2a, & 1\le j\le g,\\
   0\le D_i\le 1000T+4000+g, & i\in I,\\
   D_i\ge1000T, & i\ \text{ordinary outside } I.
 \end{array}                                                     \tag{1}
$$
Take scalar caps zero at the marks and on the ordinary labels take
$$
       m_i=
       \begin{cases}
          \min(D_i,2T) & i\in I,\\
          \lfloor0.88\min(D_i,2k)\rfloor & i\notin I .
       \end{cases}
$$
Let $\mathcal J$ be the resulting ordinary invariant dimension,
pairing each weight space with all monomials under these caps, with
no total degree condition on the monomials. By Direct (5) the set
$G=\{i\text{ ordinary}:D_i\ge1.9k\}$ has size $n\sim a$
uniformly, and $I\cap G=\varnothing$, hence $|I|=o(a)$.

We claim the lower bound
$$
       \mathcal J\ge \exp(cT\log(a/T))[s_\lambda]h_a[h_b]           \tag{2}
$$
for some fixed $c>0$.

### Placing the scalar exponents

As in [Direct, Sections 2–3](../transverse-weights/Direct.md#2-a-middle-space-with-marked-labels), for each raw complementary weight $v$ of $S_\omega$ on the $m_0$ ordinary source labels the scalar powers satisfy
$$
       \sum_i b_i\le B=(1+o(1))K,\qquad 0\le b_i\le e+v_i+g .
$$
Here $\omega=(q-\nu_{m_0},\ldots,q-\nu_1)$, $\beta=(q^g,\omega)$ and the two marked exponents at the source cost at most $(b+1)^2$ choices. The majorization estimate Direct (4) gives
$$
        \#\{i:e+v_i<1.9k\}=O(a(1+M)/k)=o(a)
$$
since $g+M=o(k)$. Indeed the effective list $e+\omega_i$ has mean at least $(2-o(1))k$, by dominance and size, and mean absolute deviation $O(M)$. The same proof with $g$ entries of size $a$ added gives the asserted bound on $G$ for (1).

For $e+v_i<1000T$ use a deficient tag, namely $b_i$ itself, flagged as deficient. It is below $1001T$ as $g=o(T)$. At all other labels take
$$
  r_i=\lfloor0.8\min(e+v_i,2k)\rfloor,\qquad
  b_i=x_i+c_i r_i,\qquad 0\le x_i<r_i .
$$
These are the nondeficient tags $(x_i,c_i)$. They have total color cost at most $(1/1.52+o(1))a$, since $r_i\ge1.52k-1$ on all but $o(a)$ labels, and the other nondeficient labels have $c_i\le1$ by their individual bounds. Charge $4000$ per deficient label with $b_i\ge T$, zero to other deficient labels. This adds $o(a)$, so the total cost $W\le0.68a$.

Split the invariant dimension by the tag histogram. For one fixed assignment its contribution embeds into the old Schur space with sign twist on the stabilizer of the tags, keeping the weights satisfying the original inequalities. This uses recovery of $b_i$ from its tag and $v_i$. Use codes $2(x_i+\lceil2k\rceil c_i)$ on nondeficient tags and $2b_i+1$ on deficient ones. The code sum counting repetitions is at most $6K$. Peel $\lfloor T/4\rfloor$ nondeficient zero-color labels into singleton tags as in [Direct, Section 4](../transverse-weights/Direct.md#4-assigning-scalar-positions), using the largest classes first, keeping them nonempty and recording the donor indices and counts. There are at least $0.3a$ such labels before peeling and at most $\lceil2k\rceil=o(a)$ of their classes. Thus only $o(T)$ donors are used. Refining the stabilizer can only increase the old dimension.

At most $5\sqrt K$ tags are now occupied, by the code sum and $T=o(\sqrt K)$. Apply [the two kinds of assignments](Schedules.md#4-two-kinds-of-tags) and [Gram](Gram.md) with these occupied classes, $Q=\lfloor19a/20\rfloor$ and $L=\max(1,\#\{i\le a-2:\nu_i\le Q\})=O(\log a)$ by the variation and median hypotheses. We obtain jointly injective projections onto chains with the residual first-row bounds of Gram. They commute with the coordinate torus and the old refined stabilizer. For an assignment the new scalar positions $p_i$ satisfy
$$
  p_i\le b_i,\quad p_i<2T\quad\text{on deficient labels},\qquad
  2T\le p_i\le1.02 x_i+6T\quad\text{on nondeficient labels}.
$$
For peeled labels use the original residue in this inequality. The nondeficient positions thus fit the scalar caps in (1) as soon as $w_i\ge v_i$, since $1.02\cdot0.8=0.816$, $e+v_i\ge1000T$ and $T=o(k)$.

### The first row and the common shifts

For each output histogram of the positions keep the peeling record, the sorted exceptional tags and the catalogue choice. The log count at fixed output is at most
$$
          (2\delta+o(1))T\log(a/T)+O(T+\log a).
$$
This is [Direct, (8)](../transverse-weights/Direct.md#5-putting-the-colors-in-the-top-row) with the same code-sum bound. In particular exceptional tags below $T$ that did not move are also recorded when deficient. Each nonexceptional position has a unique role and the position with the output color decodes the input tag. This remains true when the zero-color tags in the interval $[0,T)$ are advanced. The set $I$ of deficient labels is known from the output positions.

For clarity, use [the top-row decomposition of Direct](../transverse-weights/Direct.md#5-putting-the-colors-in-the-top-row) with the assigned colors, of accumulated sums $D_s'$ through stage $s$. For $1\le s\le J$,
$$
 D_s'\le 1.01\cdot1.1 f_s W
          \le 1.01\cdot1.21\gamma_{s-1}(0.68a)
          \le0.9\gamma_{s-1}Q ,
 \qquad
 0.81Q-D_{J+1}'\ge 0.81Q-1.01\cdot0.68a\ge Q/20 .
$$
Here $J$ denotes the last geometric stage until the end of this paragraph. The residual shapes $(q-D_s',\mu_s)$ therefore give detached top strips on all good chains. In their symmetric powers the orbits of the **assigned** colors have precisely the old refinement stabilizers at each position. By Frobenius reciprocity they recover the old invariant spaces simultaneously, with the sign twist and the individual weight restrictions, adding the assigned colors to the respective old weights. Different input histograms are distinguished by these orbits at fixed output and record. The exceptional classes are separate and the terminal singletons support powers of total degree through $\lfloor Q/20\rfloor$. With at least $T/100$ such positions this gives the factor $\exp((T/100)\log(a/T)-O(T))$. All these branches have effective degree at least $a-1.01\cdot0.68a-Q/20\ge0.26a$ at $y_1$, and $a$ at each subsequent $y_j$ by one-variable branching.

At deficient labels the effective degrees now lie between $e+v_i$ and $1000T+4000$, since the labels are never peeled and their assigned colors are at most $4000$. Apply the common operator
$$
                    \prod_{j=1}^g\prod_{i\in I} E_{i,y_j}
$$
in the complementary directions. Every donor loses $|I|=o(a)$ units, and every receiver gains $g=o(T)$. At each stage donor weight thus exceeds receiver weight by at least $0.2a$ eventually, so each operator is injective on all the contributing weights by the two-coordinate strings. They commute, their product preserves the position groups, and distinct weights remain distinct after this common shift. On $I$ we now have $D_i\ge e+v_i+g\ge b_i\ge p_i$, giving precisely (1) with the required cap. The additional index $I$ was already determined at fixed output. The terminal gain absorbs the record and marked-exponent costs. Summation over outputs using joint injectivity gives (2).

Define a second subset *after* these shifts, using (1),
$$
       J=\{i\in I:D_i<55T\}.
$$
For the upper estimate on $\mathcal J$ we may fix
$$
       |I|,\quad |J|,\quad \sum_{i\in I}D_i,\quad
                               \sum_{j\in J}D_j ,                    \tag{3}
$$
at polynomial cost in $a$, since $0\le D_i\le a$. We may also fix $|G|$ and $\sum m_i$ at polynomial cost, so the auxiliary orders and numbers of tests in the construction below are uniform once the scalar string order has been chosen. Within one
such component choose standard sets $J\subset I$ of the indicated
sizes. Its ordinary invariant dimension is computed using exactly
these two sets and the subgroup preserving them, by restriction to
one representative of the orbit. In particular this convention
costs no binomial factor.

## 2. Three binary reserves

Use $t=\lfloor T/100\rfloor$, $T_1=\lfloor k/40\rfloor$.
The following reserves at each of the $b$ sites will be used.
All orders in the table are even.

| Sites | Degree | Purpose |
|---|---:|---|
| outside $I$ | $60T$ | $h$ tags and the marker probes |
| outside $I$ | $4T$ | $[X_i,Y_0]^{4T}$ |
| outside $J$ | $50T$ | symmetric tests in $Y_0$ |

Here $Y_0$ is one new binary variable. Write $r_i$ for the
total of the three entries at a given site. Thus
$$
    r_i=0\ (i\in J),\qquad r_i=50T\ (i\in I\setminus J),\qquad
    r_i=114T\ (i\notin I).
$$

Use only the $m_0-|I|$ ordinary labels outside $I$ in the
donor sets and complementary filters of [Direct, Section 6](../transverse-weights/Direct.md#6-giving-both-anchors-a-binary-degree), with
$$
 m=\left\lceil (114T-e)_+/t\right\rceil,\quad
 R=mt,\quad d_0=(m_0-|I|-m)t .
$$
Here $m=o(a)$ since $q=O(a\log a)$. The two disjoint subsets
exist, and every possible donor has weight at least $R+t$ if
$m>0$, by its effective degree at least $1000T$.
The resulting operator $\mathcal T_X$ of [Direct, Section 6](../transverse-weights/Direct.md#6-giving-both-anchors-a-binary-degree) is injective
at generic $X$ on the full sum of initial weights.
We will need this also with all $X_i=0$ for $i\in I$ **inside
the complementary map only**. The same proof applies. The two
anchors still form a basis of the binary space, the nonanchor
covectors restrict to a basis, and the isolating specialization
only requires prescribing other columns outside $I$. In particular
the anchor coefficients on each chosen donor set are unchanged.

The remaining binary capacities after the donor filters and
complementary map, before the three reserves, are
$$
     \widehat D_i=
      \begin{cases}
        D_i-2t & i\text{ ordinary outside }I,\\
        e+R & i=z_1,z_2,\\
        D_i & i\in I\text{ or }i=y_j.
      \end{cases}
$$
For later use, the actual transverse degree in $Z_i$ is at most
$a-D_i$ on $I$. It is at most $a-55T$ everywhere outside
$J$. Indeed on ordinary labels outside $I$ a single donor
loses at most $t$ units, the marks have effective degrees at
least $114T$, and the remaining labels outside $J$ have
$D_i\ge55T$. All other factors use binary variables alone.
The component at the total transverse degree bound
$\sum_{i\in I}(a-D_i)$ is obtained by retaining the part with no
$X_i$ at the sites of $I$ in the complementary map, i.e. the
specialization just discussed. This statement concerns extraction
of the component, which could be zero on an individual summand.

## 3. Filling the remaining degrees

Use the binary argument of Direct §7 with the new caps and set
$$
 b_i^*=\widehat D_i-m_i-r_i-T_1{\bf1}_{i\in G},\qquad
 u=2(B-q)-2d_0-\sum_i m_i-\sum_i r_i-nT_1 .
$$
All $b_i^*\ge0$. On $J$ use $m_i\le D_i$, on $I\setminus J$
use $m_i\le 2T$ and $D_i\ge55T$. On ordinary labels outside $I$
one has $114T+2t\le0.115D_i$ and $m_i\le0.88D_i$. On $G$
the additional $T_1$ fits because $T=o(k)$ and $D_i\ge1.9k$.
All $b_i^*\le a$, their sum is $\Delta+u$, and
$u\ge0.18K$ eventually by $T=o(k)$, $q=o(K)$ and
$m_i\le1.76k$.

For each weight orbit under the subgroup preserving $I,J$,
homogenize the monomials with their caps $m_i$. The string
variance estimate of Direct §7 is unchanged, since the stabilizer
is a product of symmetric groups with constant caps on its factors.
Thus at least half of each relevant dimension is on orders
$s\le nT_1/20$. Fix $s$ at polynomial cost, including the
string length. For each weight use the corresponding binary
covariants $F_w(X;Y')$ with values in its raw transverse space,
of order $s$ and degree $m_i$ at each site.

Choose $3b\le l\le3b+3$ congruent to $u$ modulo $4$, and
$j=(u-l)/4$. Use the residual polynomial of Direct §7 with $j$
squared brackets, $l$ factors $[X_i,Y']$, and $\Delta$
first-coordinate factors. Require now that **no edge have both
endpoints in $I$**. We have
$\sum_{i\in I}b_i^*=o(K)$ by (1), $T=o(k)$ and $|I|=o(a)$.
To ensure $2j$ units exactly, we
allow the use of $I$ as a single additional vertex of capacity
$\sum_{i\in I}\lfloor b_i^*/2\rfloor=o(K)$. The full sum is at
least $(u-b)/2\ge2j$ and the sum excluding any one vertex is
at least $(u-b)/2-o(K)\ge j$. Truncate each capacity at $j$
and pair the halves of $2j$ selected units grouped by vertex.
Distribute the combined vertex back into individual labels within
their capacities. The nonedge degrees sum to $l+\Delta$ as required.

Sum the allowed terms with coefficient one, obtaining $P_w(X;Y')$.
It is invariant under the weight stabilizer. On the chart
$X_i=(1,s_i)$ it is nonzero even when $X_i=(1,0)$ throughout
$I$, choosing the remaining slopes distinct and nonzero real
and $Y'=(0,1)$. In fact every permitted term is positive there.

Contract $F_w P_w$ against the $s+l+1$ symmetric covariants
on $G$ of degree $T_1$ at each site and order $s+l$.
They exist by Center §1, since $s+l\le nT_1/10$ eventually and
$s+l\equiv nT_1\bmod 2$ by the even reserves. For each test
index sum the translates over the weight orbit and add the
results for all orbits. As in Direct, the components are in
independent raw weight spaces, and the sum respects permutations
of the ordinary labels preserving $I,J$.

## 4. Three layers of tests

Apply the operator $\mathcal T_X$ of Section 2. This leaves two
auxiliary binary indices of order $d_0$ each. Apply the ordered
marker construction of Direct §8 using **only the $b-|I|$
labels outside $I$**. In detail put $b'=b-|I|$,
$$
 L_i(X)=X_i\otimes \prod_{\substack{j\notin I\\j\ne i}}X_j
                     \in D'=U\otimes\operatorname{Sym}^{b'-1} U .
$$
Use the $h$ ordered tags for the anchors and $y_1,\ldots,y_g$
and contract them together with both auxiliary indices against
each symmetric probe on these $b'$ labels at degree $60T-h$.
By Center §1 and decomposition into irreducibles the probes span
generically. The maximum required order $b'h+2d_0$ is at most
$b'(60T-h)/10$ eventually, with parity $b'(60T-h)$, and
$60T-h\to\infty$, $60T-h=o(b')$. The cost is
$(2b')^h(d_0+1)^2$. At this stage we do not yet average.

Now multiply by
$$
                    \prod_{i\notin I}[X_i,Y_0]^{4T}.                 \tag{4}
$$
Contract the $Y_0$-indices against each symmetric probe of degree
$50T$ at all $b-|J|$ labels outside $J$, of order $4Tb'$.
These probes likewise exist by Center §1, using the even degrees
and $4Tb'\le 50T(b-|J|)/10$. They cost only $4Tb'+1$ copies.

Finally average over all $b$ sites. Every factor has now been
charged in the binary budget, and all auxiliary indices have been
contracted equivariantly. The polynomials have degree $a$ at
each site. The $\Delta$ first-coordinate factors give binary
highest order $\Delta$, the remaining binary operations being
invariant. The complementary map is transverse highest of type
$\nu$ and invariant under adding binary rows to transverse rows.
This gives the target multiplicity in question.

## 5. Recovering the input from all tests

Suppose the averaged results vanish jointly for a fixed component
(3) and fixed $s$.

**First recover $J$.** Extract the terms with actual transverse
degree at each $j\in J$ strictly above $a-55T$ and total on
$J$ equal to $|J|a-\sum_{j\in J}D_j$. Every contributing
translate must have precisely this set $J$, since the size is
fixed and no other label can reach the required individual degree.
The total forces each of these sites to use its full transverse
degree, so this extraction sets $X_J=0$ inside the complementary
map alone. On every other factor the original binary variables
remain. The outer probes are the same for all surviving translates,
since they are symmetric outside $J$. At generic $X$ they span,
so we recover a vanishing polynomial identity with $Y_0$ free.
This identity now holds for all $X$. We can specialize
$Y_0=(1,0)$.

**Next recover $I$.** Work on the affine chart $X_i=(1,s_i)$.
Fix the desired $I\supseteq J$, and reduce the preceding polynomial
identity modulo
$$
                        (s_i^{4T}: i\in I\setminus J).                \tag{5}
$$
For any other translate with deficient set $I'\ne I$, some
$i\in I\setminus J$ is absent from $I'$, since both have the
fixed size and contain $J$. Its factor in (4) vanishes in this
quotient. The common factor (4) of the surviving terms is now
invertible over the rational function field of the remaining slopes.
Extract total transverse degree $|I|a-\sum_{i\in I}D_i$ on
$I$. By (3) this is well defined throughout our source component.
It specializes $X_I=0$ inside the complementary map, leaving
every other factor unchanged. All operations with transverse
degrees commute with taking the chart and quotient (5).

**Recover the ordered marks.** The marker probes are identical
throughout the terms with this fixed pair $J\subset I$.
They and the tags depend only on the slopes outside $I$.
They span and distinguish the ordered placements of marks exactly
as in Direct §8. This argument works over the quotient (5), since
the spanning and independence matrices have left inverses over the
field of slopes outside $I$. For the chosen placement, the remaining
permutations preserve the marks, $I$ and $J$, and hence give
identical translates of the already symmetric input. Their common
multiplicity is nonzero.

The two donor indices are consequently free again. The matrix of
$\mathcal T_X$ with the indicated complementary specialization
is independent of $X_I$ and has full column rank over the same
field by Section 2. Cancel it and separate the initial weight
spaces. For each $w$ the symmetric tests on $G$ depend only on
sites outside $I$, so the same argument recovers
$$
                         F_w(X;Y')P_w(X;Y')=0
                                   \pmod{(s_i^{4T}: i\in I\setminus J)} .
$$
Work now over the field including the slopes of $J$ and $Y'$.
By the positivity in Section 3, the constant coefficient of $P_w$
in the variables of (5) is nonzero. Thus $P_w$ is a unit modulo
(5). Since $F_w$ has degree at most $2T<4T$ in each of these
slopes, its vanishing in this quotient implies it vanishes identically
on the chart and hence everywhere by separate homogeneity. This
recovers the full input. The proof also works when either of the two
sets or their difference is empty, with empty sums and products.

The choices in (3), the string orders and lengths, and the inner
and outer probes cost only polynomial factors in $a$.
Including the marker probes, the loss in logarithm is
$O((g+1)\log a)=O(\log^2 a)=o(T\log(a/T))$.
Combining with (2) proves the comparison. $\square$
