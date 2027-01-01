# The first two rows on the scale of the lower-row variation

The [proposed theorem](Proof.md#1-statement-and-reduction) requires $\lambda_1=O(a(1+M+b-a))$ on any sequence of failures at large $a$. Here $aM$ is the minimum sum of absolute deviations from one number of rows three through $a$, padded by zeros. The earlier absolute row estimates would then give $\lambda_1=O(a^{3/2})$ at **all** gaps and heights, with no separate assumption on $\lambda_2$ or $\lambda_3$. These estimates use earlier research drafts and give no numerical onset.

The [assignment lemma](Clocks.md) treats even very slowly growing intervals. A rare batch uses just one scalar position, with the charge for that position covered by the color assigned to its label. The corresponding extra scalar cap is bounded in total using the middle-interval argument.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in decoder caps strings
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The decoder check includes finite synthetic tag assignments, including absent tags, rare batches, and exact rational probability sums. The cap tests cover weight changes and compressed shapes. The string script checks the variance estimate by branching with two letters. These calculations do not prove the asymptotic estimates.
