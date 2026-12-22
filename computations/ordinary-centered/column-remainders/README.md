# Long columns in binary extraction

[Four-page note](output/pdf/Columns.pdf) · [Proof in text](Columns.md) · [Polynomial checks](remainder.txt)

Research note of 21 December 2026. This gives two local results for the [ordinary Foulkes investigation](../prefix-area/README.md). Independent mathematical review is pending. The unrestricted comparison remains open.

## Result

The [two propositions](Columns.md#2-two-approximations-with-exact-errors) replace the scalar factor for a fixed singleton shape by expressions in the diagram after deleting one or two columns. For each replacement they determine when the error vanishes identically, and otherwise give the first monomial of the error with its sign.

In the [application](Columns.md#4-which-counts-can-survive), write $p$ for the area below the binary rows, $a$ for the smaller degree, $B$ for the second row and $l,h$ for the first two column lengths of the singleton shape $\tau$. If $p\le a$ then the following hold.

* For $B<\binom{l+1}2$ the scalar through $q^B$ agrees with the contribution at the pole $z=1$.
* For $B+l<\binom{h+1}2$ the scalar vanishes through $q^B$.

Here $\tau$ is an intermediate diagram. The nonlinear factors still have to be combined with it to obtain the tail of the partition whose multiplicity is sought.

## Internal review and checks

The proof expands the determinant in elementary functions. The [check](remainder.py) instead uses the ordinary Jacobi–Trudi determinant in complete functions and Laurent polynomials in $z,q$ with integer coefficients. Multiplication by $(1-q)C_f(z)$ clears all denominators without changing either leading monomial. The code verifies the zero cases and, in every nonzero case, the predicted order, least $z$ degree at that order and signed coefficient.

For $1\le f\le10$ and $1\le|\tau|\le11$, the first check gives 1,002 exact identities and 938 nonzero errors. The second check uses shapes with a second column and gives 389 exact identities and 1,441 nonzero errors. The labels “exact” and “sharp” in the results refer to these two outcomes. Finite polynomial comparisons do not prove the general identities.

To reproduce with Python 3.10 or later and the [partition routine](../common-roots/cluster.py) in the repository, use

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -B remainder.py | diff -u remainder.txt -
~~~

The optional [reading copy builder](reading_copy.py) requires pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).
