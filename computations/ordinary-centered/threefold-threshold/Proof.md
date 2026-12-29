# A necessary density of triple occurrences in every fixed omission rank

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending, including for the earlier inputs.

## 1. Statement

Fix $r\ge2$ and use the ordinary adjacent comparison at $b=a+1$. Suppose there is a sequence of failures with $a\to\infty$,
$$
                  [s_\lambda]h_a[h_b]>[s_\lambda]h_b[h_a].
$$
Use $a$ vector slots and $a$ letter coordinates. At each index take any nonzero symmetric letter highest vector $F$ of type $\lambda$, degree $b$ per slot, killed by the averaged transfer
$$
       M=\operatorname{Av}_{a+1}\prod_{i=1}^a E_{ui},
              \qquad E_{ij}=z_i\cdot\partial_{z_j},
$$
where $u$ is new. Such a choice exists by matrix Cauchy and equivariance.

On $r$ ordered labels $I$, use the determinant differential $[I]$ on the slots outside $I$ in increasing order, in the first $a-r$ letter coordinates. Use the sign of listing $I$ first. These commuting operators satisfy the bracket identities in rank $r$ by exterior duality. We work before any projection.

Let $\mathcal D$ consist of all fixed bracket monomials nonzero on $F$ infinitely often, up to injective relabeling. At order $k$ (number of brackets) let $d_i$ be the number of lists containing label $i$. Write
$$
         N_j=\#\{i:d_i\ge j\},\qquad
         s=N_1-k,\qquad \tau=N_2-k,\qquad H=N_3 .
$$
A singleton has degree one, a two has degree two and a high position has degree at least three. In particular $s-\tau$ counts the singletons.

**Theorem 1.** If $\mathcal D$ has unbounded orders, then it contains products of arbitrarily large orders with
$$
                                H\ge k .
$$
More precisely, there is a fixed nonempty product $Q$ and at most $r$ distinguished labels such that arbitrary numbers of copies of $Q$ belong to $\mathcal D$ when the distinguished labels are shared and all other labels are disjoint between copies. Each copy has at least its order in **nondistinguished** labels of degree at least three. One may require the nondistinguished degrees to be at most three.

The result is a necessary condition on the whole family. It need not hold for every nonzero product. In rank three, $H\ge k$ forces all positive degrees to equal three and leaves no distinguished occurrences. [Exclusion of repetitions of balanced ternary products](../ternary-balance/Proof.md#1-the-restriction-on-an-ordinary-failure) then rules this out, recovering the [ternary bound](../ternary-bound/Proof.md#1-results). For larger $r$ the incidence count permits more possibilities. The ordinary conjecture remains open here.

### 1.1. Preparations

The family is closed under dropping factors. In any finite linear expansion of a member in bracket monomials some summand belongs to the family. Any fixed finite list of nonmembers vanishes eventually, simultaneously over relabelings by symmetry of $F$. As in the [application of simultaneous splitting](../simultaneous-splitting/Proof.md#6-omission-products), $\mathcal D$ consists exactly of the products surviving modulo a permutation-invariant ideal on countably many $r$-columns. Thus we can use both simultaneous splitting and the [finite description of profiles](../surviving-profiles/Proof.md#3-finite-descriptions).

Apply the latter at threshold three. The finite template lists with at most $r$ distinguished labels have multiplicities in a finite union of boxes. If an unbounded coordinate has a template as in the theorem, its copies belong to the family by dropping factors. For the last assertion on degrees, keep three occurrences together on each high nondistinguished label and split all its other occurrences into singletons. On $n$ copies [simultaneous splitting](../simultaneous-splitting/Proof.md#1-the-statement) does this with a bounded number of exceptional original labels. Discard every copy with an exception. This gives arbitrary repetition of the new template.

Otherwise every unbounded coordinate contributes strictly fewer nondistinguished high labels than its order, and the other coordinates and distinguished labels contribute only bounded errors. By finiteness
$$
                       k-H\ge c k-O(1)                               \tag{1}
$$
uniformly in $\mathcal D$ for some $c>0$. We will get a contradiction under (1). We only need $k-H\to\infty$.

**Lemma 2.** For each fixed bound $M_0$ on maximum degree, the members of $\mathcal D$ with $s\le1$ have $\tau$ bounded below by a constant depending on $M_0$ and the family.

**Proof.** Use the bounded degree part of the [template argument](../surviving-profiles/Proof.md#31-bounded-degrees-outside-fixed-positions) without distinguished labels. This expresses each member as a sum of products on disjoint sets of labels, the factors of uniformly bounded order and the entire multidegree preserved. Keep a surviving term. By the [Hall restriction](../bounded-pieri/Proof.md#1-results) there are only boundedly many factors of negative $s$. Hence there are boundedly many factors with positive $s$ too. Among the factors with $s=0$, only boundedly many have a singleton by the [balanced singleton theorem](../singleton-blocks/Proof.md#1-statement). It follows that $s$ is bounded below and the singleton count is bounded above. This proves the assertion. $\square$

The essential difference from a linear lower bound on $s$ is that arbitrarily many balanced factors without singletons are allowed.

## 2. A bounded change in the objective

Let $C\ge1$ be an integer at least the exception bound for simultaneous splitting in this family. Fix
$$
 \begin{aligned}
   L_0&=C+20,& L_{i+1}&=100(L_i+C+20)^2\quad (0\le i\le C),\\
   D&=L_{C+1},& \delta_*&=10^{-6}/D^2 .
 \end{aligned}
$$
Choose an integer $B\ge r+10$ so large that
$$
        s\le1,\quad \tau\le-B+1
           \quad\Longrightarrow\quad \max d_i>100/\delta_*             \tag{2}
$$
by Lemma 2. In particular all constants are fixed before choosing the order. Write $x_+=\max(x,0)$ and take exact rational slopes
$$
 \begin{aligned}
  V(s)&=-0.56(s+1)_++1.10\min(s+3,0),\\
  U(\tau)&=-0.40(\tau+1)_++1.10\min(\tau+B,0),\\
  P_0&=H+V(s)+U(\tau),\\
  w_*(t)&=t^2-(t-D)_+^2,\qquad W=\sum_i w_*(d_i),\\
  P&=P_0-\delta_* W .
 \end{aligned}                                                        \tag{3}
$$
Use maximizers of $P$ among members at each order. Any split $d\mapsto 3,d-3$ with $d\ge6$ increases each of $N_1,N_2,N_3$ by one. The gain in $P_0$ is at least $0.04$ and convexity gives no increase of $W$. If more than $C$ positions had degrees at least six, simultaneous splitting would give a surviving strict improvement. Thus at most $C$ such positions occur.

One of the $C+1$ intervals $(L_i,L_{i+1}]$ is empty of degrees. Pass to a sequence of orders tending to infinity with a common such interval $(L,J]$. Call the positions above it centers. Pass again to keep their count $p\le C$ fixed. All other degrees are at most $L$. In particular
$$
                  J=100(L+C+20)^2\le D .
$$
A center need not have degree tending to infinity. The empty interval will make the estimate for changing it uniform. This is useful because $B$ was chosen **after** the scales for the degrees.

## 3. Marks

For a selected monomial $G$ of order $k$ we use output brackets of size $r+1$ and order $k$, with an additional row of variables $x$ above the $r$ old rows. Give the new position $u$ degree $h$ and mark $k-h$ old positions, adding one to their output degrees. We want the coefficient with the full exponent at $u$ and precisely the designated marks elsewhere to equal $G$.

All centers are unmarked and all other high positions are marked. Write $q$ for the number of unmarked twos, $j$ for the marked singletons, $l$ for the unmarked singletons and $z_0$ for the marked positions of old degree zero. Use the following table, setting $v=(-s-1)_+$ and $t=(-\tau-1)_+$ in row A.

| Row | Condition | $h$ | $q$ | $j$ | $l$ | $z_0$ |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| A | $\tau\ge-B+2$ | $p+3$ | $\max(2,\tau+3)$ | $t-v$ | $(s+1)_+-(\tau+1)_+$ | $v$ |
| B | $\tau\le-B+1,\ s\ge0$ | $p+3$ | 0 | $-\tau-3$ | $s+3$ | 0 |
| C | $\tau\le-B+1,\ s=-1,-2$ | $p+2$ | 0 | $s-\tau-1$ | 1 | $-s-1$ |
| D | $\tau\le-B+1,\ s\le-3$ | $p+2$ | 0 | $s-\tau$ | 0 | $-s-2$ |

The marks number $k+\tau-p-q+j+z_0=k-h$. The quantities are nonnegative since $\tau\le s$. There are enough twos in A by (1), and the marked twos there tend to infinity. In C and D at least one center exists by (2), so $h\ge3$. In B with $p=0$ we have $s\ge2$ by (2).

After passing to a subsequence take every bounded list size fixed and every remaining one tending to infinity. Use these lists in the coefficient construction.

* The marked high noncenters and marked twos are main positions. Also put any divergent lists of marked singletons or marked zeros on the main list. Of these types take as protected degree $p_0$ first zero if the marked zeros diverge, then one if the marked singletons diverge, otherwise two. In the last case $\tau$ is bounded below and (1) gives arbitrarily many marked twos.
* Put the fixed lists of marked singletons and marked zeros in a single auxiliary argument, together with the unmarked twos if $q$ is bounded, and with the unmarked singleton in C. The new position $u$ is included in the argument.
* Other unmarked positive positions are ordinary. Split these into individual degree-one occurrences, identifying them again after the polynomial construction. For diverging $q$ distinguish the ordinary list of split twos from the other ordinary vectors.

We use the [output coefficient rule](../bounded-pieri/Proof.md#7-three-disjoint-sets) on $MF=0$. At any receiver $w$ retain its full output exponent in $x$ and exponents zero or one elsewhere of total $k$. Each resulting old bracket coefficient acts first on $F$, followed by transfers to $w$ from each other position with exponent zero. For each fixed receiver, exponent pattern and output multidegree the determinant signs are common. A surviving term requires some member of $\mathcal D$ of its old multidegree. Indeed each test order is fixed before going far out in the original sequence. The exclusions are over only finitely many patterns up to relabeling. We first count the patterns still requiring coefficient zeros, then justify those zeros.

## 4. Counting changes

At a receiver different from $u$ let $\epsilon=0,1$ be the exponent at $u$, so its new old degree is $h-\epsilon\ge2$. Count changes **off the receiver** as follows.

| Symbol | Meaning |
| --- | --- |
| $m,m_2$ | Misses on marked repeated positions, and those on marked twos |
| $\gamma,\eta$ | Misses on marked singletons and marked zeros |
| $x,y,c'$ | New marks on unmarked twos, unmarked singletons and centers |

All counts are after identifying split positions. Use primes for the competing profile and $\Delta$ for new minus old. At $u$ or a receiver of degree $d\ge2$ other than an unmarked two,
$$
 \begin{aligned}
   s'&=s+\eta-y,& \tau'&=\tau+\gamma-x,\\
   m+\gamma+\eta&=x+y+c'+
      \begin{cases}0&w=u,\\d-h+\epsilon&w\ne u,\end{cases}\\
   \Delta H&=m_2+
      \begin{cases}0&w=u,\\
          {\bf1}_{h-\epsilon\ge3}-{\bf1}_{d\ge3}&w\ne u .
      \end{cases}
 \end{aligned}                                                        \tag{4}
$$
At any other receiver let $e$ indicate an unmarked two and $\delta$ indicate old degree zero. Its degree is $d=1-\delta+e$. Then
$$
 \begin{aligned}
     s'&=s+\eta-y+\delta,& \tau'&=\tau+1+\gamma-x-e,\\
     m+\gamma+\eta&=x+y+c'+d-h+\epsilon,\\
     \Delta H&=m_2+{\bf1}_{h-\epsilon\ge3}.
 \end{aligned}                                                        \tag{5}
$$
These follow by counting exponent units and threshold crossings, as in the [ternary calculation](../ternary-bound/Proof.md#4-the-receiver-counts). A center marked away from the receiver stays high.

### 4.1. Bounds before the adjustment by $W$

In (4), $\Delta V,\Delta U\ge0$. In (5), $\Delta V\ge-0.56$ and $\Delta U\ge-0.40$.

* In A with $s\ge-1$ there are at most $s+1$ singleton donors and no marked zeros, so $\Delta V=0.56(y-\delta)$, using $\delta=0$ in (4). For $s<-1$ there are no singleton donors and $s\le s'\le-1+\delta$. With $\tau\ge-1$ there are no singleton marks, $q=\tau+3$ and the lower endpoints for $\tau'$ are $-3$ in (4) and $-2$ in (5). Thus in (4) the gain is $0.40\min(x,\tau+1)$. For $\tau<-1$ we have $q=2$, $\tau'\ge\tau-2\ge-B$, and $\tau'\le-1$ in (4) or $\tau'\le0$ in (5).
* In B the new $s'$ ranges from at least $-3$ up to $s+\delta$. In (4) the gain is $0.56\min(y,s+1)$. In C we have $-3\le s'\le-1+\delta$, and in D we have $s\le s'\le-2+\delta$. In B–D, $\tau'\ge\tau$ and $\tau'\le-1$ even in (5), by the bounds on $\gamma$. In particular if $\tau\to-\infty$, a positive $\gamma$ in (4), or any receiver in (5), gains at least $1.10$ at $U$.

With $X=x+y$, the same ranges give the coarse estimate
$$
                         \Delta P_0\ge 0.40X-4 .                       \tag{6}
$$
Indeed in A we have $\Delta U\ge0.40(x-3)$ and $\Delta V\ge0.56(y-1)$. In B saturation of the gain gives $\Delta V\ge0.56(y-3)$, and in C and D we have $X\le1$. The estimate includes the possible drop of one in $H$.

### 4.2. Large degrees and the adjustment

Set $d=0$ at $w=u$ for estimates only. We have $m+\gamma+\eta\le X+C+d$. Because only noncenters can miss and each increase is by one,
$$
 \Delta W\le (2L+1)(X+C+d)+(C+3)^2
        -{\bf1}_{w\ne u} w_*(d)
        -c'(2J-1),                                                    \tag{7}
$$
where $w_*$ is from (3). Indeed $h\le C+3$ and each marked center loses at least $2J-1$. Unmarked twos and singletons that receive new marks only decrease $W$.

If the receiver is a center then $w_*(d)\ge Jd$ since $d>J$ and $D\ge J$. In particular
$$
           \Delta W\le (2L+1)X-Jd/2 .
$$
For $X\ge20$, (6) excludes this receiver by $\Delta P>0$. For $X<20$ the decrease in $W$ is at least $Jd/3$. By (4), $\Delta P_0\ge0$ unless $h=3,\epsilon=1$. This last case for a center occurs only with $p=1$ in C or D. Then this is the unique center and $d>100/\delta_*$ by (2). Even a loss of one in $P_0$ is more than offset by the decrease in $W$. Thus **no center receives**.

At every other receiver $d\le L$. Dropping both negative terms of (7) gives $\delta_*\Delta W\le 10^{-4}(1+X)$ by the choices in Section 2. Thus $X\ge20$ is impossible by (6), and for $X<20$ we have $\delta_*\Delta W<0.01$. The values of $P_0$ are multiples of $0.02$. Hence
$$
              \Delta P_0\le0,\qquad
              \Delta P_0=0\ \Longrightarrow\ c'=0 .                   \tag{8}
$$
For the second implication even one center mark makes the right side of (7) strictly negative since $J=100(L+C+20)^2$. All required changes at these receivers number at most a fixed constant, regardless of $k$.

## 5. Remaining coefficient patterns

### 5.1. At $u$ and marked repeated receivers

In (4) a miss on any divergent list of marked zeros or marked singletons is impossible. For the latter $\tau\to-\infty$ and $\Delta U\ge1.10$ at the first miss, while for the former $s\to-\infty$ and $\Delta V\ge1.10$. Either contradicts (8), since $H$ loses at most one. Thus all remaining main misses are included in $m$.

At $u$ or with nonnegative indicator difference in (4) we need
$$
                   m_2=c'=0,\qquad \Delta V=\Delta U=0 .
$$
In A this forces $y=0$ and $x=0$ except possibly when $q=2$. In B we have $x=y=0$. In C and D we have $x=0$ and $y\le1$, with any changed singleton auxiliary. Thus there is no positive ordinary direction. At $u$ this leaves only nonprotected main misses and auxiliary changes besides the target. At a marked repeated receiver $m\le d-1$ except possibly in A with $p=0,\epsilon=1$ where $m\le d$. In that exception the nonnegative difference requires $d=2$ and the exponent at $u$ is mixed, meaning strictly between zero and $h$.

The negative indicator difference is possible only for $h=3,\epsilon=1,d\ge3$. Then $m_2\le1$.

* If $m_2=1$ the score $P_0$ ties. Again $c'=0$ and all changed donors are auxiliary by the preceding calculation. We have $m\le d$. At most one main miss is protected, and that can occur only if $p_0=2$.
* If $m_2=0$ no protected position misses. In A, $p=0$ and $y\le1$ by $\Delta V\le1$ and the exact formula when $y>0$. In B, $p=0$ forces $s\ge2$ by (2), so $\Delta V\le1$ gives $y\le1$ there too. In C and D, $p=1$ and the only possible changed ordinary position is a mark at the sole center.

Thus in this last case there is at most one positive ordinary direction besides those on the distinguished list of split twos. Positivity here means an exponent of one on a split ordinary entry.

### 5.2. Other receivers

In (5) the loss at $V,U$ is at most $0.96$ in total. We must have
$$
                          h=3,\qquad \epsilon=1,\qquad m_2=0 .
$$
Also $\tau$ cannot tend to minus infinity since $\Delta U$ would be at least $1.10$. All marked singletons and marked zeros are therefore auxiliary. In C and D the only possible ordinary change is a mark at the sole center. In A and B we have $p=0$ and $y\le\delta$. Indeed for $y>\delta$ we gain at least $0.56$ on $V$, using $s\ge2$ in B, whereas $U$ can lose at most $0.40$. A full ordinary singleton receiver adds one positive direction only when $\delta=0$. A full unmarked two is either auxiliary or supplies two positive directions on the distinguished list. This again gives at most one positive direction off that list.

## 6. Simultaneous coefficients

We give the details extending [Lemma 4 in the ternary proof](../ternary-bound/Proof.md#3-simultaneous-coefficients-with-cancelling-weights) to the required setting. Here the old column space is $U_0=\mathbb C^r$ and the new one is $D'=\mathbb Cz\oplus U_0$. Use its main pairs
$$
  X_d=\operatorname{Sym}^{d+1}D'\otimes\det_{D'}^{-1}\otimes\chi,
  \qquad Y_d=z\operatorname{Sym}^{d}U_0\otimes\det_{D'}^{-1}\otimes\chi
$$
with the same auxiliary sign character $\chi$ and the ordinary pairs $D',U_0$ on **two separate lists**. The coefficient input combines the degree $h$ at $u$ with the auxiliary positions and twist as in [the arbitrary auxiliary version](../many-ternary-labels/Proof.md#2-coefficients-and-transfers).

The old coefficient at the target is prescribed to be $G$. Besides the unchanged target, the preceding sections require zeros with arbitrary auxiliary exponents subject to the total and the following changes. All unlisted entries are unchanged.

| Exponent at $u$ | Main changes | Ordinary positives |
| --- | --- | --- |
| $h$ | Misses away from $p_0$ | None |
| $0,1$ | Full receiver $d\ge2$ and $m<d$ misses away from $p_0$ | None |
| $1$ | Optional full receiver $d\ge2$ and boundedly many misses away from $p_0$ | At most one off the distinguished list and boundedly many on it under the spanning condition below |
| $1$ | Full receiver $d\ge3$ and $m\le d$ misses, one protected at $p_0=2$ | None |

The main and ordinary changes have respective weights $d,-1,+1$ for a full receiver, a miss and a positive ordinary direction. In the third row keep the operations obtained by deleting any zero-weight subsets of directions. In the last row the only possible nonempty such deletion is the entire set at $m=d$. It leaves the value at the same input with exponent one at $u$, already a zero in the third row. Thus none of the specified zeros reduces to the target.

### 6.1. Normal directions and the endpoint

At a closed-orbit norm minimum with a nonzero protected list, use the [common lines and normal complement](../ternary-degree-growth/Proof.md#22-the-choice-of-a-normal-complement). To allow positive directions on the distinguished list we impose joint spanning of $U_0$ by the marked forms **together with the other ordinary vectors**, meaning that no proper subspace supports them all. This condition is needed only for $p=0$ and $q\to\infty$.

Here is why that modification suffices. The normal complement must contain the full receiver directions of weight at least two, the missed directions off the protected degree and the positive directions of the distinguished list. Take the corresponding spaces for all common lines as in the linked construction. The high weights are absent from the orbit tangent. At weight minus one on any common line, the maps out of the line act injectively on a nonzero protected entry, by multiplication after removing the common factor. The new condition concerns just the weight plus one on a common line and zero on the others. A Lie map in this grade goes from the residual space into that line. If it acts trivially on the main lists and the other ordinary vectors, joint spanning forces it to vanish. This holds at each common line by the corrected permutations interchanging the lines. Thus the required spaces still meet the tangent trivially in each simultaneous grade and admit the stable complement.

The normal polynomial from the linked proof sums over common lines, with projection of the input requiring all $h$ letters at $u$ on the indicated line. At full $u$ only the original line contributes, on which a wrong auxiliary prescription or a normal miss gives zero. At zero exponent the original line is excluded and a full main receiver has weight minus one at every other line. At mixed exponent every line is excluded.

For the one possible ordinary direction outside the distinguished list, use the [positive tangent correction](../ternary-bound/Proof.md#32-normal-and-tangent-parts-of-the-new-conditions). The map $T:U_0\to\mathbb Cz$ kills $z$, so it annihilates the full receiver and all other positive directions. On the input it leaves the exponent at $u$ one or raises it to two, both mixed. On a missed main direction it gives a derivative along the fixed space of the lower operation with that miss and this positive direction removed. The lower operation vanishes to arbitrarily high Taylor order there by the normal calculation and equivariance.

For the last row take the opposite correction $S:\mathbb Cz\to U_0$ killing $U_0$, as in the [single missed direction calculation](../ternary-degree-growth/Proof.md#23-checking-the-mixed-derivatives). All other misses are annihilated. On the input the exponent at $u$ stays one or drops to zero, with the full receiver unchanged. On the receiver the resulting weight is $d-1\ge2$ and the exponent at $u$ stays one. These give zeros by the same normal calculation also at $m=d$. The additional operation from deleting all the directions at that endpoint has mixed exponent and no derivatives. No simultaneous use of both tangent corrections is needed.

### 6.2. Uniformity and spanning

The [product-rule module argument](../ternary-bound/Proof.md#33-the-module-action) applies verbatim with these two ordinary lists. In particular all required deletions are included, none reaches the target, and the derivative orders and types are bounded. The filtration by derivative order gives the same finite module and converts ordinary powers into powers for the product-rule action. The closed-orbit approximation, localization, powers of the bad ideals and reduction to lists of fixed tensor dimensions use only finite dimensions and reductivity as in the linked proofs. The lower bound on the protected count is eventually satisfied. The extra bad ideal for joint spanning is handled as follows.

When $p=0$ and $q\to\infty$ we are in A. The old product has degree at most $L$ in each label. A greedy choice gives at least $k/(rL)$ brackets on mutually disjoint labels. There are $k-H-3$ twos to mark, tending to infinity. Choose the marks to cover every two on a growing subcollection of these brackets, since each needs at most $r$ choices. Every other occurrence in this subcollection is marked or an ordinary singleton. On extending the marked column powers to symmetric tensor inputs, the alternating contraction for each selected bracket with unused indices open vanishes on failure of the joint spanning condition. Thus the desired old coefficient belongs to arbitrarily high powers of this bad-set ideal by disjointness, exactly as in the [uniformity argument](../ternary-degree-growth/Proof.md#24-uniformity). This property persists under list mixing within types. The marked choice is made before solving the coefficient problem. With $p>0$ there is no demand for any positive direction on the distinguished list, by Section 5.

The invariant theorem now gives the desired output bracket polynomial after multilinearization and substitution on column powers. Identifying the split ordinary entries adds only coefficients of the specified patterns. We have isolated the target.

## 7. Final transfers

Fix a sufficiently large test as above, then take $a$ arbitrarily large along indices where $g=GF\ne0$. For $D_0=b-k$ the slot degrees of $g$ are $D_0+d_i$, and the isolated equation is
$$
                       \prod_{i\ {\rm unmarked}}E_{ui}g=0 .
$$
There are $D_0+h-1$ donors. Use them in increasing degree. Each transfer is injective if its donor degree is strictly greater than the current degree of $u$, by factorial adjunction and the commutator. At equality, vanishing implies vanishing of the reverse. All center transfers are strict at the end since $J>h$. Cancel them.

* In A there are $D_0-1-s-z_0\le D_0$ zero donors and at least two donors of old degree two. The noncenter total is $D_0+2$. Thus zeros finish at most at $D_0$, singletons at most at $D_0$, and twos at $D_0+2$, all steps strict. In C there are $D_0$ zeros and one singleton, again strict. Both contradict $g\ne0$.
* In D there remain $D_0+1$ zero donors, any such subset of the zero set $Z$ since $z_0\ge1$ marks there can vary. In B there remain all $D_0-1-s$ zeros and any $s+3$ singletons among $s-\tau\ge s+4$ available. In each row the last donor is at equality. All earlier steps are strict. These variations leave $G$ fixed and the simultaneous coefficient bounds unchanged, by permutation within each degree class of the lists.

As in the [two equality arguments](../ternary-bound/Proof.md#71-equality-on-zeros), take any two distinct positions $i,j$ in the variable set, $Z$ in D and the singleton set $I$ in B. Choose common earlier donors avoiding them and use either last. Both final transfers and their reverses kill the intermediate vector. Their cross commutator gives $E_{ij}$ up to sign. It commutes with the common strict steps, hence $E_{ij}g=0$. The corresponding group thus acts on $g$ by the determinant power specified by the common degree.

In D all the old differentials use all slots in $Z$. Untwisting by their inverse determinant character gives a constituent $\det^b$ on $Z$ in $F$. Since its full slot type is $\lambda$, interlacing forces all but at most $2(a-|Z|)$ parts to equal $b$. This is impossible by the [bounded-exception comparison](../reverse-growth/Theorem.md#1-statement), since the order is fixed before $a$ grows.

In B moving the unique incidence at $i\in I$ to any other occupied label kills the product on $F$ eventually. Indeed $s$ decreases by one, gaining $0.56$ even at $s=0$. The count $\tau$ stays fixed or increases by one below its upper kink, and $H$ cannot decrease. The increase in $W$ is at most $2D$, even for a move to a center. Thus the move strictly improves (3) unless the bracket is already zero.

Apply the [cofactor identity and determinant compression](../singleton-blocks/Proof.md#7-when-all-the-fixed-factors-are-balanced). In detail, expand with a repeated row in the factor at $i$ and use the preceding vanishing on the support. For $E^0$ using only the first $a-r$ rows and $\sigma_{it}$ the slot swap, this gives
$$
                   E^0_{ii}g+(-1)^k\sum_{t\in Z}E^0_{it}\sigma_{it}g=0 .
$$
A move to a fresh slot gives the indicated transposition by symmetry of $F$. Maximize the total degree in the last $r$ rows on $I$ and resolve by these degrees in all slots. Since $|I|=s-\tau\ge B-1\ge r+2$, the determinant character permits concentrating these rows at a nonvanishing evaluation on at most $r$ columns of $I$. Thus we can take a nonzero resolved component $f$ with at least two zero-tail slots in $I$, retaining the determinant character on that subset. Projecting the identity there at such an $i$ gives
$$
             (D_0+1)f+(-1)^k\sum_{t\in Z_0}E_{it}\sigma_{it}f=0 ,
$$
where $Z_0$ is the zero-tail subset of $Z$. A positive tail at $t$ would require a larger total on $I$ before the swap. The compression estimate in the linked proof gives $|\langle E_{it}\sigma_{it}f,f\rangle|\le\|f\|^2$. Consequently $D_0+1\le|Z_0|\le D_0-1-s$, impossible.

Every row has given a contradiction. This rules out (1) for an unbounded family and proves Theorem 1. $\square$
