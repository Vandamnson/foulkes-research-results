# Review of the long-row and middle-interval arguments

1 January 2027. I reviewed the main proofs in leading-rows and middle-interval, including the applications of their earlier inputs. I found no blocking gap. I checked the hypotheses used from the polynomial-gap and absolute-row arguments but did not reprove those two theorems. The calculations below supplement the finite tests. Independent mathematical review and formal verification remain outstanding.

## 1. An economical reduction to fixed rank

The deduction of the distance bound only needs two external assertions about a hypothetical sequence of failures.

1. The first part is $o(a^2)$ by the third assertion of corner-response.
2. For each fixed $r\ge3$ the absolute-rows corollary gives a center $c\in[0,2a]$ with $\sum_{i=r}^b|\lambda_i-c|=O_r(a^{1+1/(r-1)})$.

Indeed
$$
 ab=(b-r+1)c+o_r(a^2).
$$
Thus $c/a\to1$ since $b\ge a$. All $g=b-a$ padding zeros and all parts below any fixed fraction of $a$ in the tail each contribute $\Omega(a)$ to the variation. Their count is $O_r(a^{1/(r-1)})$, so $g+L=a^{o(1)}$ and a lower median of the tail is asymptotic to $a$. The fixed index $r$ may be arbitrarily large. No uniformity in $r$ is needed.

To exclude $B=\lambda_2\le a$, use (3) in middle-interval with $\mu=(B,\nu)$. By iterated Pieri every individual site degree on type $\mu$ is at most $B$. Thus the source kernel already lies in $\operatorname{Sym}^a P_a$. Multiply by $g$ copies of the constant site vector in $\operatorname{Sym}(P_a)$. This operation is injective and commutes with simultaneous translations, hence gives $S\le T$. This avoids any additional input to exclude small $B$.

Given these preliminaries, the first positive drop of exponents in leading-rows works even when several of the largest exponents coincide. For $k_2\ge a^\xi$ pass to limits of $\log\max(1,k_i)/\log a$ for $2\le i\le r$ with $1/(r-1)<\xi/2$. At the first drop $d$ the center bound gives $M_d=O_r(1+\max(0,k_{d+1})+a^{1/(r-1)})=o(k_d)$. The fixed-rank proposition forces a contradiction. Hence $\lambda_2/a\le a^{o(1)}$, and the same estimate with arbitrary fixed $r$ now gives $M_2\le a^{o(1)}$. The middle-interval bound and the size identity imply the claimed distance estimate. The low-variation refinement in middle-interval is unnecessary for this deduction.

## 2. Middle-interval character calculation

The initial translation kernels at $\mu$ agree with Euler characteristics by the Laplacian bound. The sign of the mixed Casimir in the Laplacian is negative. For a vertical strip in rows $I$ the mixed eigenvalue is
$$
 \sum_{i\in I}(\mu_i-i)+\binom{|I|}{2}\le |I|(\mu_1-1).
$$
The diagonal term is $j(N-|\mu|+j)$, giving strict positivity for $j>0$ under the stated margin. It is essential to distribute the Euler characteristic over the outside-degree profiles before changing the differential. For the replacement differential, resolve each middle factor by its two full caps, keeping the exterior letters when extracting types.

The majorization estimate applies to individual degrees by embedding the symmetric factors in the ordered tensor products. Removing the exterior strip costs at most $a$ in the absolute deviation and padding costs at most $(g+1)z$. Thus at least $a-4aL/H$ sites lie in the middle, and at most $2aL/H$ can occur at the small resolution cap. Consequently
$$
 N-|\rho|\ \ge\ (a-4aL/H)H/4-2H(2aL/H)-aL-a
             \ \ge\ aH/4-7aL\ \ge\ B .
$$
For each further quotient, the long exact sequence uses $H^j$ at the larger cap and $H^{j+1}$ at the smaller cap. Both vanish for $j>0$. Taking middle permutation invariants is exact. The same argument at the square identifies the shared contribution as $C$. The degrees of all other constructed target profiles are positive.

The two initial regions have at least $H/2-g$ available interval starts, including the odd $H$ case. The two list rejection probabilities sum to at most $72.8/128+564/4096<3/4$. The rounding charge gives receiver load at most $(1/7+2/128)a<0.159a$. Even adding $a/3+g$ leaves the load below $a/2$. At a given final degree, the ordinary donors have identical moves, and all receivers and the distinguished donor are uniquely identified. Thus no symmetrization across different initial classes is required. At fixed list and count $k$, the recorded ranks recover the input profile and every split. The sum of the record charges is bounded by
$$
 2016c\sum_{k\ge1}k(60c)^{k-1}=\frac{2016c}{(1-60c)^2}<1.
$$
The same distribution of lists is available to all profiles, which justifies averaging after summing.

## 3. Encoding and projections in leading-rows

The source specialization at $d$ anchor columns is injective on the open set where the leading minor is invertible, by row additions. On the target the determinant contraction is polynomial and has site degree $q-w_p$. Nonanchor covectors restrict to a basis on the same open set. The determinant twist on ordinary permutations contributes exactly $\operatorname{sgn}^q$.

In the encoding, $M/T_d=O(\delta)$ and $CT=o(k_1)$ for every fixed $C$, so the deficient bound gives $C|I|T=o(aT_d)$. The regular block capacity is eventually larger than $0.98N$, while the total expected allotment coefficient is $0.92(1.01)$ and the $O(P+\log^2a)$ reserves are $o(N)$. A deficient site may begin with $F_p<0$. The later common shifts from the extra sites supply $g$ even to exceptional labels whose colors were reset to zero, giving $D_p\ge F_p+g\ge |x_p|$. The donor degrees exceed every receiver degree throughout.

In the projection step the choices can depend on the vector being tested, since all admissible choices from the common polynomial list are retained. The list simultaneously approximates the fitting event and the first two time-indicator moments. Independent exception choices and thinning preserve the required moment estimates after averaging over that list. The auxiliary group actions on assigned slots preserve ordered group assignment and realize the same type projectors as the coordinate subspaces on the symmetric power. This point permits testing a nonzero component. Cartan inclusion then transfers the conclusion to the whole original representation by orthogonality.

For (11), split $n_i(n_i+L)$ into the square and linear terms. Use $p_i'\ge 10^6(J+1)L n_i/Q$ for the first when $p_i<1$ and $p_i'\ge\gamma$ for the second. The two costs are at most $\gamma^2Q^2/(10^6(J+1))$ and $\gamma L^2Q$. The additional conditional slot variance is at most $\gamma L^2Q$. On tensor-product types the discrepancy operator dominates $\|\sigma-(1-\gamma)\chi\|^2$ because $\chi-\sigma$ occurs as a weight of the other factor. Choosing a maximal first-factor weight in a highest vector forces the first factor there to be highest by applying the simple raising operators. The actual residual slots form a subset of the tested slots, so a bad first row in the former forces one in the latter by branching. The summed bad probability is strictly smaller than the probability of the simultaneous fitting event within the exception budget.

In the branching operation, (10) creates disjoint columns for the new top strip. Colors at one position decode all old tags, and the orbit of the color monomial has precisely the refined stabilizer. Terminal classes have separate positions, giving independent invariant linear forms. The extra terminal powers are in the tensor product supplied by Pieri before restriction to individual weights. The common transfers are injective on the full permitted range. A fixed permutation of regular positions is reversible, and some listed permutation meets the adjacency bounds for every raw-weight and position orbit. Projection for all these permutations jointly therefore retains the dimension, including the terminal gain. The factor $\exp(cP\log a)$ dominates the records because $\sqrt P=o(P)$ and $g=a^{o(1)}$.

## 4. Leading types, detector and recovery

On an orbit, every off-site term of $E_{ji}E_{ij}$ returning to that orbit exchanges two tuples at equal raw weight and deficiency flag. The coefficient product is $\alpha_{pj}\alpha_{p'i}$. The sign twist does not alter the Cauchy–Schwarz bound. Compression of the bad projectors, which are positive contractions, bounds the rank lost without requiring invariance under the suffix groups. Subtracting the two suffix Casimirs gives the displayed formula for $R_i$ with the positive linear term $j-i$. The resulting error
$$
 O_d(a/\delta^3)+o(a^2T_d^2/(\delta ak_i))=o(aT_d)
$$
uses $T_d\asymp\delta k_d$ and $\delta\ge1/\log a$.

The reference-vector ratio in the test construction depends nontrivially on all $r+2$ directions used. Omitting a moved index ensures the permuted ratio uses a different set, even in rank two. The remaining determinant degrees can be filled because no direction asks for more than $N_*/r$ units. Correction at gap $j$ changes the sum of the rows by $jv_j+b't_j$, as $r\rho_j-jl_j=jv_j+b't_j$. If a correction is positive at $j>1$, then $k_j-k_{j+1}=O_d(\delta k_j)$, justifying the budget $O_d(aT_{j+1})$. The separate detector charge $G$ fits in the gap selected at $s$, including $s=d$ where it affects the final part.

For the simultaneous anchor transfer, $H/c=o(a)$ allows disjoint sets. At the isolation specialization every other summand is killed by a missing exemption in some multiplier. In the surviving term the restricted anchor covector has coefficient $-1$ on its own donors and zero on the other sets. The corrected $n$th replacement has nonzero diagonal $u_{p_n}(w'-n+1)$ since $w'\ge H\ge n$, and every other term lowers the weight at that donor. The product is therefore injective, including on the direct sum of initial weights. The specialization gives a nonzero minor over the field of the outside columns even after setting the leading columns on $I$ to zero inside the contraction.

The total effective degree is $\sum_i(A_i-q)-dQ'$ before paying for the leading polynomials, detector and reserve. Subtracting these charges and the free type gives (16). Its margin covers the deficient pairs before greedy filling. At the specialization used for the residual multiplier, every wedge contains at most one deficient direction, so its leading minor is generically nonzero even at that specialization. Squared minors and the common anchor wedges preclude cancellation.

The first transverse extraction forces the exact $J_0$ and sets the corresponding leading columns to zero only in the contraction map. At an anchor the bound used here is $e+H\ge U_0+V_0\ge4T+V_0$. Invert the rank-$s$ tests over the fraction field before reducing. This gives a polynomial identity with the detector variable free. Reduction then isolates $I$, and the second transverse extraction commutes with that reduction. The remaining tag, rank-$d$ test and transfer inverses use only columns outside $I$ plus free auxiliary variables. The residual multiplier has nonzero constant term in the truncated variables. Once it is canceled, the degree below $U_0$ makes the recovered congruence an identity. The earlier corrections can now be inverted jointly. I found no need to divide by a possibly nilpotent quantity at any step.

## 5. Additional tests

Run the companion scripts with Python 3.10 or later and assertions enabled.

* [Anchor test](review_anchor.py) and [output](review_anchor.txt). The test uses a semistandard tableau basis on exterior columns and evaluates simultaneous coefficient substitutions directly by multilinearity of determinants. It sets the deficient leading columns to zero inside the contraction and uses all disjoint donor choices. The six evaluation matrices had full column ranks $50,52,24,112,72,16$ modulo $10^9+7$, certifying rational rank on these instances. These include repeated donor coefficients and more than one donor per anchor.
* [Three-letter translation test](review_middle.py) and [output](review_middle.txt). Fraction-free elimination computes the joint kernel of three translations and two simple raising operators. A separate Weyl alternating sum computes the Euler multiplicity. All 161 full-cap kernels and 1,234 decompositions agreed with the corresponding Euler sums. For all 17,151 profiles satisfying the individual resolution margin the profile Euler sum agreed with its kernel, including 739 positive cases with a nonconstant spectator. Among profiles outside the sufficient test, 4,835 disagreed. This gives a control for the importance of the vanishing argument.

All seven earlier scripts in leading-rows and middle-interval also reproduced their recorded outputs byte for byte, and both SHA-256 manifests matched. The checks test individual formulas and small examples. They give no onset for the asymptotic arguments.
