# The even adjacent transfer at every fixed distance from the bottom

The [proof](Proof.md) proposes that for every fixed $r\ge1$ and even $b=a+1$, the one-letter transfer on types with $\lambda_{a-r}\ge B_r$ loses exactly one copy at $(2b,b^{a-2},0)$ and is otherwise injective. The exchange pencil repairs this loss. The constants $B_r$ are nonexplicit here. For $r=1$ the [Capelli draft](../capelli-transfer/Proof.md) gives 22.

The [polynomial threshold draft](../fixed-rank-polynomials/Proof.md) already gives the ordinary comparison at fixed distance and large enough row length. The question here is whether the same explicit map works, with controlled exceptions. The argument combines a fixed annihilator, a determinant-character calculation, an induction on vanishing conditions and a separate reduction of long families sharing one label.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in cubic charts cofactors reserves stars
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The checks test the cubic receiver in ranks through eight, local first variations including free directions, signs of omitted minors, extraction with empty petals, transfer schedules, induction counts and the combinatorics of moving the common label. They do not verify a theorem in unbounded rank. The [earlier checks](../fixed-rank-polynomials/README.md) cover several of the algebraic ingredients used here.
