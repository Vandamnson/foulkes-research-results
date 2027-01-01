# Two linear factors in the square Foulkes problem

The [proposed theorem](Proof.md) says that every homogeneous degree-$a$ polynomial on degree-$b$ forms, $b\ge a\ge2$, is determined by its values on forms with $b-a+2$ linear factors. The other factor has degree $a-2$. At the square this means two factors, and at the adjacent pair it means three. The last transfer can fail on the full intermediate space. The proof uses a third auxiliary variable to show that its kernel misses the preceding image.

Section 4 gives the resulting injection for partial factorizations and a constraint on the kernel of the canonical Foulkes–Howe map. Full splitting can still lose rank, as happens at $(5,5)$. The argument makes no claim of priority.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The partition check uses the standard library. The weight tests also use NumPy, here at version 2.3.1.

```sh
set -eo pipefail
for name in partitions residual_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [partition check](partitions.py) uses the full multilinear input spaces for six small pairs. The [weight tests](residual_check.py) independently evaluate actual products of forms and apply the four-slot equations to monomials. The ranks are certified lower bounds from elimination modulo 1009. All tests are finite. See the [description of their scope](REVIEW.md#computations).
