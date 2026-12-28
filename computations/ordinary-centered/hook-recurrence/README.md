# A single two at every gap

[The draft](Proof.md) proposes the ordinary Foulkes comparison at $(A,B,2,1^{k-1})$ with arbitrary $k\ge1$, $a\le b$ and dominant top rows. At odd gaps it reduces the character to two genuine terms by decreasing the gap by one. It also identifies the even-gap expression with a symplectic hook and derives a related odd orthogonal identity.

[Internal review](REVIEW.md) records the checks and limitations. Independent review is pending. The full conjecture remains open in this work.

## Reproduction

From this directory in the research checkout, use Python 3.10 or later with assertions enabled. All checks use integer arithmetic and the standard library.

```sh
set -eo pipefail
for name in neighbor ordinary strings
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

* [Neighbor identities](neighbor.py) and [output](neighbor.txt) compute the Gaussian differences for $1\le H\le15$, $1\le W-H\le12$ and $1\le r\le H$. They test the cleared quotient, all applicable identities in Sections 2 and 4 involving the shorter gap, and the irreducible signs used in Theorem 1.
* [Ordinary comparison](ordinary.py) and [output](ordinary.txt) use [transverse involution](../root-contraction/involution.py) on the two plethysms separately, for $3\le a\le11$, $1\le b-a\le8$, $1\le k\le a-2$. They compare all 360 characters. They also use [direct weight enumeration and Weyl extraction](../polarized-quotient/mixed.py) on the indicated top pairs with $a\le7$, $b\le10$, $k\le4$. The involution calculation uses the neighboring [common-roots](../common-roots/README.md) directory.
* [Classical restrictions](strings.py) and [output](strings.txt) expand the two alternating determinants as Laurent polynomials by subsets of columns, with each rank from 1 through 7, every permitted leg, and each first part from 1 through 7. They test the stated identities after multiplying by the Weyl denominators. They also check the intervening string lengths of (6).

The scripts are checks of the formulas. The proof for unbounded parameters uses the algebraic identities.
