# Restricting a polynomial with no site of degree one

Local proof draft, 15 December 2026. Let $C$ be a complex $h$ by $n$ matrix with every $h$ columns independent, $1\le h<n$. Let $X$ be a matrix of indeterminates with $n$ columns and any fixed positive number of rows. Put
\[
            K_C=\{X:CX^\top=0\}.
\]
We say a polynomial has no singleton if in each of its monomials the total degree at each column of $X$ is zero or at least two.

**Lemma.** If $F$ is homogeneous of degree $m$ with no singleton and
\[
                               n\ge m+2h-1,                        \tag{1}
\]
then $F|_{K_C}=0$ implies $F=0$.

For $m=0$ this is immediate. We show inductively that every partial derivative of order $j$ vanishes on $K_C$, starting with $j=0$. Fix one such derivative $G$ for $j<m$, and let $I$ be the set of columns used in taking it, with $|I|\le j$. At each $X$ in $K_C$, the gradient of $G$ annihilates the tangent space $K_C$. Thus each row of the gradient lies in the row space of $C$, by the bilinear pairing. If a column outside $I$ is zero, all the entries of the gradient in that column vanish. Indeed differentiating $F$ in other columns does not create terms of degree one there. It follows that the **whole** gradient vanishes at any point of $K_C$ with $h$ columns zero outside $I$, since every $h$ columns of $C$ are independent.

Choose any $n-h$ columns of $X$ as free coordinates on $K_C$. The remaining ones are determined linearly, again by the hypothesis on $C$. At least $n-h-j$ of the free columns avoid $I$. In these free coordinates each entry of the restricted gradient is a polynomial of degree at most $m-j-1$ vanishing whenever any $h$ of the indicated columns are zero. There are at least $h$ indicated columns by (1). A nonzero monomial would have to use at least
\[
                        n-h-j-h+1\ \ge\ m-j
\]
of them, since otherwise setting $h$ of the omitted columns to zero would preserve that monomial. Distinct surviving monomials stay distinct. This contradicts the degree bound. Thus every derivative of order $j+1$ vanishes on $K_C$. At order $m$ this says all coefficients vanish.

## A limitation

The bound need not be optimal. For $h=1$ it is sharp in degree two. Take $n=2$, $C=(1,1)$ and $F=x_1^2-x_2^2$ in one row. This vanishes on the kernel and is nonzero. In this case (1) reads $n\ge3$, so the example is one column below it.

In fact there is an example for every $h$ with $m=2,n=2h$. Take one row of $X$, index the columns by $i=0,\ldots,n-1$, and use $C_{ki}=i^k$ for $0\le k<h$. Write $v_i=(-1)^i\binom{n-1}i$. Then $K_C$ consists of $x_i=v_i p(i)$ for polynomials of degree at most $h-1$, by dimension and the vanishing of the finite difference of order $2h-1$ on polynomials of degree at most $2h-2$. Consequently
\[
                            \sum_i x_i^2/v_i=0
\]
on $K_C$, by that same identity applied to $p^2$. This is a failure for a particular full-spark matrix in the unrestricted polynomial lemma. The construction does not show a rank defect in the ordinary comparison.
