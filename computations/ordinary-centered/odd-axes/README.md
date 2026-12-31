# Odd inner degree and a first row of length $b+2$

The [main proof](Proof.md) proposes the ordinary Foulkes comparison for $b=a+g$ odd, $g\ge1$, $\lambda_1=b+2$ and $a\ge16(g+1)$. It gives $a\ge15(g+1)$ outside $g=4,6$. The cases $g=1,2$ already follow at all sizes from earlier project results. The main proof includes a second argument at gap two.

For positive source multiplicity put $h=\ell(b+2-\lambda_a,\ldots,b+2-\lambda_1)$ after padding to $a$ rows. Additional ranges follow from two separate constructions.

- The [odd-gap argument](Odd-gap.md) covers $g\ge a$ of either parity. Together with [the additional calculation](Additional-odd.md), it covers every odd $g\ge3$ with $h\le g+1$.
- The [even-gap argument](Even-gap.md) covers $h\le g$ when $g$ is even and $g\mid a+1$.

See the [internal review](REVIEW.md). These are research drafts. They use earlier project results identified where needed. The unrestricted conjecture remains open here. Independent mathematical review and formal verification are pending.

## Reproduction

Run in this directory with Python 3.10 or later and assertions enabled. The scripts use only the standard library.

```sh
set -eo pipefail
for name in bounds odd even averaging small_gap_two seven small_odd
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Scope |
|---|---|
| [Linear constants](bounds.py) · [output](bounds.txt) | Tests the finite cutoffs in the argument and checks the integer parameters through $g=300$. |
| [Odd gaps](odd.py) · [output](odd.txt) | Checks rational estimates, hook counts and the finite maximizations in the projection bound. |
| [Even gaps](even.py) · [output](even.txt) | Tests pole orders and signed sums in a finite range, and expands the local translation exactly. |
| [Local averaging](averaging.py) · [output](averaging.txt) | Compares direct sums over anchor injections with the operator expression on 155 patterns for one, two and three marks. |
| [Gap two](small_gap_two.py) · [output](small_gap_two.txt) | Computes 17 target multiplicities by integer Newton identities and the Weyl alternant. |

The additional checks at [gap seven](seven.py) and [gaps three and five](small_odd.py) give [exact projection bounds](seven.txt) and [15 nonzero evaluations](small_odd.txt), respectively.

The scripts check the stated computations. The general proofs of the representation identities and nonvanishing arguments are in the drafts.
