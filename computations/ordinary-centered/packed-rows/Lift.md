# A determinant from only d sites

Companion to [Theorem 1](Proof.md). We prove the lifting lemma of [Section 3](Proof.md#3-the-two-inputs-to-the-comparison). The core is $F=\mathbb C^d$ with basis $x_i$, the row letters are $y_1,\ldots,y_L$, and the deficit alphabet is $W$. Let $B_{iv}$ be contraction on the duals of $x_i,y_v$. On one site it differentiates the combined symmetric product and takes interior product in the row wedge. The operators $B$ and the deficit contractions $C$ are odd derivations with all anticommutators zero. The replacements $A$ commute with $C$ and commute with $B$ modulo $C$. All this can be checked on generators.

## 1. The product of the core contractions

Use $d$ independent direction arguments $t_j=\sum_i Z_{ij}x_i$. For an expression $f$ killed by $A,C$, let
$$
   \Omega(Z)=\prod_{j=1}^d
      [t_j^{d-1+L}\,;\,y_1\wedge\cdots\wedge y_L],
          \qquad \mathcal B_Z(f)=\left(\prod_{v,i}B_{iv}\right)(\Omega(Z) f).
$$
In this formula apply the contractions first in increasing $i$ within $v=1$, then similarly at $v=2$ and so forth. Each of the $d$ new sites has parity $L\bmod2$. The resulting expression is killed by all $B$ by anticommutation. The other equations persist by the commutator rules and $A\Omega=C\Omega=0$. In the row action the character $\det_Y^d$ cancels $\det_Y^{-d}$, so this operation preserves the full row type. The operator product carries core character $\det_F^{-L}$. Site count increases by $d$.

Use the output restriction in [the main proof](Proof.md#3-the-two-inputs-to-the-comparison), with an additional deletion of all pure residual sites of row degree greater than $B_*$. Denote the map including empty evaluation by $\mathcal R$. If each $t_j=x_j$, every term leaving any uncontracted row on a new site vanishes because it still has core support one. Hence
$$
  \mathcal R\mathcal B_1(f)=
      (-1)^{\binom d2\binom L2}
      \left(\frac{(d-1+L)!}{(d-1)!}\right)^d
      \left(\prod_j p^0(x_j^{d-1})\right)\mathcal R f .            \tag{1}
$$
Indeed all $dL$ contractions must hit the added sites. For each row index the $d$ hits are a permutation of the sites. For general $Z$ their signed sum contributes $\det Z$ per row, by the odd product rule. The symmetric derivatives contribute the falling factorial on each site. For the identity assignment at row $v$ every previous site has $L-v$ remaining letters when a later site is hit, giving sign $(-1)^{(L-v)\binom d2}$. This gives (1). We choose $p^0$ with every displayed factor nonzero.

## 2. Projecting the direction tensor

A direct bound on the input degree $d(d-1+L)$ would spoil the argument. We show that **as a polynomial in all entries of $Z$**,
$$
       \mathcal R\mathcal B_Z(f)
             \quad\text{is divisible coefficientwise by}\quad
           (\det Z)^{m},\qquad m=(L-d B_*)_+ .                     \tag{2}
$$
The restriction is fixed in the standard basis independent of $Z$. Only the cutoff on pure row degree is needed to prove (2).

Expand by the product rule for one row index $v$ at a time. Group the terms according to how many of its $d$ hits act on the new sites and which sites are hit. Any surviving new site ends with at most $B_*$ row letters. Thus altogether at most $dB_*$ letters were missed there. At least $m$ distinct row indices have all their $d$ hits on the new sites. For each such row the permutation sum factors out $\det Z$. To see this even among the partial hits, hold the other rows' assignments fixed. The remaining exterior order and the core exponents after the complete row are independent of its permutation. The position of a given row inside each exterior factor before the hits is also fixed. Interchanging two hit sites changes the sign by the anticommutation of odd actions on distinct factors. The derivative multiplicities depend only on the site exponents. Thus each complete row gives its own alternating determinant, proving (2). The expansion can use labelled factors before supercommutative multiplication. This also covers coincident factors and all parities.

Put $n=d-1+L$. Polarize in the columns so the direction argument belongs to
$$
                           \bigotimes_{j=1}^d\operatorname{Sym}^n F.
$$
Every coefficient functional in (2) lies in the image of multiplication by $(\det Z)^m$ from polynomials of column degrees $n-m$. Under the core group on the left of $Z$ this shifts the dual types by a determinant character. Hence the only input types detected have spread at most
$$
                   d(n-m)\le d(d-1+dB_*)=o(a).                    \tag{3}
$$
Indeed before the shift their total polynomial degree is $d(n-m)$. Project the direction tensor $\bigotimes_j x_j^n$ to the sum of these small-spread isotypic components. Every coefficient after restriction is unchanged, simultaneously for every $f$. The original operation before restriction is core equivariant with the indicated determinant twist, so the projected tensor adds at most (3) to the spread of the group span of $f$. Each polarized coefficient still solves the equations because the polynomial identity holds for arbitrary directions. This proves the desired lift once we prepare suitable $A,C$ solutions $f$.

## 3. The deficit operators in fixed dimension

Use a form $p^0$ as in [single-form interpolation](../all-pairs/Bottom.md#fixed-dimension-at-least-four). It can be chosen arbitrarily close to the Fermat form by the perturbation and balancing proof. Thus all $p^0(x_i^{d-1})$ are nonzero and the $d$ by $d$ matrix $p^0(x_i^{d-2}x_j)$ is invertible.

Use [ordered substitution](../paired-sites/Slice.md#2-the-contraction-and-replacement-equations) for $A,C$ only. To spell it out, translate the coordinates $[x_i^{d-2}w\,;\,1]$ to zero by replacements on each deficit letter $w$. The matrix is $p(x_i^{d-2}x_j)$. Next translate $[x_1^{d-1}w\,;\,y_v]$ to zero by deficit contractions on $w,y_v$. The coefficient is $p(x_1^{d-1})$. The second substitutions fix the first coordinates. The parameters for $C$ are exterior parameters. Both systems have unique normalizing solutions on the open chart. Composition with any additional replacement or deficit contraction does not change the normalized values by uniqueness. Hence these are rational solutions and the identical choices of pivots are equivariant for $Y,W$.

Take the free inputs with the small auxiliary. Expanding first in formal parameters, each $A$ or $C$ removes one of $E$ deficit letters. Then substitute the parameters. Each has denominator dividing a bounded power of the product of the two minors and numerator of bounded core degree, since the second pivot uses just one deficit letter. Clear by one common power, adding $O_d(E)$ sites. The spread increases by $O_d(E)$ by [the word argument](../full-rows/Proof.md#normalization-at-a-cost-independent-of-the-total-row-degree). Each operator argument has spread at most one and the coefficients after clearing have core degree $O_d(E)$. At zero pivots and $p^0$ the result is the input times a common nonzero scalar. This is exactly the recovery needed in (1), since the other deletions there retain the independent inputs of [the counting lemma](Counts.md). No row operator is needed in the rational normalization. Applying Sections 1–2 proves the lifting lemma at fixed $d$.

## 4. The deficit operators in growing dimension

Here we use a set of directions $u_j$ separate from the $t_j$ of Section 1. We give the details to ensure the large $L$ does not enter any degree bound at this step.

Apply [the deficit construction](../full-rows/Growing.md#1-deficit-contractions-and-replacements) to the free inputs. With a separate name $w$ for each deficit occurrence, assign directions $u_j$ cyclically with counts $e_j\le\lceil E/d\rceil$. For each such name use
$$
       f\longmapsto p(u_j^{d-1}) f-\sum_v
         [u_j^{d-1}w\,;\,y_v] C_{w^*,y_v^*}f .
$$
This kills its $C$ operators and preserves the prior ones by the odd product rule. It is row equivariant. Extend each name by one alternating column in the paired blocks of that construction, at cost $m_A=2d\lceil E/(2\lfloor d/32\rfloor)\rceil$ sites. Evaluate back into $W$. This imposes $A$ while preserving $C$, with the column alternations contributing a determinant twist.

At the Fermat evaluation for $p$ each unchanged pair of blocks contributes one after normalization. A moved deficit in the alternating columns leaves a marked site with at most $2\lfloor d/32\rfloor+\lceil\log_2 d\rceil\le d/4$ core letters for large $d$, by the untouched local columns. Such a term is deleted. For $u_j=\sum_i U_{ij}x_i$ block diagonal in ten nearly equal blocks, every nonidentity correction also has a small-support site, so it is deleted. The additional cutoff on pure sites does not affect the recovered inputs.

Insert the empty entries $\prod_j p(u_j^{d-2}x_j)^{l_j}$, taking $l_j$ minimally so that
$$
                  m_j=(d-1)e_j+(d-2)l_j
                         \ge 8(d+1)(1+\max_i e_i) .
$$
With $M=E+d$, these exponents have $m_j=O(M)$, $\sum l_j=O(M)$. The restricted output is the restricted input times
$$
                 \prod_j\left(\sum_i U_{ij}^{d-1}\right)^{e_j}
                                 U_{jj}^{(d-2)l_j}.
$$
Use [the column projection proof](../full-rows/Growing.md#3-detecting-the-scalar-with-small-spread) with determinant exponent zero. Its estimate uses only the displayed column degrees and $e_j=O(M/d)$. The scalar has norm distance $o(1)$ from the diagonal monomial in the block tensor metric. The latter tests a vector with sum of block Casimir expectations $O(d^3+d^2 M)$. Projecting to block spreads $O(M+d^3)$ therefore keeps a nonzero scalar for a suitable common column tensor. Largest parts in each block are also $O(M+d^3)$ since the mean is $O(M)$. The ten-block restriction rule then gives full core largest part $O(M+d^3)$. The separate last letters of the extra entries contribute $O(M)$.

Thus with $E+m_A+\sum l_j=o(a)$ extra sites we obtain $A,C$ solutions of spread increased by $o(a)$ with the prescribed evaluations. We apply (1) to these already projected expressions. The determinant projection (2)–(3) uses its own columns, so the exponent $L$ never enters the block estimate for the $u_j$. Both highest types survive. This proves the lifting lemma. $\square$
