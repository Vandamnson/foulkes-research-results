# Internal review of the two degree bounds

[Manuscript](Comparison.md) · [Guide](README.md)

This is a self-review and a record of exact calculations. There is no external referee report or Lean certification.

## Mathematical checks

1. **The mixed quotient.** Throughout the four terms of $B(r,c)$ the first row changes and the tail stays fixed. The space at the smaller site count embeds by multiplication by the constant bracket, and decreasing the cap means discarding the highest-degree generators. Inside a common space these two operations commute and the intersection is the rectangle with both bounds lowered. This remains true on translation invariants, including when a first row is illegal. For the nonempty tail the axis terms vanish. Telescoping gives (3) with the indicated orientation.

2. **The transfer.** In (5) the coefficient of each monomial in the brackets of degrees at least two is a polynomial in two sets of ordinary variables. The initial number of linear brackets is at most $j-1$. Consequently the initial weight difference is at least $i-j+1$ and the power $i-j$ of the lowering operator is injective even when the final weight is negative. Each linear bracket differentiates to zero in the quotient. This last assertion would fail in the space before killing the constant bracket.

3. **Second cohomology.** On two-cochains the selected rows $s<t$ contribute $\mu_s-s+\mu_t-t+1\le\rho_1+w-1$. The nonnegative sum of raising norms is retained to the extent of the bound $\rho_1-E_{00}$. Indeed $E_{10}E_{01}=E_{01}E_{10}+E_{11}-E_{00}$. The sum over all letters commutes with the transverse group. The resulting lower bound for the Laplacian is $N-d+3-w$, positive even when $d+w=N+2$. Dropping the raising norms altogether could give zero at this endpoint. The exterior letters must be included when computing the type and $E_{00}$.

4. **The two lifts.** The first uses $H^1(Q_{i,j-1})=0$ in the specified type, obtained from $H^1(P_{i,j-1})$ and $H^2(P_{i-1,j-1})$. The second uses $H^1(P_{i-1,j})$. For $j\ge4$ the bound $d+m\le(i-1)(j-1)+4$ suffices for the two first-cohomology tests and the two-box gap $m-w\ge2$ supplies the other test. The lifted tensors are distinguished by their single top bracket modulo both smaller bounds.

5. **Detecting the input.** For the reverse side the map to positive sites can hide a term from the preceding cap. When $d+m\le(i-1)(j-1)+1$ lifting at that preceding cap removes it. At $h=j$ the proof instead extracts the actual top bracket first. The residual tail has at least $j-2$ rows, so it cannot come from $j-2$ sites after including the initial letter. This makes the projection injective. For $h<j$ the area estimate uses the smaller height. At $j=4$ the possible exception $(5,4,(6,2))$ requires the separate centered cubic argument. The stronger chain (7) is only used with $w\ge2$. For instance at $(5,4,(7))$ the four numbers are $1,0,0,1$. Section 5 uses the column identity there.

6. **Endpoints and strictness.** At $j=3$ and $w\ge2$ the only relevant tail is $(i,2)$. The short preceding first row at $i=4$ gives coincident shifted exponents. At full height in Section 6 the additional mixed term is $(i,j)=(a+1,a-1)$, so the opposite orientation has zero source. The number of site assignments is $(a^2-a+4)/2$. The cyclic assignment is within capacity on $a+1$ sites for all odd $a\ge5$, including equality at five. Every determinant occurs as a square and the remaining factors have positive evaluations on the chosen real inputs.

7. **Remaining cost.** For (9), in the quotient by the preceding cap every surviving monomial has a bracket of degree $i$. Filtering by total degree in brackets of degree at least $j$ gives an upper bound on the invariant space, since passing to leading components can introduce new invariants. An equality was not assumed. The failure at $(7,5,(7,5,3))$ concerns the first inequality of (7) outside the claimed range. The mixed difference has the desired sign there.

## Exact calculations

* [mixed.py](mixed.py) uses the logarithmic derivative of the multiset generating function for all degree-$c$ monomials. A signed permutation sum computes each Schur multiplicity directly on its own alphabet. The [grids](mixed.txt) overlap. They check 1,591 instances of (2) with $h\le j$, $m\ge i$ and legal largest rectangle, including 594 at $m+w=i+j-1$. In 231 instances $d+m>(i-1)(j-1)+1$. There are 377 checks of the full telescoping formula under (1) in the grids. The two additional full-height examples give $(S,T)=(1,4),(1,10)$ and extra mixed terms $1,3$.
* [singleton.py](singleton.py) forms the exact matrices of simultaneous derivatives and simple raising operators on products of a donor and positive brackets. Integer elimination with relation vectors and division by common factors constructs bases over the rationals. It checks that the intermediate transfers remain in the joint kernel and tests linear independence at the end. The [six grids](singleton.txt) include 291 shape instances, 270 transferred columns and 113 comparisons of the four quantities of (7). Some small-letter checks of that chain are outside its stated $w\ge2$ range. The final three examples test its failure beyond the sum condition by comparing with the full character calculation.

The finite grids test the proof and the boundary conventions. The proposed uniform result relies on the mathematical argument.
