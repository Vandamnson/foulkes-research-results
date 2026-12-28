# Positive twists at every gap for two-column tails

[Proof](Proof.md) · [Internal review](REVIEW.md)

For $s\ge t+2$, $t\ge2$, $x\ge0$ and $y\ge x+2$ the binary difference
$$
       G(s+x,y)G(s,x+t)-G(s+y,x)G(s,y+t)
$$
is a genuine character. This proves positivity of the entire occupied-site sum for two-column tails at arbitrary area for every gap at least two. Gap one has a separate [ordinary comparison](../super-characters/Adjacent.md).

For third part two, the remaining ordinary comparison would follow from one sign test in (2). It asks for less than positivity of the isolated hook. The draft verifies the reduction. The residual sign and the unrestricted conjecture remain open here. Independent review is pending.

## Reproduction

Use Python 3.10 or newer with assertions enabled. From this directory run

```sh
shasum -a 256 -c SHA256SUMS
for name in intervals shells gaussian residual
do
    python3 -B "$name.py" | diff -u "$name.txt" - || exit 1
done
```

- [intervals.py](intervals.py) evaluates the bounds of Section 4 in rational arithmetic. It also checks the reflected lengths on sample pairs. [Output](intervals.txt).
- [shells.py](shells.py) supplies the finite part of the proof in Section 5. [Output](shells.txt).
- [gaussian.py](gaussian.py) checks 162 products and 60 differences (1) directly, independently of the estimates. [Output](gaussian.txt).
- [residual.py](residual.py) checks the identities of Section 1 and the residual sign on 1,248 triples. This part is evidence only. [Output](residual.txt).

The proof also uses the earlier [finite width comparisons](../two-column-splitting/README.md), [Fourier estimates](../long-strings/README.md) and [small shifts](../odd-contractions/README.md), with separate reproduction instructions.
