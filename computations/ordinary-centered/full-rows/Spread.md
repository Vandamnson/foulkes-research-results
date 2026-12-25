# Keeping the core close to a rectangle

Companion to [Theorem 1](Proof.md). Write $F=\mathbb C^d$. The spread of a polynomial type $\gamma$ on $F$ is $\gamma_1-\gamma_d$, padding by zeros. A vector has spread at most $u$ if all irreducibles in its group span do. Bounds add on tensor products by the extreme weight bounds.

**Lemma.** Work along the sequences of [Section 2](Proof.md#2-reduction-and-the-free-spaces), with $J\asymp a$. In the target free residual space of each count $n_0$, keep both prescribed highest types. There are linearly independent vectors as follows, still independent upon the indicated restriction.

* For $d$ fixed, delete the three sets of pivots for the contraction and replacement chart. For every fixed $\epsilon>0$ we may keep at least $c_{\epsilon,d}N_{n_0}$ vectors with spread at most $\epsilon a$, with $c_{\epsilon,d}>0$.
* For $d\to\infty$, delete all residual coordinates with at most $d/4$ distinct core letters. We may keep at least $N_{n_0}/2$ vectors of spread $o(a)$.

All spread bounds apply **before** restriction. All estimates are uniform over the profiles in each problem.

## 1. A trace estimate with a restriction

Use unitary metrics on the Schur realizations. Let $P=\operatorname{Sym}^p F$ and let $A\subset P$ be the span of a permutation-stable subset of the monomials, of dimension $B\ge1$. For a partition $\nu$ of size $n$ with $\ell(\nu)\le B$, consider $\mathbb S_\nu A$ inside $\mathbb S_\nu P$. Write $\mathcal C_d$ for the sum of squares of the infinitesimal actions of an orthonormal basis of traceless Hermitian matrices for the trace metric. The normalized trace of its compression satisfies
$$
 \frac{\operatorname{Tr}_{\mathbb S_\nu A}\mathcal C_d}
           {\dim\mathbb S_\nu A}
                      \le 3p(p+d)n(1+n/B).                         \tag{1}
$$
The trace notation includes orthogonal compression. Every single infinitesimal action has compressed trace zero.

Indeed let $H,L$ be the two parts of a generator acting from $A$ into $A$ and $A^\perp$. Then $\operatorname{Tr}H=0$ by invariance under permutations and diagonal unitaries. Compute the mean squared norm of the action in a tensor realization on $n$ slots. The terms using $L$ in different slots are orthogonal, also to the terms in $A^{\otimes n}$. Together their contribution is $n\operatorname{Tr}(L^*L)/B$, by unitary invariance on $A$ and evaluation at the identity. The $H$ part has mean square
$$
     \frac{\mathcal C_B(\nu)}{B^2-1}\operatorname{Tr}(H^2),\qquad
 \mathcal C_B(\nu)=\sum_i(\nu_i-n/B)^2+\sum_{i<j}(\nu_i-\nu_j)
                                                   \le n^2+Bn .
$$
For $B=1$ omit this part. Otherwise the trace form is invariant under conjugation, hence proportional to the trace metric on the traceless matrices. Summation over an orthonormal basis gives the factor by the quadratic Casimir formula. The trace of the action itself vanishes by the same invariance. Summing $\operatorname{Tr}(H^2+L^*L)/B$ over core generators gives the eigenvalue on $P$, at most $p(p+d)$. This proves (1).

On products the bounds add, since the cross terms have zero trace. Tensoring with any multiplicity space with trivial core action does not affect the normalized traces. Let $U$ be the product of the indicated smaller spaces, and project in the ambient product to core types of spread at most $v$. The Casimir dominates half the squared spread by the displayed formula. If the bound for the mean on $U$ is at most $v^2/4$, the compressed projection has trace at least $\dim U/2$. Its eigenvalues lie in $[0,1]$, so its rank is at least $\dim U/2$. Thus we get this dimension of independent projected vectors even after restricting back to $U$. In the Cauchy expansion of [the main proof](Proof.md#2-reduction-and-the-free-spaces), restriction of core coordinates is precisely the induced Schur projection on each summand. This follows by functoriality, with orthogonal inclusions in the unitary metrics.

## 2. Fixed dimension and bounded pure degrees

We first record an invariant needed for a single pure type $i\ge2$. Put
$$
      p=d-1+i,\quad D=\binom{p+d-1}{d-1},\qquad
      D_0=\dim P_{r,i,0}\le\binom{p+d-3}{d-2}\le D/3 .
$$
The last ratio is $p(d-1)/((p+d-1)(p+d-2))\le1/3$ for $d\ge4$. For each $1\le h\le D_0$, there is a positive integer $w$ such that
$$
                     (\mathbb S_{(w^h)}P)^{\mathrm{SL}(F)}\ne0.    \tag{2}
$$

Here are details allowing $p,d$ to have common factors. Rotate the $d$ letters cyclically. Every monomial of period less than $d$ is a repetition at least twice, and for each possible proper period the initial string has length at most $\lfloor d/2\rfloor$ and sum at most $\lfloor p/2\rfloor$ fixed by the period. The total number is at most
$$
       \lfloor d/2\rfloor
       \binom{\lfloor p/2\rfloor+\lfloor d/2\rfloor-1}
             {\lfloor d/2\rfloor-1}\le D/2 .
$$
Indeed split the letters and degree into their lower and upper halves. The complementary factor $\binom{\lceil p/2\rceil+\lceil d/2\rceil-1}{\lceil d/2\rceil-1}$ is at least $d$ (at $d=4$ use $p\ge5$). Also $D\ge6d$ since $p\ge d+1$ and $d\ge4$. So there are at least $D/3$ mixed monomials in full orbits after discarding the $d$ pure powers.

Write $h=ud+s$, $1\le s\le d$. In the dual space of forms take $u$ such mixed orbits and $s$ orthonormal Fourier combinations of the pure powers. The sum of the diagonal weights is constant in the core index. Off-diagonal units have zero compressed trace since different pure powers differ by more than one replacement and each mixed vector is a monomial. The Plücker vector is therefore balanced. By [the balanced orbit argument](../exterior-rectangle/Comparison.md#6-balanced-planes-of-forms) some positive-degree invariant is nonzero there. Pullback to frames gives (2) by matrix Cauchy. Use powers to choose one $w$ for these finitely many heights.

For $0<q<1$ and $\nu$ of length at most $D_0$, write $b_h=\nu_h-\nu_{h+1}$. Remove $w\lfloor(1-q)b_h/w\rfloor$ columns of height $h$ and call the remaining partition $\mu$. Then
$$
      |\mu|\le q|\nu|+w D_0(D_0+1)/2,\qquad
      \dim\mathbb S_\mu P\ge q^{D(D-1)/2}\dim\mathbb S_\nu P .
$$
The dimension inequality follows from Weyl's formula since all successive differences retain at least fraction $q$. Multiplication by the removed rectangles using (2) embeds $\mathbb S_\mu P$ into $\mathbb S_\nu P$ equivariantly for $\mathrm{SL}(F)$. Indeed use highest vectors for the second group in the polynomial domain $\operatorname{Sym}(P\otimes\mathbb C^{D_0})$, taking products on initial rows. On the image the spread is at most $p|\mu|$, since a determinant shift leaves it unchanged. This obtains any desired fixed small fraction of the original degree as a spread bound, up to a bounded error, at a constant dimension loss.

## 3. Combining the estimates at fixed dimension

Use the decomposition (4) of the main proof. Set $p=p_d$ on each type, $n=n_{ij}$ and $D=\dim P_{d,i,j}$. For each of $(1,0),(0,1),(1,1)$ choose a copy of the old core coordinate space among the nonpivot coordinates by [the three dimension inequalities](../paired-sites/Slice.md#4-embedding-and-returning-to-polynomial-solutions). No pair pivots are used. These factors together have total core degree $O_d(E+L)=o(a)$ by (2) of the main proof, including the exterior bound on $(1,0)$. On every other factor one can initially use the whole new core space since $D\ge\dim P_{r,i,j}$. Its Schur dimension is at least the old one.

Take a large fixed cutoff $I>d+1$. On the product of the factors with $p\ge I$ use Section 1 with $A=P$. Since $\sum np=(d-1)n_0+J-E=O_d(a)$ and $\max p\le d-1+L=o(a)$,
$$
 \sum_{p\ge I}np(p+d)=o(a^2),\qquad
 \sum_{p\ge I}n^2p(p+d)/D
         \le 2\left(\sum np\right)^2/\binom{I+d-1}{d-1}.
$$
Choose $I$ so large that at least half the dimension is available at spread $\epsilon a/3$ for all sufficiently large $a$. The remaining factors with $p<I$ and deficits use core degree at most $IE=o(a)$. Finally on the finitely many pure types below $I$ with $i\ge2$ use Section 2 with $q$ so small that $q\sum np+O_{d,I}(1)\le\epsilon a/3$ eventually. The product of the dimension fractions is bounded below by a positive constant. These choices cost at most $\epsilon a$ in total spread and restriction leaves the selected vectors independent. Different Cauchy summands and profiles remain separate under the indicated coordinate projections. Tensoring with the unchanged multiplicities and summing proves the first assertion.

## 4. Growing dimension

On every occupied type $p\ge d-r$ since $p_r\ge0$. Use for $A$ all core monomials supported on more than $d/4$ letters. For a uniform degree-$p$ monomial, expected support is $dp/(p+d-1)$ by counting those omitting a given letter. This is at least $0.49d$ eventually, so $B=\dim A\ge0.3D$. At every step of increasing the core dimension and degree by one, the ratio of the previous dimension to the new one is
$$
               \frac{(t-1)p_t}{(p_t+t-1)(p_t+t-2)} .
$$
It is at most $0.3$ for all sufficiently large $t$, uniformly in $p_t\ge1$, by the arithmetic-geometric mean bound on $p_t(t-1)$. Thus $B$ eventually exceeds the old dimension on all types. Also $B_{\min}=\min B$ grows at least exponentially in $d$ by $p\ge d-r$.

Use Section 1 on all the factors. Now $\sum np=O(da)$, $p\le d+i$ and $\sum ni^2\le LJ$, so
$$
 \sum np(p+d)=O(d^2a+La)=o(a^2),\qquad
 \sum n^2p(p+d)/B\le 3\left(\sum np\right)^2/B_{\min}=o(a^2).
$$
In the latter inequality $p\ge d-r$ is used again. The uniform $o(a^2)$ bound in (1) permits a common threshold $v=o(a)$ with compressed rank at least half on every summand. Summation proves the second assertion. $\square$
