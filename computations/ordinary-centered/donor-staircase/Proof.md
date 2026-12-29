# A bounded excess of labels in the adjacent transfer

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent review and formal verification are pending.

## 1. Statement

Suppose along a sequence with $a\to\infty$, $b=a+1$, we have
$$
                 [s_\lambda]h_a[h_b]>[s_\lambda]h_b[h_a].
$$
Choose any nonzero letter highest vector $F$ of type $\lambda$ in the kernel of the transfer
$$
            M=\operatorname{Av}_{a+1}\prod_{i=1}^a E_{ui},
                         \qquad E_{ij}=z_i\cdot\partial_{z_j}.
$$
There are $a$ vector arguments of dimension $a$, with a new argument $u$. The input is symmetric of degree $b$ in each argument. Such a vector exists by equivariance and matrix Cauchy.

Fix $r\ge2$. On an ordered list $I$ of $r$ labels use the determinant differential in the first $a-r$ letter coordinates at the other slots in their increasing order, signed by listing $I$ first. Write this as $[I]$. The operators commute and we take no projection. The identities of formal $r$-row brackets apply by exterior duality.

In a bracket monomial $G$, let $k$ count the factors and $d_i$ the occurrences of label $i$ in the omitted lists. Put
$$
   s=|\operatorname{supp}G|-k,\qquad
   H=\#\{i:d_i>r\},\qquad L=\#\{i:0<d_i<r\}.
$$
The support consists of labels of positive degree. Call $s$ the excess, $d_i>r$ heavy, $s=0$ balanced and all positive $d_i=r$ regular.

A fixed monomial $Q$ repeats if for every fixed number of disjoint copies their product acts nontrivially on $F$ infinitely often. A fixed polynomial persists relative to $Q$ if this holds after multiplying it by those copies, which must use fresh labels. Relabeling is immaterial by symmetry, up to the orientation signs.

**Theorem 1.** Suppose a nonempty regular $Q$ repeats. In each of the following ranks and for every $t\ge1$, there is a persistent monomial with
$$
         H\ge t,\qquad 0\le s\le B_r,\qquad L\le(r+1+B_r)t.
$$

| $r$ | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: |
| $B_r$ | 1 | 2 | 4 | 7 |

In rank three we can also require **at least three singletons** (labels of degree one) whenever $s=2$.

For arbitrary fixed $r\ge2$ one can require $H\ge t$ and
$$
                          r s\le (r-2)t+\frac{(r-1)(r+2)}2 .                \tag{1}
$$
The finite bounds in the table use a reproducible enumeration. Section 6 proves (1) without computation. Both results allow a maximal tuple of private factors as specified below. The [previous growth argument](../paired-positions/Proof.md#3-growing-the-number-of-high-degrees) gives $s\le t$ directly.

## 2. Private factors

Choose a class of multihomogeneous bracket polynomials of positive order with the following properties.

* It includes every nonzero polynomial with fewer labels than brackets.
* All its members have at most as many labels as brackets. Each of odd order vanishes modulo the squares in one row of the formal bracket matrix.
* There is a finite bound on the number of members on mutually disjoint supports whose product can persist.

For instance take just the first class, using the [squarefree-row theorem](../squarefree-descent/Proof.md#1-statement). We can also include all balanced polynomials killed by that row reduction and all balanced even-order monomials with a singleton, by the [balanced singleton theorem](../singleton-blocks/Proof.md#1-statement). In this last example include also all linear combinations of these latter monomials in their individual multidegrees.

Maximize the number $p$ of such disjoint factors in a persistent product. Allow the empty tuple. Call a monomial $G$ viable if $PG$ persists for **some** tuple $P=P_1\cdots P_p$ on labels disjoint from $G$. It then has $s\ge0$ and can be enlarged by any fixed number of disjoint fresh copies of $Q$. We prove Theorem 1 with viability. The tuple is allowed to change.

We recall the [private factor argument](../surplus-labels/Proof.md#2-a-maximum-and-private-sets-of-labels). Include each $P_i$ with an even number of disjoint copies of $Q$, and pad its support by zero positions to size its resulting order $m$. Use $m$ output brackets on that set, increasing each individual degree by one. Prescribe the old product as the coefficient marking every label there. This works after sufficient padding by copies, using [even surjectivity or odd exactness](../bounded-pieri/Proof.md#1-results). In the odd case the next coefficient is zero by the row reduction assumption. A receiver outside this set forces all its marks. A receiver inside leaves an old polynomial on at most $m-1$ labels, a permissible replacement when nonzero. Also add separate reserve groups supplying even numbers of copies of $Q$ by the same rule. At most one group is hit, so arbitrarily many unhit copies can be guaranteed.

In every step below a finite list of active coefficients is fixed before choosing the final reserve. For a nonviable active monomial, each of its products with a possible replacement tuple is nonpersistent. So all these products vanish eventually with sufficiently many reserve copies, by negating persistence. This applies to all their relabelings and further commuting multiples. Private and reserve sets will always be disjoint from the active calculation.

## 3. The donor choice

Write $h=r+1$. Starting with a viable $G$, allow extra copies of $Q$ in $G$, and choose $h+s$ labels of its support as donors. In decreasing order of their degrees require
$$
                          d_{(j)}\ge h-j \qquad(1\le j\le r).           \tag{2}
$$
For now each donor has degree at most $r$. In the **extended choice**, also allowed below, some donors may instead have degree at least $r+2$.

The following rules give a viable next monomial. They describe necessary properties of at least one alternative, without asserting that all the numerical choices arise.

Mark every positive position outside the donors. Include a sufficiently large main list supplying fresh copies of $Q$, all marked. Call this the initial mark set. Let $K_0$ be the active order, including the main list. There are $K_0-h$ initial marks. The active output degrees are the old degrees plus one at the marked positions, unchanged at the donors, and $h$ at a new position $u$. The receiver $w$ can be any of these labels or external. It disappears from the old coefficient. Each other position has its output degree lowered by one if it receives a mark in that coefficient, unchanged otherwise. Write

* $x$ for the number of degree-one donors so marked,
* $\ell$ for the total number of donors so marked,
* $m$ for the number of initial marks missed, excluding the receiver,
* $\epsilon$ for the new mark indicator of $u$ when $w\ne u$.

The next monomial has the old degrees so obtained, with zeros discarded. Thus
$$
          s'=s+\mathbf1_{\{w\ {\rm external}\}}-x.                     \tag{3}
$$
At $w=u$ one has $\ell=m$. Otherwise, with $d_w=0$ externally, mark counting gives
$$
                     \ell=h-d_w+m-\epsilon .                           \tag{4}
$$
If $w$ is external, a donor, or an initially marked position outside the main list, then
$$
        \ell\ge h-d_w+
          \#\{\text{missed initial marks outside the main list}\}.       \tag{5}
$$
As in $m$, the receiver is omitted from this last count. In the ordinary choice we have $H'\ge H+1$. In the extended choice this still holds except that **at a donor of degree at least $r+2$ as receiver** one has only $H'\ge H$.

### Proof of the rules

Apply [the simultaneous coefficient theorem](../receiver-jets/Proof.md#2-simultaneous-coefficient-statement) with the fixed positions outside the main list and $u$ as its further list. Take $C$ to consist of all initially marked heavy positions. The prescribed old product is the starting monomial with the extra copies. We recall which coefficients are made zero.

| Main exponents | Other requirements for vanishing |
| --- | --- |
| All one | Full at $u$, any further pattern different from the prescribed one |
| All one | One at $u$ |
| All one | Zero at $u$, full at a member of $C$ |
| All one except a single zero | One at $u$, full at a member of $C$ |
| All one except a single $h$ | One at $u$ |

Use the [coefficient rule on the transfer equation](../bounded-pieri/Proof.md#7-three-disjoint-sets). At the receiver use the full exponent in the added row and retain only exponents zero and one elsewhere, one meaning a mark. Apply each old bracket coefficient to $F$ before transferring to the receiver once from every unmarked old slot. These terms sum to zero with the orientation signs, common at fixed receiver and multidegree in the coefficient expansion. For an external receiver the active polynomial uses exactly $K_0$ marks. For an internal receiver it uses exactly $K_0$ minus that receiver's output degree. This gives (3) and (4). The second row of the table forces at least one main miss when $\epsilon=1$ in (5).

All initially heavy labels survive as heavy unless they are the receiver. This includes the high donors in the extended choice. Each main miss gives a new heavy position, as does $u$ if neither marked nor the receiver. At $w=u$ the first row forces the target or at least one main miss. At a main receiver the last row forces a gain. At $w\in C$ the second through fourth rows force at least two new heavy labels to compensate for the lost one. All remaining receivers give a gain by the second row except for the possible tie when a heavy donor is lost.

If no alternative contains a viable monomial, use Section 2 to discard them all. The sole surviving coefficient acts by a product giving a nonzero vector $g$ infinitely often, including the private factors and reserve. Let $K$ be the total order and $D=b-K$. Every private label, even a padded zero, is marked. There are $D-1-s$ unmarked slots of degree $D$ outside all sets, and the $h+s$ donors have degrees $D+d_i$. Transfer from the first group, then from the donors in increasing order. At donor $j$ in the decreasing numbering the receiver has degree $D-1+h-j$. Condition (2) makes every step strict. All counts are valid eventually since the test is fixed. By the factorial norm identity
$$
       \|E_{ui}v\|^2-\|E_{iu}v\|^2=(\deg_i v-\deg_u v)\|v\|^2
$$
these steps are injective. Their product cannot annihilate $g$, a contradiction. This proves the rules. $\square$

## 4. Keeping one additional label

Start with the empty monomial. After each step keep the donors that survive, and keep at most one more position of degree less than $r$, called the spare. Ignore all other positions for the selection. They remain in the polynomial and are initially marked at the next step. Regular positions can always be obtained from additional copies of $Q$.

For the first choice the available list consists of regular positions only. Thereafter the pool contains the updated surviving donors and the updated spare if present. In increasing order, for $j=0,\ldots,r+s$, choose the smallest unused degree at least
$$
                               \max(1,j-s).
$$
This is possible with the unlimited regular supply and satisfies (2). Keep the smallest unused degree below $r$ as the new spare, if available. A spare is in the further list, outside the main list. Its old degree in the next monomial either stays the same, rises by one (a missed mark), or disappears if it is the receiver.

Here is a complete finite rule for the possible states $(s,\text{donor list},\text{spare})$ in this selection. For every submultiset of the donors to mark, decrease their degrees by one and discard zeros. Thus $\ell$ donors have been marked, including $x$ singletons. Discard any move with $s'<0$.

| Receiver | $s'$ | Additional test | Update before selection |
| --- | --- | --- | --- |
| External | $s+1-x$ | $\ell\ge h+e$ | Keep spare with increment $e$ |
| Donor of degree $d$ | $s-x$ | $\ell\ge h-d+e$ | Remove that unmarked donor, keep spare with increment $e$ |
| Spare of degree $d$ | $s-x$ | $\ell\ge h-d$ | Remove spare |
| Other internal | $s-x$ | None | Keep spare with increment $e$ |

Allow $e=0,1$ if there is a surviving spare and use zero otherwise. The test column follows from (5). This rule deliberately keeps possibilities the coefficient theorem might eliminate. It contains every move needed in Section 3.

## 5. Finite checks

Starting at $(0,(r^{r+1}),\varnothing)$, [the enumeration](transitions.py) closes under the preceding rule and gives the following [results](transitions.txt).

| $r$ | States | Largest $s$ |
| --- | ---: | ---: |
| 2 | 6 | 1 |
| 3 | 33 | 2 |
| 4 | 205 | 4 |
| 5 | 1380 | 7 |

The [second check](estimates.py) enumerates choices on individually labeled donors, reconstructing the same state sets. For $r=3$ every state with $s=2$ has at least three singleton donors. Only donors can newly enter the degree range $1,\ldots,r-1$ at a step. In fact a surviving marked position has old degree unchanged or increased, and $u$ when retained has degree at least $r$. Consequently $L$ grows by at most $h+B_r$ at each step. Section 3 increases $H$ by at least one, and the enumeration keeps $s$ within the table for any number of steps. This proves the finite-rank assertions.

## 6. A bound for arbitrary rank

This time use no spare. Write $E$ for the sum of the $h+s$ donor degrees. Start with $E=rh$. Keep all surviving donors after each step. For an external or donor receiver add one fresh regular donor to restore the correct size by (3). If needed repair the staircase (2) as follows.

* At an external receiver the new degree $r$ restores (2) automatically. Each former degree drops by at most one, so the first $r-1$ former degrees give positions two through $r$, all still positive.
* At another receiver at most one further replacement by a fresh $r$ is necessary. If no donor was the receiver, the first $r-1$ former degrees again work with one fresh $r$. If a donor was the receiver, at least $r-2$ of the former first $r-1$ remain. Together with two fresh degrees $r$ they supply (2), since the $j$th survivor among them formerly ranked at most $j+1$. The list has space by $s'\ge0$. In either case the extra replacement can discard the smallest positive degree, increasing $E$ by at most $r-1$.

Before any repair, at an external or donor receiver the change in $E$ is $r-d_w-\ell\le-1$ by (5). At any other receiver it is $-\ell$ and if $\ell=0$ no repair is needed. Thus every external step decreases $E$ by at least one, and every internal step increases it by at most $r-2$.

If $q$ of $t$ steps were external then $q\ge s$ by (3). Hence
$$
    h+s+\tfrac12r(r-1)\ \le E\le rh+(r-2)t-(r-1)q.
$$
The left inequality counts at least one per donor and the staircase increments. Simplification gives (1). This completes the proof. $\square$

The repetition hypothesis is essential to this argument. The proof does not show that an arbitrary sequence of ordinary failures admits a repeating regular product. The unrestricted comparison remains open.
