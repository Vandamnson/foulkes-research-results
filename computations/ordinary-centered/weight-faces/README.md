# Weight faces and an exact one-box difference

Research drafts developed with OpenAI Codex. In characteristic zero put $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$ for $2\le a<b$. We ask whether an ordinary violation could be recovered as a leading weight at larger parameters.

* The [complement argument](Proof.md) puts the prescribed target weight strictly inside the reduced weight polytope for every determinant complement and every ordered mixed alphabet when $S>0$, apart from three explicit families with $S=T=1$.
* In the [original alphabet](Original.md) proper faces do occur. A maximizing weight read from a positive source forces $S=T$, and the whole source Newton polytope is contained in the target's.
* The [one-box identity](Embedding.md) realizes any coefficient of a symmetric power of a symmetric power as a common coefficient on the top layer and as the exact difference $T-S$ one box below it. It implies hardness of deciding strictness even on a nonnegative adjacent family, via [Fischer and Ikenmeyer](https://arxiv.org/pdf/2002.00788#page=5).

These statements use linear prices on letters. Neither weight support nor the embedding of a single coefficient decides the comparison for arbitrary shapes. No priority claim is made.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in check direct embedding
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Local checks](check.py) and [record](check.txt) cover the incidences, collisions and price improvements of the complement argument.
* [Direct tests](direct.py) and [record](direct.txt) use ordinary Newton recursion and the alternating determinant. On 217 shapes with positive source they test 145,008 sorted price comparisons across the two settings. There are also 8,960 Newton inclusion checks.
* [One-box tests](embedding.py) and [record](embedding.txt) compute the two ordinary coefficients on both shapes in seven examples by weight recursion without odd letters. They include a zero encoded by equality of two positive coefficients.

These are finite diagnostics. The assertions at general parameters depend on the arguments in the notes.
