# A receiver with positive starting degree

[Proof](Image.md) · [Internal review](REVIEW.md) · [Local obstruction at seven columns](Image.md#4-caution-at-seven-columns)

Each of $m\ge2$ labelled slots of degree $d$ contributes once to a receiver initially of degree $h$. Which outputs can transform by $\det^{d-1}$ in the donors? There are none except zero for $h\le d-3$. At $h=d-2$ only the stated parity survives, and from $h=d-1$ onwards the entire determinant space occurs. This extends the image lemma used at [gap two](../distinct-omissions/Omissions.md). It is a result about one transfer. The [gap-three comparison](../three-receivers/Three.md) remains at eight columns.

Research draft of 22 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending.

## Reproduce

With Python 3.10 or later and the sibling [rank routine](../plane-transfer/ranks.py) in place, run with assertions enabled.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in direct primitive
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

* [Labelled transfer matrices](direct.py) · [58 parameter triples](direct.txt)
* [Integer polynomial division](primitive.py) · [84 primitive polynomials](primitive.txt)
