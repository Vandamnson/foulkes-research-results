# A single weight test for the next kernel

This supplements Section 7 of [Pairs and triples](Blocks.md). It gives a finite test in any specified rank and a candidate for the next step. The test has no asymptotic extrapolation.

Let $n=a+1$ and consider the outer increment at tail size $2n$. On $r$ letters take the multiplication map of Section 7 with source of character
\[
                  h_n P,\qquad
        P=\left[\mathrm{degree}\ n\right]\sum_{l\ge0}
                         h_l\left[\sum_{d\ge2}h_d\right].
\]
The map lands in the positive-site quotient with no cap. For testing ranks we follow it by evaluation on $n$ vectors with sum zero. Every relation in that quotient vanishes on every such configuration. We need only this implication.

## Detecting all possible extra summands

Every constituent of $P$ has length at most $\lfloor n/2\rfloor$ by Pieri. Tensoring with $h_n$ adds a horizontal strip of size $n$, so every possible label $\xi$ in the source has first row at least $n$ and length at most $1+\lfloor n/2\rfloor$. Choose $2\le r\le1+\lfloor n/2\rfloor$ and put
\[
          w=(n,w_2,\ldots,w_r),\qquad
          w_2+\cdots+w_r=n,\qquad 0\le w_2-w_r\le1
\]
with decreasing weak order.

Every source label with at most $r$ rows dominates $w$. One can transfer any excess of the first part above $n$ into smallest later parts and then balance the last $r-1$ parts by moving single boxes from a largest part to a smallest one whenever their difference exceeds one. Sorting after each move gives weakly decreasing dominance. Thus $w$ occurs in every such representation by the semistandard tableau weight criterion. Alternatively, the individual weight moves follow by the lowering operators for the corresponding pairs of letters and permutation of weights.

Consequently if the kernel at weight $w$ has the dimension predicted by Section 7, the kernel is exactly the sum of the two forced modules in all shapes on these $r$ letters. When $r=1+\lfloor n/2\rfloor$ this proves the kernel assertion on all alphabets for that $n$. Indeed the maps defining the quotient and multiplication are natural under restriction of the alphabet. A nonzero highest kernel vector of length at most $r$ uses only the first $r$ letters and remains a kernel vector upon setting every other letter to zero. This also preserves the two forced submodules and their multiplicities.

Put $L=\prod_{i=2}^r(w_i+1)$. There are $L$ ordered splits of $w$ into two weights of size $n$, since the first coordinate is determined by all the others. There is at most one equal split. Thus the alternating square contributes $\lfloor L/2\rfloor$. The rectangle $(n,n)$ contributes one, by deleting the $n$ first letters from its tableau and sorting the remaining row. Our predicted dimension is
\[
                          \lfloor L/2\rfloor+1 .
\]

## Exact rank certificates

Use products of polarized power sums as a basis of $P$. They span by expanding a product and inducting on coincidences of sites. Merging two positions with degree at least two keeps that lower bound. Independence follows from the character computation in Section 7.

At the chosen weight the columns are indexed by a coefficient of $\prod_i\langle t,v_i\rangle$ times a product of power sums $\sum_i v_i^\alpha$ with $|\alpha|\ge2$. The total powers from the latter factors form a weight $u$ of size $n$ with $u\le w$, and the coefficient of the product of linear forms has exponent $w-u$. The program verifies the number of these columns independently using the multiset recurrence. It evaluates them on centered configurations reduced modulo the prime $8191$. Each such row is the reduction of an integer evaluation, taking the last site to be the exact negative sum of the preceding sites before reduction. Hence this rank is a lower bound for the complex rank. The two explicit submodules give the matching upper bound.

The elimination in [critical.py](critical.py) packs digits in base $2^{32}$. Each digit before reduction is smaller than $8191^2$. The first fold adds the low thirteen bits to the remaining bits. Since $2^{13}\equiv1$ modulo the prime, the value is unchanged modulo that prime. After the second fold every digit lies between zero and $8191$, and a digit equal to the prime is replaced by zero. The script compares the packing operation with individual modular reductions, including extremal inputs.

See [the exact dimensions](critical.txt) for the test results. These calculations are evidence for a uniform kernel identity. They do not justify passing from one $n$ to another. The rank needed to make the assertion on all alphabets increases with $n$.
