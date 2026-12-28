# Free occupied-site modules for mixed tails

[Proof](Proof.md) · [Internal review](REVIEW.md)

The proposed ordinary characteristic-zero comparison holds at all gaps $b-a\ge2$ for every tail $(3^v,2^w,1^f)$ with $v,w,f\ge1$. Theorem 1 also includes families of width four and arbitrary width. The first two rows are unrestricted subject to size and dominance.

The main construction is a free decomposition with coefficients independent of both Foulkes parameters. It uses the shear complex on a product of projective lines and two Koszul complexes. The decomposition applies also at gap one, where the signs of the individual terms still need attention. The unrestricted conjecture remains open here. Independent mathematical review is pending.

## Reproduction

Use Python 3.10 or newer with assertions enabled. From this directory run

```sh
shasum -a 256 -c SHA256SUMS
for name in characters sections transfer
do
    python3 -B "$name.py" | diff -u "$name.txt" - || exit 1
done
```

- [characters.py](characters.py) computes the proposed generator characters in finite ranges and checks the expansion and both orientations at 32 pairs. It uses [transverse extraction](../root-contraction/involution.py) and the [ordinary cycle calculation](../common-roots/full.py). [Output](characters.txt).
- [sections.py](sections.py) checks the small line bundle twists by Weyl extraction in the transverse letters. It includes all shear cochain factors at twist one. [Output](sections.txt).
- [transfer.py](transfer.py) performs the finite steps of Section 5 using the [Gaussian recursion](../two-column-splitting/binomial.py), [integer products](../odd-exterior/gaussian.py) and [cycle formula](../common-roots/full.py). [Output](transfer.txt).

The first two scripts are cross-checks. The third is part of the proof. The comparison also uses the previous [positive-twist theorem](../odd-exterior/README.md), [long-string theorem](../long-strings/README.md) and [central concavity result](../binary-concavity/README.md).
