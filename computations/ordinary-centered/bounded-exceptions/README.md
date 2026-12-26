# A constant number of rows at the lower edge for consecutive powers

For $b=a+1$, the [draft](Proof.md) proposes the ordinary characteristic-zero Foulkes comparison at $\lambda_{a-1}\ge a$ when
$$
             1+\#\{i<a:\lambda_i=a\}\ \ge\ \min(a/2,192).
$$
The argument applies to both parities. The [binary monomial theorem](Monomials.md) uses a fixed number of positions and includes an [obstruction for unadjusted first exponents](Monomials.md#5-why-an-unadjusted-first-list-can-fail). See also the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted comparison remains open.

## Checks

Use Python 3.10 or later with assertions enabled in this directory of the repository. The recorded run used Python 3.13.5 and its standard library. Keep the adjacent project directories available.

```sh
set -eo pipefail
for name in adjacent certificates variation boundary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Adjacent orders](adjacent.py) and [results](adjacent.txt) compare two calculations of transvectants and test the unadjusted obstruction with a direct binary projector.
* [Coupling certificates](certificates.py) and [results](certificates.txt) select groups and verify the actual integer coefficients for sample first and second exponent lists. For the final coupling the complementary exponents give a unique nonzero matching term.
* [First variation](variation.py) and [results](variation.txt) compute the two projected vectors' independence directly, including positive exponents at every outside position.
* [Boundary examples](boundary.py) and [results](boundary.txt) check the shifted diagrams, total sizes and adjusted first lists at the exceptional profiles.

These are consistency checks of the new argument. The $N\ge a/2$ branch uses the prior [both-parities comparison](../distinguished-site/README.md), including its finite endpoints. Earlier dependencies and their reproduction commands are also documented in [the splitting package](../split-quadratic/README.md).
