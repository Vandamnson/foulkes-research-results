# Adjacent transfers and the equal-row obstruction

[Proof](Proof.md) · [Internal review](REVIEW.md)

For binary characters, all the free summands at the adjacent gap give nonnegative differences when their twist is at least two and the number of sites is at least five. At twist one the only possible losses after any genuine multiplier are at the trivial representation.

For the [mixed-tail families](../occupied-splitting/Proof.md#1-ordinary-comparison) this gives the ordinary Foulkes comparison at every gap when the first two rows differ or the area below them is odd. The remaining cases in this argument have $b=a+1$, $A=B$, even $|\nu|$ and $\ell(\nu)+3\le a\le|\nu|+1$. Independent mathematical review is pending. The unrestricted conjecture remains open here.

## Reproduction

Use Python 3.10 or newer with assertions enabled. From this directory run

```sh
shasum -a 256 -c SHA256SUMS
for name in spectrum short verify
do
    python3 -B "$name.py" | diff -u "$name.txt" - || exit 1
done
```

- [spectrum.py](spectrum.py) decomposes the finite exterior differences and checks the finite Gaussian conditions. It uses the [Gaussian recursion](../two-column-splitting/binomial.py) and [integer products](../odd-exterior/gaussian.py). [Output](spectrum.txt).
- [short.py](short.py) checks the remaining small indices and the pairing of the last term with a preceding term. [Output](short.txt).
- [verify.py](verify.py) supplies the polynomial certificates on unbounded residue classes in Section 5. [Output](verify.txt).

All three scripts are parts of the proof. The range outside the finite tests also uses [the long-string estimates](../long-strings/README.md) and their [small-index extension](../odd-exterior/README.md).
