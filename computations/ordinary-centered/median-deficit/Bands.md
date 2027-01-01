# Moving small weights without merging their stabilizers

Let $m=a-2$, $U$ the permutation space on $m$ ordinary coordinates, and $y$ one extra coordinate fixed by the ordinary permutations. In a Schur module
$$
                 W=S_\beta(U\oplus\mathbb C y)
$$
use the weights $w_i,w_y$ counting occurrences of the indicated basis directions, possibly with a common sign twist for permutations. Write $D_i=e+w_i$, $D_y=e+w_y$ for a fixed $e\ge0$. The convention in [the main paper](Proof.md) is to use coordinate covectors for the basis. The infinitesimal matrix unit $E_{i,y}$ replaces one occurrence of $y$ by direction $i$.

Suppose as $a\to\infty$
$$
 \begin{gathered}
    1\le U_0=O(\log a),\qquad H=o(a),\quad H\in\mathbb Z,\qquad
    \log a=o(T),\quad T\le(\log a)^2,\qquad U_0 T=o(H).
 \end{gathered}
$$
Fix any group $P$ permuting the ordinary labels. Consider the dimension of its invariant space in the direct sum of the weight spaces satisfying
$$
         D_y\ge0.8a,\qquad \sum_{i=1}^{m}|D_i-H|\le aU_0.           \tag{1}
$$
The same proof works on any $P$-stable subspace that is a sum of subspaces in the individual weights.

**Lemma.** Up to a factor $\exp(O((\log a)^2))$, this dimension is at most the dimension of $P$-invariants on the sum of the weight spaces with
$$
                   D_y\ge0.7a,\qquad D_i\ge50T\quad(1\le i\le m).  \tag{2}
$$
In particular the comparison holds for any stabilizer of scalar exponents. The loss is uniform in $P$ and the exponent list.

## 1. Choosing intervals

Put $c=50T$. Work first at a single weight. In each of the following disjoint regions choose one interval of $c$ consecutive integers with few occupants, counting labels with repetition:
$$
       [H/4,H/2),\qquad
       [2H,4H),\quad[4H,8H),\quad\ldots,\quad[R,2R).
$$
Here $R$ is the largest power-of-two multiple $2^jH$, $j\ge1$, with $2R\le a/100$. It exists eventually, and $R>a/400$. Endpoints in the first region are rounded inward. In a region $[r,2r)$ of length $r$, partition from the left into full intervals of length $c$, ignoring an incomplete terminal piece. Choose an interval with fewest occupants, breaking ties from the left. Its count is at most $3c/r$ times the entire region's count since $c=o(H)$. The same assertion holds in the first region with $r=H/4$.

Denote the chosen intervals by $A_1,\ldots,A_s$ and their left endpoints by $l_1,\ldots,l_s$. The last one is empty. Indeed at most $aU_0/(R-H)=O(U_0)$ labels are in its region, and $cU_0/R=o(1)$. All regions combined contain at most $2aU_0/H$ labels by (1). The same bound holds for all labels below $l_1$.

## 2. The shift

Use the following rule on the occupied values of $D_i$.

* Add $c$ to values strictly below $l_1$.
* Translate $A_j$ onto $A_{j+1}$ for $j<s$, preserving the offset from the left endpoint.
* Leave all remaining occupied values fixed.

The rule is injective. Below $l_1$ it uses only values below $l_1+c$; the only possible old occupants in its new range were themselves moved. Inside the chosen intervals it uses the disjoint intervals $A_2,\ldots,A_s$, the final one initially empty. All resulting values are at least $c$.

The total increase is $o(a)$, uniformly. The first operation costs at most $2caU_0/H$. For an interval in a region of length $r$ the shift per occupant is at most $16r$, including the jump from the first region to the second. Summing the occupancy bounds gives at most $48c$ times the total number of labels in the regions, again $O(caU_0/H)=o(a)$. Every receiving value during a move stays below $a/100$ eventually.

If the increases are $d_i$, act on this weight space by
$$
                        \prod_i E_{i,y}^{d_i}.
$$
The factors commute. Every unit step is injective by the two-coordinate $\mathfrak{sl}_2$ strings, since throughout the procedure the donor weight exceeds the current receiver weight. Their difference is unchanged by the common offset $e$. The final donor value is at least $0.7a$.

The interval rule is permutation-equivariant. With the list of endpoints fixed, distinct initial weights give distinct final weights by inversion of the rule, including recovery of the donor by adding back the total increase. Equal ordinary coordinates remain equal, and unequal ones remain distinct. Thus the maps on this direct sum give a $P$-equivariant injection into (2), also with a sign twist. There are $O(\log a)$ recorded integers in $[0,a]$, costing $\exp(O((\log a)^2))$ possibilities. Summation over these records proves the lemma. $\square$
