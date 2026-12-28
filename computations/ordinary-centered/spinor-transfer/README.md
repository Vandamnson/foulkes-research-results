# A spinor transfer for all exterior indices

The [draft](Proof.md) applies a commuting Lie algebra action on spinor valued forms to the exterior interpolation used in the ordinary Foulkes problem. The same linear operator works in every exterior degree when the dimension is odd. It proves a comparison of graded modules with a specified external tensor factor. Section 5 gives the resulting weighted inequalities for ordinary multiplicities. Section 6 explains why the factor cannot simply be removed.

The argument uses [Slupinski's spinor action](https://www.numdam.org/article/ASENS_1996_4_29_1_23_0.pdf#page=3) and the earlier [even transfer](../even-gap-transfer/Proof.md), [exact correction](../third-width-transfer/Proof.md) and [odd contractions](../odd-contractions/Proof.md). See [internal review](REVIEW.md). Independent review is pending.

## Reproduction

Run from this directory in the repository using Python 3.10 or later. The scripts use the standard library and import character and elimination routines from the adjacent directories. No downloaded data are needed.

```sh
set -eo pipefail
for name in ladder kernels comparison
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [ladder.py](ladder.py) checks the commutator on every basis vector at odd dimensions 1 through 9. It builds matrices by iterating the degree-one formula in the monomial basis and computes exact ranks modulo 1000003. See [output](ladder.txt).
* [kernels.py](kernels.py) checks free twists, spin characters, primitive differences, common multiples and the bound for Veronese quotients. It includes the failure of cancellation for the hook in Section 6. See [output](kernels.txt).
* [comparison.py](comparison.py) tests both parities of the gap. For each input it checks each occupied term and each correction with both its own factor and a common one, then compares the sum to the two full ordinary characters from transverse Weyl extraction. See [output](comparison.txt).

These finite checks test the formulas and their implementation. The arguments with unbounded parameters are in the draft.
