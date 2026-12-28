# One four followed by threes and twos

The [proof draft](Proof.md) gives the ordinary characteristic-zero comparison for every $\lambda=(A,B,4,3^v,2^w)$ with $v,w\ge1$ at all $1\le a\le b$.

The two exceptional site counts yield alternating sums. A bracket identity expresses them in terms of the comparisons from the threes-and-twos problem. The identity needs a lower bound at one degree. Three determinant columns reduce this bound to two Gaussian characters whose coefficients depend only on the number of threes.

This leaves the tails $(4,2^w)$ and $(4,3^v)$ in the study of third part four, including the singleton. See also the [single-four comparison with trailing ones](../single-four/Proof.md) and the [two initial fours](../rank-compensation/Proof.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled. The Python checks use the standard library and the neighboring research directories.

```sh
set -eo pipefail
for name in binary hooks cutoff ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [binary.py](binary.py) implements the ring operations using the [binary routines](../root-contraction/cluster.py) and checks the two recombinations coefficient by coefficient.
* [hooks.py](hooks.py) checks the scalar and order-two multiplicities of the hook expressions on progressions. The separate endpoint checks with no threes are included for reference and give no assertion about all such tails.
* [cutoff.py](cutoff.py) implements the three-column expansion, proves the two-coefficient reduction by interpolation and checks the signs by mixed forward differences.
* [ordinary.py](ordinary.py) starts from [ordinary Weyl extraction](../root-contraction/involution.py) and tests the identities at small site counts. In its output the free rank includes the entire coefficient at the cutoff before reserving generators for the second comparison.

The finite certificates for the proof are in the hook and cutoff calculations. The remaining checks compare formulas and sample the result. Earlier proof dependencies have their own reproduction instructions.
