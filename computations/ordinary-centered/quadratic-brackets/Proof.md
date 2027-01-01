# Quadratic brackets in the ordinary Foulkes comparison

In characteristic zero let $\lambda=(A,B,\nu)\vdash ab$, with $q=\nu_1$, $l=\ell(\nu)$ and zero for missing parts. The order of the plethysms matters. Write
$$
             S_b=[s_\lambda]h_a[h_b],\qquad T_b=[s_\lambda]h_b[h_a].
$$

**Theorem.** Suppose $b\ge a\ge4$. At every height,
$$
              \boxed{\quad B+2q\le 2a+4\quad\Longrightarrow\quad S_b\le T_b.\quad}
$$
This draft incorporates finite exact comparisons. Independent review is pending. The unrestricted conjecture remains open here.

## 1. What changes at the boundary

The [preceding shear argument](../missing-scalar/Proof.md) proves the result through $B+2q\le2a+3$. Consider equality at $2a+4$ and the adjacent step $b=a+1$. Set
$$
      x=B-b,\qquad s=x+q=a+3-q,\qquad g=b-s=q-2 .
$$
At $q\ge4$ the earlier construction on $s$ sites would have to eliminate **two** degrees in a shear parameter. Here we remove a site instead. The remaining $s-1$ sites allow us to eliminate just the top shear degree. The price is the part of the centered space in which some site reaches degree $s$, plus the difference between $s$ and $s-1$ sites. The former has a coefficient of transverse type $\eta=(\nu_2,\nu_3,\ldots)$. All scalar letters were used at the removed site. The latter can be included using a bracket of degree $s+1$.

For the type $\eta$ the new ingredient is a polarized product. Exchange whole quadratic brackets between a scalar highest vector and a transverse vector killed by translations. On retaining only quadratic scalar brackets the resulting transformation is the identity plus a positive semidefinite operator. This leaves room to distinguish the additional vectors by their number of linear brackets. A derivation on brackets reduces that number when necessary. See [the construction and its proof](Dense.md#2-exchanging-whole-quadratic-brackets).

The three accompanying arguments use the notation for differences at fixed $(B,\nu)$, positive sites, and centered spaces of [the site differential](../site-differentiation/Proof.md). Each is stated separately to specify its assumptions on caps, height, and the legal range of the smaller first row. An illegal partition has coefficient zero.

## 2. Proof of the theorem

Take $B+2q=2a+4$. The diagonal is equality, and for $l>a-2$ the source is zero by horizontal Pieri. Assume $b>a$ and $l\le a-2$.

* For $q\le2$ use [the comparison through third part two](../hook-reflection/Proof.md). For $q=2$ one can also start from the [adjacent identity](../super-characters/Adjacent.md) and the [even-gap comparison](../even-gap-transfer/Proof.md) at gap two. At every subsequent step $a+3\le i\le B=2a$ one has $B-i+2\le a-1$ and $B-i+4\le i$, so (2) of the site differential applies. Above $B$ the source is constant and the target nondecreasing.
* For $q=3$ the assertion is [the theorem at $B=2a-2$](Third.md), using the quotient with exactly one linear bracket.
* For $q=4$ use [the fourth-width corollary](Exchange.md#5-finite-endpoints) at $B=2a-4$.

Suppose now $q\ge5$. We have $B+q\le2a$. The [height and staircase criteria](../staircase-contractions/Proof.md#6-the-ordinary-comparisons) give the comparison in each of the following cases.

1. If $l\ge B-a=x+1$, the height alternative applies.
2. If $l\le q-2$, then for $i\le q$ with $\nu_i>0$ we have $B+i+\nu_i\le B+2q-2=2a+2$. With $\nu_i=0$ use $B+i\le B+q$. Thus the staircase alternative applies.

It remains to consider $q-1\le l\le x$. By [the three-row-sum comparison](../three-row-sum/Proof.md) we may further suppose $B+q+\nu_2>a+2l$. As $a=s+q-3$ and $B=2s-2$, this gives
$$
                2l\le s+\nu_2\le s+q.
$$
These are precisely the hypotheses of [the quadratic bracket argument](Dense.md), including its finite endpoint at $x=4$. Its conclusion holds at every gap. This completes the proof. $\square$

## 3. Scope of the finite calculations

The three proofs use the direct Schur recurrence in [characters.py](../linear-output/characters.py) on respectively 164, 241 and 35 adjacent labels. Each comparison is checked before summation. A second computation uses the standard representation of the group on the sites and the [marked-site formula](../marked-restriction/Proof.md#1-the-restriction-theorem). The [review](REVIEW.md) explains this cross-check. Neither the numerical tests of the operators nor the sample of their parameter inequalities are used to extrapolate a comparison to other labels.
