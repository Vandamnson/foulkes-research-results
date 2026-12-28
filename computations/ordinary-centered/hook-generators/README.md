# A hook formula for the last adjacent twist

The [draft](Proof.md) proves a factorization of the binary character that can obstruct equal rows in [adjacent transfers](../adjacent-twists/Proof.md). It proposes the ordinary comparison at every gap for $(A,B,3^v,2^w,1^f)$ with $v,w,f\ge1$, together with the wider families in Theorem 1. The proof uses [free occupied-site modules](../occupied-splitting/Proof.md). The unrestricted conjecture remains open. See the [internal review](REVIEW.md). Independent review is pending.

## Reproduction

Run from this directory in the repository with Python 3.10 or newer. No external packages are needed.

```sh
set -eo pipefail
for name in residue characters verify
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

- [residue.py](residue.py) computes (5) and (7) by logarithmic differentiation in transverse degree, followed by the Weyl denominator. It performs Laurent division by $1+u^{-1}$, checks positivity of the quotient and tests (8) for 59 shapes, with a separate failure test on the excluded boundary. See [output](residue.txt).
- [characters.py](characters.py) starts from ordinary characters using [transverse involution](../root-contraction/involution.py), with a [cycle expansion](../common-roots/full.py) check at small parameters. It uses [binary operations](../common-roots/cluster.py) to invert the two symmetric series in (2), compares both top degrees with (6) at every site in range, and tests the adjacent ordinary multiplicities directly for $L\le a\le p$. See [output](characters.txt).
- [verify.py](verify.py) uses the four-variable Weyl alternant on the weights of $U_3$ for (4), through $v=40$. It also tests products with $U_2-U_0$ on the entire extracted first twist for selected shapes. See [output](verify.txt).

The three checks are supplementary. Their samples do not replace any of the arguments in the draft.
