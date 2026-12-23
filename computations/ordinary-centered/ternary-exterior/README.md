# The product 2/9 for a repeated odd row

[Main statement](Exterior.md#1-a-necessary-product-for-a-failure) · [Finite test](Exterior.md#3-a-finite-comparison-just-above-the-discrete-minimum) · [Exact equalities](Exterior.md#6-exact-equalities-with-the-limiting-product) · [Internal review](REVIEW.md)

Research draft of 23 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending. No claim of priority is made.

Let $a<b$ and $\lambda\vdash ab$. Pad to $b$ rows. Suppose that for a positive **odd** integer $r$ the deviation $D=\sum_{i=4}^b|\lambda_i-r|$ is $o(a)$ on a sequence with $a\to\infty$. The proposed theorem forces
$$
                   \frac{\lambda_2\lambda_3}{a^3}\to\frac29
$$
on any such sequence of failures of the ordinary Foulkes inequality. Equivalently, staying a fixed distance away from this product permits a sufficiently small positive multiple of $a$ as the deviation. No effective constant or onset is given.

In the exterior character, distinct exponent pairs are required at sites without exceptional letters. Fitting their unit squares into the quadrant gives the lower bound on the product. Above the limiting product a finite minimum for the coefficient integral yields a strict comparison under the additional hypotheses of Proposition 4. The [family of exact equalities](Exterior.md#6-exact-equalities-with-the-limiting-product) has both multiplicities one and approaches the same product. The finite test handles some diagrams at the boundary, which remains unresolved in general.

The [earlier odd-base result](../binary-holes/README.md) measures deviation after **two** rows. Here three rows may vary, with a condition on the product of the second and third. The [even-base calculation](../ternary-deviations/Deviation.md) uses different scales and supplies the estimate on exceptional letters.

## Reproduction

Use Python 3.10 or later and the standard library with assertions enabled. Keep the sibling [mixed coefficient utilities](../ternary-deviations/exact.py), [ordinary trace calculation](../common-roots/full.py) and [partition utilities](../common-roots/cluster.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in check triangles integral
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

* [Character checks](check.py) compare the exterior formula to the ordinary trace calculation. The [record](check.txt) also checks the exact finite comparison against both endpoints and the diagonal.
* [Triangle checks](triangles.py) test both lower bounds on 137,979 finite sets, then compute 12 exact pairs of multiplicities on small complete triangles. The [size calculations](triangles.txt) use the explicit family of Section 6 through $k=256$. Only the small cases calculate multiplicities.
* [Integral checks](integral.py) compare numerical quadrature and a convergent series and print the [asymptotic slope diagnostic](integral.txt). At $\rho=9/2$ the predicted limiting slope is zero. A finite difference need not vanish there.

These checks do not establish the asymptotic estimates or resolve the full conjecture.
