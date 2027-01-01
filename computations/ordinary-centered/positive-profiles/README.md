# Transferring arbitrary positive orders to a common receiver

Take $m$ labelled degree-$b$ vector variables and move $r_i$ letters from the $i$th into a new vector variable. Work in characteristic zero.

* [One letter above the donor degree](Proof.md). For $m\le b$, every positive distribution of $b+1$ letters has exactly the rectangular kernel $\mathbf S_{(b^m)}V^*$. This includes several donors giving multiple letters.
* [Centered upper bounds](Caps.md). In arbitrary degree, a sum of powers of linear ideals describes the kernel on highest vectors after dehomogenization. It gives a test involving the sizes of the first few rows.
* [Three donors](Three.md). For total $b+d$ with $r_i\ge d\ge1$, all types of width at least $b+d$ survive injectively except for a specified alternating copy at equal orders $r_i=d$. A [binary family](Boundary.md) gives explicit examples in every donor degree $2d\ge4$.
* [Determinant reduction](Descent.md). At arbitrary donor count a sufficiently long last row reduces the higher excess to one.

These are statements about a single receiver with assigned extraction orders. They do not settle the effect of averaging the receiver with the donors, a separate issue in the ordinary conjecture.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in profiles cap_check three_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [profiles.py](profiles.py) constructs the original operator from binomial coefficients on ordinary monomials. [The output](profiles.txt) groups by letter dimension, donor count and degree. Each of the tested profiles in a line gives the same sorted weight count, domain dimension and nullity.
* [cap_check.py](cap_check.py) constructs both sides of the centered identity in one and two letters, on up to five sites. It [checks](cap_check.txt) the sum of the two ranks against the centered dimension.
* [three_check.py](three_check.py) uses [the slot generators](../critical-factor/chains.py) to compute the kernel separately on the full multiplicity space for every three-row or shorter label, through $b=9$, for every allowed excess and distribution up to reordering. It also tests both adjacent transpositions on each extra line. [Full output](three_check.txt).

All three tests use the prime $1000003$. Their numerical ranges are supplementary. The arguments in the notes are algebraic.
