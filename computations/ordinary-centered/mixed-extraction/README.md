# Two independent extractions in the adjacent Foulkes comparison

[Proof](Mixed.md) · [Ordinary application](Mixed.md#5-the-ordinary-comparison) · [Internal review](REVIEW.md)

Let $D_u$ take one letter from each of $a$ labelled slots of degree $a$. The [adjacent correction](../alternating-recovery/Recovery.md#3-two-maps-with-a-common-obstruction) $B$ is injective on the kernel of $D_wD_u$ with two independent receiving arguments. [Theorem 1](Mixed.md#1-a-test-on-labelled-tensors) gives a norm inequality on this kernel. It requires no symmetry on the inputs.

After removing a full column at $b=a+1$, the ordinary problem uses alternating inputs. Any nonzero vector lost by the two comparison maps must vanish under repeated extraction $D_u^2$ and survive under $D_wD_u$. The draft gives a multiplicity bound and identifies an infinite family that passes the symmetry and diagonal tests but fails the reverse transfer. The unrestricted case $\lambda_a=1$ remains open.

Research draft of 22 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending.

## Reproduction

Use Python 3.10 or later with assertions enabled. Keep the sibling [exterior operations](../alternating-recovery/operators.py) in place. The scripts use the standard library.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in identity kernel compression ranks relations family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Calculation | Output |
|---|---|
| [Labelled commutators and the exact error term](identity.py) | [94 examples and four binary wedges](identity.txt) |
| [Exact labelled kernels on four weight spaces](kernel.py) | [Dimensions and norm checks](kernel.txt) |
| [Three-slot projection by polynomial arithmetic](compression.py) | [65 scalars](compression.txt) |
| [Repeated and independent extractions](ranks.py) | [Seven exterior weight spaces](ranks.txt) |
| [Tests on alternating relations](relations.py) | [Rank bounds](relations.txt) |
| [One letter outside the binary alphabet](family.py) | [Coefficient and nullity checks](family.txt) |

All reported modular ranks are lower bounds for ranks in characteristic zero. The rational ranks are exact. The finite checks accompany the proofs.
