# Paired minors for an even outer degree

For $b=2m>a$, let $\lambda\vdash ab$ have first row $b+2$. [The argument](Proof.md) proposes
$$
                  [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
                 \qquad\text{if }a\le m\text{ or }b-a\ge23.
$$
This statement has no asymptotic qualifier. Complementation reduces the positive source to one copy at an even partition. The target construction uses paired minors and a test by colours. When an odd tall column needs a single extra site in each of two minors, conditioning on the other coordinates gives a nonnegative expectation.

The [cubic comparison](../cubic-even-tail/Proof.md) deals with the adjacent case. For even $b$ the gaps that these arguments leave to check at this first row are among $3,5,\ldots,21$ with $a>m$ and odd $a$.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in criteria small
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[criteria.py](criteria.py) checks 225810 parameter pairs in the finite part of the proof and verifies the cyclic codes for 3775 distinct lengths. See [the arithmetic transcript](criteria.txt). [small.py](small.py) checks 219 families of small column supports and uses the [coefficient routine](../full-determinant/multiplicities.py) for four cubic values. See [the small transcript](small.txt). Keep the sibling directory in place when reproducing this check.
