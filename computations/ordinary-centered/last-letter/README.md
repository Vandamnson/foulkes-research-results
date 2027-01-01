# How many last letters can transfer

For $b\ge n\ge2$ take a highest vector of shape $\lambda$ with $n$ rows in $\operatorname{Sym}^n(\operatorname{Sym}^b V)$. Extract one letter per slot into a common receiver. The [main theorem](Top.md) proposes that the coefficient using $\min(n,\lambda_n)$ copies of the last letter in the receiver is injective, with one family of one-dimensional kernels. Exactly one fewer copy suffices there. There are no exceptions at $b=n+1$.

The [one-letter proof](Proof.md) introduces the restriction to a dependent set of slots and the explicit lift through the adjoint. The [strip consequence](Strips.md) restricts the predecessors in the ordinary comparison. The transfer in the theorem is taken before averaging.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in binary_identity strip_rank
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[binary_identity.py](binary_identity.py) checks the binary polynomial identities on grids and expands the exceptional coefficient in 475 frames. [strip_rank.py](strip_rank.py) uses the [slot operators](../critical-factor/chains.py) modulo 1000003. It tests all full-height labels in the indicated small ranges and just the exceptional shapes at entries with a star. It projects using the penultimate Gelfand–Tsetlin row as explained in [Strips](Strips.md). Both scripts serve as cross-checks. The proofs are algebraic and independent of the runs.
