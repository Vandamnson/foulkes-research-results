# Eight full columns at gap three

[Proof](Three.md) · [Internal review](REVIEW.md) · [Earlier gap-three bounds](../disjoint-transfer/README.md)

For **$b=a+3$ and $\lambda_a\ge8$**, this draft proves the ordinary characteristic-zero Foulkes comparison for both parities. The [third receiver](Three.md#3-removing-the-third-receiver) reduces the problem to the two different proofs at gap two. At even $b$ there is a separate [comparison for one excess and one deficit](Three.md#5-one-excess-and-one-deficit-at-gap-three).

The [December 14 argument](../disjoint-transfer/README.md) used thirteen columns at this gap with restrictions near the rectangle, or twenty-five columns for $a\ge24$ without those restrictions. Individual shapes can also be handled by other criteria. No literature priority is claimed.

Research draft of 22 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending. This leaves the unrestricted ordinary conjecture open.

## Reproduce

Use Python 3.10 or later with assertions enabled. The five programs use only the standard library. The cycle-index calculation is the longest.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in blocks alternants patterns profiles endpoint
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

* [Small constituents by weight counts](blocks.py) · [Seven multiplicities](blocks.txt)
* [Schur recursion](alternants.py) · [Independent computations](alternants.txt)
* [Determinant substitutions and adjoints](patterns.py) · [Results](patterns.txt)
* [Profiles and skew fillings](profiles.py) · [Results](profiles.txt)
* [Six-letter cycle index](endpoint.py) · [Endpoint](endpoint.txt)

The exact finite inputs to the proof are the seven coefficients in Section 5 and the endpoint at $(6,9)$. The pattern and profile tests illustrate arguments that are proved for general parameters.
