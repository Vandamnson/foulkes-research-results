# Degree two below the core dimension

Companion to [the ordinary comparison](Proof.md). We give the lifting and interpolation details at $s=d-2$, $d\ge5$. The site generators are (4) there. The restriction and the independent free inputs are as in [the counting lemma](Counts.md). In this proof $p$ denotes the empty variables and $F=\mathbb C^d$.

## 1. Imposing the three equations

We need a polynomial solution of the replacements $A$ and the odd contractions $B,C$ for each input. It must have the same two alphabet types, recover the input under a common evaluation and restriction up to a common nonzero scalar, and increase site count and spread by $o(a)$. Here and below the recovery is of the **restricted** input, which is sufficient for independence. We describe the changes in [the construction on $d$ added sites](../packed-rows/Lift.md).

### The deficit letters

For fixed $d$ take a point $p^0$ near the sum of powers as in Section 2 below. Use ordered translation by $A,C$ only. The pivot entries are
$$
       [x_i^{s-1}w\,;\,1],\qquad [x_1^s w\,;\,y_v],
$$
with coefficients $p(x_i^{s-1}x_j)$ and $p(x_1^s)$, respectively. Both systems are invertible at $p^0$. These pivots are exactly those deleted at their types in the fixed-dimensional restriction. The [ordered substitution argument](../packed-rows/Lift.md#3-the-deficit-operators-in-fixed-dimension) works since $A,C$ commute, the second system fixes the first coordinates, and each operator in the expansion removes a deficit letter before inserting the parameters. The first parameter denominators divide the first determinant. The second uses entries with a single deficit letter and has denominator dividing the product of the two minors. Clearing a common power of this product of order $O(E)$ therefore costs $O_d(E)$ sites and spread. For the latter bound, the at most $E$ operator arguments have spread at most one each and the cleared coefficients have core degree $O_d(E)$. The result is equivariant on $W,Y$ and at zero pivots recovers the original input times the clearing polynomial.

For $d\to\infty$ take $p^0$ to be the sum of powers. Follow [the deficit correction](../full-rows/Growing.md#1-deficit-contractions-and-replacements) with the following counts. Use a different name per deficit slot and directions $u_j$ cyclically assigned with counts $e_j\le\lceil E/d\rceil$. For the name $w$ on direction $u_j$ apply
$$
      f\ \longmapsto\ p(u_j^s)f-
            \sum_v[u_j^s w\,;\,y_v] C_{w^*,y_v^*}f .
$$
The derivative of the new coefficient is the empty factor, giving the $C$ equations. For $A$ use the two blocks with $s$ columns each, $\lceil\log_2 d\rceil$ exchanges and at most $f_0=\lfloor d/32\rfloor$ extended columns in a block, on $2d\lceil E/(2 f_0)\rceil$ empty sites. There is still an untouched local column. An extended alternation kills the corresponding replacement. Any moved name is on an added site without row letters, preserving the $C$ equations. At evaluation unmarked sites in each block are distinct pure powers, so on a marked site the core support is at most $2f_0+\lceil\log_2 d\rceil\le d/4$ as in that proof. After multilinear evaluation back into $W$, the original unchanged assignment contributes one with the given normalization. The alternating columns contribute only a determinant twist to the core.

For the direction projection, take $u_j=\sum_i V_{ij}x_i$ block diagonal on ten nearly equal blocks. All correction terms left from the first operation then vanish under the small-support test. Multiply by $\prod_j p(u_j^{s-1}x_j)^{l_j}$ with $l_j$ least nonnegative so that
$$
                  m_j=s e_j+(s-1)l_j\ge 8(d+1)(1+\max_i e_i).
$$
All $m_j=O(E+d)$ and $\sum l_j=O(E+d)$. The scalar on the restricted inputs is
$$
              \prod_j\left(\sum_i V_{ij}^s\right)^{e_j}V_{jj}^{(s-1)l_j}.
$$
The [block projection estimate](../full-rows/Growing.md#3-detecting-the-scalar-with-small-spread) applies without a determinant in these directions. Specifically the excess norm beyond the diagonal term in column $j$ is bounded by
$$
       \sum_{k=1}^{e_j}\binom{e_j}k d^k\binom{m_j}{sk}^{-1/2}
           \le\sum_{k=1}^{e_j}\binom{e_j}k d^k(k/(8e_j))^{sk/2}
                            \le \sum_{k\ge1}d^{-4k}
$$
eventually, since $s=d-2$. Empty sums are zero. The diagonal term has squared norm one. Its sum of block Casimir expectations is $O(d^3+d^2(E+d))$ by the same formula, since the $m_j$ differ by at most $d$. A projection to block spreads $O(E+d^3)$ thus detects the scalar. In each block the mean part is $O(E+d)$, so the largest part is $O(E+d^3)$. By restriction to ten blocks the original core largest part is bounded by the sum of the ten largest parts. Indeed the Littlewood–Richardson rule gives this bound for every contributing global type. Including the $\sum l_j$ extra last arguments costs only $O(E+d)$ more. We obtain a simultaneous projection of spread cost $o(a)$ on the added directions. The number of added sites is $O(E+d)=o(a)$.

### All core contractions

Write $t_j=\sum_i Z_{ij}x_i$ in new independent directions. With $f$ already satisfying $A,C$, apply every $B_{iv}$, in order of row letter $v$ then core letter $i$, to
$$
      \left(\prod_{j=1}^d[t_j^{s+L}\,;\,y_1\wedge\cdots\wedge y_L]\right) f .
$$
If $L=0$ one can omit this step. Otherwise anticommutation gives the $B$ equations and the $C$ equations persist. Commutators with $A$ give only $C$. The two row determinant characters cancel, and the contraction tensor has core determinant character to power $-L$. At $Z=1_d$ any uncontracted letter on a new site gives a pure residual core power and is killed by the restriction. Thus the scalar on the restricted $f$ is
$$
          (-1)^{\binom d2\binom L2}
              \left(\frac{(s+L)!}{s!}\right)^d\prod_j p^0(x_j^s)\ne0.
$$

Also set to zero all pure residual sites with row degree above $B_*=\lceil a^{3/4}\rceil$. At general $Z$ at most $dB_*$ of the row letters on the added sites can remain. Each row index completely contracted there contributes its own determinant, by [the assignment signs and projection proof](../packed-rows/Lift.md#2-projecting-the-direction-tensor). Thus every coefficient after the test is divisible by $(\det Z)^{(L-dB_*)_+}$. After that shift the remaining total degree is at most $d(s+dB_*)=o(a)$. Polarizing and projecting the direction input at the identity onto types of at most this spread preserves the restricted evaluations. This costs $d$ sites, increases spread by $o(a)$, and proves the required lift. The argument at large $L$ involves no clearing polynomial of degree proportional to $L$.

## 2. A single form of degree two below dimension

For $d$ fixed let $G=\mathrm{SL}(F)$ and $P=\operatorname{Sym}^s F^*$. There is a point $p^0$ as close as desired to the sum of powers with closed affine orbit and projective stabilizer equal to the center of $G$. We use the [perturbation proof](../all-pairs/Bottom.md#fixed-dimension-at-least-four). The Fermat point is balanced with zero infinitesimal projective stabilizer since $s\ge3$. The balancing equations have invertible derivative in the imaginary compact Lie algebra directions, by the Gram matrix on the infinitesimal images. A small perturbation can therefore be balanced near this point. A balanced point has closed orbit and, with zero infinitesimal projective stabilizer, finite projective stabilizer by polar decomposition and convexity as in [the plane argument](../paired-sites/Pairs.md#1-a-balanced-choice).

To avoid the exceptional finite-order symmetries, diagonalize a nonscalar element of finite order. Choose two letters with distinct eigenvalues. For fixed remaining exponents the monomials form a string of length $j+1$ if these two letters together have degree $j$. Any eigenspace misses at least $\lfloor(j+1)/2\rfloor$ entries, since consecutive entries have different eigenvalues. For $j\ge1$ this is at least one third of the length. Thus at $d\ge6$ the codimension is at least
$$
             \frac{G_d-\binom{2d-5}{d-3}}{3}>d^2-d .
$$
Indeed at six the bound is $91/3$, and for $d\ge7$ it exceeds $G_d/6$ by the binomial ratio $(d-1)/(2(2d-3))$. The latter simpler lower bound exceeds $d^2-d$ at seven and grows by a factor above three.

For $d=5$ we need cubic counts in 35 dimensions. The following table gives bounds for the dimension of any one eigenspace. The class dimension for multiplicities $m_i$ is $25-\sum m_i^2$.

| Multiplicities | Class dimension | Upper bound for eigenspace dimension |
|---|---:|---:|
| $4,1$ | 8 | 24 |
| $3,2$ | 12 | 19 |
| $3,1,1$ | 14 | 18 |
| $2,2,1$ | 16 | 18 |
| $2,1,1,1$ | 18 | 16 |
| $1,1,1,1,1$ | 20 | 10 |

* The exact two-letter string bound for the first case misses at least $6+3+2=11$ entries. For $3,2$ the counts by degree in the second space are $10,12,9,4$. No two consecutive groups can contribute.
* For $3,1,1$, count by the total degree in the singleton letters. At most $10,6,6,2$ contribute from the four groups, by the distinct singleton eigenvalues and the string test. The first two groups cannot both contribute, giving at most 18.
* For $2,2,1$, fix the degree in the singleton. Counts within the two double spaces for the first three groups are $(4,6,6,4),(3,4,3),(2,2)$, giving bounds $10,6,2$ by nonadjacency. The last two singleton degrees, two and three, cannot both contribute.
* For $2,1,1,1$ count incidences of a cubic with a distinct quadratic monomial divisor. Each of 15 quadratics has at most two possible extensions to the given eigenvalue. At least one has fewer than two, since only one quadratic eigenvalue permits both extensions. At most four pure cubes have the given eigenvalue by the three cube roots. Every other cubic has at least two distinct quadratic divisors. Hence at most $\lfloor(29+4)/2\rfloor=16$ cubics contribute. For distinct eigenvalues the same count gives at most $(15+5)/2=10$.

Thus in every case the codimension exceeds the class dimension. The closures of the unions of eigenspaces per conjugacy class are proper, and there are countably many such classes. Avoid them before balancing, which does not change these exclusions.

The affine stabilizer is the scalar subgroup of order $u=\gcd(s,d)$. We give details because $u$ can be two. For a core module $V$ of homogeneous degree $e$ and maximum spread $D$, whenever
$$
                     e+sx\equiv0\bmod d,\qquad x\ge C_d(1+D),
$$
evaluation of the first factor at $p^0$ maps
$$
           (\operatorname{Sym}^x(P^*)\otimes V)^G
                           \quad\text{onto}\quad V .               \tag{1}
$$
On each type remove its smallest part by a determinant twist. Its new degree $e_0\le dD$ is divisible by $u$ by the congruence. Matrix coefficients now have degree $e_0$ on $G$. Each product of $u$ matrix entries descends to a regular function on the closed orbit $G/\mu_u$ by the [homogeneous space description](../paired-sites/Pairs.md#2-bidegrees-and-evaluation) and therefore extends polynomially to $P$. Fix extensions of these finitely many products. This realizes the equivariant function $g p^0\mapsto g v$ for any prescribed vector of the type, with polynomial degree $O_d(1+D)$. Average the extension over the compact form to preserve equivariance. Each homogeneous part of degree $x'$ now obeys $e+sx'\equiv0\bmod d$ by central scaling.

The degrees of invariants nonzero at $p^0$ generate $(d/u)\mathbb Z$. Indeed a scaling preserving all invariant values lies in the projective stabilizer action by separation of closed orbits. The resulting scalings have order dividing $d/u$ and all such scalings occur. Some positive invariant degree is available by separation from zero. Thus every sufficiently large multiple of $d/u$ occurs by the numerical semigroup argument. Fill each $x-x'$ using an invariant with value one, proving (1). Also the [rational invariant count](../all-pairs/Orbit.md#3-counting-multipliers) on $\mathbb P(P)$ gives at least $c_d y^{G_d-d^2}$ independent invariants in sufficiently large degrees $y$ divisible by $d$. Indeed the dimension difference is $G_d-1-(d^2-1)$. Write independent invariant fractions as ratios of matching homogeneous invariants, vary their exponents independently in a small linear interval and fill to $y$ by the same semigroup.

Use (1) on the core span of the lifted solutions at each count and multiply the two polynomial factors in the site algebra. Since the empty entries are killed by all the derivations, the products are still solutions. After evaluating at $p^0$ they recover the original evaluations by multiplicativity, as needed in [Section 4](Proof.md#4-completing-the-core).

## 3. Growing dimension

The [one-form construction](../uniform-pairs/Forms.md#1-statement) with $k=1$ applies at $s=d-2$ with the following parameters. For a polynomial module of degree $e$, largest weight entry at most $D$ and empty degree $t$, require
$$
       M=(st+e)/d\in\mathbb Z,\qquad
       t\ge t_0+100(D+s t_0+d(d+2)),\quad t_0=(d+1)s(d-1).
$$
At the sum of powers first take weights $\eta_i\equiv M\bmod s$ and permutation character $\operatorname{sgn}^M$. Use the least $c_0\ge D$ of this residue, $n=(M-c_0)/s$, $b_i=(c_0-\eta_i)/s$. We have $dn+\sum_i b_i=t$ and $0\le b_i\le n$ since $e\le dD$, $c_0<D+s$ and the degree bound leaves the stated slack. The binary tests still fit since $s\ge2+5\lceil\log_2 d\rceil$ eventually. Complete to $sn$ determinants as in [the sum of powers proof](../uniform-pairs/Forms.md#2-evaluation-on-a-sum-of-powers).

For an arbitrary weight use the [minors with row and column degrees $2,s-2$](../uniform-pairs/Forms.md#3-reaching-every-weight). They have size $d+1$ and weight $s\mathbf 1+(s-a_0)e_i+a_0 e_j$ with $a_0=2,3,4$. The switches between 3 and 4 on $s-1$ factors per path edge reach all residues of sum zero modulo $s$. The required difference has sum zero by $dM-e=st$. This uses no coprimality. One additional factor with $a_0=2$ per edge distinguishes the path ordering. Thus the $s(d-1)$ factors cost degree $t_0$ and increase the weight bound by at most $s t_0$. The same leading terms at a common perturbation give surjectivity of invariant evaluation at a generic point.

For the application use the [torsion-free module estimate](../uniform-pairs/Forms.md#4-consequences) after removing the smallest parts, so the cost uses spread and the loss is at most $(e+1)^{d^2}$ with the original degree. First multiply the independent solutions by the part of empty degree $\lfloor X/2\rfloor$ of spread $o(a)$. At least half the empty dimension is available by [the trace estimate](../full-rows/Spread.md#1-a-trace-estimate-with-a-restriction) since $d^2/G_d,d^2/a\to0$. The recovered evaluations certify independence over the empty fraction field, so this gives the product dimension lower bound. The remaining empty degree is at least a fixed positive multiple of $a$ by (7) of the main proof, while the combined spread and every fixed polynomial in $d$ are $o(a)$. The solution module is torsion-free by the ambient free monomial basis. The integral determinant condition holds since the final core degree is $dc'$. This proves the claimed lower bound.
