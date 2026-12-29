# A marked receiver and two first derivatives

The [draft](Proof.md) gives a necessary condition on the kernel of the averaged one-letter transfer at $b=a+1$. Fix $r\ge2$ omitted slots per determinant. If arbitrarily long products with every used label occurring exactly $r$ times survive, then bounded tests can force as many labels as desired to occur at least $r+1$ times. The size of the bounded test can depend on the requested number. The result does not require a bound on a row length.

[The coefficient theorem](Proof.md#2-simultaneous-coefficient-statement) prescribes one coefficient and kills five classes of coefficients simultaneously. Two classes involve exceptions in one position of a long list. They are treated by controlling first derivatives. The argument uses the [closed-orbit calculation and scalar coefficient theorem](../bounded-pieri/Proof.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in markers tangents
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

### Exact checks

[Markers](markers.py) tests the part of Theorem 2 symmetric in the $N$ main positions for $r=2$, $N=8,9$. The auxiliary degrees, including the receiver first, are $(3,4,4,1)$ and $(3,4,3,2)$. The first position after the receiver is the sole member of $C$ and the only marked auxiliary. Thus $p=4$. See the [output](markers.txt).

A candidate is a product of ternary determinants averaged over permutations of the cubic main positions. Polarize those positions and put the same cubic $XYZ$ in all of them. Here $X$ is the new direction. For the fourth line of the table replace one position by an arbitrary binary cubic in $Y,Z$ and sum over the positions. For the last line use $X^3$ in the same way. These sums give the individual position test up to the nonzero factor $N$ by symmetry. The tensor contraction uses the sum of all distinct orderings of the three colors for each monomial tensor, changing only column normalizations at any fixed pattern.

This evaluation suffices on the symmetric part. The diagonal of a symmetric multilinear function determines it by polarization. The orbit of the old quadratic $YZ$ contains all nonsingular binary quadratics. Changing the old basis also transforms the free columns and the exceptional cubic, all of whose coefficients are tested. Thus zero at the displayed tensors gives all required zeros on this part. The same argument gives injectivity on the target data. At $XYZ$, diagonal scalings require equal total color counts, and exchanging $Y,Z$ pairs the target rows up to the determinant sign. There are no fixed rows since the first old auxiliary degree is three. The upper bounds are therefore four and five. Exact integer elimination with the zero rows first reaches both bounds, proving realization of the whole symmetric target for these examples. Sampling candidate determinants suffices for this lower bound, with a fixed seed.

[Tangents](tangents.py) checks the exponent exclusions and tangent arrows for sample configurations through rank six. It records a rank-one collision and compares nine small tensor contractions with direct signed expansions. See the [output](tangents.txt). These calculations do not certify a general threshold or the nonsymmetric cases.
