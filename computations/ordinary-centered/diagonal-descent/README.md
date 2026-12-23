# A smaller adjacent comparison at a pair of equal arguments

[Draft](Descent.md) · [The diagonal equation](Descent.md#3-the-diagonal-equation) · [Shorter types](Descent.md#5-shorter-types-can-lie-in-the-marked-kernel) · [Internal review](REVIEW.md)

For $b=a+1$, with exactly $a$ rows and $\lambda_a=1$, consider a residual alternating input lost by the [two-equation comparison](../alternating-recovery/Recovery.md#3-two-maps-with-a-common-obstruction). Differentiate where two old arguments coincide, then take a determinant of derivatives in the new direction and all the other old arguments. The result lies in the kernel of the averaged transfer at $(a-2,a-1)$.

When $\lambda_{a-1}\ge4$, the [two-column argument](../four-slot-transfer/Four.md#1-statements) forces this result to vanish. This eliminates the full-length component of the first derivative. Shorter components and higher orders of vanishing remain. For every odd $a\ge5$ the last section exhibits two independent vectors of weight $(2a+1,(a+1)^{a-2},1)$ after restoration of the first column. The two-equation comparison is injective on their span.

Research draft of 23 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open.

## Reproduction

Use Python 3.10 or later with assertions enabled. Keep the sibling [exterior operations](../alternating-recovery/operators.py) in place. All tests use the standard library.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in descent family probe
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Record |
|---|---|
| [Transfers and determinants](descent.py) | [628 determinant identities and 329 diagonal identities](descent.txt) |
| [Two vectors at one weight](family.py) | [Exact evaluations of the two tests](family.txt) |
| [Marked kernel at shorter length](probe.py) | [32 frames and the signed cofactor sum](probe.txt) |

The proofs are algebraic. The checks do not assert injectivity on any whole multiplicity space.
