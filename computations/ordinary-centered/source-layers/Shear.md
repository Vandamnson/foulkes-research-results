# Inserting the scalar row into complementary columns

Use the notation of the [main proof](Proof.md) and [(J)](Slack.md). We prove
$$
                           \mathcal J\le(x+1)^2T_b .
$$
The extra operation when $q>a$ is to insert $r=q-a$ copies of the scalar row into different complementary exterior columns. This supplies the shear bound even when it does not follow from the transverse type.

## 1. Centering with weight-dependent caps

For a fixed scalar degree $l$ in (J), take the kernel of $\sum_{i=1}^m\partial_{s_i}$. The degree caps $c_i(w)$ are upper bounds depending only on $w$. The derivative therefore maps the entire space at $l$ into the space at $l-1$, and respects simultaneous invariance. Rank-nullity bounds its degree-$l$ dimension by the sum of kernel dimensions at $j=0,\ldots,l$. Kernel vectors are invariant under common scalar translation. It suffices to embed each fixed kernel at $j\le x-r-u/2$ in the target of Section 4 of the main proof, since summing over $l,j$ costs at most $(x+1)^2$.

Work at each active weight $w$, with regular set $G$ as in (J). For the marks $z=y_1,\ldots,y_g,o$ set
$$
    h_{y_1}=4X_0,\qquad h_{y_j}=2X_0+j\ (j>1),\qquad
    h_o=3X_0,\qquad h_*=\sum_z h_z .
$$
These are distinct, with the first the largest, since $g=o(T)$. They are smaller than $|G|$, and $h_*=O((g+1)X_0)=o(u)$. Multiply by the centered product
$$
                       \prod_z e_{h_z}\big((s_z-s_i)_{i\in G}\big)
$$
of elementary symmetric functions. Each mark has degree at most $h_z$. The coefficient of the simultaneous top powers is $\prod_z\binom{|G|}{h_z}$.

Pad by a symmetric centered scalar polynomial on $G$ of degree $l_0=x-r-j-h_*\ge3$. For even degree sum the translates of a product of squared differences over $l_0/2$ edges, taking full cycles and a partial cycle on $G$. This is positive on distinct real inputs. For odd degree use the even construction at $l_0-3$ times the nonzero sum of cubes of deviations from the mean on $G$. These polynomials cost at most $2l_0/|G|+7$ degrees at each site. Including the elementary functions the cost on $G$ is $O(1+k+g)=o(T)$, and elsewhere on the ordinary sites it is zero.

At this point total scalar degree is $x-r$, and at each ordinary label the scalar degree is at most $D_i-1$ and strictly below $2X_0$. All operations are equivariant for ordinary permutations as $w$ varies. Taking the top mark powers here would leave an injective operation on the direct sum of weights, since it multiplies each weight separately by a nonzero polynomial and a nonzero constant.

## 2. Transfer and insertion

Adjoin $o^*$ as a further coordinate covector. First move
$$
                     R_0=r+5X_0
$$
occurrences of $y_1^*$ to $o^*$ by the divided power $E_{o,y_1}^{R_0}/R_0!$. Write $w'$ for the resulting weight, so $w'_o=R_0,\ w'_{y_1}=w_{y_1}-R_0$. Next apply the linear substitution
$$
 y_1^*\longmapsto y_1^*+t\,\sigma,\qquad
 \sigma=\sum_{i\ \mathrm{all\ sites}}s_i e_i^*
$$
on the covectors, fixing the other directions. Here $e_i^*$ denotes each coordinate covector, including $y_j^*$ and $o^*$. Take the coefficient of $t^r$. Its scalar degree is now exactly $x$.

Restrict the covectors to the sum-zero space $V=\ker\mathbf1^*$ in the permutation space on these $b-1$ sites, where $\mathbf1^*=\sum_i e_i^*$. Use the complementary isomorphism
$$
                        (\det V)^q\otimes S_\beta V^*
                                         \simeq S_\nu V .
$$
Here $\dim V=m+g$, and $\beta$ complements $\nu$ in the rectangle of width $q$ at this rank. Use the volume $\iota_{\mathbf1^*}(\bigwedge_i e_i)$, with a fixed order on the labels. Its twist is the sign to power $q$ on ordinary permutations. Interpret $S_\nu V$ as transverse highest polynomials, as in the [exterior-column realization](../transverse-weights/Binary.md#1-binary-columns-and-complementary-weights). This gives transverse translation invariance. Scalar translation changes $\sigma$ by a multiple of $\mathbf1^*$, which vanishes on restriction. The other scalar factors were already centered.

### Individual degrees

In each dual exterior column a coordinate covector excludes that label from the complementary determinant. Use all $q$ columns, including empty ones. Before the $t$-substitution the maximum transverse degree at any label $i$ would be $q-w'_i$. In a term replacing $r$ copies of $y_1^*$, expand the inserted copies of $\sigma$. If $n_i$ inserted covectors use label $i$, their extra scalar degree there is $n_i$. Each nonzero term has transverse degree at most
$$
                     q-w'_i+r\,\mathbf1_{i=y_1}-n_i .
$$
Indeed any repetition of the same coordinate within a dual column vanishes. Thus the added scalar powers are paid for by exactly these exclusions. For ordinary labels the strict cap $a-1$ follows from Section 1. At the origin, $e+R_0\ge5X_0$, so $h_o$ fits. At $y_1$ we have $D_{y_1}-R_0-r\ge0.7a-2r-5X_0>h_{y_1}$ eventually, and the other marks have $D_{y_j}\ge0.7a>h_{y_j}$. This proves the combined cap everywhere.

### Shear degree

For this check leave the inserted covectors unexpanded. A surviving term uses $\sigma$ in $r$ distinct dual columns, since two copies in one wedge give zero. A transverse row $Z$ shifts to $Z+v_j\sigma$ under the shear. In a column already containing $\sigma$, every shifted term using the new direction vanishes by alternation. In each other column it can be used at most once. The degree in the shear vector is therefore at most $q-r\le a$. This argument uses exterior contractions before writing the result as a highest polynomial. In that realization each column is evaluated by a determinant with the indicated transverse rows and dual covectors, together with the fixed row $\mathbf1^*$.

## 3. Recovering after averaging

Average over all permutations of the $b-1$ sites. Extract the scalar powers
$$
              s_{y_1}^{h_{y_1}+r}\prod_{z\ne y_1\ {\rm marked}} s_z^{h_z}
$$
at the marks, leaving the ordinary scalar variables free. Before insertion the unique largest possible single-site degree is $h_{y_1}$, at $y_1$ only. Thus attaining $h_{y_1}+r$ forces a permutation fixing that label and forces all $r$ inserted scalar factors to use it. Every remaining mark has degree above the pre-insertion maximum at an ordinary label. Hence the mark set is preserved. Its other maxima are distinct, and attaining their sum forces each of them at its own label. Only permutations fixing every mark contribute, and ordinary invariance makes their contributions identical.

Taking all inserted factors at $y_1$ multiplies the transferred coefficient at each original weight by
$$
                         \binom{w_{y_1}-R_0}{r}\ne0
$$
before restriction, since $r=o(a),\ |e|=o(a)$. After restriction the active covectors form a basis and $o^*$ is minus their sum. Returning all $R_0$ copies to $y_1^*$ gives in the original $y_1^*$-weight the additional factor
$$
                        (-1)^{R_0}\binom{w_{y_1}}{R_0}\ne0 .
$$
All other returns strictly lower that weight. The coefficient operation is triangular with injective diagonal over the remaining polynomial variables, using the top-power multiplication of Section 1. It is therefore injective on the full sum, also after determinant complementation. In particular the averaging retains the kernel dimension at each fixed $j$.

The three target tests in the main proof now hold, so the marked restriction theorem gives the claimed bound by $T_b$ at each $j$. This proves the comparison for $\mathcal J$. $\square$
