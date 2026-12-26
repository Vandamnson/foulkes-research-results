# Regularity when low exterior degrees are missing

Use [the notation of the comparison](Proof.md#3-recording-the-site-count), in the strict case with $f\ge3$, $k\ge d+4$, $g\ge2$. We verify the geometric inputs to [interpolation at regular moments](../odd-support/Interpolation.md). Here support of a vector on the row side of a sector means the image under contraction by the dual of that sector's symmetric power.

## 1. Padding the occupied sectors

As in [the negative-shift argument](../sliding-window/Fixed.md#1-the-source-moment), a positive source gives a unit vector on the initial commuting sectors of degrees $i-l\ge0$ with core and row moments $\lim\mu_t/a$ and $\tau$. Multiply isometrically by $g-1$ successive new variables, preserving row densities and inserting unit core entries. Every occupied degree before the last step is at least $g-1\ge1$. There is positive mass at a degree at least two, since the mean initial size exceeds $l$. The old core moment there is positive definite and we take full row groups separately on each nonzero support, with positive definite densities. Apply [the padding lemma from degree two](../fixed-window/Quadratic.md#1-the-padding-lemma-for-old-degree-two), using its single-support version when needed, or [the linear-block extension](../adjacent-window/Linear.md#1-statement) when a linear block is present. This gives a vector with the prescribed last unit core entry, the same support densities, and only the common scalar infinitesimal stabilizer on the enlarged groups.

Take the unit tensor in the determinant line of [the twisted representation](Proof.md#3-recording-the-site-count). This adds $D$ times the identity to the core moment, precisely the correction needed since $b/a\to1$. The resulting vector $v$ has moment $\lim\Lambda_a/a$. The connected stabilizer $K$ in the product of the two unitary groups has scalar core action. Indeed it preserves each occupied row support, and the infinitesimal determinant action can be absorbed by scalar changes on those supports. The scalar conclusion before twisting therefore applies. In particular the Lie algebra projects injectively to the row algebra since a core scalar acts with strictly positive degree in every sector.

## 2. Negative subsets

We use [the transverse criterion](../moment-padding/Padding.md#2-a-criterion-at-a-vector-with-symmetries). In a maximal torus of $K$ take a nonzero Hermitian direction with core value $z$ and row values $y_i$. The statement concerns infinitesimal real values throughout this section. Use an eigenbasis on $U$ diagonalizing the row moment within the torus weight spaces. For an initial subset $B$ the value is
$$
                   w(B)=cz+\sum_{i\in B}(y_i+z),
                                 \qquad c=fD-d>0 .
$$
This expression also defines a function on subsets below the allowed sizes. All supported subsets have $w(B)=0$ and size at least $l=d+g$. Their incidence vectors average to $\tau$ up to permutation with the squared coefficient norms. In particular every index occurs sometimes and is absent sometimes.

There must be a negative subset among the allowed sizes. Indeed a supported set can have **any two** positions flipped without falling below size $d$. If all these changes are nonnegative, then this set minimizes $w$ over the whole parity class. Partition any proposed even set of flips into pairs and add the individual changes, using the linearity of $w$. This works at every supported set if there is no negative allowed subset. A zero coefficient $y_i+z$ would then allow the optimal signs on all nonzero coefficients independently of parity, forcing constant membership there. Consequently all coefficients would vanish, and then $cz=0$ also, impossible. With no zero coefficients the unrestricted minimizer is unique. If it has the wrong parity the minimizing sets all differ from it at precisely one index, contradicting the strict opposite-parity inequality. If it has the right parity, varying membership is impossible.

Let $m$ be the smallest supported size. Then $m\ge d+2$. Write $D_m$ for the number of negative subsets of the allowed parity with size at least $m$. By [the exchange and deletion lemma](Roots.md) the number of negative roots of $K$ satisfies
$$
                                   n\le4D_m .
$$
The key is to count exchanges between supported sets whenever deleting two positions could fall below $m$. A negative set of smaller size can still be needed to guarantee a negative direction.

In size $i$, orthogonal to the occupied core support, there are at least $P_i-P_{0i}$ copies per negative subset. These are transverse since row derivatives use only the occupied core support and core derivatives have zero torus character, as in [the transverse count](../odd-support/Geometry.md#4-the-extra-symmetric-coordinates). For $i\ge d+2$ the old dimension is at most $P_i/3$ by the [last step dimension ratio](../sliding-window/Fixed.md#4-a-tight-set). At $i=d+2$ the stronger bound $P_{0i}\le1$ holds. Consequently
$$
                     P_i-P_{0i}\ \ge\
  \begin{cases}
   1 & i=d,d+1,\\
   \binom{f+1}2-1\ge5 & i=d+2,\\
   \tfrac23\binom{f+2}3>5 & i\ge d+3 .
  \end{cases}
$$
Thus the negative transverse dimension strictly exceeds $n$, including if $D_m=0$ since some allowed negative subset exists. The kernel (4) is finite. The transverse criterion gives a regular preimage of the same moment.

## 3. Avoiding finite symmetries

For any nonscalar core of finite order the eigenspace losses in degrees $q,q+2$ are at least $f-1$ and
$$
                        B_4=\binom f3+\binom{f-1}2+2(f-2)+2
$$
by [the two-letter count](../fixed-window/Quadratic.md#4-finite-symmetries). Since $q\ge2$ and both sizes $h,h+2$ occur, the codimension of the fixed space is at least
$$
                     (f-1)\binom k2+B_4\ \ge\ k^2-k+f^2-f .
$$
The determinant twist merely changes which eigenspace is tested for each row eigenvector. This bound beats the conjugacy class dimension at $f\ge4$. At $f=3$ it suffices unless all three core eigenvalues are distinct. In that case a prescribed product occurs on at most three ordered pairs of eigenletters, so the loss on quadrics is at least three, strictly improving $f-1$. This improvement persists in higher degrees by multiplying by an eigenmonomial.

For a scalar core and nonscalar row part let $J$ count unordered pairs of row eigenletters with unequal eigenvalues. The row conjugacy class has dimension $2J$. In size $h$ the graph joining subsets that exchange a pair of different eigenvalues has $J\binom{k-2}{h-1}$ edges and maximum degree at most $h(k-h)$. At least one endpoint of each edge is missed by any one eigenspace. Hence at least
$$
                  \frac{J\binom{k-2}{h-1}}{h(k-h)}
                       =\frac{J\binom kh}{k(k-1)}\ \ge\ J/2
$$
exterior monomials are missed, since $2\le h\le k-2$. There are $P_h\ge6$ core copies, giving total codimension at least $3J>2J$.

Countable avoidance and the regular-moment perturbation in [the evaluation proof](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials) now apply. Requiring all sectors to have nonzero projections excludes scalar pairs outside (4). $\square$
