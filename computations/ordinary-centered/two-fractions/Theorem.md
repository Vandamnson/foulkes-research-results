# Two rows of positive area and a long block of equal rows

Local research draft for independent review, 15 December 2026. Characteristic zero.

## 1. Statement

Fix $q\ge1$, $k\ge0$ and $\xi>0$. Put $b=a+q$. Let $\lambda$ be a partition of $ab$ padded to $a$ rows. Write
\[
           S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]

**Theorem for review.** For all sufficiently large $a$ depending only on $q,k,\xi$, the ordinary comparison $S\le T$ holds if
\[
              \lambda_2\ge \xi a^2
      \quad\text{and at least } a-k \text{ rows have one common length }c .
\]
No parity or individual bounds on the exceptional rows are required. The proof gives no numerical onset.

The additional argument here concerns $c$ odd and sublinear, with some lower rows differing from $c$ by amounts proportional to $a$. In this case we identify the minimum possible limiting fraction of area in the second row. On the minimum itself the ordinary comparison is proved by comparing genuine binary characters after grouping the three signed factors. This case includes ties among the smaller exceptional rows.

## 2. Reduction

Suppose there is a sequence of failures. Pass throughout to subsequences. For large $a$, $c\le b$, since otherwise $(a-k)b+2\xi a^2>ab$ and both leading rows would be exceptional (the area bound forces $c=O(a)$). If $c/a$ has positive limit, use [the constant-block estimate](../unequal-rows/README.md). For $c=o(a)$ even, use [the even-length argument](../critical-count/Comparison.md), including the fixed-height result cited there at $c=0$.

Hence assume $c=o(a)$ odd. The partition has the form
\[
  \lambda=(c+\alpha_1,c+\alpha_2,c+\rho_1,\ldots,c+\rho_r,
                  c^{a-2-r-l},c-\beta_l,\ldots,c-\beta_1)
\]
for fixed $r,l$, with $\rho,\beta$ partitions and $\beta_1\le c$ when present. Allow $r=0$ or $l=0$. In the [small-base comparison](../small-base-rate/Comparison.md) the product determining the regime is
\[
                         (1+\alpha_2/a)\prod_i(1+\rho_i/a).
\]
If $\rho_1/a\to\infty$ this product divided by $a$ tends to infinity and that comparison applies. Otherwise take limits
\[
          \rho_i/a\to t_i\in[0,\infty),\qquad
          \alpha_2/a^2\to x\in[\xi,1/2],\qquad
          \alpha_1/a^2\to 1-x .
\]
If all $t_i=0$, use [the sublinear-change argument](../retained-sites/Theorem.md), since $qc+|\rho|+|\beta|=o(a)$. Thus we may assume that the positive sublist $t^+$ of $t$ is nonempty. Its length is denoted by $r_+$.

## 3. A quadratic minimum

Over vectors indexed by nonnegative integral lists $I$ of length $r_+$ put
\[
 E(t)=\min\left\{\frac12\sum_I z_I^2:
       z_I\ge0,\ \sum_I z_I=1,\ \sum_I I z_I=t^+\right\}.
\]
We have
\[
            z_I=(A-w\cdot I)_+,\qquad
            0<A<1,\quad 0<w_i<A,\quad 0<E(t)<1/2                 \tag{1}
\]
at the unique minimum. To see this maximize
\[
           A-w\cdot t^+-\tfrac12\sum_I(A-w\cdot I)_+^2
                       \qquad(A\in\mathbb R,\ w\ge0).
\]
Positive values exist by taking $w=A w'$ with $w'>0$, $w'\cdot t^+<1$ and $A>0$ small. The sum then has fixed finite support and is $O(A^2)$. An upper level set at a positive value is bounded by the term at zero and the positive entries of $t^+$. The objective is upper semicontinuous and is minus infinity if $A>0$ and any $w_i=0$. Hence the maximum is attained with $A>0$, $w>0$. Differentiation of the locally finite sum gives exactly the two constraints. Positive $t_i$ force $w_i<A$ and more than one positive $z_I$, proving (1). The inequality below proves minimality and uniqueness.

Extend the indexing to all $r$ coordinates, extending $w$ by $A+1$ for zero limits. The formula for $z$ is unchanged after padding the old indices with zeros. For any finitely supported $y_I\ge0$ one has the exact identity
\[
 \begin{split}
 \tfrac12\sum_I y_I^2-E(t)
  &= A\left(\sum_I y_I-1\right)
      -w\cdot\left(\sum_I I y_I-t\right)\\
  &\qquad+\tfrac12\sum_I(y_I-z_I)^2
                             +\sum_I(w\cdot I-A)_+ y_I .          \tag{2}
 \end{split}
\]
It follows by expanding the square and also holds for all feasible vectors by finite first moments. In particular $A$ exceeds every nonzero-index occupancy by at least $\min_i w_i>0$.

## 4. The interior above the minimum

If $x>E(t)$, the limiting equations in [the small-base comparison](../small-base-rate/Comparison.md) have an interior solution. Here only the coordinates in $t^+$ occur among the secondary main letters. The two leading letters give a segment. We give details to check the role of the exterior sign.

In [Shift](../small-base-rate/Shift.md), $h_i=1/(1+t_i)$ on that sublist and $s=\prod h_i$, because the simplex count is $a-c+1\sim a$. The measure assigns mass $s$ to each secondary lattice point $(h_i I_i)_i$. Absorb $\log s$ into the constant term of the exponent, scale the secondary slopes by the respective $h_i$, and write $u$ for the second simplex coordinate. The potential to minimize, up to an additive constant, is then
\[
  \sum_{I\in\mathbb N^{r_+}}\int_0^1
       \log(1+\exp(L_I(u)))\,du-\theta-\nu x-\omega\cdot t^+,
       \qquad L_I(u)=\theta+\nu u+\omega\cdot I,\quad\omega<0 .    \tag{3}
\]
Indeed the desired secondary means $1-h_i$ become $t_i$ after division by $h_i$. The derivative in $\theta$ fixes total mass one and that in $\nu$ fixes the second leading fraction.

Form densities on the intervals by taking a common strict convex combination of the indicators of $[0,z_I]$ and $[1-z_I,1]$ for every $I$, understood up to null sets. Their first moments in $u$ summed over the indices are $E(t)$ and $1-E(t)$ before combination. Choose the mixture giving $x$. The resulting densities $g_I$ realize all desired means, take values in $[0,1]$ and are strictly between zero and one on an open interval at $I=0$ and every unit index. This uses $0<z_I<1$ there.

The objective is bounded below by the sum over the finite support of $z$ of the integrals of $(L_I)_+-g_I L_I$. This continuous, nonnegative, homogeneous function of the parameters vanishes only at zero, since the affine functions must vanish on the indicated open intervals. Thus the objective is coercive. At bounded parameters it tends to infinity if any $\omega_i\uparrow0$, by summing on that axis. The minimum is interior and termwise differentiation is valid by exponential convergence. Hence [the relative factor formula](../small-base-rate/Factor.md) and [its comparison](../small-base-rate/Comparison.md) give eventual positivity and $T/S\to\infty$.

## 5. At and below the minimum

[Support](Support.md) proves eventual vanishing on both sides for $x<E(t)$. For $x=E(t)$ it gives the separation and bounds on binary Schur labels needed in [the boundary comparison](Boundary.md). That comparison gives $T\ge S$ including all subleading changes to the two main rows. Thus no sequence of failures remains under the hypotheses of Section 1.
