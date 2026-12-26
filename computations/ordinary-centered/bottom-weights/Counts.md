# Counting with specified core weights

Companion to [the comparison](Proof.md). Use its notation and (2)–(3) there. A core basis coordinate at a site type is called a color. Disjoint sets of colors give independent copies of the row and deficit space $Z_{ij}$ in the free algebra, including at odd sites. Write $p=p_d=s+i-j$ and $D_{t,i,j}=\binom{p_t+t-1}{t-1}$ when $p_t\ge0$.

## 1. A count before the core projection

Use the [lower-width restrictions](../pair-compression/Counts.md). In fixed dimension delete pure powers of core letters at every pure residual site. At $(0,1)$ delete all $x_l^{d-3}$ and at $(1,1)$ delete $x_1^{d-2}$. In growing dimension delete every residual core monomial supported on at most $d/4$ letters. Also keep only profiles with the following conditions, putting $B_*=\lceil a^{3/4}\rceil$.
$$
 \begin{gathered}
 i\le\max(B_*,2E),\qquad i\le B_*\text{ at pure sites},\qquad p_r\ge0,\\
 \#\{\text{pure linear sites}\}\le C_r,\qquad
                    n\le J/2+O_r(E+1).
 \end{gathered}                                                     \tag{C1}
$$
Here $n$ is the residual site count. In particular $\max p=o(a)$.

For fixed $d$ at pure types $i\ge2$, and at all types with $p\ge d$ in this paragraph, use the smaller cap of
$$
                  b(p)=\binom{p+d-2}{d-2}-(d-1)                   \tag{C2}
$$
colors. This is the number of mixed monomials on $d-1$ letters. Other fixed-dimensional types can use all nondeleted monomials. For growing $d$ cap at the minimum among the following three numbers of surviving monomials of degree $p$.
* Those using no last letter.
* Those using neither of the last two letters.
* Those using the last letter.

For fixed $d$, $p\ge d$, the spare capacity is at least
$$
       b(p)-D_{r,i,j}\ge\binom{p+d-3}{d-3}-(d-1)
$$
by comparison with $r=d-1$. At low degrees the permitted dimensions are at least the old ones by the [pivot counts](../pair-compression/Counts.md#1-availability-of-colors). In growing dimension every one of the three counts exceeds the old dimension by a factor tending uniformly to infinity. Indeed $p\ge d-r$. In $d-2,d-1$ or $d$ letters a uniform monomial of degree $p$ or $p-1$ has expected support at least $.48d$ eventually by the stars and bars formula. Hence at least a fixed positive fraction survive. For the last group append one copy of the last letter to a surviving degree-$p-1$ monomial. The resulting lower bounds grow at least exponentially in $d$ and dominate the old dimension uniformly by the [successive dimension ratios](../full-rows/Spread.md#4-growing-dimension) up to core dimension $d-2$.

**Free count.** For some $n$ in (C1) the dimension at the two given highest types $\tau,\beta$ within these caps is at least $c_r N/a$ for a constant $c_r>0$. We sum over all profiles at this count. The auxiliary is omitted.

Here are details on preserving the dimension under the smaller caps. Use [the two changes of free counts](../packed-rows/Counts.md#2-recording-many-linear-sites), before any core projection.

1. Write $D_1=D_{r,1,0}$. Choose a fixed even $K_1\ge6$ so large that the spare capacity at pure degree $K_1$ is at least $D_1(D_1+4)$. This is possible in (C2) since $d\ge5$, and the growing bounds also suffice. For a pure linear Cauchy label $\nu=(u_1,\ldots,u_{D_1})$ the source core dimension is at most $\prod_l(1+u_l)^{D_1}$ by Weyl dimension. Embed its row factor $\mathbb S_{\nu'}Y$ in $\bigotimes_l\bigwedge^{u_l}Y$. Split each wedge with $u_l=K_1 v_l+t_l$, $0\le t_l<K_1$, into $\operatorname{Sym}^{v_l}(\bigwedge^{K_1}Y)\otimes\bigwedge^{t_l}Y$ by splitting exterior multiplication. Use a distinct linear color for each remainder and $D_1+4$ distinct degree-$K_1$ colors for each index. By Cauchy this gives multiplicity at least $c_r\prod_l(1+u_l)^{D_1+3}$. The resulting gain pays for summing over the linear labels since $\sum_\nu\prod_l(1+u_l)^{-3}<\infty$.
2. For each source site with $i>B_*$ and $j\le i/2$, split both sets of positions as evenly as possible into $K_2\lceil i/B_*\rceil$ pieces, $K_2=12r+24$. Each piece has $i'\le B_*$ and $i'-j'\ge B_*/(9K_2)$ eventually. Exterior and symmetric multiplication give an equivariant surjection onto the old alphabet factor, hence a section. Use separate sets of $\lfloor\sqrt a\rfloor$ colors per piece. There are $O_r(a^{1/4})$ pieces in all. In (C2) the spare capacity is at least a constant times $B_*^2$ since $d\ge5$. In growing dimension the cap at these degrees is at least a constant times $B_*^3$ eventually, with the old fraction tending to zero. Thus the separate sets fit in addition to unchanged factors. For a fixed list of old large sites one can first use the ordered tensor product, which contains the appropriate signed powers. The gain per site is at least $a^5$ eventually since the old core dimension is $O_r(a^{r-1})$. This pays for summing over at most $(C_r a^2)^l$ lists of length $l$. The remaining unchanged types with $i>B_*$ have $i<2j\le2E$.

For fixed linear label and fixed list, the recording sets are disjoint from the unchanged colors, and different remaining profiles can be summed since the added counts are then fixed. The dimension bounds use the same total target dimension for each choice with summable reciprocal gains. There are at most $E$ nonpure sites. The pure linear count is bounded by $K_1D_1$ and all other pure sites use at least two row letters. This gives (C1). Summing the target counts costs $O(a)$ to choose one $n$, proving the free count.

## 2. The rank to be preserved

Choose this $n$ and the assignment $k,q,\xi$ of [Section 3](Proof.md#3-the-assignment-of-weights), allowing $k=1,q=0$ in the zero case. We claim that, in the full target residual space with auxiliary $\mathbb S_\xi F$, the subspace of combined core types of spread at most $\epsilon a$ for fixed $d$ or $o(a)$ for growing $d$ has rank at least $c'N/a$ after the stated restrictions. Here $\epsilon$ is any fixed positive constant, chosen before the estimates, and $c'>0$ may depend on it and fixed dimensions. The vectors keep count $n$, (C1), and highest types $\tau,\beta$.

Use matrix Cauchy, or exterior Cauchy at odd sites. In each profile a type with $n_{ij}$ sites and capped color dimension $b_{ij}$ contributes a core factor $\mathbb S_\rho\mathbb C^{b_{ij}}$ with $|\rho|=n_{ij}$ and $\ell(\rho)\le b_{ij}$. The associated row and deficit factor depends on $\rho$ and parity alone. We work in the corresponding full space $\mathbb S_\rho(\operatorname{Sym}^p F)$. Restriction is the Schur projection to surviving monomials, so distinct profiles and Cauchy labels remain separate. All operations below are on core factors. We may tensor by the entire multiplicity space on the two alphabets.

The intended difference $q$ is between each of the first $d-k$ and each of the last $k$ core coordinates. For $k=1$ request a difference
$$
                  \theta\frac{p n_{ij}}{d-1},\qquad
                  \theta=\frac{(d-1)q}{P}\in[0,1]
$$
from every type, with $\theta=0$ if $q=0$. For $k=2$ request $q$ just from pure pairs and zero elsewhere. Use the unit lowest vector in $\mathbb S_{(q^k)}F$ with weight $q$ on the last $k$ letters, zero elsewhere. We first use this smaller auxiliary, later restoring $\xi'$ by Cartan multiplication. The task is to make the traceless diagonal means of the other factors cancel the traceless part of this weight, keeping the variance small.

## 3. A trace estimate with two sets of colors

Use the trace metric on Hermitian matrices and the induced unitary tensor metrics. For an orthonormal basis of traceless Hermitian matrices the sum of squares of the corresponding actions is the Casimir. As in [the compressed trace proof](../full-rows/Spread.md#1-a-trace-estimate-with-a-restriction) its eigenvalue on a partition $\mu$ in dimension $d$ is
$$
      \sum_i(\mu_i-\bar\mu)^2+\sum_{i<j}(\mu_i-\mu_j)
                                  \ \ge\ (\mu_1-\mu_d)^2/2 .        \tag{C3}
$$
For a subspace use the normalized compressed trace as expectation. For an action $H$ define variance by $\langle H^2\rangle-\langle H\rangle^2$, so the norm of the image **outside** the subspace is included.

Partition some surviving monomials of $\operatorname{Sym}^p F$ into two nonempty disjoint sets spanning $A_0,A_1$ of dimensions $b_0,b_1\ge b_{ij}$. Put $m=n_{ij}$. Inside $\mathbb S_\rho(A_0\oplus A_1)$ take the whole subspace of bidegree $(m_0,m_1)$ for any $m_0+m_1=m$. Its dimension is at least $\dim\mathbb S_\rho\mathbb C^{b_{ij}}$. Indeed map each color diagonally into two copies and project onto that bidegree. Identifying the copies back gives the scalar $\binom m{m_1}$, by expanding the scalar action $(1+t)^m$.

The mean weight on this subspace is the sum of $m_l$ times the mean monomial weight in $A_l$, $l=0,1$. Off-diagonal means vanish. The sum of variances of the core actions is at most
$$
          C p(p+d)m\left(1+\frac m{\min(b_0,b_1)}\right)          \tag{C4}
$$
for an absolute constant $C$. To see this, compress a generator to $A=A_0\oplus A_1$ and separate its part mapping out of $A$. The contributions mapping out in different tensor positions are orthogonal. Their sum for a map $L$ out of $A_l$ is $m_l\operatorname{Tr}(L^*L)/b_l$ by unitary invariance in the block. The scalar diagonal blocks give exactly the means. On each traceless diagonal block the sum-of-squares trace form is a scalar multiple of the trace metric, bounded as in the cited proof by $(m_l^2+b_lm_l)/(b_l^2-1)$ for $b_l>1$. Indeed decompose under the two unitary blocks and use the Casimir bound at degree $m_l$. Omit a traceless block of dimension one.

For the maps $A_0\to A_1$ the mean squared action is a multiple of the squared Hilbert–Schmidt norm by the same block invariance and irreducibility of this matrix space. Summing over matrix units bounds the multiple by
$$
                   \frac{m^2+(b_0+b_1)m}{b_0 b_1}.
$$
In fact the sum over **all** matrix units on $A$ of the adjoint times the action is the full unitary Casimir, including its scalar part, at most $m^2+(b_0+b_1)m$ on $\mathbb S_\rho A$. This follows by adding back the centered scalar in (C3). The reverse maps satisfy the same estimate. For either direction the squared Hilbert–Schmidt norms of the blocks of the core generators sum to at most $p(p+d)\min(b_0,b_1)$ by the Casimir bound on $\operatorname{Sym}^p F$ and taking adjoints. The corresponding sum on a diagonal block or a map out is at most $p(p+d)b_l$. These bounds give (C4), allowing a fixed factor for the sum of the different kinds of maps. They account for the possible exchanges between the two sets inside one Schur factor.

## 4. Assigning the means in the trace estimate

For growing $d$ apply Section 3 to every occupied type. For $k=1$ split the surviving monomials according to whether the last letter is absent or present. At the absent end the desired difference per site is $p/(d-1)$. At the other end it is nonpositive since the full set is permutation invariant. Both groups have equal means among the first $d-1$ letters. For $k=2$ on pure pairs split by absence or presence of the last two letters taken together. The absent end supplies difference $d/(d-2)$ per site and the other end a nonpositive difference, with equal means within both groups of letters. The capacity in Section 3 of the main proof lies inside this interval. On other types for $k=2$ use the same two-set split with requested difference zero. The growing caps fit all these sets.

For fixed $d$ choose a large fixed cutoff $I>d+K_1$. Apply Section 3 at $p\ge I$. For $k=1$ again split according to the last letter. For $k=2$ these types require only zero difference, so use the same last-letter split with target mean uniform on all $d$ letters. We can use just mixed monomials here even on nonpure sites. There are $b(p)$ in the absent set and $\binom{p+d-2}{d-1}-1\ge b(p)$ in the present set. Thus the caps fit. The mean on the full mixed set is uniform.

In each application the desired difference can first be obtained with real counts. Round one count down or up per type to make the error in the **total** difference at most $O(\max p)$. Indeed start with the lower choices in difference and raise one at a time to the upper choices until crossing the desired total. One change costs at most $2\max p$. All errors from this rounding are in the same traceless direction, using the one-letter split at all large types in fixed dimension. The resulting traceless mean error has norm $o(a)$ since $k\le2$ and $\max p=o(a)$.

Bounds (C1) imply
$$
 \sum m p=O(da),\qquad
 \sum m p(p+d)=O(d^2a+J\max(B_*,2E))=o(a^2).
$$
For growing $d$ the additional term in (C4) sums to $o(a^2)$ by exponential growth of the minimum dimension and $p\ge d-r$. For fixed $d$ its sum is at most $C_d a^2/b(I)$ since $p\ge I$. It can be made as small a fixed fraction of $a^2$ as needed by choosing $I$ large.

## 5. The finitely many low degrees at fixed dimension

Nonpure factors at $p<I$ and the bounded number of pure linear sites there have total core degree $O_{r,d,I}(1+E)=o(a)$. Keep their capped Schur spaces on surviving coordinates for use at the end. Their requested difference is $o(a)$.

For each remaining low type, pure with $i\ge2$, use the [rectangular multipliers](Pencil.md#1-three-rectangular-multipliers) at $p=d-2+i$. Their height range is precisely (C2). Use one common step $w$ for the finite list. For the label $\rho$ write $b_h=\rho_h-\rho_{h+1}$. Fix a small constant $0<\omega<1$. At height $h$ remove
$$
                 w\left\lfloor (1-\omega)b_h/w\right\rfloor
$$
columns, leaving a partition $\mu$ of size at most $\omega m+O_{d,I}(1)$. On the removed columns use a mixture of the invariant rectangles and the biased rectangles of (1) there. The available difference per removed box is $p/(d-1)$ for one letter, or $p/(2(d-1))$ for two letters. Use a proportion $\theta$ biased in the first case, and in the second case a proportion $2(d-1)q/(dn_2)$ at pure pairs and zero elsewhere. These proportions lie in $[0,1]$. Round the number of biased rectangles down at each height. Thus the total missed difference is at most $O_d(\omega a)+O_{d,I}(1)$.

In the matrix Cauchy domain use initial rows for all these highest polynomials. Their product is a core highest vector $v_\rho$ in the Schur factor of label $\rho-\mu$. Each multiplier survives the mixed restriction, so their product also survives. Use the unit vector on its line. It spans the highest line of the irreducible core module generated by that vector. For an empty product use the trivial module. Its weight has exactly the calculated differences. By (C3), for such a unit highest vector of weight $\lambda$ the sum of variances is $\sum_{i<j}(\lambda_i-\lambda_j)$, since the mean is the traceless part of $\lambda$. The same bound with dominant ordering holds for the auxiliary lowest line of Section 2. Across these finitely many factors and the auxiliary the variance is $O_d(a)$ at fixed $d$. In growing dimension there is only the auxiliary line and its variance is $O(da)$.

At the end we multiply by $\mathbb S_\mu A$ for the mixed coordinate space $A$. By Weyl dimension,
$$
         \dim\mathbb S_\mu A
             \ \ge\ \omega^{\dim A(\dim A-1)/2}\dim\mathbb S_\rho A,
$$
since every successive difference was retained to at least that fraction. The right side bounds a fixed positive fraction of the capped dimension. Over finitely many such low degrees this loses only a fixed factor. The sum of remaining core degrees is $O_d(\omega a)+O_{d,I}(1)$.

## 6. Projection and multiplication

For each Cauchy tuple form the tensor product of the following subspaces inside the ambient full core modules.
* The bidegree spaces from Sections 3–4.
* The lines of $v_\rho$ in their irreducible modules for the removed columns in Section 5.
* The auxiliary lowest line of Section 2.

Use the product Hermitian metrics. The expected Casimir is the sum of the individual sums of variances plus the squared norm of the **sum** of the traceless means, since the normalized trace on product spaces factors. The latter sum has norm $o(a)$ in growing dimension. In fixed dimension it is bounded by $O_d(\omega a)+o(a)$ by the rounding estimates. This uses that the preferred differences sum to $q$ before rounding, precisely canceled by the auxiliary line. Consequently the expectation is $o(a^2)$ in growing dimension. In fixed dimension it is at most
$$
                C_d a^2(1/b(I)+\omega^2)+o(a^2).
$$

Orthogonally project the ambient tensor product onto full core types of spread at most $v$, with $v=\epsilon a/2$ at fixed $d$, or a suitable $v=o(a)$ at growing $d$. The estimates hold uniformly over the selected profiles and labels. Choose $I$ large and then $\omega$ small enough in fixed dimension, so the expectation is at most $v^2/4$ eventually and the remaining degrees cost less than $\epsilon a/2$. By (C3) the compressed projection then has trace at least half the dimension of the original product space. Its eigenvalues lie in $[0,1]$. In particular, after projecting and then testing back on that product space, the rank is still at least half the original dimension. Choose accordingly many projected vectors with independent tests.

We justify that rank **after multiplying back** the small remainders. On the high-degree factors the test is coordinate projection to the two surviving sets and the chosen bidegrees. On the auxiliary it is projection onto its lowest line. For the removed columns the test is projection onto the highest lines of the irreducible modules just specified. These last tests need not be available directly on the output after multiplication. Instead, in each low Schur factor multiply in its matrix Cauchy domain by a weight basis of $\mathbb S_\mu A$, and then apply the mixed-coordinate restriction. Multiplication by the restricted $v_\rho$ is injective there, by the domain property.

For detail, suppose there is a nonzero linear relation among the resulting vectors, allowing all tuples of remainder basis elements. Apply the high-degree tests and the auxiliary test, which are on other factors. Order the weights of the low **core factors separately**, lexicographically on the concatenated weight tuples in a fixed order. Among nonzero coefficients take the greatest remainder weight tuple. In the weight obtained by adding all corresponding highest weights to this tuple, only the highest lines of the removed modules for that greatest tuple can contribute. Every other weight of each such irreducible is strictly smaller in lexicographic order, and mixed-coordinate deletion preserves the diagonal weights. This assertion takes place in the separately restricted core Schur factors before any alphabet multiplicity spaces are combined. The coefficient at this top tuple is a combination of the independent projected tests tensored with linearly independent products by the restricted $v_\rho$. It cannot vanish. This proves independence. The small nonpure and linear factors set aside in Section 5 can now be tensored back directly. Multiplying by a fixed nonzero vector of $\mathbb S_{\xi'} F$ on the auxiliary by Cartan multiplication is injective as well, with degree cost $O_r(d)$, which is absorbed in the remaining spread budget.

All multiplications here are equivariant on the full input modules before testing. Tensoring the remainders adds at most their total degree to spread. Thus the constructed vectors belong to the required combined types before coordinate restriction. Their restricted rank is bounded below by a fixed positive fraction of the capped count, using the Schur dimension bounds and the independent row and deficit multiplicities from Section 2. Summing over the profiles and Cauchy labels proves the claimed rank. $\square$
