# Preserving the full group on the first rows

Companion to the [ordinary comparison](Proof.md). We give the two modifications of the lifts at the half-height boundary. Now all exterior pairs of $k$ letters contribute, with no distinguished first letter. Use $F=\mathbb C^d$, $U=\mathbb C^k$, $Y=U\oplus V$, $B=\bigwedge^2U$, $m=\dim B<B_d$, with $k\ge3$ fixed and $d=r+g$. Use the [even model and residual spaces](Proof.md#2-counting-the-residual-sites) with $r\ge2$ fixed. We use the notation
$$
   [f\,;\,\xi]\in \operatorname{Sym}^{d-1+i-j}F\otimes
             \operatorname{Sym}^j W\otimes\bigwedge^i Y
$$
for a site of parity $i$. Keep the auxiliary tensor $\mathbb S_\delta F$. A pure site has no $W$ letter. Write $p$ for the pure empty coordinates, $\theta$ for pure linear entries on $U$ and $q$ for pure pairs on $U$. Write $R$ for the polynomial algebra of **all pure even sites on $U$**, including $p$. Also write $R^{pq}=\mathbb C[p,q]$.

## 1. The assertion

Use any number of sites. Take solutions of the replacements $A$ from $W$ to $F$, the odd contractions $B_F,C$ of $F,W$ with $Y$, and the additions of $U$ to $V$. Keep highest types $\sigma,\beta$ for $V,W$. Take the solutions lying in $(\theta)^u$ and project to exact order $u$, giving $I$. As in [the leading space argument](../uniform-pairs/Lift.md#1-the-assertion), take
$$
                     \mathcal H=\{f\in I: R' f\subset I\}
$$
where $R'=R$ in the fixed case and $R'=R^{pq}$ in the growing case. This is a torsion-free module by the ambient monomial basis and is stable under both general linear groups of $F,U$. In fixed site and row degrees the projection admits an equivariant splitting by complete reducibility.

The source residual space of dimension $N$ has $n_0$ sites, $U$ degree $n_U$ and count $u$ of variables in $\theta$ in dimension $r$. Let $M\ge1$ bound the sum of its site count, row, deficit and old core degrees including auxiliary.

**Lemma.** There are $N$ vectors in $\mathcal H$ of site and $U$ degrees
$$
                    n'=n_0+L_p+mL_q,\qquad n'_U=n_U+2mL_q           \tag{1}
$$
for common nonnegative integers $L_p,L_q$.

1. For fixed $d$ we may use $L_p,L_q=O_{r,k,d}(M)$ and obtain independence after evaluating $p,q$ at [the chosen point](Orbit.md#1-a-choice-of-point) and setting all higher variables of $R$ to zero. In particular, after evaluating just $p,q$, the vectors are independent over the polynomial ring in the higher variables.
2. For growing $d$ they are independent over the field of $R^{pq}$ and have $L_p,L_q$ and core spread bounded by $C_{r,k}(M+d^3)$. The spread bound holds on their span under both general linear groups.

## 2. A row operation using the exterior square

Use $m$ core monomials $f_j$ of degree $d+1$ or pure powers of directions. Write $Q_j$ for the alternating pairing $[f_j\,;\,v\wedge v']$ on rows. They will be taken in normalized variables or with harmonic corrections. Use a chart where
$$
              D=\det\big(Q_j(u_s,u_t)\big)_{s<t,\,j}
$$
is invertible for a fixed basis $u_i$ of $U$. The entries commute. The pairings identify $B$ with the column space of values on the $m$ forms. For each later row $v$ let $L_v:U\to B$ be defined by
$$
               (Q_j(L_v(u)))_j=(Q_j(u,v))_j.
$$
On $U^*\otimes B$ use the map
$$
       \mathrm{tr}(\phi\otimes(x\wedge y))=\phi(x)y-\phi(y)x .
$$
Adding $w\in U$ to $v$ adds $u\mapsto u\wedge w$ to $L_v$, whose trace contribution is $(k-1)w$. Therefore
$$
                v^\circ=v-\frac1{k-1}\mathrm{tr}(L_v)              \tag{2}
$$
removes the additions, is natural for $U,V$ basis changes and has coefficients of site degree zero. It costs at most one $D$ per later letter. Scaling each pairing separately does not change the rule. The factor $D$ has site degree $m$ and $U$ character $\det^{k-1}$, of degree $2m$.

## 3. Fixed core dimension

Use [the fixed contraction normalization](../paired-sites/Slice.md#2-the-contraction-and-replacement-equations) at $p^0$. This requires just the independent directional derivatives guaranteed by [the orbit calculation](Orbit.md#1-a-choice-of-point). In the resulting coordinates the pivots set to zero are $d$ pure linear coordinates per row, $d$ empty coordinates with one deficit per deficit letter and one linear coordinate with one deficit per row and deficit letter. The other coordinates on this locus are free. The normalization is equivariant on $Y,W$.

In these coordinates choose an invertible pivot at $q^0$ and apply (2). The choice of frame for the plane in the orbit calculation is free, so take its values on the chosen columns to be the identity. At fixed $p^0,q^0$ the new conditions $\mathrm{tr}(L_v)=0$ involve only mixed pairs of $U$ with $v\in V$. We explain which of those coordinates can be kept arbitrary.

Choose $\lceil k/2\rceil$ distinct basis pairs covering all $k$ indices. Leave their columns available for solving the trace equations. The coordinates in each such column range over a copy of $U^*$ on points. In the identity pivot, a component at $u_i$ in the column for $u_i\wedge u_j$ gives $u_j$ under trace, and the component at $u_j$ gives $-u_i$. Hence these columns alone suffice. There are at least $B_r$ other columns, since $B_d>2B_r$ and $\lceil k/2\rceil\le B_d/2$ by $m<B_d$. We can thus retain $B_r$ full copies of the mixed pairs, with arbitrary values on them. The columns refer to core monomial positions, so their selection respects the $U$ action on the expressions.

Embed the source residual factors in the remaining coordinates. The three losses from the first normalization are allowed by [the dimension inequalities](../paired-sites/Slice.md#4-embedding-and-returning-to-polynomial-solutions), which use the source omission of the empty one-deficit coordinates when $r=2$. All other types have at least as many core coordinates as in the source by multiplying their old core monomials by an extra monomial of degree $g$. Use the old core inclusion for the auxiliary tensor. These choices give free algebra injections on the retained coordinates, equivariant for $U,V,W$. The choices for $U$ and $V$ need only respect their separate actions. No pure even site on $U$ occurs in the residual input.

Use (2) on all later letters of these embedded expressions and clear $D$ once per later occurrence, thus $L_q=|\sigma|$. Now pull back from the normalized coordinates and clear the common empty denominator of the first normalization. Its exponent for this part is $O_{r,k,d}(M)$ since a generator with $i$ row letters and $j$ deficits costs $O_d(1+i+j)$ powers. Include a further bounded reserve for arbitrary polynomial multipliers in the normalized pure even entries on $U$. Indeed on each such entry the only possible change is a core contraction with parameter linear in $\theta$ over functions of $p$. Pure entries have no deficits. Every correction has a factor from $\theta$, and each entry has at most $k$ row positions. Thus the reserve for arbitrary products is bounded by exterior nilpotence on a fixed finite set of odd variables. This proves the bound on $L_p$, the total site degree of the empty clearing. Each original pure linear variable on $U$ remains linear in $\theta$ and no row change alters a letter of $U$. On exact order $u$, the normalized multipliers act as the original ones, proving membership in $\mathcal H$ with $R'=R$.

To test independence set all pivots of the first normalization to zero, take the chosen values of $p,q$, use the trace-zero mixed pairs and set all higher pure even $U$ entries to zero. All changes are then identities, and all denominator clearings are common nonzero scalars. The original residual variables remain free and have exactly $u$ pure linear factors on $U$. One may first restrict to the described locus and then read off this order, since the conditions involve only linear zeros on those odd coordinates and otherwise no $\theta$. Independence follows. After evaluation of just $p,q$, a coefficient minor in the remaining higher pure even variables is nonzero at their origin. This proves the stronger field independence over those variables as claimed in part 1.

## 4. Growing core dimension

Apply [the directional construction](../uniform-pairs/Lift.md#2-correcting-a-single-row-position) on all ordered row positions with $U$ as one group and $V$ as the other. We describe the changes to make clear the independence of the estimates from $d$.

* Use the common degree-$g$ input $P$ inside each residual generator, the old auxiliary inclusion and the cyclic directions $t_j$ with two empty clearings per row name. Impose the deficit replacements by [the paired alternating columns](../uniform-pairs/Lift.md#3-deficit-replacements-and-corrected-pairs), using $O(E+d)$ added sites. The same section supplies harmonic alternating pair entries $\widehat Q$ from the single direction $x_1$. Their deviations on $U$ pairs have two pure linear factors on $U$. On pairs of $U,V$ at $t_j^{d+1}$ each deviation has a factor from $[x_1^{d-1}F\,;\,U]+\sum_j[t_j^d\,;\,U]$. Thus $p(x_1^{d-1})^{8dk}$ clears all those denominators once, even including arbitrary further pure $U$ pair multipliers.
* Use $\lfloor d/m\rfloor$ disjoint lists of $m$ directions. For each later letter use one list cyclically, applying (2) with the corrected pairings at its powers $t_j^{d+1}$. Clear one pivot determinant each time, so $L_q=|\sigma|$. No change is made on $U$. These substitutions preserve harmonicity because on the named slots they are linear combinations of constant row evaluations with harmonic coefficients. They preserve the $U,V$ actions up to the stated determinant character. Apply the empty clearing just described. As every old pure linear entry on $U$ still contributes at least one $\theta$, the leading components belong to $\mathcal H$ with $R'=R^{pq}$ by the arbitrary multiplier argument.
* Label the $d$ directions by their positions in the lists and assign leftovers arbitrarily. Use ten nearly equal blocks per label and block diagonal columns $t_j=\sum_i B_{ij}'x_i$. Specialize $p$ to the Fermat point and each $q$ row to the sum of powers on its label, as in [the restricted output test](../uniform-pairs/Lift.md#5-an-identity-on-the-restricted-output). Keep on every other coordinate only the extra-letter monomial $P_*=x_{r+1}\cdots x_d$ and use the extra letters alone for $P$. The mixed pairing entries in (2) are zero there by small support, so the later letters stay unchanged. All moved deficits and directional corrections vanish by the same support argument. Higher even $U$ sites can also be set to zero since none occur in the original residual product.

Use the additional empty factors $p(t_j^{d-2}x_j)^{L_j}$ as in the cited test. The resulting scalar on the original embedding is
$$
       ([P_*]P)^{n_0}\prod_{j=1}^d
       \left(\sum_i(B_{ij}')^{d-1}\right)^{f_j}
       \left(\sum_i(B_{ij}')^{d+1}\right)^{e_j}(B_{jj}')^{(d-2)L_j}.
$$
Here $f_j$ counts the two empty clearings per row name in that direction and $e_j$ counts uses of the list containing $j$, zero if unused. There is no inverse scaling of any $U$ slot. These exponents are $O_k(1+M/d)$ and give actual column degrees before restriction as well, by the separate scaling rule in Section 2. The scalar is common across all ordered presentations. The formula counts all additional sites as in (1).

The [column norm and projection proof](../uniform-pairs/Lift.md#6-bounding-the-core-types) now applies directly. In detail choose $L_j$ minimally to bring each column degree to at least $8(d+1)(1+\max_i(e_i+f_i))$. The resulting degrees differ by at most $d$ and $\sum_j L_j=O_k(M+d)$. The displayed frame functional differs from the diagonal monomial functional by norm at most $(1-d^{-4})^{-d}-1$ eventually. The sum of the block Casimirs on the diagonal vector has expectation $O_k(d^3+d^2 M)$ and the extra-letter Casimir on the repeated squarefree monomial has expectation $2g(g-1)n_0$. Projecting both inputs to spread at most a sufficiently large multiple of $M+d^3$ preserves a nonzero scalar. There are only $10m$ blocks. By Littlewood–Richardson the projected full core types have largest part $O_k(M+d^3)$, and the remaining inputs have degree $O_k(M+d^2)$ apart from determinant twists. Thus the spread bound holds also after taking the group span. The restricted output is still the original embedding times a nonzero scalar, proving independence over the field of $R^{pq}$. This proves part 2. $\square$
