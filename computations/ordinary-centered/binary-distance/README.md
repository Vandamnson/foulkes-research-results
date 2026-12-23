# A product bound for ordinary Foulkes multiplicities

[Proof draft](Distance.md) · [Finite test](Distance.md#2-the-more-precise-finite-test) · [Infinite family](Distance.md#7-an-unbounded-separation-with-positive-source) · [Internal review](REVIEW.md)

For $b>a$, $\lambda=(A,B,\nu)\vdash ab$, $4\le L=\ell(\lambda)\le a$ and $3\le q=\lambda_3<L$, put
$$
 P=|\nu|+2q,\qquad V=\lceil\sqrt{2B}\rceil,\qquad
 D=\lceil\sqrt P\rceil,\qquad Q=\max(q,V).
$$
The draft proposes the ordinary comparison whenever
$$
    L\ge V+3D,\qquad L>q+D,\qquad (L-q-D)(a-Q-D)>B+P.
$$
Theorem 3 gives a more precise test. The [earlier criterion](../binary-profile/Profile.md) required $2B\le(L-q)^2$. Section 7 gives examples of positive source with $B/(L-q)^2$ arbitrarily large and $B/((L-q)(a-q))$ tending to one. Use the two criteria separately. The statement about hypothetical sequences of failures uses earlier asymptotic results and has no explicit onset. Independent mathematical review is pending. The unrestricted conjecture is open in this project.

## Reproduction

Run these commands from this directory with Python 3.9 or later and assertions enabled. Only the standard library and project files are needed.

```sh
set -eo pipefail
for name in criterion alternation bounds ordinary ordered
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [criterion.py](criterion.py) implements Theorem 1 as `simple(a,nu,B)` and Theorem 3 as `test(a,nu,B)`. Use a tuple of the parts from the third row down for $\nu$. The sample checks both sides of rounded thresholds. [Output](criterion.txt).
* [alternation.py](alternation.py) tests the gain from alternation for every split of up to four absorbed arguments using binary transvectants. [Output](alternation.txt).
* [bounds.py](bounds.py) checks the minimization, the two thresholds for boundaries, incidence estimates, complete incidence characters and the parameters of the infinite family. [Output](bounds.txt).
* [ordinary.py](ordinary.py) evaluates eight pairs of ordinary multiplicities by capped Weyl coefficients. [Output](ordinary.txt).
* [ordered.py](ordered.py) compares two resolutions on ordered weights and tests the new loss bound at individual terms. [Output](ordered.txt).

The calculations use [diagonal.py](../binary-diagonal/diagonal.py), [cluster.py](../common-roots/cluster.py), [equations.py](../binary-incidence/equations.py), [two_sites.py](../binary-incidence/two_sites.py), [terms.py](../binary-pairs/terms.py) and [increments.py](../binary-tableaux/increments.py). See also the [checks for the transferred differential](../binary-all-rows/README.md).
