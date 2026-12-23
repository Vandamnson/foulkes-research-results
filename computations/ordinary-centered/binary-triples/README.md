# Three interacting corrections

[Proof](Triples.md) · [Internal review](REVIEW.md) · [Simultaneous incidence](../binary-incidence/README.md) · [Earlier interaction example](../binary-interaction/README.md)

The proposed theorem compares ordinary multiplicities for $b>a$ and $\lambda=(A,B,\nu)$ of length $4\le L\le a$, with $q=\nu_1\ge3$ and $2B\le L(L-2q)$, when $\nu$ has at most two distinct part sizes differing by at most three. In particular it treats $\nu=(q^v,(q-3)^{L-2-v})$ with both sizes present and $q\ge4$. Independent review is pending.

## Reproduction

Run in this directory in the repository with Python 3.9 or later without optimization. Only the standard library and nearby project files are needed.

```sh
set -eo pipefail
for name in maps bookkeeping bounds large
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

* [maps.py](maps.py) checks the characters of the restriction sequences and the nonzero forbidden bracket coefficient. [Transcript](maps.txt).
* [bookkeeping.py](bookkeeping.py) checks the signed character identities on the two sides of the second differential and the evaluation of extrema over ranks. [Transcript](bookkeeping.txt).
* [bounds.py](bounds.py) allows every rank satisfying the elementary dimensional bounds and checks the resulting estimate against the ordinary multiplicities of the earlier interaction example. [Transcript](bounds.txt).
* [large.py](large.py) uses the [degree-cap calculation](../binary-incidence/Counting.md) for 27 further ordinary comparisons. [Transcript](large.txt).

The local inputs include [two_sites.py](../binary-incidence/two_sites.py), [equations.py](../binary-incidence/equations.py), [terms.py](../binary-pairs/terms.py), [threshold.py](../binary-jets/threshold.py), [increments.py](../binary-tableaux/increments.py), [corners.py](../binary-tableaux/corners.py), [diagonal.py](../binary-diagonal/diagonal.py) and [cluster.py](../common-roots/cluster.py).
