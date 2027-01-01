# Partial products with three unrestricted rows

Over the complex numbers let $b\ge a\ge n\ge3$, put $q=b-a+n$, and restrict degree-$a$ equations on forms of degree $b$ to forms with $q$ linear factors. The remaining factor is arbitrary.

* [The ternary proof](Proof.md) proposes injectivity in three variables for $n=3$ and for $b\ge(n+1)^2-3$. It extends to arbitrary dimension in a range depending on the gap.
* [The first extension](Several.md) permits up to $a-n$ boxes beyond the first three rows, with one fewer at an odd square, for $a\ge\max(128,8n+64)$ and $b\ge2(n+14)^2$.
* [The second extension](Many.md) uses a [bound on the separate transverse degrees](Cap.md). It gives a criterion allowing more rows and up to order $a^{3/2}$ boxes in the fourth row at height four for small gaps. The constants and range appear in Section 4.

The proof uses [Peng, Theorem 1.2 and the small seeds in its proof](https://hexagonmath.org/pdf/2612.00293v2#page=1) at lower order. The induction in Section 5 of the ternary proof adapts [Liu, Proposition 6.2](https://hexagonmath.org/pdf/2612.05491v1#page=19). These statements concern partial products. In particular, the square case with three factors does not assert determination by fully split forms.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in ternary near_full profiles
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [ternary checks](ternary.txt) cover interpolation, omitted pairs, truncated multiplication, endpoint arithmetic and direct evaluations at factorizations. The [first](near_full.txt) and [second](profiles.txt) extensions have separate checks of their integer inequalities. The second also includes small ranks for the cross-block raising equations. All ranks use the prime 1,000,003. The checks apply only to the tested instances.
