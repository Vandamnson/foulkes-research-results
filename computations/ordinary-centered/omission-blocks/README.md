# Omissions in the adjacent Foulkes transfer

The [proof](Proof.md) gives a proposed finite ordinary comparison at $b=a+1$ for shapes whose first and penultimate rows satisfy explicit bounds. Write $w=\lambda_1-b$ and pad to $a$ rows. At even $b$ one sufficient condition is $\lambda_{a-1}\ge 21+8w$. At odd $b$ the draft covers $\lambda_a\le1$ when $k=\min(a,\lambda_{a-1}-\lambda_a)\ge20$, $k>5w$ and $b\ge24w^2+18$. The [precise even test](Proof.md#1-a-finite-comparison-from-two-rows) also reaches $k>5w$ under a shape condition.

The [graph rule](Proof.md#2-a-graph-of-determinant-derivatives) uses an edge for the two slots left out of each determinant derivative. Six vertices in three pairs give the [first vanishing test](Proof.md#3-twelve-derivatives). A star then forces a determinant on the singleton slots. At odd $b$ a [compressed transfer](Proof.md#5-a-bound-from-the-zero-slots) controls the total excess in the remaining case.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled. The Python checks use the standard library and the neighboring research directories.

```sh
set -eo pipefail
for name in identity graphs compression branch bounds ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The proofs here use no finite computation. The checks have the following scopes.

* [Signed expansion](identity.py) compares direct monomial differentiation with every individual receiver contribution. [Results](identity.txt)
* [Graphs](graphs.py) enumerates endpoint choices for two families, including the subdivided arm. [Results](graphs.txt)
* [Compression](compression.py) uses exact polynomial expansion and the factorial monomial metric for (12) and the one-slot mixed Casimir. [Results](compression.txt)
* [Branching](branch.py) restricts by interlacing and then alternates to extract the trivial representation on the singleton group. It checks (14) for individual remaining types. [Results](branch.txt)
* [Bounds](bounds.py) checks the profile estimates, the decrease in the absolute value of the compressed coefficient and the example parameters. [Results](bounds.txt)
* [Ordinary multiplicities](ordinary.py) counts the two characters after complementing at even width $p=b+2$. On $n$ slots the dual of the Schur module twisted by $\det^p$ has label $(p-\lambda_n,\ldots,p-\lambda_1)$ and single-site degree $p-d$ in place of $d$. The permutation character is unchanged. This reduces the two calculations to degrees two and three in at most four letters. Direct monomial counts and Weyl alternation give the [results](ordinary.txt), with [Newton recursion](../linear-output/characters.py) on the original labels at $b=8$.
