# Four positions and a Capelli identity for the adjacent transfer

The [draft](Proof.md) proposes that at even $b=a+1$ the one-letter transfer $M$ is injective for $\lambda_{a-1}\ge22$ except for one copy at $(2b,b^{a-2},0)$. The exchange pencil $M+\tau N$ repairs this loss, with any transcendental parameter working for all widths. The [odd-width draft](../odd-adjacent/Proof.md) gives injectivity of $M$ for $\lambda_{a-1}\ge17$ when $b$ is odd.

The [central calculation](Proof.md#2-a-local-condition-for-the-center) uses two sums of ordered minors, of sizes three and four. It also gives a [five-copy consequence](Proof.md#4-a-consequence-for-determinant-tests-of-arbitrary-rank) at every omission rank.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in capelli moments profiles marks cofactors maximal swaps
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The seven checks are independent of any local project installation. None is used as a substitute for an argument at arbitrary width.

* [capelli.py](capelli.py) computes the ordered determinants in symmetric and exterior tensor models and checks their factorial expansion, eigenvalues and a negative control.
* [moments.py](moments.py) compares the two central eigenvalues with the power sums for 68,240 highest weights of total weight zero, in dimensions four to fourteen and positive mass at most twelve.
* [profiles.py](profiles.py) checks coverage by the four initial profiles, the local deletions and the two simultaneous splits.
* [marks.py](marks.py) and [cofactors.py](cofactors.py) check the binary cubic tests and the signed selection, adapting the corresponding [odd-width computations](../odd-adjacent/README.md).
* [maximal.py](maximal.py) checks the support bounds, forced markings and strict donation order with the new parameters. It uses the binary expansion in marks.py.
* [swaps.py](swaps.py) tests the negative swap equation in two initial letters by rational elimination.
