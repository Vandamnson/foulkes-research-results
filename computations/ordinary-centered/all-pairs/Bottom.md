# Allowing arbitrary bottom rows

Companion to [the band comparison](Proof.md). The notation $a,b,g,r,d,c,K,S,T,E,H_K$ is that of Theorem 1 there. We again take $c=b+r-1$ even and $\binom K2<B_d$, with $B_t=\binom{2t}{t+1}$.

## 1. Statement

**Theorem 2.** For fixed $r\ge2$, $K\ge3$ there is $\epsilon>0$ such that for all sufficiently large $a$ and all the indicated gaps,
$$
                      \boxed{\quad E+H_K\le\epsilon a
                                   \quad\Longrightarrow\quad T\ge S .\quad}
$$
The last $r$ rows are unrestricted. The constants are nonexplicit. The stronger gains in [Theorem 1](Proof.md#1-a-band-of-row-lengths) retain their hypotheses.

We give a proof by exclusion of sequences with $a\to\infty$, $E+H_K=o(a)$ and $S>T$. We can again assume $g\le2e^{280}\log b$, since [the large-gap reduction](../uniform-pairs/Proof.md#2-reductions) only needs $E\le a$. Thus $b\sim a$, $d=O(\log a)$. Take a fixed gap or a gap tending to infinity. Write
$$
     \delta=(\lambda_{a-r+1},\ldots,\lambda_a),\quad
     \Delta=|\delta|,\quad J=\sum_{i\le a-r}(\lambda_i-c)_+ .
$$
Then $J+\Delta=a+r(d-1)+E\sim a$. Pass to a subsequence on which $J/a,\delta_1/a$ have limits. We first develop a construction for $\delta_1<c$.

## 2. Carrying a subpartition on the empty sites

Use the target [model (4)](Proof.md#2-counting-the-residual-sites). Write $s=d-1$. The pure empty variables $p$ form the core representation $\operatorname{Sym}^s F$. For each $1\le i\le r$ let $e=d-i$ and use a highest vector of type $((2s)^e)$ on $2e$ empty sites. Here is an explicit construction. Use the first $e$ core letters on two blocks of $e$ sites, with $s$ columns in each block. Insert their alternating tensor in each column. Exchange indices with a one in a given binary digit between the two blocks, using separate columns for the $\lceil\log_2 e\rceil$ digits. One local column remains since $e\le s$ and $s\ge2$. Evaluation at the sum of pure powers forces identical permutations in the two blocks and gives $e!$ with unnormalized alternations. The weight and highest property follow from the determinants on the initial letters. This includes $e=1$.

Write
$$
    \delta_i-\delta_{i+1}=2s n_i+u_i,\qquad 0\le u_i<2s,\qquad
    \delta_{r+1}=0 .
$$
Let $\delta^0,\delta^1$ be the partitions of successive differences $2s n_i,u_i$, respectively. Then $\delta=\delta^0+\delta^1$, $|\delta^1|=O_r(d)$. Multiplying the constructed highest vectors to powers $n_i$ supplies the core type of the complement of $\delta^0$ in the $d$-row rectangle of width $\delta^0_1$, on
$$
             X_\delta=\sum_i2(d-i)n_i\le\delta^0_1\le\delta_1
$$
empty sites. Thus there is a nonzero core special linear invariant
$$
             C_\delta\in\mathbb C[p]_{X_\delta}
                                      \otimes\mathbb S_{\delta^0} F,
       \qquad s X_\delta+|\delta^0|=d\delta^0_1 .                    \tag{1}
$$

It suffices to construct target solutions on $b-X_\delta$ sites with auxiliary $\mathbb S_{\delta^1} F$ and the original other types. Multiply such solutions by $C_\delta$, using Cartan multiplication on the auxiliary tensors. This map is injective. Indeed realize all the Schur modules as highest vectors for the second factor in the polynomial algebra on $F\otimes\mathbb C^d$ by matrix Cauchy. Their multiplication is Cartan multiplication in a domain. Adjoin the independent $p$ variables and use a monomial basis of the remaining sites including the exterior ones. The multiplication is injective coefficientwise since $C_\delta$ uses no such remaining variable. All site equations still hold since the empty entries are killed by the derivations. The core degree before this multiplication must be $d(c-\delta^0_1)$ by (1). We use the smaller site count only for constructing vectors in the original model.

On the source we may omit its auxiliary tensor in upper bounds at the cost
$$
             \dim\mathbb S_\delta\mathbb C^r=O_r(a^{j_r}),
                        \qquad j_r=r(r-1)/2,                        \tag{2}
$$
by Weyl dimension. For the lift we may tensor the free residual inputs instead with any one nonzero vector of $\mathbb S_{\delta^1}\mathbb C^r$. It has degree $O_r(d)$ and is untouched by the site operations. This use of different auxiliary partitions is valid because the source estimates discard the core condition, or bound its effect separately in Section 5.

## 3. Positive limiting excess

Suppose $J\asymp a$. Then $\delta_1\le\Delta=a-J+o(a)$, hence $\delta_1<c$. Use the transpose $\tau=\alpha'$ of the excess partition through row $a-r$. Pass to a subsequence with limits of $\tau_i/a$ for $i\le K$. These limits sum to $\lim J/a$ since $H_K=o(a)$. Put $h=\tau_1$. For a source monomial of weight $\tau$ the first letter occurs on $h$ sites. If $s_1$ of these have row degree one, the [first-letter count](../uniform-pairs/Proof.md#3-the-source-space) gives
$$
       \sum_{y\text{ absent}}i+\sum_{y\text{ present},\,i\ge3}(i-2)
                  =J-2h+s_1,\qquad s_1\le\binom{2r-1}r+E .
$$
Thus $2h\le J+o(a)$.

### Strict interior

Suppose $J-2h\asymp a$. Use [Sections 2–5 of the main proof](Proof.md#2-counting-the-residual-sites) with the auxiliary changes of Section 2 above. We detail why the comparison is unchanged.

* At least three normalized parts of $\tau$ have positive limits, and $|\gamma|-2\gamma_1,\gamma_k$ are both of order $a$. The residual counts are as before with size bound $O_{r,k}(1+d+E+H)=o(a)$ since the remaining auxiliary has size $O_r(d)$. The upper estimate (5) has the extra factor (2).
* The required pair count is $Y_0=J/2+o(a)$ and the empty count becomes $X_0=b-X_\delta-n'-Y_0$. Hence $X_0\ge J/2-o(a)$ by $X_\delta\le\delta_1\le a-J+o(a)$. The scalar identity (6) has right side $d(c-\delta^0_1)$, still divisible by $d$. All three budgets $X_0,Y_0,t_0$ are of order $a$. These are precisely the hypotheses of the two filling arguments.

* The gain for increasing $d$ absorbs (2). For fixed $d$ the exponent before that loss is at least 19 for $d=3$, and at least $3(B_d/2-3)-d^2$ otherwise. This exceeds $j_r$ at four and thereafter by $r\le d-1$ and $B_{d+1}>2B_d$.

### The face of the cone

Suppose $J-2h=o(a)$, allowing either sign. We spell out the changes to the earlier proofs because their theorems as stated refer to height near $a/2$. Now $h\sim J/2$.

The same first-letter count shows that, outside pure empty sites and pure pairs involving $y$, both site count and total row degree are $O_r(1+E+|J-2h|)=o(a)$. The positive limits following $\tau_1/a$ number $1\le l\le B_r$ by Cauchy on the pure pairs involving $y$ and Pieri on other positions. Call the sum of the remaining tail $H=o(a)$. Use the residual spaces in [the fixed proof](../paired-sites/Proof.md#3-a-bound-on-the-source) or [the growing proof](../uniform-pairs/Proof.md#3-the-source-space), respectively, with source auxiliary omitted. Their upper bounds have the extra factor (2). In the lift take the small auxiliary from Section 2. The size bound becomes $O_r(1+d+E+H+|J-2h|)=o(a)$.

For the counts attaining the maximum, $n_q=J/2+o(a)$ and $n_p=a-J/2+o(a)$. Both lifts use the residual site count $a-n_p-n_q$, and their row grading refers to $J,h$ themselves, so no normalization formula changes. The pair count to be filled is still $n_q+z-lL_q$ where $z=J-H-h-n_q$ for $l\ge2$ and zero otherwise. The empty count becomes
$$
                       X=n_p+g-X_\delta-L_p\ge J/2-o(a).
$$
The final core degree before (1) is again $d(c-\delta^0_1)$. The smallest long row $\tau_{l+1}$ and $n_q$ are both of order $a$.

Consequently [the fixed filling and count](../paired-sites/Proof.md#4-filling-the-two-degrees) apply with the same residue and both required bidegrees of order $a$. Before (2) the exponent gain is at least five at $d=3$ and at least $2\binom{2d-2}{d-1}-d^2-1$ for $d\ge4$. Both exceed $j_r$. For growing $d$ use [the empty and pair filling](../uniform-pairs/Proof.md#4-filling-the-empty-sites). The Casimir estimate there needs only $X\asymp a$ and $d\to\infty$, and the final pair interpolation has degree of order $a$ and spread $o(a)$. The dimension gain again absorbs (2). Multiplying back by (1) gives the comparison in both cases.

## 4. Small excess and a first bottom row near the width

It remains to treat $J=o(a)$, so $\Delta\sim a$. First suppose $\delta_1/a\to1$, including the possibility $\delta_1\ge c$. Use the same width $c=b+(r-1)$ and set $s=r-1$. Through row $a-s$ the total absolute deviation from $c$ is
$$
                        w=J+E+|\delta_1-c|=o(a).
$$
If $s\ge2$, apply [the single-form bound](../fermat-lifts/Fermat.md#1-a-fixed-fraction-independent-of-the-number-of-short-rows), Corollary 2. Its hypotheses hold eventually for this fixed $s$.

For $r=2$ and fixed gap, the number of boxes moved from the rectangle $(b^a)$ is at most $a+J+(\delta_1-c)_++(\delta_2-c)_+=a+o(a)$, since $c=b+1$. Apply [the repeated-parts bound](../repeated-parts/Window.md#1-a-linear-increment-at-fixed-gap).

For $r=2$ and $g\to\infty$ the following direct use of the single-form proof handles $s=1$. Its corollary above was stated only for $s\ge2$. Use [the untransposed model](../fermat-lifts/Fermat.md#4-the-polynomial-model-and-the-target-coordinates) in core dimensions $1$ and $j=1+g$ with just the last part as auxiliary, and deficits and excesses through $a-1$. The last part is below $c$ and has size at most $j+w$ by area. The row-count condition is $1+\ell(\text{deficits})+\ell(\text{excesses})\le a$, with the same inequality after increasing both core and site count by $g$. The ground site in dimension one has exactly one coordinate.

Let $C_j$ be the free target dimension in (13) of that proof with the specified retained core subspaces. Its upper estimate now reads $S\le C_j$. Indeed every active source core factor of nonnegative degree is one-dimensional and injects into the retained target space. In an old active degree $1+l-u\ge0$ the new degree is $j+l-u\ge j-1$. Thus the support and pure-power exclusions there still leave a monomial for large $j$. This injection respects both tail groups and the auxiliary inclusion. Ground factors contribute dimension one, proving the upper estimate.

The [target estimate (20)](../fermat-lifts/Fermat.md#7-finishing-the-comparison) uses only the target construction in dimension $j\ge128$, $b\ge10^8j^4$, $w\le10^{-5}b$ and the same area identity. All hold eventually. In particular the deficit corrections, Casimir estimate and evaluation there involve only $j$, and the auxiliary size bound needed is $j+w$ here. It gives
$$
                  T\ge\frac{C_j\binom{N+G-1}{G-1}}{4(jc+1)^{j^2}},
        \qquad G=\binom{2j-1}j,\quad N\ge .99 b .
$$
For growing $j=O(\log a)$ use just $j^5$ variables in the binomial as in the main proof. This gives $T\ge S$ eventually.

## 5. Small excess with the first bottom row separated from the width

Finally let $J=o(a)$ and $\delta_1\le(1-\kappa)a$ for some fixed $\kappa>0$. Now $b-X_\delta\ge\kappa a$. Use the original even transposed model of Section 2. The only variables set aside are the pure empty sites $p$. Denote the sum of the free residual dimensions over all counts $n_0$ of remaining sites by $N$. We retain highest types $\tau,\beta$ on the entire row and deficit alphabets, with source auxiliary omitted. As before omit empty one-deficit sites in dimension two by [injective restriction](../paired-sites/Proof.md#3-a-bound-on-the-source). The site count $n_0\le E+J$ and all old degrees are $O_r(E+J)$, since every remaining site has a deficit or a row letter. Put $M=O_r(1+d+E+J)=o(a)$ allowing for the small auxiliary of Section 2.

### Source estimates

Write $G_t=\binom{2t-2}{t-1}$. We have
$$
             S\le C_r a^{j_r+G_r-1}N,\qquad
             S\le C_r a^{j_r}N\quad\text{if }r=2,3 .               \tag{3}
$$
The first inequality counts the ground monomials on $G_r$ variables at the determined degree $a-n_0$ and uses (2). For the second, the ground module at a fixed degree is multiplicity-free for $\mathrm{SL}_r$. It is one symmetric power in dimension two. In dimension three it is a symmetric power of the symmetric square, whose general linear decomposition has all even partitions of the prescribed size once. To recall a proof of multiplicity at most one, the triangular group has an open orbit on symmetric matrices by elimination with nonvanishing principal minors. Two highest polynomials of the same weight have invariant quotient there, hence are proportional. At fixed degree different types remain different on the special linear group. Pairing with a multiplicity-free module costs at most the dimension of the remaining representation, giving the second estimate.

In fact $r=2$ is impossible in this subcase with $S>0$. The pure empty factor has first part $a-n_0=a-o(a)$. The combined type of the sites before adjoining the original auxiliary would have to be $(c-\delta_2,c-\delta_1)$, by duality. Its second part is $o(a)$ by Pieri, since all other core degrees sum to $o(a)$ and the pure factor is a single row. This contradicts $\delta_1\le(1-\kappa)a$. In particular $d\ge4$ below.

### Fixed core dimension

Use [the contraction normalization](../paired-sites/Slice.md#2-the-contraction-and-replacement-equations) with no later row operations and no pair variables set aside. It applies at any form $p^0$ with independent directional derivatives. The [same dimension inequalities](../paired-sites/Slice.md#4-embedding-and-returning-to-polynomial-solutions) embed all free residual coordinates after its three pivot deletions. There are no pair deletions. Apply the changes to the entire row alphabet equivariantly. Clear a common power of the empty pivot denominator, using $O_d(M)$ sites. These are genuine solutions, since $p$ itself satisfies the equations. Include the small auxiliary of Section 2 and pad to a common site count $n'=O_d(M)$ by powers of a fixed empty entry nonzero at $p^0$. At zero normalization pivots and fixed $p^0$ we recover the free residual inputs times nonzero scalars. Different counts $n_0$ have different total degrees in the surviving residual variables, so all $N$ vectors are independent there. Their common core degree $e$ is $O_d(M)$.

We justify the needed form evaluation for $d\ge4$ in [Section 6](#6-a-single-form-in-degree-one-below-dimension). It gives such a point $p^0$ and a polynomial in $p$ of degree $x=O_d(e+1)$ with $x\equiv e\bmod d$, such that multiplying and then projecting to core invariants preserves the evaluations of the $N$ vectors. Thus their coefficient minor over $\mathbb C[p]$ stays nonzero. The remaining degree $b-X_\delta-n'-x$ is of order $a$ and divisible by $d$, by (1) and the total core degree. By the same section the dimension of invariant multipliers at this degree is at least $c_1 a^{G_d-d^2}$. Field independence, followed by multiplication back by (1), gives
$$
                            T\ge c_1 N a^{G_d-d^2} .
$$
For $d=4,r=3$ the exponent is four, exceeding $j_3=3$ in (3). For $d\ge5$ we have $G_d-d^2>j_r+G_r-1$. Indeed $G_d\ge3G_{d-1}$, and $2G_{d-1}>d^2+(d-1)(d-2)/2$ at five and thereafter. This proves the comparison for fixed $d$.

### Growing core dimension

Take the largest residual dimension over $n_0$, at least $N/(a+1)$. Use just the directional corrections and deficit replacements in [Sections 2–3 of the growing lift](../uniform-pairs/Lift.md#2-correcting-a-single-row-position). All $J$ row names are a single group, with no substitutions by other rows. There is no order projection in odd variables. The products are polynomial solutions equivariant on the full row and deficit alphabets, and multiplication by $p$ preserves them. There are no corrected pair coefficients or denominator reserve (5) here.

For precision, use the same repeated extra-letter input, with squarefree test $P_*$, and ten blocks of almost equal size for the directions. Evaluate $p$ on the sum of pure powers and keep only exact extra-letter monomial $P_*$ on all remaining sites. Low support kills every moved deficit and every directional correction as in [the restricted output argument](../uniform-pairs/Lift.md#5-an-identity-on-the-restricted-output). With the additional empty factors of that proof, its common scalar (6) has $e_j=0$ and $f_j=O(1+J/d)$. Thus [the norm and projection proof](../uniform-pairs/Lift.md#6-bounding-the-core-types) applies with no pair exponents. We get at least $N/(a+1)$ field-independent solutions over $\mathbb C[p]$ in common site count $n'=O_r(M+d^3)$, with core spread $O_r(M+d^3)=o(a)$.

Let $X=b-X_\delta-n'\asymp a$. Multiply their core span by the low-spread half in empty degree $\lfloor X/2\rfloor$ from [the Casimir argument](../uniform-pairs/Proof.md#4-filling-the-empty-sites). The dimension is at least
$$
             \frac{N}{2(a+1)}
                 \binom{\lfloor X/2\rfloor+G_d-1}{G_d-1}
$$
by field independence. Spread is still $o(a)$. On the remaining $\lceil X/2\rceil$ empty factors use the growing form interpolation of Section 6. Its congruence is precisely divisibility of the resulting core degree by $d$, true by (1). The invariant count loses at most $(dc+1)^{d^2}$. Since $G_d\ge d^5$ eventually and $d=O(\log a)$, this lower bound absorbs (3) by the binomial estimate in the main proof. Multiplication by (1) finishes the construction.

## 6. A single form in degree one below dimension

We give the two interpolation details used in Section 5. The algebra is $\mathbb C[p]=\operatorname{Sym}(\operatorname{Sym}^{d-1}\mathbb C^d)$.

### Fixed dimension at least four

We need a balanced form with independent derivatives and projective stabilizer equal to the center in $\mathrm{SL}_d$. Follow [the balancing argument](Orbit.md#1-a-choice-of-point) for a single form, starting with the Fermat form. Its degree is at least three, so the infinitesimal projective stabilizer is zero by the mixed and diagonal coefficients, and the derivatives are independent. It suffices as there to avoid all nonscalar finite-order projective symmetries by a small perturbation before balancing.

For $d\ge5$ the two-coordinate string estimate gives codimension of each projective eigenspace at least
$$
              \sum_{j=0}^{d-1}\binom{2d-4-j}{d-3}
                          \left\lfloor\frac{j+1}2\right\rfloor
                      \ge \tfrac12\binom{2d-3}{d-2} .
$$
The sum at five is 24. The simpler bound exceeds $d^2-d$ at six and grows by a factor above three thereafter. This exceeds the dimension of any conjugacy class under consideration.

At $d=4$ there are 20 cubic monomials. Consider eigenvalue multiplicities on the four letters.

* For $(3,1)$ and $(2,2)$ group monomials by total degree in the second eigenspace. The counts are respectively $(10,6,3,1)$ and $(4,6,6,4)$. Adjacent groups have different eigenvalues. The largest eigenspace has dimension at most 13 and 10 respectively, giving codimensions above the class dimensions 6 and 8.
* For $(2,1,1)$ scale the eigenvalues to $1,1,x,y$ with $1,x,y$ distinct. For eigenvalue one we get four cubics in the repeated letters, none with one single letter, at most two with two single letters and at most two with three. Indeed at most one of $x^2,xy,y^2$ equals one, and the cubic string has at most two occurrences of a value. For any other eigenvalue the bounds by number of single letters are $0,3,4,2$. Thus the dimension is at most nine and the codimension exceeds the class dimension 10.
* For four distinct eigenvalues, each quadratic monomial has at most one extension to a cubic of a given eigenvalue. Counting distinct quadratic divisors gives at most ten incidences. At most three cubics can be pure powers of the chosen eigenvalue and every other cubic has at least two distinct quadratic divisors. The dimension is at most six, giving codimension above the class dimension 12.

The perturbation and polar argument therefore gives the required point. The center acts faithfully on the affine form by $\zeta$ for $\zeta^d=1$. As in [the two-factor evaluation](Orbit.md#2-evaluation-in-two-degrees), the affine orbit is closed with trivial stabilizer, so group entries extend as polynomials. Invariant degrees nonzero there generate $d\mathbb Z$ by closed orbit separation under scaling and hence include all sufficiently large multiples of $d$. Extending the compact kernel on core degree $e$, averaging over the center and filling degrees therefore works in every degree $x\equiv e\bmod d$ with $x\ge C_d(e+1)$. The [rational invariant count](Orbit.md#3-counting-multipliers) on the one projective space gives exponent $(G_d-1)-(d^2-1)=G_d-d^2$. These are exactly the fixed-dimensional assertions of Section 5.

### Growing dimension

The [form interpolation proof](../uniform-pairs/Forms.md#1-statement) with one row works with $s=d-1$ in place of $d+1$ as the form degree. We record the counts. For degree $t$ in $p$ and an input of core degree $e$ with weights bounded by $D$, require $M=(st+e)/d$ integral. At the special form sum of powers, use the same permutation character $\operatorname{sgn}^M$ and residues $\eta_i\equiv M\bmod s$. Take $c_0\ge D$ least with this residue. Then $n=(M-c_0)/s$ full blocks and $b_i=(c_0-\eta_i)/s$ extras have $0\le b_i\le n$ and $dn+\sum b_i=t$ once $t\ge100(D+d(d+2))$. This follows from $e\le dD$ and $c_0<D+s$. There are still $s\ge2+5\lceil\log_2 d\rceil$ positions for large $d$, so the binary tests and the completion to $sn$ determinants work unchanged.

The pure-power minors use degrees $2,s-2$, have size $d+1$ and weight $s{\bf1}+\alpha$. Take one distinguished minor and $s-1$ adjustable ones on each path edge. The residue switches work since $dM-e=st$. The common perturbation separates the signed path translates just as in [the leading term argument](../uniform-pairs/Forms.md#3-reaching-every-weight). There are $h_0=s(d-1)$ factors of degree $d+1$ and total polynomial degree $t_0=(d+1)h_0$. The enlarged weight bound is $D+st_0$. Thus $t\ge t_0+100(D+st_0+d(d+2))$ suffices for generic evaluation onto the input. Removing the smallest core part first and using [the torsion-free module argument](../uniform-pairs/Forms.md#4-consequences) gives the same dimension divisor $(e+1)^{d^2}$ for an input module of spread at most $D$ and original core degree $e$. This supplies the growing-dimensional estimate and completes Theorem 2. $\square$

## 7. Positive sources with arbitrarily small relative height

Start with [Proposition 2](Proof.md#6-a-positive-source-away-from-half-height) and denote its parameters by $a_0,b_0,c_0,n,s,g$. For **any** integer $v\ge0$ put
$$
 a=a_0+4v,\qquad b=b_0+4v,\qquad c=c_0+4v,\qquad
 \lambda=((c+3)^{2n}, c^{a-3-2n-s},(c-2)^s,4v,0,0) .
$$
This is a partition of $ab$, with $E=2s$, $H_3=0$, $\Delta=4v$ and $S>0$. Indeed the site generators in core dimension three are unchanged and the row and deficit labels are unchanged. In (1) use core dimension three on the source, $i=1$ and $n_1=v$. This inserts the auxiliary of type $(4v,0,0)$ on $4v$ additional empty sites, increasing the determinant exponent by $4v$. The multiplication is injective by the same polynomial argument, including at $v=0$.

Taking $n=14$, $g=s=1$ gives $a=73+4v$, $b=74+4v$ and $h=28$ for all $v$. Here $\Delta/a\to1$ and $h/a\to0$, while the source is positive and Theorem 2 applies eventually. This family verifies compatibility of the hypotheses with positive source in the small-excess regime. It makes no claim about which other comparison criteria apply to the same shapes.

## 8. A consequence at either parity

For fixed $r\ge2$ and $K\ge3$ satisfying $\binom K2<B_{r+1}$, there exists $\epsilon>0$ such that for every sufficiently large $a$ and **every $b>a$**, the condition
$$
    \sum_{i=1}^{a-r}\operatorname{dist}(\lambda_i,[b+r-1,b+r-1+K])
                       \le\epsilon a
$$
implies $S\le T$. Indeed $B_d\ge B_{r+1}$, so apply Theorem 2 if the lower endpoint is even. If it is odd, use [the one-sided comparison](../wide-sites/Proof.md#1-results) with only the lower deficits. Take the smaller allowance and larger onset. For example the first $a-2$ rows may lie in $[b+1,b+6]$, or the first $a-3$ rows in $[b+2,b+13]$, with a small linear total deviation allowed in either case. In both statements the omitted rows are free subject to the partition conditions.
