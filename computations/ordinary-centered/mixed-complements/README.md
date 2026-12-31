# An exponential gain for mixed complements

[The proof draft](Proof.md) proposes $T>0$ and $T\ge e^{2a(b-a)/3}S$ for the two ordinary Foulkes multiplicities under the two numerical tests in (1). They use the lengths of the top rows and left columns of a rectangle complement and the number of boxes outside that hook. The first test requires very large parameters and the second limits the concentration of the weights. The cut can include columns of height proportional to $a$. In §8 both parities occur with $S>0$ and with a growing gap, even with every southeast remainder of area at most $u^2$ in the stated families.

The argument uses a mixed even and odd alphabet, estimates a highest matrix coefficient at a positive diagonal and compares the two alphabets by counting monomial pairs. It concerns the first legal order at a fixed tail. It does not prove injectivity of any prescribed map.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in characters peaks pairs
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [character checks](characters.py) test the signed corrections and insertion, [peaks.py](peaks.py) tests tilt and integration identities, and [pairs.py](pairs.py) tests the equal-degree pair argument for the source. These are finite checks. The estimates for the full parameter range depend on the proof.
