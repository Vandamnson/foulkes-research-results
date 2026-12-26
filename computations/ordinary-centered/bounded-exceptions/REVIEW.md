# Internal review

Self-review of the [comparison](Proof.md) and [binary monomial argument](Monomials.md). Independent review and formal verification remain pending.

## 1. Projection range and site count

In the ordinary application $N$ is one plus the number of exact $a$ rows through $a-1$, assuming $\lambda_{a-1}\ge a$. The new projection argument only needs the range $192\le N<a/2$. The [earlier result](../distinguished-site/Proof.md) supplies $N\ge a/2$. For the remaining range with penultimate row at least $a$, the case $N=1$ already follows from [one deficit](../one-deficit/Comparison.md). The unresolved count after this reduction therefore lies between one and 190 exact $a$ rows. The lengths of other rows and $a$ may still grow. Outside these penultimate-row hypotheses no general reduction to this count is asserted.

The replacement of the projection lemma in the previous arguments requires the same kernel, including the product itself for odd degree. Both second images in those arguments need only a constant margin in $N$. Their dimensions count row multiplicities by equivariance, with the restriction separating the two images.

## 2. Adjusting the first exponents

During development the unadjusted balanced list failed when one degree equaled $a-1$ and all remaining first and second exponent pairs were proportional. The [explicit family](Monomials.md#5-why-an-unadjusted-first-list-can-fail) has an actual zero projection. The revised theorem specifies the first exponents it uses. For $L\ge N-2$ the adjustment leaves at least two occurrences of adjacent integers, even before choosing which large degree to omit. Any one deletion retains both values. For $L<N-2$ a proportional small list of positive entries instead has enough total degree to add a further position if the first excess is one.

At $M\ge3$ the bound $a\ge128M$ guarantees at least fifteen selected positions in Section 3. The three smallest positive second entries in the all-positive case cost at most the available excess over $c$ by the two length estimates. A reserve of three columns leaves twelve positions for two groups of six. Their first exponents are at least $4M$ per group. When the selected excess can reach $4M$ or $4M+1$, the reserve uses at least two contractions, so only orders below $4M$ are needed on the free columns.

## 3. Two adjacent orders

At fixed binary weight, the monomial basis diagonalizes the first-factor Cartan operator with distinct eigenvalues. The two cross terms of the total lowering times raising operator connect all these monomials. This proves irreducibility of the pair on this weight space. The tridiagonal property in the coupled basis uses the tensor operator of highest weight two, and self-adjointness shows a zero adjacent entry would disconnect the pair. Thus an eigenvector cannot have two successive zero coordinates. The [local test](adjacent.txt) checks this on 247,924 individual orders, including individual zeros. In the diagonal case parity then decides the even orders.

The [certificate tests](certificates.txt) use exact arithmetic with a term-ratio recurrence and assert that both neighboring choices are exercised. They include constructions at $N=192$ and above. They test selected couplings. The full plethysm multiplicities at these large degrees have not been computed here.

## 4. Isolating the first variation

Moving a repeated factor entirely toward one coordinate ensures a fixed weight has only one candidate variation at the chosen center. Other centers are separated by $a>4M$. It is essential that the first variation itself be nonzero, as well as that one test kill it and detect the old image. Section 4 of the proof gives these two tests separately. Multiplication in the two outside groups permits full support of the exponents. The exceptional case $v=t\varepsilon_i$ only needs an upper bound of one dimension.

The [independence check](variation.py) uses a different calculation. On total binary weight zero the invariant projector is the sum of $(-1)^k F^{(k)}E^{(k)}/(k+1)$ with divided powers. Indeed on a weight-zero line of highest weight $2s$ the eigenvalue is the sum of $(-1)^k\binom{s}{k}\binom{s+k}{k}/(k+1)$, equal to one at $s=0$ and zero otherwise by the alternating binomial difference of a polynomial of degree $s-1$ for $s>0$. Local matrix entries of divided raising then lowering are convolved by total order. The two-by-two principal determinant tests independence by positivity in the invariant monomial normalization. A diagonal change to normalized monomials leaves this determinant unchanged. The chosen sample sizes include dimensions below the theorem's threshold for this local test.
