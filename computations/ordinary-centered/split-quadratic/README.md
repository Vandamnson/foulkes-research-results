# Splitting a quadratic at even consecutive powers

[The main draft](Proof.md) proposes an ordinary multiplicity comparison for odd $a\ge11$, $b=a+1$, $\lambda_{a-1}\ge a$. Write $N=a-\#\{i<a:\lambda_i>a\}$. The sufficient condition is $N\ge a/2$ or $N\ge256\lceil a/N\rceil$. Independent review and formal verification are pending.

* [Projection against a product of odd degree](Projection.md) identifies the first map's loss. It uses the [binary monomial lemma](Monomials.md).
* [A second alternating image](Split.md) recovers the lost character by splitting a quadratic between two sites.
* [Internal review](REVIEW.md) records dependencies, verification and limitations.

## Reproduction

Run in this directory of the repository with Python 3.10 or later and its standard library. The recorded run used 3.13.5. The code uses adjacent project directories. Keep assertions enabled.

```sh
set -eo pipefail
for name in monomials large variation split ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The following checks supplement the proof.

* [Small monomials](monomials.py) and [results](monomials.txt) use the direct diagonal projection on torus words and check small local reductions. The intermediate dimensions below $a/2$ are additional experiments.
* [Large exponents](large.py) and [results](large.txt) construct and check selected contraction sequences, including the extra position in the proportional case. The search among representatives here is only for these examples.
* [First variation](variation.py) and [results](variation.txt) recompute the ratios by a determinant permanent and check the ranks over the rationals.
* [Splitting](split.py) and [results](split.txt) compare full alternating sums to the two-group expression and test the shifted diagrams by evaluation modulo $1000003$.
* [Ordinary multiplicities](ordinary.py) and [results](ordinary.txt) compare ordinary and complementary character computations and test the mixed model at smaller sizes.

The range $N\ge a/2$ uses the finite bases of the [earlier even projection argument](../one-deficit/Comparison.md#4-coalescing-the-linear-forms). To check these separately run the following from this directory.

```sh
(cd ../one-deficit && python3 -B coupling.py | diff -u coupling.txt - && python3 -B projection.py | diff -u projection.txt -)
```
