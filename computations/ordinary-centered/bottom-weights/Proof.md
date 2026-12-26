# Removing the bottom restriction at the lower even width

Research draft of 25 December 2026, developed with OpenAI Codex. The arguments here and the earlier results used in them await independent mathematical review and formal verification. Work over $\mathbb C$.

## 1. A one-sided bound

Fix $r\ge2$. For $b>a$ put
$$
           g=b-a,\qquad d=r+g,\qquad s=d-2,\qquad c=b+r-2=a+s .
$$
Suppose $d\ge5$ and $c$ is even. For $\lambda\vdash ab$ set
$$
          S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
If $\ell(\lambda)>a$ then $S=0$ by Pieri. Otherwise pad to $a$ rows.

**Theorem 1.** There exist $\eta_r>0$ and $a_r$ depending only on $r$ such that for every $a\ge a_r$ and every indicated gap
$$
           \boxed{\quad E=\sum_{i\le a-r}(b+r-2-\lambda_i)_+
                         \le\eta_r a\quad\Longrightarrow\quad S\le T .\quad}
                                                                    \tag{1}
$$
The last $r$ rows are unrestricted. The allowance and onset are nonexplicit. For $r\ge4$ the condition $d\ge5$ is automatic. For $r=2$ this measures deficits at $b$ itself in all but the last two rows, with $b$ even and $b-a\ge3$. The unrestricted ordinary conjecture remains open.

The [previous bound at this width](../growing-pairs/Proof.md#1-statement) includes the size of the last $r$ rows in the cost. With a large bottom row, imposing its complementary weight on empty sites can consume the degree needed for interpolation. We give the nonempty sites a prescribed bias among the core letters and cancel it with the bottom representation **before** imposing the core equations. The tight cases require one or two preferred letters. For two letters we use a [binary pencil of hyperplanes](Pencil.md).

## 2. Reduction and free spaces

Suppose there are failures with $a\to\infty$ and $E=o(a)$. Excluding these proves (1), by taking allowances $1/j$ and onsets $j$ in its negation. The [large-gap reduction](../pair-compression/Proof.md#2-reduction-and-model) gives $g\le 2\mathrm e^{280}\log b$. Thus $b\sim a$, $d=O(\log a)$, and we may take $d$ fixed or tending to infinity. Put
$$
 \delta=(\lambda_{a-r+1},\ldots,\lambda_a),\quad \Delta=|\delta|,\quad
 J=\sum_{i\le a-r}(\lambda_i-c)_+,\qquad J+\Delta=2a+rs+E.
$$
Pass to subsequences with limits for all normalized bottom parts, $J/a$ and $\Delta/a$.

We can assume
$$
      \Delta\asymp a,\qquad \delta_1\le (1-\kappa)a,\qquad J\asymp a    \tag{2}
$$
for some $\kappa>0$. Indeed $\Delta=o(a)$ is excluded by the previous bound. If $\lim\delta_1/a\ge1$ and $r\ge3$, apply [the higher-width result](../rotation-sites/Proof.md#1-a-one-sided-bound-for-every-gap) with parameter $r-1$. Its width is exactly $c$ and the next row adds only $o(a)$ deficit. At $r=2$ the width is $b$ and the total deficit from the rectangle is then at most $b+o(a)$, covered by [the uniform increment](../directional-lift/Directions.md#1-a-common-bound-at-both-parities), Corollary 2. Finally if $J=o(a)$ under the second condition of (2), then $\Delta-2\delta_1\ge2\kappa a-o(a)$, covered by [the positive-margin criterion](../pair-compression/Proof.md#1-two-criteria), Theorem 1(1).

Use the [even transposed model](../pair-compression/Proof.md#2-reduction-and-model). Let $\alpha,\beta$ be the positive excesses and deficits in the counted rows, sorted decreasingly, and $\tau=\alpha'$. Use row and deficit spaces $Y,W$ with highest types $\tau,\beta$ and dimensions their lengths. At $a,b$ sites respectively use $t=r,d$ with core $F_t=\mathbb C^t$. Site type $(i,j)$ has parity $i\bmod 2$ and space
$$
     \operatorname{Sym}^{p_t}F_t\otimes Z_{ij},\quad
       p_t=t-2+i-j\ge0,\qquad
       Z_{ij}=\operatorname{Sym}^j W\otimes\bigwedge^i Y .             \tag{3}
$$
Use the free supercommutative algebra. Impose replacements from $W$ to the core and both families of odd contractions against $Y$. Tensor with $\mathbb S_\delta F_t$ and take special linear invariants on the core. These dimensions are $S,T$.

Call $(0,0)$ empty, all others residual, and call $j=0$ pure. Let $N$ be the dimension of the **free residual** source at the two highest types, summed over counts up to $a$, omitting the auxiliary. With $G_t=\binom{2t-3}{t-1}$ and $j_r=r(r-1)/2$, [the source bounds](../pair-compression/Proof.md#2-reduction-and-model) are
$$
     S\le C_r a^{G_r-1+j_r}N,\qquad S\le C_r a^{j_r}N\quad(r\le4).
                                                                    \tag{4}
$$

## 3. The assignment of weights

The [free count](Counts.md#1-a-count-before-the-core-projection) gives a target residual count $n$, with $n\le J/2+o(a)$, at which the dimension in selected coordinates at the two highest types is at least $c_r N/a$ for a constant $c_r>0$. The construction records many linear sites in larger even sites and splits large exterior degrees. It does not combine pairs. We choose this count before deciding how to assign core weights. Write
$$
       F=F_d,\qquad P=sn+J-E,\quad X=b-n,\qquad
                   P+sX=dc-\Delta .
$$
Here $P$ is the residual core degree and $X\ge\Delta/2-o(a)$ is the empty budget before imposing the equations.

From the differences $z_i=\delta_i-\delta_{i+1}$ with $\delta_{r+1}=0$ choose a partition $\delta^0$ by retaining some multiples of $2s$ in each difference. Put $\xi=\delta-\delta^0$. By the [empty-site construction](../all-pairs/Bottom.md#2-carrying-a-subpartition-on-the-empty-sites) applied with $s=d-2$ as in [the lower-width argument](../pair-compression/Proof.md#3-the-available-degree), the part $\delta^0$ costs
$$
       X_0=(d\delta^0_1-|\delta^0|)/s
$$
empty sites. This uses $s\ge1+\lceil\log_2(d-1)\rceil$. Cartan multiplication in the auxiliary letters by the resulting invariant is injective, using only the empty coordinates besides those auxiliary letters.

We will take all differences up to rounding except possibly one at $k=1$ or $2$. In the latter situation write
$$
      \xi=(q^k)+\xi',\qquad |\xi'|=O_r(d),\quad q\ge0 .
$$
We use $q$ a multiple of $2s$ and keep all remainders in $\xi'$. In every case we need $X-X_0\ge\epsilon_0 a$ for some fixed $\epsilon_0>0$ along the sequence. Define
$$
             B=d\delta_1-\Delta-sX=P-d(c-\delta_1).
$$
Pass to further subsequences with limits of $n/a$ and $B/(sa)$. The following choices meet the budget.

* If $B/(sa)$ has negative limit, round down all differences and use $q=0$. This leaves a positive fraction of $a$.
* Suppose that limit is nonnegative and $z_1\asymp a$. Take $k=1$. Before rounding to a multiple of $2s$ set
$$
                      q_*=\frac{\max(B,0)}{d-1}+\epsilon_1 a
$$
for a sufficiently small fixed $\epsilon_1>0$. Indeed $B\le d(\delta_1-\Delta/2)+o(da)\le dz_1/2+o(da)$, and $d/(2(d-1))\le5/8$. Also $(P-B)/(d-1)=d(c-\delta_1)/(d-1)\ge\kappa a$, and if $B<0$ here then $|B|/(d-1)=o(a)$. Thus rounding down gives $q\le z_1$ and $q\le P/(d-1)-\epsilon_1 a$. We have $X-X_0\ge((d-1)q-B)/s\ge\epsilon_1 a-o(a)$. In this case the residual letters must supply a difference $q$ between each of the first $d-1$ core coordinates and the last.
* Suppose that limit is nonnegative and $z_1=o(a)$. Since $B\le d(\delta_1-\Delta/2)+o(da)$, we have $\Delta=2\delta_1+o(a)$ and $B=o(sa)$. Thus $z_2\asymp a$ and $n=J/2+o(a)$. The selected counts have only a bounded number of pure linear sites and at most $E$ nonpure sites. It follows that the pure pair count $n_2$ is $J/2+o(a)$ uniformly. Indeed all pure degrees $i\ge3$ contribute a total of at most $3\sum (i-2)$ over those degrees, and the sum of all positive $(i-2)$ is $o(a)$. Now take $k=2$ and $q$ the rounding down of $\epsilon_2 a$ for a sufficiently small fixed $\epsilon_2>0$. Then $q\le z_2$, $X-X_0\ge((d-2)q-B)/s=\epsilon_2 a-o(a)$. We will use only pure pairs for this bias, with
$$
                    q\le d n_2/(2(d-1))-\epsilon_2 a
$$
uniformly, by decreasing $\epsilon_2$ if necessary. The desired difference is $q$ between the first $d-2$ letters and each of the last two.

In the second and third cases the differences just specified cancel the traceless part of the weight of the auxiliary extremal vector with $q$ on the last $k$ letters. It is essential to obtain this cancellation on a space of large rank after the coordinate restrictions used in the lift.

## 4. Completing the comparison

The [biased count](Counts.md#2-the-rank-to-be-preserved) supplies at least $c' N/a$ independent free vectors after restriction, now with auxiliary $\mathbb S_\xi F$, of spread at most $\epsilon a$ at fixed $d$ or $o(a)$ at growing $d$. Spread means the maximum largest minus smallest part of the irreducible core types in the span of the translates. Here $\epsilon>0$ can be taken as small as needed after the budget is fixed, at a cost in the constant $c'>0$.

Apply [the lower-width lift](../pair-compression/Lift.md#1-imposing-the-three-equations) to these vectors. The site restrictions, $E=o(a)$, and the cutoff on large pure exterior degrees are exactly those used there. The auxiliary vector space is untouched by the site equations. The lift is a tensor operation on the original inputs, including the auxiliary by the identity. Hence the spread estimate is on the **combined** module. In detail, for fixed $d$ the deficit normalization consists of at most $E$ derivation arguments transforming as core directions or scalars, and clearing and coefficient tensors of degree $O_d(E)$. In growing dimension the added directions are projected to spread $O(E+d^3)$, the alternating columns shift only the determinant and the extra positions cost $O(E+d)$. In both cases the product of the core contractions applied after adjoining the sites with all row letters uses a direction input of spread at most $d(s+d\lceil a^{3/4}\rceil)=o(a)$ after its direction projection. These estimates add $o(a)$ to the initial spread and preserve the restricted evaluations up to a common nonzero scalar. Thus on a common count $n'=n+o(a)$ there are genuine solutions independent over the field of the empty entries, by the coefficient minor on the restricted inputs. The count is common since the added sites depend only on the chosen parameters and the two alphabet degrees.

There remain $x=b-X_0-n'\ge\epsilon_0 a/2$ empty sites for large $a$. The current core degree $e'=sn'+J-E+|\xi|$ satisfies
$$
                         e'+sx=d(c-\delta^0_1).
$$
For fixed $d$, reserve the largest multiple $y$ of $d$ at most $\epsilon_0 a/4$. The [fixed-dimensional evaluation lemma](../pair-compression/Lift.md#2-a-single-form-of-degree-two-below-dimension) in degree $x-y$ preserves the independent evaluations on projection to invariants for sufficiently small $\epsilon$. The congruence holds by the displayed identity. Multiplying by the available independent invariant polynomials of degree $y$ and then restoring $\delta^0$ gives
$$
                        T\ge c'' a^{G_d-d^2-1}N.
$$
For $d=5$ this exponent is $9$, exceeding $j_r\le6$. For $d\ge6$ it exceeds $G_r-1+j_r$ since $G_5=35$ and $G_d=(4-2/(d-1))G_{d-1}$. This contradicts (4).

For growing $d$ the [single-form estimate](../pair-compression/Lift.md#3-growing-dimension) first uses $\lfloor x/2\rfloor$ empty sites, retaining at least half the empty power at spread $o(a)$. Field independence gives the product lower bound. The remaining sites exceed the interpolation cost, since $d=O(\log a)$, and the determinant condition holds as above. Restoring $\delta^0$ gives
$$
              T\ge \frac{c'' N}{a(dc+1)^{d^2}}
                     \binom{\lfloor x/2\rfloor+G_d-1}{G_d-1}.
$$
Eventually $G_d-1\ge d^5$, so the binomial is at least $a^{d^5/2}$ by using $d^5+1$ variables. This again contradicts (4), finishing the proof. $\square$

## 5. Two families with positive source

For $k=1,2$ and $u\ge40$ take
$$
 \begin{aligned}
 &r=4,\quad a=20u-3,\quad b=a+1,\quad d=5,\quad c=20u,\quad z=8u,\\
 &h=(20-4k)u+3,\qquad
   \lambda=((c+2)^h,c^{a-4-h},z^k,0^{4-k}).
 \end{aligned}
$$
These partitions have size $ab$, $E=0$, $\Delta=8ku$ and $\tau=(h,h)$. The deficit at $c+1$ through row $a-4$ is $4ku-10$. The core degree needed to put the entire bottom on empty sites alone would cost at least $(5-k)z/3$ sites, whereas the free product with $h$ pairs has only $b-h=4ku-5$ empty sites at the target before any lift. The first family has one long bottom row, the second two equal ones.

We give an explicit nonvanishing argument for $S$. In source dimension four use $h$ pair sites with both row letters, of core degree four, and $a-h=4ku-6$ empty sites of degree two. On $(4-k)2u$ of the pair sites take $2u$ determinants on the first $4-k$ coordinates, each on $4-k$ sites and raised to the fourth power. This supplies the highest weight $(z^{4-k},0^k)$. On the remaining $(12-2k)u+3$ pairs and all empty sites use $6u$ full determinants, each squared. To assign their slots give each remaining pair two occurrences and each empty site one, a total of $24u$. List equal occurrences consecutively and assign them cyclically to the $6u$ determinants, so each receives four distinct sites.

Symmetrize within the two kinds of sites. The polynomial is nonzero since all terms are positive on a generic real list of vectors by even powers. It is core highest of weight $(c^{4-k},(c-z)^k)$, since the full determinants add $12u=c-z$ on each coordinate. This weight pairs with the auxiliary $\mathbb S_{(z^k)}\mathbb C^4$ to give a nonzero core special linear invariant. The row type is $(h,h)$.

The [projection from commuting sites](../beyond-pairs/Proof.md#3-passing-from-even-coordinates-to-solutions) gives a preimage in the kernel with these types. Explicitly here a directional primitive for a row letter $y_j$ is $[v^3\,;\,y_j]/(3p(v^2))$ where $p$ denotes the empty entries. Its directional derivatives give the odd coefficients with denominator $p(v^2)^2$. There are eight contractions and ten independent pure squares span the empty space, so empty degree $10(2\cdot8-1)+1=151$ suffices by the cited monomial argument. We have $4ku-6\ge151$. Thus $S>0$ throughout both families, and (1) gives $T\ge S$ for all sufficiently large $u$.
