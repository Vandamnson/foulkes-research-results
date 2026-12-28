# Three tests for the adjacent transfer with two omissions

Let $b=a+1$ and consider possible failures of the ordinary comparison as $a\to\infty$ and $\lambda_{a-2}\to\infty$. For a highest vector in the kernel of the averaged transfer, let $D_{ij}$ be the determinant derivative omitting old positions $i,j$, with the first $a-2$ letter coordinates.

[Corollary 2](Proof.md#7-three-tests-of-prescribed-order) shows that for every fixed $N$ at least one of
$$
    \prod_{r=1}^N D_{x_ry_r}^2,\qquad
    \prod_{r=1}^N D_{cx_r}^2,\qquad
    \prod_{r=1}^N D_{x_ry_r}D_{x_rz_r}
$$
must survive eventually. Use distinct labels except where a repetition is indicated. These are **unprojected** derivatives. [Theorem 1](Proof.md#1-statement) gives the underlying statement about repeated vertices, with no multiplicity inequality assumed. Neither assertion excludes all possible losses.

The passage to ordinary failures uses the earlier [penultimate-row result](../singleton-zeros/Proof.md#1-the-comparison) and [bounded-exception result](../reverse-growth/Theorem.md#1-statement). The kernel argument uses the [squarefree coefficient theorem](../binary-omission-frames/Proof.md#1-the-coefficient-theorem) with its rank certificate.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled. The Python checks use only the standard library.

```sh
set -eo pipefail
for name in patterns identities matching
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

These scripts check the graph construction, signs, identities and counting in the proof. The earlier C++ certificate has its own [reproduction instructions](../binary-omission-frames/README.md#reproduction).
