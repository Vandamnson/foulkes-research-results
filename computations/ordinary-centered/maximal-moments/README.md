# Orders up to half the width in the adjacent determinant lift

[Proof](Proof.md) · [Internal review](REVIEW.md)

For odd $a\ge7$, put $b=a+1$ and take $\lambda$ of length $a$ with $\lambda_a=1$, $\lambda_{a-1}\ge a+1$ and $\lambda_1\ge2a-1$. The proposed theorem excludes every kernel vector of the two-operator lift whose first nonzero order of coincidence is at most $(a-1)/2$.

A second result gives at least $p(r)$ independent images at
$$
        \lambda=(2a-r+1,a+r+1,(a+1)^{a-3},1)
$$
for every odd $r\ge3$ and odd $a\ge2r+3$. Here $p(r)$ counts partitions of $r$. The proof distributes brackets over both colliding slots and identifies the entire quotient at order $r$ for a family with more general rows. The argument uses the cancellation in equation (10) of the proof. It leaves higher orders open. The ordinary inequality on these shapes already follows from the [one-short-row result](../one-deficit/Comparison.md). The unrestricted conjecture remains open in this work.

## Reproduction

Use Python 3.10 or later with assertions enabled. Only the standard library is needed. The programs use [formal moments](../growing-order/formal.py), [determinant utilities](../fixed-order/direct.py) and [partitions and frames](../fixed-order/ranks.py) from this repository. From this directory, in a shell supporting pipefail, run

```sh
set -eo pipefail
for name in coefficients frames lift
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Program | Recorded result |
|---|---|
| [Selected coefficients](coefficients.py) | [Full small expansions and larger selected rows](coefficients.txt) |
| [Transfer and frame calculations](frames.py) | [Exact ranks, determinants, two distinguished slots and partition counts](frames.txt) |
| [Original quotient](lift.py) | [Integer matrices at widths seven and nine](lift.txt) |

The direct test at $\mu=(2a,a^{a-2})$ also gives injectivity of $\pi D$ there for $a=7,9$ by nonsingular evaluations. The statement for all widths uses the two-operator lift. All proofs and checks await independent review and formal verification.
