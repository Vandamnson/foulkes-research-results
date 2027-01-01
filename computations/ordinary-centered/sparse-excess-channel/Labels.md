# Adding choices on a light subset

We use the high deficit alphabet $A=X^+$ of [the local construction](XChannelSharp.md), consisting of $h$ old letters and $g$ new ones $z_i$. Let $u$ count the total $A$-degree at a site, and let $q$ be the total new degree there minus $g-1$. The local construction gives $q\ge0$ with residues $30,\ldots,90$ modulo $1000$ absent. All total degrees sum to at most $a^{1+o(1)}$. At least $a-o(a)$ sites form a single permutation class with character $\epsilon$. On the remaining sites make no change. Assume $h\ge500$.

We construct at least $\exp(a^{.525})$ orthogonal copies of the space, with the same signed degrees and character. The following properties hold on their direct sum.

* The low highest, low contraction, earlier excess highest and $W$-to-earlier equations still hold.
* The total change of letter weights in either alphabet is $O(a^{.534})$.
* The four squared-norm bounds in [the main proof](Proof.md) still hold up to factors $a^{o(1)}$.

## 1. A uniform choice among eligible sites

Let $s_1=\lfloor a^{.525}\rfloor,\ B_0=\lfloor a^{.002}\rfloor$. For each monomial, among the sites of the permutation class declare those with $u\le B_0$ eligible. Their number $N$ is at least $a-o(a)$ by the total degree bound. First put a uniform superposition over all placements of $s_1$ distinct labels at eligible sites in a separate register. Thus each placement has amplitude $(N(N-1)\cdots(N-s_1+1))^{-1/2}$ on that monomial and an ineligible placement has zero amplitude. This defines an isometry $P$.

Every single-letter addition in $A$ changes the vector of placement amplitudes in Euclidean norm by at most $C\sqrt{s_1/a}$. Indeed at most one site changes eligibility. If a site is lost then the inner product of the two unit vectors is $\sqrt{1-s_1/N}$, and the reverse change has the same estimate.

The isometry commutes with internal $A$ roots and all negative roots. For the raises $E_{il}$ from low letters $l$ of $Z$ to $i$ in $A$, the sum of squared norms of the commutators on unit vectors is at most
$$
                             a^{1.525+o(1)}.                         \tag{1}
$$
To see this for each $i$, factor the difference through the column of derivatives indexed by site and $l$, then the diagonal vector difference between placement amplitudes before and after adding letter $i$ at the specified site, then the row of multiplications by letter $i$ indexed by site. The low derivatives do not affect eligibility. The two outer operators have norms at most $a^{.5+o(1)}$ by total degree and the adjoint test of [Operators, Section 1](../diffuse-channel/Operators.md#1-compression-and-a-useful-norm-identity). This proves (1) including the sum over the subpower number of $i$. All estimates take place on degrees at most the total degree bound plus a constant.

## 2. Encoding the placement

Use $250$ pairs of shifts on the first $500$ old letters,
$$
                  (L i,L(R-i)),\qquad
        L=\lceil a^{.004}\rceil,\quad R=\lfloor a^{.003}\rfloor,
                       \qquad 0\le i\le R
$$
with independent choices for the pairs. Each label has total shift $E=250LR$. Fix any subset of $s_1$ of the $(R+1)^{250}$ labels. On each labelled site add its shifts in the normalized monomial basis. Also raise $q$ to one of
$$
                         q'=1000(q+2)+50\pm5
$$
by increasing the exponent of $z_1$. Add $E+q'-q$ to the exponent of $y$. This keeps the signed degree fixed. At an eligible site all increases are $O(a^{.007})$, in particular bounded by $a^{.009}$ eventually. Use the two amplitudes of magnitude $1/\sqrt2$ with phases as in [the two-branch construction](../diffuse-channel/Operators.md#3-lowering-the-leading-deficit-letters), depending on $q$ and the $y$ exponent. For $y$ exponent $t\ge1$, the square roots $\sqrt{t+E+q'-q}$ in the two branches have difference $o(1)$ and sum at least $2\sqrt t$. Thus the compressed derivative is exactly $\partial_y$, and its discarded squared norm on a monomial is the mean shift, as is that of multiplication by $y$. These discarded forms are diagonal.

The output determines the placement, all labels, the branch and the input. In particular $q'$ reads the old $q$ and the branch. The old $X$ letters had degrees at most $B_0$, and distinct labels differ in at least one of those coordinates by at least $L$. Thus we may erase the placement register isometrically. The unsigned uniform choice is equivariant under permutation of the class, so the character is preserved. Different sets of labels have disjoint images. Even after one row operation the labelled positions are distinguished by their residues, and the labels are still read by separated intervals. We use this last observation for orthogonality between different placements or label sets in root estimates. With a fixed placement the two branches on a site are used coherently.

There are
$$
                      \binom{(R+1)^{250}}{s_1}\ge \exp(a^{.525})
$$
choices. The total changes to the weights are bounded by $O(s_1 a^{.009})$. All untouched equations in the statement follow because the construction acts only on $A$ and $y$. In particular eligibility is independent of the low letters.

## 3. Errors from the shifts

The marginal probability of a given site being labelled is at most $2s_1/a$ on every monomial. Hence the expectation of any sum of degrees on the labelled sites, before the shifts, is at most $a^{.525+o(1)}$ even on a superposition. For the earlier excess raises from $y$ and the raises from $W$ into $y$, compression under the shifts is exact. The placement register may be used in computing these norms by the separation above. For a fixed placement, terms discarded at distinct sites are orthogonal. For the former roots their total squared norm is bounded by
$$
        O(a^{.009})\left(j s_1+\frac{2s_1}a|\nu|\right)
                                \le a^{.537+o(1)} .
$$
For the latter the same bound holds with just the $W$ degree in place of the parentheses' degree term and no $j s_1$ term. These inequalities also hold at a cutoff by using the full total degree bound on the corresponding letters.

For internal $A$ roots and raises from $Z$, compare the new sum over unlabelled sites to the previous full sum by subtracting its labelled terms. All unaffected terms commute with the shifts at fixed placement. Before and after the shifts the internal labelled terms have total squared norm bounded by
$$
                             a^{o(1)}s_1^2 a^{.018}=a^{1.068+o(1)}
$$
by Cauchy–Schwarz, since leading degrees on the labelled sites are at most $O(a^{.009})$. For the raises from $Z$ the same inequality over sites, summing the derivative squares over $Z$ first, gives the bound
$$
               a^{o(1)}s_1 a^{.009}\frac{2s_1}a |\omega|
                                       \le a^{1.059+o(1)}.
$$
For fixed placement these comparisons require only the input support at eligible sites. Operators on unlabelled sites preserve that support. Together with (1) and the original estimates this proves the asserted bounds on the direct sum. $\square$
