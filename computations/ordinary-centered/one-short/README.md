# Pairing early and late generators for tails of threes

The [draft](Proof.md) treats the ordinary Foulkes comparison with a third part of three. Write $s$ for the number of rows and $v$ for the number of threes below the first two. At even gap it proves the comparison when $a-s<v$. For tails $(3^{s-3},j)$ with $1\le j\le3$ it treats every gap at $s=a-1$ and further even-gap ranges. See Theorem 1 for the full statement and [the internal review](REVIEW.md) for the limitations.

The proof uses a free comparison identity at every shift and explicit free submodules after projecting to occupied sites. The finite check in Section 5 is part of the proof. Independent review is pending.

## Reproduction

Use Python 3.10 or later from this directory in the repository. The scripts use the standard library and reuse character calculations in adjacent directories.

```sh
set -eo pipefail
for name in base marked switches rectangle ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [base.py](base.py) performs the finite certificate in Section 5 using original complementary minors, followed by inclusion-exclusion in the transverse variables. It also compares the first-site formulas with transverse Weyl calculations. See [output](base.txt).
* [marked.py](marked.py) independently tests the polarized functional on the dual side. At small sizes it allows the second and third supports to overlap and includes the resulting extra term. Its [output](marked.txt) lists row choices and determinants.
* [switches.py](switches.py) checks (4), including the cases crossing $a$, and the two exact cancellations in Section 7. See [output](switches.txt).
* [rectangle.py](rectangle.py) checks (9) and compares the projected scalar coefficient by inclusion-exclusion to the signed evaluation in Section 6. See [output](rectangle.txt).
* [ordinary.py](ordinary.py) compares the lower bounds to full plethysm characters by transverse Weyl extraction. When two rows of cohomology are possible, it stays within the source range in which neither is needed. It uses the scalar alone at the extra target site count if necessary. See [output](ordinary.txt).

The [spinor transfer](../spinor-transfer/Proof.md) is used for additional weighted checks. Individual ordinary differences in the stated theorem use the unmultiplied signs.
