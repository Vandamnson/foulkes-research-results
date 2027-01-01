# Merging two signed degrees when the gap is at least two

Use the hypotheses and notation of [the sparse occupation argument](../sparse-excess-channel/Proof.md#1-statement), including (1), (2), with $g\ge2$. We treat the second branch of the alternative there. In fact the upper bound on the occupations $K_p$ in that alternative is unnecessary on this branch.

## 1. Two classes of sites

Start with a harmonic highest space satisfying its two concentration conditions, of dimension at least $S/4$, with up to $a^{.47}$ originally ordered sites. Apply [the differentiation lemma](Donors.md) with $k_0=\lfloor a^{.17}\rfloor,\ L\sim a^{.40},\ T=a^{.437}$. Derivatives may use originally ordered sites. Each chosen subset leaves the character on the unchosen sites outside the originally ordered set, which is all that is required.

Write $k\in[.001 k_0,k_0]$ for the number of chosen donors, $D=kL\asymp a^{.57}$ for the total loss, $d=c-b$. Use [the quadratic transfer](QuadraticTransfer.md) with $u=1,\ v=a^{.22}$ and $m=\lfloor k(L-v)/2\rfloor$. The remaining margin condition there follows from $k\le a^{.17}$ and $w=a^{o(1)}$. Take a coefficient of largest rank, at logarithmic cost $O(k^2\log a)$, and balance its residual signed surplus as in §5 of that lemma. Thus $r=D-2m=O(a^{.39})$ ordered sites have signed degree $d+1$, and $m$ receivers have degree $d+2$. All other sites have degree $d$. Apart from the $r$ residual sites and at most $a^{.47}+k$ ordered sites of degree $d$, the two classes of receivers and ordinary sites separately have character $\epsilon$.

We have a harmonic highest space of dimension at least
$\exp(-2a^{.51})S$, of types $\omega,\nu'$, where
$$
 \nu'_{<j}=\nu_{<j},\qquad
 \nu_j-D\le\nu'_j\le\nu_j-(1-a^{-.005})D,\qquad
 \nu_{>j}/\nu'_{>j}\ \text{is horizontal}.
$$
In particular there has been no relaxation of harmonicity so far.

## 2. The leading deficit bound

Let $s_0=\lceil a^{.48}\rceil,\ B=a^{.54}$. Before any other changes choose $s_0$ disjoint pairs of an unordered receiver and an unordered ordinary site. Move one signed unit from the former to the latter by the rational site transfer. This is injective since the gap is two. It preserves all row and harmonic conditions and yields $2s_0$ more ordered sites at $d+1$. The two other degree classes each still have $\gg s_0$ unordered sites.

For an orthonormal monomial put $x_p=\sum_{i\le h}x_{ip}$ for the total old leading deficit degree at site $p$. Append at each site of degree $d,d+2$ a two-state record with unit amplitude vector
$$
             (\cos\theta(x_p),\sin\theta(x_p))
$$
where $\theta=0$ through $B/4$, equals $\pi/2$ from $B/2$ on, and interpolates linearly. Call a site marked in state two. The product isometry leaves all row weights unchanged. All internal old leading raises commute with it, as do the negative raises, low raises internal to the low letters, and low-low contractions. For the raises from $Z$ to $X$, changing one leading exponent by one changes the full vector of record amplitudes by $O(B^{-1})$. Factoring the commutator through the low derivative column and high multiplication row as in [the placement estimate](../sparse-excess-channel/Labels.md#1-a-uniform-choice-among-eligible-sites) gives
$$
                         M_{X,Z}\le a^{2+o(1)}B^{-2}
                                      =a^{.92+o(1)}                  \tag{1}
$$
in expectation on unit vectors. The low derivatives do not affect the records, and the derivative column bound includes the sum in squares over low letters.

Retain all records in the orthogonal direct sum, each with at most $4|\omega|/B\le a^{.46+o(1)}$ marks, hence at most $\exp(a^{.47})$ different records. In each record include all marked and previously ordered sites in the ordered set. Enlarge it deterministically to include $s_0$ sites each at $d,d+2$, along with all $2s_0+r$ sites at $d+1$. The two remaining classes still have their respective characters. At every unmarked unordered site $x_p\le B/2$.

Spread occupations separately within each ordered signed-degree class by the compact groups of [the two-site occupation argument](../site-occupation-bounds/Proof.md#4-a-two-site-calculation). Use the direct product over records and classes on the orthogonal direct sum. All these actions commute with all row and contraction operators. The averaged density of the normalized space projector has diagonal blocks on which the pair estimate there applies, with arbitrary other spectators. In each block of nonzero trace, after normalizing that block, the $p$-th moment bound gives
$$
       O_p(1)s_0 ((1+M/s_0)/B)^p
$$
for the probability that some ordered site has $K_l>B$, where $M\le a^{1+o(1)}$ is total degree. This bound is uniform since the three group sizes are comparable to $s_0$, and the ratio is at most $a^{-.02+o(1)}$. Averaging the blocks and choosing $p$ large enough gives some translate with normalized trace of the bad $x_l>B$ projection below $a^{-110}$, since unordered sites are unchanged. Take the spectral subspace of the compressed bad projection at eigenvalues $\le a^{-100}$, retaining at least half the dimension.

Finally project to $x_l\le B$ at all sites. This retains dimension and all exact equations listed above, since the cutoff uses only the total $X$-degree at each site. It changes (1) by negligible error by its $a^{-50}$ discarded norm, polynomially many low letters, and degree bounds. The dimension estimates and (1) concern the whole direct sum. We need no uniform bound in a fixed record.

## 3. Joining the classes and adding new letters

Attach each site's role $s=2,1,0$ for signed degree $d,d+1,d+2$, respectively, as a separate index permitting arbitrary degrees in the old variables. In each record, on the unordered sites take the normalized sum of all placements of the two classes with their respective variables transported, multiplying by the character of the transporting permutation. The result is well-defined because the input already has that character on each stabilizer. This is an isometry since different placements have different role indices. It intertwines all row operators and low contractions, and gives the required character on the union if the role indices are permuted with the sites.

Introduce $g$ new deficit letters $z_1,\ldots,z_g$ and write $q$ for their total degree minus $g-2$. The following one-site map uses the laws of [the deficit isometry](../sparse-excess-channel/XChannelSharp.md#2-laws-for-the-number-of-lowered-letters) with $P=a^{-.45},\ p=hP,\ T_0=a^{.001}$ (there called $T$), and $\Delta=10000(h+g)$. We use only the $X$ part, with no initial change in $y$. The allowed role space is the span of $s=0,2$ on unordered sites, or the fixed role at an ordered site. All exponents refer to normalized monomials.

Choose $i$ uniformly to lower $X_i$ by $b'$ with the law (4) there at occupation $x_i$. As there, a positive choice has squared amplitude $p_{b'}(x_i)/h$, and the zero choices are combined into one branch with squared amplitude $\sum_i p_0(x_i)/h$. For $x>B+2$ use just the zero choice.

* At zero set $q=s$, leaving $y$ unchanged, and use the vector $|(g-2+s)e_g\rangle$ on new letters for $s=0,1$. For $s=2$ use $\sum_i\sqrt{\pi_i}|g e_i\rangle$, indexed here by new letters, with
$$
         \pi_i=\frac{a-2m/g-\mathbf1_{i=g}\,m(g-2)}{g(a-m)}.
$$
These are positive eventually and sum to one. They give exactly the mean $a-2m/g$ on each letter if there were $m$ receivers and $a-m$ ordinary sites and all choices were zero.

* At $b'=1$ take $q=1000(i-1)+9+4s$ or this value plus two, equally weighted. Increase the $y$ occupation by $q-s-1$, and use the phases of [the two-branch construction](../diffuse-channel/Operators.md#3-lowering-the-leading-deficit-letters) to make the compression of $\partial_y$ exact. Indeed the two shifted derivative lengths average to at least the required length, and their difference is less than one, so the two phases can be fixed recursively for $y$-occupations at least one.

* At positive Poisson choices use $q=s+b'$, leaving $y$ unchanged and using no phase.

For both positive choices use the single new monomial $|(g-2+q)e_g\rangle$. Each branch ends at signed degree $d+g$. In fact on any site the allowed $q$'s decode the role and the entire nonzero choice. The small choices have residues $9,11,\ldots,19$, and the Poisson choices have residues in $92,\ldots,94$ or $108,\ldots,110$ modulo 1000. The separation by $\Delta$ in the Poisson law distinguishes the coordinate and Poisson index. All allowed $q$'s avoid residues $30,\ldots,90$ and are nonnegative. Within the two unordered roles $s=0,2$ there are **no adjacent $q$'s**, including between roles. The same assertion holds on each ordered site with its fixed role. Hence this is an isometry erasing the role with disjoint monomial supports. In particular it preserves the character after joining the classes.

## 4. Bounds before labelling

Put $A=(z_1,\ldots,z_g,X_1,\ldots,X_h)$. The estimates of XChannelSharp §§4–6 simplify here. We give the details of the changes. All estimates are on unit vectors, including those in the direct sum over records.

The $X_i$ loss has conditional mean $P\omega_i+o(1)$ and variance at most $a^{.64+o(1)}$ by (4) there, using the unchanged $\omega$ weights through §2. The total expectation of new and $y$ degrees added over the zero choices, counting absolute deviations coordinatewise, is at most $a^{.55+o(1)}$ by the same law. One may couple to independent baseline samples for the zero choices even at sites choosing $b'>0$. The effect of the $r+2s_0$ intermediate roles on the baseline means is $O(g(r+2s_0))$. The replacement of $2m$ by $D$ costs $r/g$ per coordinate. The baseline variances are at most $ag^2$.

Independence of the local samples on input monomials and disjoint output supports justify Chebyshev and Markov over mixtures. Thus except for squared norm $o(1)$,
$$
 .5aP\le\omega_i-w(X_i)\le1.5aP,\quad
 w(z_i)=a-D/g+o(D/g),\quad w(y)=\nu_j-D+o(D/g).
$$
For $u_l=q_l+g-2$ the new degree at site $l$, the conditional bounds also give $\mathbb E u_l\le a^{o(1)}(1+P x_l)$ and $\sum_l\mathbb E u_l^2\le a^{1+o(1)}$.

Compress single-site operators through the map of §3. Old $X_i$ annihilation and off-diagonal $X_i\partial_{X_j}$ have the first two multipliers of XChannelSharp (7), namely $1-P/2+O(\Delta P/T_0)$ and $1-P+O(\Delta P/T_0)$, respectively. Indeed transitions preserving $q$ preserve the entire choice and role, and the phases at fixed choice depend only on $y$, so the proof there applies verbatim. Annihilation and creation on $y$ compress exactly, also on the two-role domain. A root from old letters to new letters compresses to zero by the absence of adjacent $q$'s. Internal off-diagonal roots in $z$ also compress to zero, since within a fixed $q$ no pair of monomials is joined by one such transfer, using $g\ge2$ for the zero choice at $s=2$. These assertions use the joint isometry on both roles, so they hold after joining the classes as well.

The sum-of-squares identity of [the local norm calculation](../diffuse-channel/Operators.md#1-compression-and-a-useful-norm-identity) now gives
$$
 M_A\le a^{1.098+o(1)},\qquad M_{A,Z}\le a^{1.54+o(1)},\qquad
 M_{Y_{<j},\{y\}}\le a^{.554+o(1)},\qquad M_{\{y\},W}\le a^{.551+o(1)} .
$$

Indeed old internal $X$-roots have compressed squared error at most $a^{2+o(1)}(\Delta P/T_0)^2$, in addition to the $a^{1+o(1)}$ contribution of the original roots by highest weights and commutation. Discarded cost per site is at most $O(P)(x_i+1)x_j$ for $X_i\partial_{X_j}$, by comparing the actual squared norm against the compressed one as in XChannelSharp §6. Its sum is at most $a^{1+o(1)}PB$. Transfers from $X$ to new letters cost at most $a^{o(1)}\sum_l(\mathbb E u_l+1)x_l\le a^{1+o(1)}(1+PB)$ in squares and the reverse follows by commutation. New internal roots cost at most $a^{o(1)}\sum_l\mathbb E(u_l+1)^2$. For transfers from $Z$ the original compressed term uses (1), the multiplier error uses the same derivative-column bound as for $X$, and discarded costs are at most $a^{o(1)}B|\omega|$ by the maximum local leading occupation.

Both negative root sums compress to their old zero raises. The discarded squared cost for each of $\partial_y,y$ on one site is the expected $y$-increment there, a diagonal form bounded by $O(h^2 P T_0)$ since the unit branch requires $x_i\le2T_0$. This works for all old $y$-occupations without a cutoff. Multiply by $|\nu|+ja$ for the earlier raises and $|\nu|$ for the raises from $W$. This proves all four bounds. The earlier highest conditions, $W$-to-earlier raises, low highest conditions and low-low contractions are still exact.

## 5. Counting and restoration

Apply [the label construction](../sparse-excess-channel/Labels.md) with $q=\sum_i w_l(z_i)-(g-2)$ at each site in place of the offset there. Its proof uses only the nonnegative $q$, the forbidden residues, and the bound on $q$ on light sites, all still valid. In particular $q'\!-\!q$ is the actual total new-degree increase. The resulting dimension is multiplied by at least $\exp(a^{.525})$.

Permute each record's $s=4s_0+r\le a^{.49}$ ordered sites first, with the same site action and row conditions on each resulting copy. We have (5) and (6) of [the projection argument](../sparse-excess-channel/Proof.md#3-projection-with-a-power-margin) with $D=kL\asymp a^{.57}$ and the unchanged low excess type $\nu'_{>j}$ in place of $\nu_{>j}$. In the projection argument there, $\nu'_{>j}\subseteq\nu_{>j}$ only improves the lower gap for $y$. All upper margins are measured against the original $\alpha,\beta$. Keep whole site types with a good witness, retaining at least half the rank, then take a largest record projection at logarithmic cost at most $a^{.47}$. No spectral estimate is needed within that individual record. The low equations and the set of retained site types persist there.

The same counting argument gives some $\rho,\tau$ as in (7) there. The height of the low excess difference against the original $\nu_{>j}$ increases by at most one because $\nu_{>j}/\nu'_{>j}$ is horizontal. Apply [ordered-site interpolation](../ordered-site-interpolation/Proof.md#1-the-comparison) with $\kappa=.49,\ \eta=.003,\ H=500$, feasible by the margins $.2aP,.6D$ which exceed $a^{.508}$ eventually. The logarithmic cost is at most $a^{.502}$. The hypotheses of [the smaller restoration estimate](../sparse-excess-channel/Restoration.md#1-hypotheses) still hold, since the combined heights are at most $a^{.005}$, and both differences still have size exceeding $a^{.55}$. This gives, with fixed factors absorbed,
$$
                     T\ge \exp(a^{.525}-a^{.515})S
                          \ge \exp(a^{.52})S .
$$
Together with [the sparse case](../sparse-excess-channel/Proof.md) this excludes a violation eventually in (1), (2) at every gap $g\ge2$.
