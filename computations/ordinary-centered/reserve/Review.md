# Internal review and scope

14 December 2026. Questions and checks for independent mathematical review.

## Where the maps are defined

1. In the mixed convention $X$ records deficits and $Y$ records excesses. The mixed highest weight has positive label $(b^d,\rho)$ in the target. The row $b$ is repeated $d=b-a$ times. The permutation twist is $\operatorname{sgn}^b$ on **both** sides. The identification of the contraction kernel with an orthogonal complement takes place in each bidegree. The dimension calculation uses the disjoint-support condition $d+\ell(\rho)+\ell(\delta)\le b$.
2. For (4), fixing the scalar generator to one is valid only with outer degree held fixed. If there are no degree-one generators left in the slice, the count of marked factors can still be less than the original outer degree. For scalar deficits and excesses of size $c\le b$ with $a\ge3$ and even $b$, the exact source counts partitions of $c$ with parts **between two and $a$**. This follows by (26) of [Corrections.md](../dual-count/Corrections.md) in one letter at width $b$. Its generating function is $(1-z)\prod_{i=1}^a(1-z^i)^{-1}$. The profile upper bound counts partitions with all parts at least two and **length** at most $a$. The upper bound is strict in eight entries of the scalar grid. For example at $(a,b,c)=(5,6,6)$ the source is three and the upper bound four.
3. In the determinant replacement (7), it is the number of occurrences in the product of reserve determinants that matters. Different occurrences may use overlapping column sets or be equal. Each individual replacement has disjoint marked and reserve columns. The recovery sets unmarked $X$ to zero before any passage to the quotient. It need not preserve the incidence equations. Restriction to incidence takes place separately at generic positive inputs.
4. For (9) the derivative transfers one unit of $U$ degree in the direction opposite the change of $X$ degree. Averaging over *all* permutations would lose the fixed sites. Further averaging is only over permutations fixing the two distinguished sites. The $d=1$ calculation checks two copies directly on incidence at $\lambda=(15,10^6,8,7)$ for $a=9,b=10$. The two-by-two evaluation determinant is $-635470619702840820080640$. The exact ordinary coefficients are $S=1$ and $T=7$. Only the stabilizer averages are checked at $d=2$.
5. In Compression, replacements have to avoid retained degrees for the Pieri count and to preserve a consecutive pair of multiplicity one. The accounting divides by the maximum number of origins of a single profile. It does not assume a simultaneous independent choice for all origins.

## Uniformity in Theorem C

* The total rank $P_0$ can be much larger than the active rank $R$. The Weyl dimension bound is used only for the active groups. Extending alphabets preserves the multiplicities of the selected labels by specialization. The final dominance and incidence tests use the **full** rank.
* The first arguments in the two alphabets are tied to one another in (21). Using equality of every exponent mean with its target would contradict (22). Only the first or tied arguments can carry the error. The aggregate error is controlled by the mean number of shifted factors.
* Comparing entropy gains requires (24a). The rough factors $\exp(O(R))$ in the moment estimates can be larger than $1/\epsilon$. The estimate for the log weight uses Jensen on the distribution with probabilities $w/F$. The count bound for $T_v<l^2$ uses $100^{-l/(3\log l)}2^R l^2=o(1)$, valid even at the endpoint $R=l/\log l$.
* The Chebyshev step controls weights, while the exponential tail estimate and Weyl dimension bound delete whole irreducible copies whose **highest** weights would be too large. The subsequent pigeonhole step fixes two highest labels and two site counts. It does not fix a whole degree profile.
* The shift $g$ is one or two. In the determinant average the powers $d-g$ and $d+g$ are both even. Both groups have the same rounded count and together contribute determinant exponent twice that count. The new small degrees and the high degrees can be distinguished before the last sites are added.
* At the last step the $J_0$ new $Y$ degrees are all distinct and exceed the previous cutoff. This gives an actual tensor product decomposition before restriction, so the Pieri choices are simultaneous. The inequalities $J_0^2=o(E)$ and $D_0/T_v\gg \epsilon l^2$ use the full allowed error in (16a). The total support of the negative variables remains $o(b)$.

## Remaining obstruction

The three lower bounds in Profiles cannot automatically be added. In the scalar test the triples $(b,c)=(6,5),(6,6),(8,8)$ give maxima $1,2,5$ against sources $2,3,6$. The actual targets are $3,4,12$. None is a counterexample. The kernel polynomial in Restriction establishes failure of a sufficient tool outside its stated range, and has no claimed lift to a Foulkes obstruction.

## Three boxes per row

The earlier family with $b=4s$ and deviations $\rho=\delta=(3^s)$ is now covered for all sufficiently large $s$ at fixed gap. For instance at gap two and $s\ge4$, $b\ge3s+4$ and Theorem E applies. The argument using only (3) of Reserve would require at least $2(d+s+s)-1$ sites even for the shortest contributing profile. This is where the new restriction criterion (31) matters.

There are three distinct checks to make in Theorem E.

1. The involutions on both alphabets cancel the outer parity change because the inner degrees are equal. One must apply them before reducing to three variables each. The source upper bound becomes multiplicity-free **at fixed profile**, with potentially several profiles giving the same label.
2. Equation (31) separates a full first column and preserves at least one occurrence of each marked index in the remaining tensor. The disjoint pivot sets apply to those two factors independently by naturality of the Schur inclusion. The test with cubes of minors treats only the case of a rectangular negative label, at length two.
3. The polynomial of degree $D$ used in (32) is evaluated on $D$ pure powers of degree $d$. Its polarization with any two inputs equal to the same pure power is zero because $2d>D$. General inputs need not have this vanishing. The resulting independence is stronger than linear independence of the individual coefficients and is needed for the degree-$2h$ products. The marked polynomials in (32) are symmetric on the marked set and the other sites separately. Multiplication by the reserve invariant takes place on unmarked sites only.

### Independent source computation

For $|\lambda_i-b|\le3$, complement $\lambda$ in $((b+3)^a)$ and transpose the complement to get a shape $\nu$ of size $3a$ in six rows. The complement gives a determinant twist by $b+3$ and site weight three. Therefore the permutation character after complementing is $\operatorname{sgn}^{b+3}$. The Schur involution changes $h_3$ to $e_3$ and exchanges the outer symmetric and exterior powers since three is odd. The source is
\[
    [s_\nu] h_a[e_3]\quad (b\text{ even}),\qquad
    [s_\nu] e_a[e_3]\quad (b\text{ odd}).
\]
The six-variable calculation counts multisets or subsets of the twenty squarefree triples and extracts by the Weyl alternant. The 1,155 examples consist of 1,029 at even $b$ and 126 at odd $b$. At $a=5,7$ all 252 values across the two parities were also computed by the ordinary correction formula (18) in [Corrections.md](../dual-count/Corrections.md). The upper bound in (29) is strict in 23 even-$b$ examples outside the equality range.

## Checking the full-height construction

The family $b=2s+2$, $a=2s$, $\rho=\delta=(3^s)$ falls outside (31). It is handled independently in [Full-height.md](Full-height.md). For the source, the differential at $e_{123}+e_{456}$ spans two pure and eighteen mixed directions. This gives the upper bound one. The trace of the square of the contraction acts on six dual basis vectors, three with each sign, giving a nonzero quartic.

For the target, the exterior product in (36) has $2km=n-1$ slots. Its ratio by $\phi_w$ is polynomial because at least two coordinates of $\phi_w$ are coprime independent linear forms. The calculation uses a quotient $V\to E$ and a lower triangular stabilizer. The functional belongs to the dual representation. Taking its negative lowest weight gives the claimed highest weight in the original representation. The degree also agrees,
\[
                 me+n-e=(2m-1)(2k+1).
\]
The nonvanishing example must include at least one kernel vector per exterior block to leave the prescribed quotient projection unchanged. This is why $n-e\ge m$ occurs. The smaller construction at $k=1$ really does miss $s=2$, where the smaller coefficient is zero. The construction actually used at $k=2$ has no such exception and the direct original coefficients at $s=2$ are one and two.

The gap between Theorems E and F still includes, for example, $d=2$, $a=2s+2$, $b=2s+4$, and deviations $\rho=\delta=(3^s)$ when $s>0$. Here the transpose of the complementary source has label $((s+2)^3,s^3)$. The corresponding target needs $((s+4)^3,(s+2)^3,2^{2s+1})$. Squaring the single vector in (35) gives six equal leading parts, so the previous proof does not address this family. This is one of several outstanding ranges of the ordinary conjecture.

