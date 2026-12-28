# One necessary double matching for the adjacent transfer

Let $b=a+1$ and consider a sequence of failures of the ordinary comparison as $a\to\infty$ with $\lambda_{a-2}\to\infty$. For each nonzero letter highest vector in the kernel of the averaged transfer on these types, [Theorem 1](Proof.md#1-statement) requires
$$
               \left(\prod_{i=1}^N D_{2i-1,2i}^2\right) F\ne0
$$
eventually for **each fixed $N$**. Here $D_{ij}$ is the determinant derivative on the first $a-2$ letter coordinates omitting slots $i,j$. These derivatives are unprojected.

This reduces the [three alternatives](../many-repetitions/Proof.md#7-three-tests-of-prescribed-order) to disjoint doubled edges. The kernel statement of Theorem 1 uses that earlier argument. The passage to ordinary failures also uses the [penultimate-row result](../singleton-zeros/Proof.md#1-the-comparison) and [bounded-exception result](../reverse-growth/Theorem.md#1-statement).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled. The Python checks use only the standard library.

```sh
set -eo pipefail
for name in cover stars compression
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The tests check a polynomial identity, small graph counts, the forced assignments in representative patterns, and the determinant compression. They do not enumerate kernels or verify the infinite quantifiers.
