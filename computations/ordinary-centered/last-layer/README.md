# A reduction to adjacent equal leading rows for threes followed by twos

The [draft](Proof.md#1-ordinary-comparison) gives a proposed proof of the ordinary comparison for tails $(3^\ell,2^w)$, $\ell\ge1$, $w\ge3$, except possibly at $b=a+1$ with $A=B$, even $\ell$, $w\ge7$ and $2\le a-(\ell+w+2)\le w-2$. It also reduces those possible exceptions to [specific scalar tests](Proof.md#6-earlier-sections).

The last section space in [the first-site formula](../first-site/Proof.md) has no spare linear factor. Instead we show that its low multiplicities increase in steps of two and pair them before multiplying by the exterior difference.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled. The Python checks use the standard library and the neighboring research directories.

```sh
set -eo pipefail
for name in thin estimates rays small early
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [thin.py](thin.py) proves two-sided estimates for Gaussian second differences at indices 5 through 8. It uses finite integer recurrences and polynomial bounds on the rest. See [output](thin.txt).
* [estimates.py](estimates.py) checks the integral constants and the comparison for bounded first index. See [output](estimates.txt).
* [rays.py](rays.py) verifies the polynomial bounds for $D\le9$ with unbounded $n$. See [output](rays.txt).
* [small.py](small.py) checks the short exterior multipliers, the central comparison through 54, and the remaining finite Gaussian inequalities and scalar tests. See [output](small.txt).
* [early.py](early.py) checks the exceptions to the reductions at earlier indices. Its two uses of partial fractions treat unbounded $n$ and unbounded $D$ separately. See [output](early.txt).
