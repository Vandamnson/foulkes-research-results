# Two symmetric donors with excess two below the number of sites

Research draft for review. Write $V_i=\operatorname{Sym}^i V$ and $P_T$ for the degree-$T$ part of the free symmetric algebra on $\bigoplus_{i\ge2}V_i$. Evaluate its generators by power sums at $n$ centered sites. For $n\ge5$ and $T=n-2$ the proposed result is the injectivity of
\[
     \operatorname{Sym}^2(V_n)\otimes P_T
       \longrightarrow R_n(2n+T) .
\]
Here the two donors are polarized on the same $n$ sites and multiplied together and by the evaluated coefficient. This is the symmetric double map needed at the first increment when $L=3a+1$. Its injectivity alone does not give the comparison.

## 1. Reduction to three finite maps

Use the maximal-length profile argument of [cap separation, Section 9](../cap-separation/Separation.md). A profile lists the degrees of the free power-sum generators. In a putative relation take the largest number $\ell$ of generators occurring with nonzero coefficient. Write the sites as directions times scales, divide by the square of the product of the scales and use separately centered blocks with independent common scales. A small block for a generator of degree $d_i$ has $k_i=2$ parallel directions with scales $(1,-1)$ if $d_i$ is even, and $k_i=3$ with scales $(1,1,-2)$ if it is odd. Its power sum is a nonzero scalar times the generator evaluated at that direction. The two transfers of $k_i$ letters to the direction are injective provided the donor degree remaining after each transfer is at least $d_i+k_i$.

First eliminate all profiles of length $\ell$ that have a part $d\ge4$. Keep that part for the last block and use the listed small blocks for the others. Extract precisely the specified degrees in the independent common scales. Each block must receive a generator, so maximality forces one per block. The final size is
\[
                 m=2+d+\sum_i(d_i-k_i).
\]
This is at least $d_i+k_i$ for every small block, since $2+d\ge2k_i$. On the last block $m\ge d+2\ge6$. The argument of cap separation, Section 9.2, needs only three independent scales and $m-1\ge d+1$. Indeed with $m-3\ge3$ free coordinates one can use the three distinct pair sums there to make the coordinate powers independent. This eliminates the chosen coefficient.

If the profile has both a two and a three, reserve a three and process all other threes before the twos. While processing threes there are at least seven positions left after each transfer, since a pair still waits. While processing twos there are at least five. These exceed or equal the required six and four. The final block is five positions with one cubic. The same final test works when the entire profile is a single cubic.

For all twos keep two generators for the last block of six positions. There are at least two twos since $n\ge5$. For all threes with $\ell\ge2$ keep two generators for the last block of eight positions. The small blocks are injective since at least six or eight positions respectively remain. Each small block has degree two or three and must receive exactly one generator. The last block may receive a single generator of twice the indicated degree. For total degree six the other possibility $4+2$ at length $\ell$ has already been eliminated, and $2+2+2$ would exceed $\ell$. Thus the three final tests on $m$ sites have domains
\[
\begin{array}{c|c}
 m&\text{domain}\\ \hline
 5 &\operatorname{Sym}^2(V_5)\otimes V_3\\
 6 &\operatorname{Sym}^2(V_6)\otimes (V_4\oplus\operatorname{Sym}^2(V_2))\\
 8 &\operatorname{Sym}^2(V_8)\otimes (V_6\oplus\operatorname{Sym}^2(V_3)).
\end{array}
\]
The two summands in each of the last two lines must be tested together. Equivariance and injectivity on the last block work also with the other directions as independent coefficient variables. The nonzero scalar factors from the small blocks and the permutations of identical generators preserve injectivity. The resulting contradiction rules out every possible maximal profile.

## 2. Finite certificates

In the first line all shapes have length at most three and dominate $(5,4,4)$ by their size. In the other two lines put $t=2,3$ respectively. Every constituent dominates $(m,m,2t-2,2)$. In fact the first two rows contain at least $2m$ boxes by applying Pieri to the degree-$m$ donors first. Starting with the coefficient instead, its second row has length at most two by the symmetric square formula for $t=2,3$. Two horizontal strips of length $m$ therefore give length at most four and fourth part at most two. These inequalities imply the claimed dominance. A nonzero kernel would contain a vector of the specified weight by the weight criterion for Schur modules.

For each weight enumerate unordered pairs of donor monomials and the single coefficient monomial or unordered pair of coefficient monomials that give that weight. For a site list $z$, write $e_\alpha$ for the coefficient of $x^\alpha$ in $\prod_i(z_i\cdot x)$ and $s_\gamma=\sum_i z_i^\gamma$. The columns are the evaluations of $e_\alpha e_\beta s_\gamma$ and, when present, $e_\alpha e_\beta s_\gamma s_\eta$. The use of product coefficients changes the polarization normalization by invertible column factors over the rationals.

The [matrix generator](blocks_test.py) uses seed 37 and the last site is minus the sum of all previous sites. The three square matrices of sizes $64,777,4213$ respectively have [determinants](blocks_test.txt) $51207,31974,48422$ modulo $65521$. The [integer elimination](determinant.cpp) uses signed 64-bit storage, with each entry changing at most $4213$ times by a product of residues. These nonzero determinants certify full column rank in characteristic zero. No estimate of a random success probability is used.
