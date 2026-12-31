# A sixth-root scale for ordinary Foulkes increments

The [argument](Proof.md) proposes fixed-tail monotonicity of the ordinary multiplicity difference between consecutive legal orders for $a\ge2^{40000}$. At $a<b\le\lambda_2$ it requires
$$
         (\lambda_2-a)(b-a)\le H(a),\qquad
            H(x)=\frac{x^{1/6}}{2^{60}(\log_2 x)^3}.
$$
Steps above $\lambda_2$ are automatic. Thus $\lambda_2\le a+\sqrt{H(a)}$ suffices throughout. This includes $\lambda_2\le a+a^{.082}$. Theorem 1 gives a quantitative lower bound on the target increment, including some first legal orders. Other first legal orders can still need a separate comparison.

The [weight lemma](Weights.md) retains the input character near the top of the partition. For gaps farther down it allows the degrees of a step of an interlacing pattern to have several possible preimages. The number of possibilities is bounded by the total degree of the step. The correction for the output character uses minors of several heights. The onset is explicit and very large.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in spacing long_steps determinants suffix scales endpoints
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The checks enumerate recovery choices and complete patterns, test long staggered schedules, evaluate mixed-height minor matrices, compare sorted suffixes, and check numerical inequalities and marker counts. They include deliberately colliding inputs. They do not compute full multiplicities at the large onset.
