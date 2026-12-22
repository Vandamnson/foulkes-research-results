# Four full columns at gap two

[Proof](Omissions.md) · [Internal review](REVIEW.md) · [Previous range](../two-receiver-lift/Two.md)

For $b=a+2$, the ordinary characteristic-zero comparison holds in this draft for **every $a$ with $\lambda_a\ge4$**. The additional range relative to the previous proof is $a$ odd and $\lambda_a=4$. The new argument at odd $a\ge5$ uses a fixed pair of different omitted positions. One of those positions supplies a donor of higher degree for the other receiver. The proof includes a separate calculation at $a=3$.

This is a research draft of 22 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending. The unrestricted conjecture remains open.

## Reproduce

Use Python 3.10 or later with the standard library, assertions enabled and the sibling [rank routine](../plane-transfer/ranks.py) in place. The last rank test is the longest.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in endpoint image average distinct
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

* [Small endpoint by Weyl alternation](endpoint.py) · [Multiplicities](endpoint.txt)
* [Determinant expansion for the image lemma](image.py) · [Differences](image.txt)
* [Three full permutation averages](average.py) · [Coefficients](average.txt)
* [Ranks for one pair of different omissions](distinct.py) · [Results](distinct.txt)

The general proof uses no experimental rank assumption. The small endpoint is the sum of six signed weight counts displayed in the proof.
