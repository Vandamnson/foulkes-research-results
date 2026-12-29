# Bounded multiplicities in determinant coefficient maps

The [draft](Proof.md) gives eventual surjectivity for bounded marks and bounded marked degrees in arbitrary fixed rank at even determinant count. At odd count it gives an exact sequence at each fixed rank for one new row. The degree at an unmarked column is unrestricted. Section 5 includes a Pieri projection.

[The application](Proof.md#6-a-finite-list-of-hall-violations) concerns a hypothetical ordinary failure at $b=a+1$. For every fixed number $r$ of omitted slots it rules out arbitrarily many disjoint groups with more factors than labels. One can fix a bounded product after which all further nonzero products on separate labels have distinct representatives. There is no conclusion of injectivity for the whole transfer.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in ranks
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[Rank checks](ranks.py) use semistandard tableaux, explicit expansion along the new rows and integer evaluations modulo 10007. Full modular minors certify equality in the even surjectivity examples, including repeated marks and two new rows. Two examples have too small a domain at $k=6$. In three odd examples the next coefficient map supplies an obstruction of dimension one, and the preceding map reaches its entire kernel. See the [output](ranks.txt). These finite checks give no general threshold.
