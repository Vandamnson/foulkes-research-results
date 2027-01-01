# Distinguishing permutations by minors

Use $a,q,D,R,J,m_0$ as in the [finite theorem](Proof.md#1-statements), with its hypotheses. We record
$$
        q\ge 7a/8,\qquad D J^2\le R,\qquad
                  32J^2\log(2a)\le m_0,\qquad 512DR\le a .
$$
Indeed $E\le11T$, $T\le a/(3\cdot 512D)$, and
$D\le8R/T$, $J^2\le m_0\le\sqrt T/4$, $T\ge1024$.

## 1. The projection estimate

Let $m_0\le m\le R$. On $\mathbb C^{m+1}$ let $G$ permute disjoint blocks of coordinate vectors independently, with at least $J$ coordinates fixed. Suppose all moving blocks have size $D$, except possibly one of smaller size. Let $\eta$ be a partition padded to $m$ parts with $\eta_1\le q$ and $\eta_J\le q-a/2$. Put $\alpha=(q,\eta)$.

**Lemma.** For every one-dimensional character $\chi$ of $G$,
$$
   \dim\operatorname{Hom}_G(\chi,S_\alpha\mathbb C^{m+1})
       \ \ge\ \frac{e^{-m/16}}{|G|}\dim S_\alpha\mathbb C^{m+1}.        \tag{1}
$$
In particular the choice of signs on the blocks is immaterial for the estimate.

Represent $S_\alpha$ by products of leading row minors of an $(m+1)$-square variable matrix, with column heights of the diagram giving the orders of the minors. Thus a minor of order $j$ uses rows $1,\ldots,j$, with arbitrary matrix columns. Matrix Cauchy identifies this space for the action on columns by taking highest vectors for the row action. Equivalently the span of products is a nonzero invariant subspace of that irreducible module. Multiplication of such polynomials adds diagrams row by row. Only column permutations are used for $G$.

## 2. Choosing the columns of the diagram

Among the $\lfloor a/4\rfloor$ rightmost columns of $\alpha$, all have heights between 1 and $J$, since $\alpha_{J+1}=\eta_J\le q-a/2$. Let $c_j$ count those of height $j$. For each $j$, make $\lfloor c_j/D^2\rfloor$ bundles of $D^2$ columns of height $j$. A bundle can serve $j$ moving blocks. The available capacity is at least
$$
      \sum_{j=1}^J j\lfloor c_j/D^2\rfloor
            \ \ge\ \frac{\lfloor a/4\rfloor}{D^2}-J(J+1)/2
            \ \ge\ m/D+2 .
$$
For the last step use $a\ge 512DR$ and $DJ^2\le R$. There are at most $m/D+2$ moving blocks. Assign them in order, filling all chosen bundles except possibly the last.

Let $\beta$ be the partition with exactly the chosen columns, $\gamma$ the one with the remaining columns, so $\alpha=\beta+\gamma$. There is no requirement that chosen columns stay consecutive. In particular
$$
   \ell(\beta)\le J,\qquad \beta_1\le a/4,\qquad
         |\beta|\le D^2(m/D+2+J)\le4DR .                            \tag{2}
$$
When $G$ is trivial take $\beta$ empty.

## 3. Interpolation on a permutation orbit

For a generic complex matrix $Z$, evaluations at its translates under $G$ map the module of shape $\beta$ onto all functions on $G$.

First consider a single bundle, at height $j$, assigned at most $j$ blocks. Use only matrix columns belonging to its blocks and $j$ fixed columns. For a special matrix, take the first $j$ entries in the fixed columns to be the standard basis of $\mathbb C^j$. Give each assigned block its own one of these directions. In that block the top $j$ entries of the matrix columns are distinct scalar multiples of the assigned direction.

For any desired permutation within a block, prescribe the scalar at each position. For every such position and each unwanted scalar $c$, take the factor “scalar at this position minus $c$”. There are at most $D(D-1)$ factors per block. Their product is nonzero at just the prescribed assignment.

One minor implements one factor in each assigned block simultaneously. In the list of fixed columns, replace the column of the block's direction by the tested position minus $c$ times that fixed column. At the special matrix the determinant is the product of the chosen factors. For a direction with no test to perform, leave its fixed column unchanged. The determinant expands into a linear combination of allowed minors. Multiplying $D^2$ such determinants, including unused all-fixed determinants, realizes the desired delta function up to a nonzero scalar. This proves full evaluation rank on the permutation groups of the assigned blocks.

Full rank is a nonempty Zariski-open condition on the matrix. There is a common nonempty open set for all bundles, even when they use the same fixed columns at different heights. At any matrix in this intersection multiply the interpolating polynomials for the bundles. Each is unaffected by the other blocks. Their products belong to the module of shape $\beta$, proving the assertion.

Choose $|G|$ polynomials $P_i$ of shape $\beta$ whose translates give an invertible evaluation matrix on a nonempty open set. Map the module of shape $\gamma$ to $|G|$ copies of the $\chi$-subspace of shape $\alpha$ by
$$
                   f\longmapsto
       \left(\sum_{\pi\in G}\chi(\pi)^{-1}\pi(P_i f)\right)_i .
$$
A kernel element has all its translates zero on this open set, by the invertible evaluation matrix. It is therefore the zero polynomial. In particular the desired dimension is at least $\dim S_\gamma/|G|$.

## 4. Dimension loss

Use the Weyl dimension formula for $\dim S_\alpha/\dim S_\gamma$, in rank $m+1$. For pairs $i<k\le J$ each ratio is at most $2a$, as $\alpha_1=q\le a$, $m\le a$, and the denominator is at least one. Pairs with $J<i<k$ contribute one. For $i\le J<k$, a nontrivial ratio requires $\beta_i>0$. Then $\gamma_i\ge q-\lfloor a/4\rfloor$, since only rightmost columns were removed from the diagram. Also $\gamma_k=\alpha_k\le q-a/2$. Thus the logarithm of that factor is at most
$$
           \log\left(1+\frac{\beta_i}{\gamma_i-\gamma_k+k-i}\right)
                   \le 4\beta_i/a .
$$
Together the logarithms are at most
$$
           \binom J2\log(2a)+4m|\beta|/a
              \le m/64+16mDR/a\le m/16 .
$$
With the interpolation from Section 3 this proves (1). $\square$

The argument allows $D$ to grow. The number of boxes used, the loss of dimension and the order of the group have distinct roles in (1) and in its [application](Orbits.md).
