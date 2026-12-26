# Internal review

This is a self-review of [the argument](Proof.md) and its checks. Independent mathematical review and formal verification are pending.

## 1. Width, parity and the two maps

The width $a$ leaves degree one more in the row column than in the core column on each old site, regardless of parity. This positive degree kills all but a single term of the first sum at a zero column. The permutation character is symmetric for even $a$. The first map uses a row-equivariant section before summing, as in the [odd case](../split-quadratic/Proof.md#3-restricting-the-first-map). The restriction is independent of the section.

For even $a$, the coalesced product itself survives projection. At last row zero the entire restricted kernel consists of the pure powers with polynomial coefficients. Each coefficient has degree $a+1$ in the distinguished column, and polarization of the symmetric multilinear part gives the degree $a-1$ symmetric factor. General fibers separate the powers. Thus there is no further quotient of this module to take.

The second map uses a degree-$a$ column and $a$ linear columns. Each term vanishes when any column is zero. The two groups in the nonvanishing proof both have at least two members, so products of brackets kill all terms with center outside the first position. For $t=a-1$, the group with $a-3$ nonzero entries needs at least two of them, explaining the size restriction in this test. Each leading coefficient is computed on arrays satisfying both equations. The tests at zero columns can be made on arbitrary arrays since this vanishing holds before taking the quotient.

Pieri gives the additional summand $(a,a)$ with multiplicity one. The claim of strictness is a lower bound on the difference. For instance at $a=10$ the [actual multiplicities](weights.txt) at this label are $37$ and $3262$.

## 2. Projection checks

For $N\ge a/2$ the [even projection proof](../one-deficit/Comparison.md#3-a-projection-for-a-product-of-linear-forms) includes finite rank checks by binary coupling. In the other range, the [subset argument](../split-quadratic/Monomials.md#4-a-subset-with-controlled-excess) assumes unequal exponent lists. The separate argument for equal lists uses $a$ even to force the excess of the chosen sum even, and uses $a\ge128M^2$ to supply disjoint pairs. This is the only new monomial case. The first variation uses the full coalesced kernel except for the product itself, so its bound is $a$. The [equal-list check](neutral.txt) includes tests at smaller dimensions outside the sufficient condition.

## 3. Finite endpoints

The [endpoint calculation](endpoints.py) is part of the proof for $a=2,\ldots,9$. For clarity the last row is allowed to equal $a$ when $a=2$. The remaining lists are exhaustive by the row bound and total size. At these sizes $N\ge256\lceil a/N\rceil$ is impossible.

For each of the 533 labels, [the second method](weights.py) verifies both coefficients separately. The two computations share the enumeration of labels. The check uses a different recursion for the multiplicities. In the free two-alphabet model, a site has row degree minus core degree $g=1$ on the source and $0$ on the target. To compute the raw weight at $n$ sites use Newton's identity on the symmetric or exterior power. At a cycle of length $j$ subtract $j$ times one site weight, multiplying by $(-1)^{a(j-1)}$. Sort each weight for the next call by symmetry. The quotient introduces one factor $1-x_i y_j$ per row and core letter pair by [the regular sequence argument](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices), and Weyl alternation in both alphabets gives the coefficient. This calculation includes core degree zero on the source at $a=2$, last row two. All 1,066 coefficients agreed.

The [small-endpoint proof](Proof.md#5-small-endpoints) delegates last rows of length at least three to the [earlier transfer](../disjoint-transfer/Surplus.md). The range with $a\ge11$ odd uses the [preceding theorem](../split-quadratic/Proof.md). The unrestricted ordinary comparison is open here.
