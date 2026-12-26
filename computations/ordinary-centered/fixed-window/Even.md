# The even interior and the empty sites

Companion to [the comparison](Proof.md). Here $p$ is even, $s\ge3$, $f\ge s+3$ and $F=\mathbb C^f$. See [the endpoint modifications](Quadratic.md) for $s=2$. Use the notation (2)–(5) throughout. In particular the core label in the target is $\mu_f$. Put
$$
 P_i=\dim\operatorname{Sym}^{s+i} F,\qquad
 P_{0i}=\dim\operatorname{Sym}^{m+i}\mathbb C^t,\qquad
 \nabla_i=P_i-P_{0i},
$$
using zero at negative degree.

## 1. The interior

Assume $k\ge3$ and all inequalities (5) are strict. Set aside the initial sites. Their polynomial generators are
$$
                R_v=\bigoplus_{0\le i\le k,\ i\ {\rm even}}
                    \operatorname{Sym}^{n+i}\mathbb C^v\otimes\bigwedge^i U
$$
with $(v,n)$ as in the main proof. Write $\mathcal P=\operatorname{Sym}R_f$. The remaining sites are called residual. Keep residual count and total $U$ degree fixed, and the highest types $\sigma,\beta$ on $V,W$. Let $N$ be the maximum free residual dimension over counts occurring at the source weights. As in [the odd argument](../odd-support/Proof.md#2-a-fixed-dimensional-statement), allowing the auxiliary Weyl dimension and $O(a^2)$ choices gives
$$
                   S\le C N a^{2+\binom t2+\dim R_t}.                       \tag{E1}
$$
The maximizing residual has total cost $M=o(a)$ in sites and letters. A positive source, before this maximization, gives a simultaneous constituent on its commuting initial factors with labels differing by $o(a)$ boxes from $\mu_t,\gamma$ by Littlewood–Richardson containment. The number of factors is $a+o(a)$. Thus [the moment correspondence](../moment-padding/Padding.md#5-passage-to-highest-weights) followed by compactness realizes the limits on $R_t$. By [the geometric lemma](../odd-support/Geometry.md#1-statement), using [the cubic endpoint](Cubic.md) if $s=3$,, $(\mu_f,\gamma)/a$ tends to a regular moment pair on $R_f$. Here $\nabla_i\ge 2P_i/3\ge8$ by [the binomial ratio](../moment-padding/Matrices.md#1-the-first-frame), and the core is positive definite because $\bar\delta_1<1$.

### Preparing the module

Denote the commuting empty entries by $p_*$ and the exterior single entries on $U$ by $\theta$. Impose the equations of (4) and the later highest types but allow all core and initial types and all site counts. In the ideal power $(\theta)^u$ take the image $I$ of these solutions at exact order $u$, for $u=0$ or $1$. Keep the subspace
$$
                       \mathscr M=\{v\in I:\mathcal P v\subset I\}.
$$
As in [the two-family module](../paired-sites/Slice.md#1-the-leading-space), this is equivariant and torsion-free by the ambient free monomial basis. The order need not be preserved by contractions on arbitrary inputs. It is a filtration on the space of solutions. The projections lift equivariantly in finite degrees.

First solve $A,B,C$ using the [normalization at a nonzero empty form](../paired-sites/Slice.md#2-the-contraction-and-replacement-equations). The core degree on empties is now $s$. Choose $p_*$ with injective directional derivative, for instance a Fermat form. Set $f$ single positions per row to zero by $B$, $f$ positions with one deficit and no row letter per deficit index by $A$, then one mixed single position per row and deficit index by $C$. The ranks are given by multiplication by $p_*$, directional differentiation of $p_*$ and the value of a nonzero coordinate of $p_*$ respectively. Earlier pivots are unaffected by later actions. The commutators and bounded cost per letter are precisely those of the cited normalization. The choice is equivariant under all row changes, including the additions. Denominators are products of fixed minors in $p_*$ alone.

On this normalized locus solve $D$ using pure pairs with one $U$ and one $V$ letter. In two core columns prescribe alternating forms on $U$ whose contractions together separate all directions. Take a sum of consecutive disjoint pairs covering all but possibly one position, and if needed a second pair covering that position. Thus $k$ pivot coordinates per later letter translate invertibly under the additions by the first rows. Subtract the unique combination from each later row to kill those pivots and make the same change on all sites. This leaves the pure initial coordinates fixed. The other coordinates are free on the slice by uniqueness. Use the same choices over each later index.

The residual source embeds into the unselected variables preserving the later actions. For the nontrivial subtractions one needs
$$
                 \nabla_1\ge f,\quad \nabla_{-1}\ge f,\quad
                 \nabla_0\ge1,\quad k\nabla_2\ge k,
                            \qquad P_1>f .
$$
These follow from $\nabla_i\ge2P_i/3$ also for $i=-1$ if $m\ge1$, and $\nabla_{-1}=P_{-1}$ if $m=0$. At other types multiply core monomials within the site by a fixed monomial of degree $g$. If $u=1$ also use one unselected initial single, disjoint from the residual.

Pull back the additions and clear common powers of the selected pair determinant. Then pull back the first normalization and clear common powers of the empty minors. Counts and degrees are $O(M+1)$ by the bounded systems and the linear cost per letter. These expressions have order at least $u$ since the initial singles remain linear in $\theta$ over functions of the empties, and the additions leave them unchanged. At fixed empties and initial pairs of the chosen ranks, read off the component with exactly the chosen initial single if used. On the locus of zero pivots all substitutions are identities. Setting the other initial exterior sites to zero gives the old residual inputs times a common nonzero scalar.

The same cleared expressions may be multiplied by any polynomial on the initial **even** sites before the first normalization is pulled back. Each normalized pure entry differs from its original value by terms containing at least one $\theta$, since only $B$ acts on it and its parameters on $U$ are linear in $\theta$. The number of $\theta$ variables is fixed, so only boundedly many factors in an arbitrary product can contribute correction terms. The normalization cost per pure entry is bounded since $i\le k$ there. Reserve this constant extra denominator cost from the beginning. On the exact order component this gives ordinary multiplication by the original pure entry, proving membership in $\mathscr M$. This extends the pair-multiplier observation of [the cited construction](../paired-sites/Slice.md#4-embedding-and-returning-to-polynomial-solutions) to all even degrees.

Consequently we have $N$ vectors independent over the field of $\mathcal P$, by the coefficient test above, in one homogeneous subrepresentation of combined degree $o(a)$. To make homogeneity explicit, the substitutions preserve site count and scalar row degrees before clearing. The pair determinant adds an even number of initial letters and the final clearing uses only empties. Thus by choosing $u$ we can prescribe the parity of the initial degree $x$.

### Completing the label

Choose $x\equiv|\gamma|\pmod2$. At site count $n'$ and initial degree $x$, the core degree is $e=sn'+x+H-E$. Thus
$$
                 |\mu_f|-e-(|\gamma|-x)=s(b-n') .
$$
This and the parity choice give exactly the central action on $V_{(\mu_f,\gamma)}$ for the kernel $z^s=1,(zw)^2=1$ from [the interpolation lemma](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials).

Multiply by the full spaces of degree $\lfloor\epsilon a\rfloor$ separately in every even sector, taking their product. As in [the odd case](../odd-support/Proof.md#3-proof-of-proposition-2), for sufficiently small fixed $\epsilon>0$ this gives
$$
                  T\ge c N a^{\dim R_f-1-\lfloor k/2\rfloor-f^2-k^2}
$$
by field independence and (I1). Indeed (3) forces the lifted components to have exactly $b$ sites, and the additions restore the full row type. The pair gain alone is at least $\frac23\binom{f+4}5\binom k2$, greater than $3+\lfloor k/2\rfloor+f^2+k^2+\binom t2$ for $f\ge6,k\ge3$ by the binomial ratios. This contradicts (E1) along any sequence of failures.

## 2. No long columns

Let $k=0$, so $J+E=o(a)$. The only initial variables are the empty forms. The sharper source estimate $S\le C N a^{P_{00}}$ holds here. Indeed use the core type $\mu_t$ directly, so there is no auxiliary dimension cost. Once a monomial in the $P_{00}$ commuting empty coordinates is specified, the residual count and later degrees are determined. There are no initial row letters. Forgetting the core highest constraint therefore costs at most the number of these monomials times $N$. The limiting core has positive trace by $\bar\delta_1<1$, so $m>0$ by (3). It is realized on a single degree-$m$ form by the same source argument. The [pure-power construction](Cubic.md#1-separating-the-degree-zero-row-sector) in degree $s$ gives a regular core moment at the desired limit directly.

Use the first normalization above alone. There are no initial singles or row additions. Multiplication by empty entries preserves solutions directly. The same copy inequalities and evaluation give $N$ independent vectors over the empty polynomial ring in one degree $o(a)$. The remaining core degree is $s(b-n')$, with the required character modulo $s$. Use [the single-form interpolation case](Edges.md#1-interpolating-on-one-or-two-matrices) with a small positive fraction of the degree for free products. The target exponent beyond $N$ is at least $P_0-1-f^2$, exceeding $P_{00}$. Indeed at $s=3$ we have
$$
                 \nabla_0\ge\binom{f+2}3-\binom f2
                       =f(f^2+5)/6>1+f^2
$$
for $f\ge6$. At $s\ge4$ use $\nabla_0\ge\frac23\binom{f+3}4$. This excludes failures here too. $\square$
