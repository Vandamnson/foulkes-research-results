# The next height in the critical Foulkes transfer

[Proof](Height.md) · [Internal review](REVIEW.md)

In degree $d+1$ on forms of degree $d$, the equations vanishing on every form with a linear factor have **no Schur component with exactly $d$ rows**. The [labeled calculation](Height.md#1-what-the-transfer-detects) classifies that height even without permutation symmetry. At even $d$ the only surviving copy has shape $((d+1)^d)$ and alternates in the slots. The ordinary adjacent inequality on the diagrams in [Section 5](Height.md#5-consequence-for-the-adjacent-comparison) was already in the [December 6 proof guide](../../ordinary-1015/bottom-comparison.txt).

Research draft of 22 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending.

## Reproduction

Use Python 3.10 or newer with assertions enabled. Keep the sibling [plane-transfer rank routine](../plane-transfer/ranks.py) in place. Only the standard library is needed.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in identities channel rectangle
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

* [Minor derivatives](identities.py) · [Log](identities.txt)
* [Three slots](channel.py) · [Log](channel.txt)
* [Rectangular exception](rectangle.py) · [Log](rectangle.txt)
