# Two determinants that force a common receiver

Fix $b=a+1$. On a sequence of possible ordinary failures with $\lambda_{a-2}\to\infty$, each fixed number of disjoint doubled edges must eventually give a nonzero determinant derivative on a nonzero highest kernel vector by the [double matching result](../double-matchings/Proof.md#1-statement).

[Theorem 1](Proof.md#1-a-restriction-on-the-surviving-matchings) shows that on such matchings of size at least 57 every third difference from independent changes of two pairs vanishes. There is a finite kernel statement for both parities, including products with triangles. Its proof uses determinants on six quadratic columns and ten cubic columns and requires no earlier rank certificate.

[Proposition 2](Proof.md#7-a-single-possible-vertex-of-degree-above-two) gives a residual graph restriction after fixing at most two surviving differences or triangles. Among vertices in subgraphs of minimum degree at least two, at most one can have degree above two. This allows cycles sharing a single vertex.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in determinants markers cofactor residual
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The tests check the determinant coefficients, receiver signs and counts, the differential substitution, and small cases of the residual bracket argument. They do not establish the asymptotic comparison.
