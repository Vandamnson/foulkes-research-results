# Growth at a near-rectangular kernel of the adjacent transfer

The [draft](Proof.md) treats $b=a+1$ even and $\lambda=(b+d,b^{a-2},b-d)$. For $b\ge8$ and $3\le d\le b$ it proposes that the target contains at least twice the source multiplicity and proves a uniform leading asymptotic for its logarithm. At $d=b$ this quantifies a family where the [adjacent transfer](../adjacent-kernel/Proof.md) has a kernel. The weaker ordinary comparison is already covered by [one short row](../one-deficit/Comparison.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in coefficients quartics bounds multiple
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Product expansion](coefficients.py) verifies the finite range through $198$, compares with the unstripped character through even width 18, and checks the cost transform through degree 70. [Output](coefficients.txt).
* [Quartic covariants](quartics.py) verifies finite Jacobian ranks, transvectant ranks, harmonic translations and an explicit seven-site invariant. [Output](quartics.txt).
* [Integer certificate](bounds.py) checks the initial range, logarithmic derivative deficit and tail bound for the recurrence proof. [Output](bounds.txt).
* [Ordinary character extraction](multiple.py) checks all 36 allowed upper partitions at widths four and six directly against the multi-letter formula. [Output](multiple.txt).
