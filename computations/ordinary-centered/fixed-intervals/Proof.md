# The ordinary comparison on every fixed interval about the rectangle

Research draft of 26 December 2026, developed with OpenAI Codex. The arguments here and the earlier project results used below await independent mathematical review and formal verification. Work in characteristic zero.

## 1. Statement

For $1\le a\le b$ and $\lambda\vdash ab$ let
$$
       S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Pad with zeros through row $a$. A longer partition has $S=0$ by Pieri.

**Theorem.** Fix nonnegative integers $r,L,K$. There are $\eta>0$ and $a_0$ depending only on these integers such that
$$
       \boxed{\quad a\ge a_0,\qquad
                \sum_{i=1}^{a-r}\operatorname{dist}(\lambda_i,[b-L,b+K])
                               \le\eta a\quad\Longrightarrow\quad S\le T .\quad}
$$
The constants are nonexplicit. There is no further condition on $b-a$ or the last $r$ rows. In particular for any fixed $C$ the comparison holds for all sufficiently large $a$ whenever all but a fixed number of final rows have length within $C$ of $b$. Arbitrarily many rows may go outside the interval subject to the displayed total cost.

The unrestricted conjecture remains open here. The argument does not give uniform constants as the width or the number of excluded rows grows.

**Method.** At even consecutive powers use an explicit linear map between multiplicity spaces. Its kernel, when nonzero, forces a limiting exterior vector whose lowest component is decomposable. That restriction gives enough control of the stabilizer to find a regular target moment, and then the target multiplicity is asymptotically larger. We only need this second comparison on sequences on which the map has a kernel.

## 2. Limiting parameters

Suppose the theorem fails. Then there is a sequence with $a\to\infty$, displayed cost $o(a)$ and $S>T$. By the [two-short-row reduction](../two-short/Proof.md#1-result) we may take
$$
            b=a+1\ {\rm even},\qquad \delta=\lambda_a\le2
$$
and the cost is still $o(a)$ when counted through row $a-1$. Raise the lower reference from $b-L$ by one whenever the fraction of these positions strictly above it tends to one. Pass to subsequences to take limits. Each such rise costs $o(a)$. The [lower edge two](../tail-transfer/Proof.md#1-results) excludes reaching $b-2$ or starting higher. Write the stopping reference as $p=b-m$ with $3\le m\le L$.

Let $\alpha,\beta$ be the decreasing lists of positive excesses and deficits from $p$ among these $a-1$ positions. Write $\Gamma=\alpha'=(\gamma,\sigma)$ where $\gamma$ consists of the $k$ initial columns of positive limiting proportion. These limits exist after passage to a subsequence since the total beyond column $m+K$ is $o(a)$. We have
$$
 \begin{aligned}
     E&=|\beta|=o(a),\quad H=|\sigma|=o(a),\quad
                      |\Gamma|=ma+p-\delta+E ,\\
     &\gamma/a\longrightarrow\tau,\qquad 1>\tau_1\ge\cdots\ge\tau_k>0,
                       \qquad \sum_j\tau_j=m+1 .
 \end{aligned}                                                               \tag{1}
$$
In particular $k\ge m+4$ by the [upper edge three](../exterior-minors/Proof.md#1-results), since otherwise the excess above $b+3$ is sublinear.

Use $U=\mathbb C^k$ and let $V,W$ have dimensions $\ell(\sigma),\ell(\beta)$. Write $Z=\mathbb C X\oplus W$, $F=\langle Y,X\rangle$, $\kappa=(p-\delta,\beta)$. The [signed model and transfer](../exterior-minors/Proof.md#2-shifting-the-site-sizes) use row space $U\oplus V$, of dimension $q$, and old and new core spaces $Z,F\oplus W$. The site generators in size $i$ are
$$
     \operatorname{Sym}^{i-m} Z\otimes\bigwedge^i(U\oplus V),\qquad
     \operatorname{Sym}^{i-m+1}(F\oplus W)\otimes\bigwedge^i(U\oplus V),
                     \qquad\text{parity }i-m\bmod2 .
$$
Omit negative degrees. Use the free supercommutative algebras with $a,b$ factors respectively. Impose joint kernels of $B_j^C=\partial_C\otimes\iota_j$ acting as odd derivations for all core letters and row indices. Take highest labels $\Gamma$ on both row spaces and $\kappa,(p,\kappa)$ on the cores. The length conditions hold since $\delta<p$ eventually and $\ell(\alpha)+\ell(\beta)\le a-1$. These spaces have dimensions $S,T$.

Call sites with no $V,W$ letters pure. On the source, pure commuting sites have sizes in
$$
                       \mathcal I=\{m,m+2,m+4,\ldots\}\cap[0,k] .
$$
All other sites cost $o(a)$ in count and total letters. Indeed at most $E+H$ sites use later letters, each such site of size $i$ has $i\le k+v$ with $v$ later row letters, and the pure exterior generators form a fixed finite list. The pure commuting sites thus have average $i-m$ tending to one. Uniformly in any used multidegree, the number of pure sites at size $m$ is at least $a/2-o(a)$, and the number of pure commuting sites above $m$ is at least $a/(k-m)-o(a)$.

## 3. What a kernel forces

For a row volume $\Omega$ use the map
$$
         f\longmapsto \Pi_{(p,\kappa)} B_1^Y\cdots B_q^Y
               \big((Y^{q-m+1}\otimes\Omega)\,\Phi(f)\big),                 \tag{2}
$$
where $\Phi$ multiplies each old core by $Y$ and $\Pi$ projects to the indicated core type. The [map calculation](../exterior-minors/Proof.md#2-shifting-the-site-sizes) uses only the indicated core degrees and parities. The volume cancels the row determinant, the odd equations hold by anticommutation, and the inserted $Y$ count after contraction is $p$. This is a map into the target. As $S>T$ take a nonzero $f$ in its kernel.

Fix a nonzero piece by full input sizes. Extract outputs with exactly $m+2$ factors of size $m-1$. If $s$ old factors are hit, the added site ends at size $s$ with core $Y^{s-m+1}$, and $s\ge m+2$. All $m+2$ small output factors come from old size-$m$ factors. Keep the added site distinguished at $s=m+2$. For any $(m+2)$-subset of row indices there and any list of $m+2$ distinct $(m-1)$-subsets at the extracted factors, the remaining coefficient after stripping the old $Y$ insertions is, up to a nonzero constant, the corresponding minor differential on the old size-$m$ variables. This is the [alternating derivative calculation](../exterior-minors/Proof.md#3-a-nonzero-derivative), valid in every row dimension. The remaining tensor has old highest type $\kappa$.

We claim **every one of these coefficients vanishes**. Otherwise embed the output for these sizes into ordered tensor powers, using signed averaging at the exterior sizes. Distinguish the last position of size $m+2$ and place the added pure cube there. With that placement the full input sizes are forced and the embedded tensor is nonzero as in the [ordered test](../exterior-minors/Proof.md#4-the-core-projection). Choose a row functional leaving a nonzero old highest tensor. The remaining $p-3$ old positions have degrees $d_i$ equal to old size minus $m$. The number with $d_i\ge2$ is at least $a/(k-m)-o(a)$, hence at least $2E+6$ eventually.

Apply [separation in arbitrary degrees](Separation.md). Moving the cube to another position gives an unwanted placement with $d_i=2$. A term with $s>m+2$ has the pure power at a position of output size $s$, thus $d_i=s-m$, and exactly $s-m-2=d_i-2$ other remaining positions have lost their $Y$. These too are unwanted placements, even from different input sizes. The test therefore gives a nonzero pairing after the core projection, contrary to (2) vanishing. This proves the claim.

Restrict both index lists to $U$. These derivatives touch only pure size-$m$ variables. We can now project the input piece to nonzero data by pure and nonpure counts at each size, preserving highest label $\gamma$ on $U$. The derivatives still vanish since every term loses exactly $m+2$ pure low variables and no other factors.

Let $l$ count the pure low sites. Use the [global minors bound](../exterior-minors/Minors.md) in dimension $k$ and degree $m$. Its threshold is fixed and $l$ tends to infinity. With
$$
                             N=\binom km-1-m(k-m),
$$
every used low type $\xi$ satisfies $\xi_m\ge l-2N$. Indeed the common kernel is a row subrepresentation, so the bound applies also with the remaining factors as coefficients.

## 4. A moment with a prescribed low plane

Let $l_i$ count the pure commuting sites of size $i>m$ in these data. A used low type is contained in
$$
           \mathbb S_{((l-2N)^m)} U\otimes U^{\otimes 2Nm}
$$
by adding boxes singly from the included rectangle. Thus $\gamma$ occurs after tensoring
$$
       \mathbb S_{((l-2N)^m)} U\ \otimes\
       \bigotimes_{i\in\mathcal I,\ i>m}
                   \operatorname{Sym}^{l_i}(\bigwedge^i U)                  \tag{3}
$$
with polynomial factors of total row degree $o(a)$. By containment there is a highest type $\rho$ in (3) with $\rho/a\to\tau$.

We spell out the constrained version of the [highest-vector moment argument](../moment-padding/Padding.md#5-passage-to-highest-weights). Embed (3) into symmetric degree $n=l-2N+\sum_{i>m}l_i=a+o(a)$ on $\bigoplus_{i\in\mathcal I}\bigwedge^i U$. The rectangle is spanned by powers of decomposable vectors of size $m$, by the orbit of its highest vector. Pair a nonzero highest vector of type $\rho$ with pure $n$th powers of vectors whose size-$m$ component is decomposable or zero. The resulting function is nonzero somewhere on this cone. Indeed projecting to the stated multidegree gives a nonzero multiple of the product of the individual powers, and these span (3).

Maximize its modulus on the unit sphere of that closed cone. The cone is invariant under the row group, so differentiating the logarithm of the modulus after dividing by the $n$th power of the norm, as in the cited argument, gives row moment $\operatorname{diag}(\rho/n)$. Explicitly the diagonal variations give the entries, and the real and imaginary lower elementary variations give zero off-diagonal entries by highest weight. Here the row moment $N_v$ satisfies $\operatorname{tr}(D N_v)=\langle v,Dv\rangle$ for Hermitian infinitesimal row actions. Compactness gives a limiting unit vector
$$
             v=\bigoplus_{i\in\mathcal I}v_i,\qquad
             N_v=\operatorname{diag}(\tau),\qquad
                         v_m\text{ decomposable and nonzero}.
$$
Indeed the mean size $m+1$ forces positive mass both at $m$ and above it. The strict row moment inequalities $0<N_v<I$ follow from (1).

## 5. The regular target moment

Twist the target at every site by $(\det F)^m$ as in the [site-count construction](../two-sided-window/Proof.md#3-recording-the-site-count). The pure commuting representation is
$$
        \mathcal R=\bigoplus_{i\in\mathcal I}
           (\det F)^m\otimes\operatorname{Sym}^{i-m+1}F
                                      \otimes\bigwedge^i U .
$$
For $n$ sites of total initial row degree $x$ and twisted core degree $e$ on $F$, the relation and desired labels are
$$
        e-x=(m+1)n+H-E,\qquad
        \Lambda_a=((p+mb,p-\delta+mb),\,\gamma) .                         \tag{4}
$$
These labels force $n=b$ by (1). The limiting pair $\Lambda_a/a$ is $((m+1,m+1),\tau)$ in diagonal coordinates.

Place $v_m$ on the core letter $Y$. For $i>m$ put $v_i$ on the following unit core vector, suppressing the twist and using unit monomials with $d=i-m$,
$$
                   \sqrt{d/(d+1)}\,X^{d+1}
                          +\sqrt{1/(d+1)}\,Y^{d+1}.
$$
The row moment is unchanged. Each size contributes $(1,d)$ to the untwisted core moment per unit mass, with no off-diagonal entries. Thus the desired moments hold. Any infinitesimal unitary stabilizer has scalar core. In a nonzero high term the two distinct mixed monomials force the off-diagonal core entries to vanish, and the pure coefficients force equal diagonal entries. Projection of the stabilizer Lie algebra to the row algebra is injective, since a core scalar acting alone has nonzero degree.

Take a nonzero Hermitian stabilizing direction in a maximal torus, with scalar core value $z$ and row values $y_j$. Set $x_j=y_j+z$. Its values on subsets are
$$
                      w(S)=(m+1)z+\sum_{j\in S}x_j .
$$
There must be a negative allowed subset. Otherwise a supported high subset would minimize over the entire parity class, since any two flips stay allowed and the changes for disjoint pairs add. Every support would then minimize there. If some $x_j=0$, all nonzero coefficients must have fixed optimal membership, contradicting variation unless all vanish. Then $z=0$ too. If none vanish, the unique unrestricted minimum must have the wrong parity by variation. Every parity minimum differs from it by one index. The supported sizes force this unrestricted minimum to be an $(m+1)$-set containing the unique low support and contained in every high support. A low position would be present everywhere, impossible.

Apply the [root estimate](Roots.md) in a torus basis adapted to the low plane. Every negative subset of size $i$ gives $i-m+1$ independent directions perpendicular to the complex infinitesimal orbit by using the orthogonal complement of the chosen core line at that size. Indeed row derivatives stay on that line, while core derivatives have stabilizing weight zero because the core action of the direction is scalar. This works also on unused sizes. The negative transverse dimension therefore exceeds the number of negative stabilizer roots. The [transverse criterion](../moment-padding/Padding.md#2-a-criterion-at-a-vector-with-symmetries) gives a regular preimage of the same pair of moments. The scalar kernel here is finite, as checked below.

## 6. Lifting the comparison to the required labels

Here we verify the parameters for the [twisted comparison](../two-sided-window/Proof.md#4-comparison-in-the-strict-case). Put $h=m+2$, so $k\ge7$ and $h\le k-2$.

**Finite-order avoidance.** The [evaluation argument](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials) needs to avoid finite-order symmetries outside the scalar kernel. For nonscalar core the loss per row subset in the linear and cubic sectors is at least one and two respectively for any given eigenvalue, by disjoint consecutive pairs of monomials in the eigenletters. Thus the loss is at least
$$
                 \binom km+2\binom kh>k(k-1)+2 ,
$$
exceeding the conjugacy class dimension. With scalar core and nonscalar row, let $J$ count unequal pairs of row eigenvalues. The [exchange graph](../two-sided-window/Moments.md#3-avoiding-finite-symmetries) gives a loss of at least $J/2$ per cubic copy since $2\le h\le k-2$. The four copies and a positive loss in the linear sector give more than $2J$.

Require nonzero projections on all sectors. The scalar kernel on $\mathcal R$ is
$$
                    (zw)^2=1,\qquad z^{m+1}(zw)^m=1
$$
for core and row scalars $z,w$. Indeed the size $m$ sector forces scalar actions, and the two consecutive allowed sizes suffice for these equations. Thus the kernel is finite. By (4) its character on the current degrees agrees with that on the desired labels when
$$
                       |\gamma|-x\equiv m(b-n)\pmod2 .                    \tag{5}
$$

**Equations.** Split the core and row alphabets into initial and later blocks. The later highest types are $\beta,\sigma$. Use the [intermediate sector construction](../consecutive-window/Lift.md#1-the-order-and-the-intermediate-sectors) at size $h$, core degree three, with core dimension two. To make explicit the checks for dimension two, the [common contraction and wedge test](../two-sided-window/Lift.md#2-a-common-choice-of-coordinates) requires two alternating $h$-forms. At a fixed nonzero direction joint vanishing costs $2\binom{k-1}{h-1}$ or $2\binom{k-1}h$ conditions respectively, both greater than $k-1$. This gives the last rank $2k$ using the two pure cubes. For the optional omission outside that minor there are $5\binom k{h+1}>2k$ positions. The five preliminary ranks per later choice are $k,2,2,k,1$ in core degrees $3,4,2,3,3$. The excess numbers of core copies over the old ones per subset equal the indicated degrees, and $\binom k{h-1},\binom k{h+1}\ge k$. Hence all later copies required by the construction fit. The optional omission changes $x-mn$ by an odd number since $h+1-m=3$, so we can impose (5).

Let $D_*$ be the maximum dimension of the free residual source space on nonpure sites at fixed site count and initial row degree with the two later highest labels. It uses $o(a)$ sites and letters. The [normalization and coefficient test](../consecutive-window/Lift.md#3-solving-and-restoring-the-equations) gives $D_*$ independent vectors over the pure commuting field, in a homogeneous representation of combined degree $o(a)$ in the torsion-free projected module with equivariant lifts. As in the cited construction, the projections and equations preserve the site count, hence are compatible with the twist. The initial and later labels combine by the row additions and core replacements.

**Dimension comparison.** Write
$$
      R_0=\sum_{i\in\mathcal I}\binom ki,\qquad
      R=\dim\mathcal R=\sum_{i\in\mathcal I}(i-m+2)\binom ki .
$$
The upper bound counts pure commuting monomials with bounded pure exterior choices, each fixing the remaining degrees. For the lower bound multiply the independent vectors by the full polynomial pieces of a small positive linear degree in each sector. Apply [regular moment interpolation](../odd-support/Interpolation.md#1-a-statement-for-modules) as in the [twisted comparison](../two-sided-window/Proof.md#4-comparison-in-the-strict-case). The dimension and degree assumptions used for regularity and finite-order avoidance there have been replaced by the checks here. The norm squared on $\mathcal R$ is the trace difference divided by $m+1$, the kernel character matches by (5) and the two degrees force the exact site count. This yields, along the sequence, positive constants $c_1,c_2$ with
$$
              S\le c_1 D_* a^{R_0},\qquad
              T\ge c_2 D_* a^{R-|\mathcal I|-4-k^2} .
$$
The cubic sector alone gives
$$
                     R-R_0\ge3\binom kh\ge3\binom k2>k^2+4+|\mathcal I|,
$$
using $k\ge7$ and $|\mathcal I|\le k$. This contradicts $S>T$ for large $a$, proving the theorem. $\square$

## 7. An interval with both offsets beyond the earlier bounds

Take even $b=8v$ and $a=b-1$, and put
$$
                \lambda=((b+4)^{5v-1},(b-4)^{3v-1},0),\qquad v\ge1 .
$$
There are $a$ rows and total size $(b-2)b+8v=ab$. By [squared flag minors](../sliding-window/Proof.md#5-positive-source-at-the-lower-endpoint), all parts even gives $S>0$. The interval $[b-4,b+4]$ has cost zero through row $a-1$, so $T\ge S>0$ eventually. The distance above $b+3$ and that below $b-2$ are both linear. This example illustrates the width of the statement. It does not assert that (2) has a kernel on this family.
