# Two powers and the sum of the second and third rows

Let $\lambda=(A,B,\nu)\vdash ab$, with missing parts zero. Set $q=\nu_1$, $l=\ell(\nu)$ and write
$$
          S_b=[s_\lambda]h_a[h_b],\qquad
          T_b=[s_\lambda]h_b[h_a] .
$$

**Theorem.** In characteristic zero, at every height,
$$
 \boxed{\qquad b\ge a\ge4,\quad B+q\le 2a+2
                       \quad\Longrightarrow\quad S_b\le T_b .\qquad} \tag{1}
$$

This is a proposed extension of the [first excess](../last-power/Proof.md) by one unit. Independent mathematical review is pending. The unrestricted ordinary conjecture remains open here.

## 1. The new boundary

By the first excess we may assume $B+q=2a+2$. For $q\le1$ use the [column specialization](../polarized-quotient/Comparison.md#5-endpoints). We may take $l\le a-2$ by Pieri. Consider first $b=a+1$. Put
$$
              K=B-a-1,\qquad n=a+1=q+K .
$$
As $B\ge q$ we have $K\ge0$. The following prior results apply directly.

* If $K=0$, use the [first-width comparison](../full-first-width/main.tex).
* If $K=1$, then $q=a$. This is included in Theorem 1 of the [second-width comparison](../second-width/main.tex).
* If $q=2$, use the [adjacent theorem with third part at most two](../super-characters/Adjacent.md).

Suppose $K\ge2$ and $q\ge3$. The [adjacent calculation](Combined.md) proves (1) for $K\ge5$, for $K=4$ with $q\ge4$, for $K=3$ with $q\ge6$ and for $K=2$ with $q\ge5$. We explain where the new argument enters.

The target restricts to the space of symmetric centered highest polynomials on $a$ sites. The codimension of its image is bounded by counting functionals that vanish under the target cap. In [the marked expansion](Cap.md) one chooses a site $z$ of excessive degree in each coefficient functional. The determinant identities for products of initial minors hold separately in every marked summand. This allows their sum to be studied by its scalar powers as in [the preceding filtration](../simultaneous-powers/Powers.md).

The last power now gives a tensor with **two** marked labels $z,i$. It is the sum with its transpose in these labels that must vanish on every tuple of coordinate wedges using all $n$ sites. The [two-label argument](Two.md) removes terms that sum to zero and separates the terms of positive degree in the second label. At even positive degree a covering test makes the associated tensor vanish. At odd degree a column with neither the marker nor a private outside label forces vanishing. The latter test holds on the full orbit under changes of columns. Pieri's rule then gives a determinant factor. Removing it produces raw invariant tensors whose dimensions can be paid for by scalar degree two in the source loss. The case $K=2$ uses a separate refinement since only scalar degrees zero and one are available.

## 2. The finite endpoints

For the remaining six pairs the [endpoint program](endpoints.py) lists all transverse partitions $\nu$ of width $q$ and length at most $a-2$ and verifies the comparison individually. After deleting their first part these are partitions in a rectangle of height $a-3$ and width $q$, hence there are $\binom{q+a-3}{a-3}$ labels. All have legal padding. Here are the results.

$$
\begin{array}{rrr|r|r|r|r}
 K&q&a&\text{labels}&\sum S_b&\sum T_b&\min(T_b-S_b)\\\hline
 2&3&4&4&2&6&1\\
 2&4&5&15&88&231&2\\
 3&3&5&10&43&95&1\\
 3&4&6&35&1116&3428&4\\
 3&5&7&126&27416&124392&0\\
 4&3&6&20&398&899&0
\end{array}
$$

Both multiplicities are computed by [Newton recurrence in the Schur basis](../linear-output/characters.py). To specify the calculation, let $f_i=h_i[h_d]$ for the desired inner degree $d$. Start with $f_0=1$ and use
$$
          i f_i=\sum_{j=1}^i h_d(x_1^j,x_2^j,\ldots)\, f_{i-j}.
$$
For a label $\lambda$ of length $m$, multiply by the Vandermonde and use exponents $u_s=\lambda_s+m-s$. Subtract $j$ times a weak composition of $d$ from $u$, keeping nonnegative distinct entries. Sorting the result in decreasing order gives the new label after subtracting the staircase. Use the sign of the sorting permutation. One may impose the additional condition that each decreased entry stays strictly above the next smaller original entry of the same residue modulo $j$. Indeed for fixed sorted output the signed sum of all assignments within a residue is the determinant of the zero-one matrix of permitted assignments. Its rows are nested. It vanishes unless the row lengths are all distinct and positive, in which case the matching is unique and gives exactly the stated interlacing. This is the reduction used by the program.

## 3. Further gaps

Keep $a,B,\nu$ fixed, allowing zero for an illegal label. Start with the adjacent inequality. At every step $a+2\le i\le B$ one has
$$
                  B-i+q=2a+2-i\le a .
$$
Thus [the first-difference theorem](../last-power/Proof.md) gives $T_i-T_{i-1}\ge S_i-S_{i-1}$. For $i>B$ the source is constant by the individual degree bound, and the target is nondecreasing by multiplication by the pure highest generator. The diagonal is equality, proving (1). $\square$
