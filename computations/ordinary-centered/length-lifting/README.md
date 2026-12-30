# Lifting and two extra sites

The [proof](Proof.md) and [lifting appendix](Lifting.md) propose a comparison with the stabilized source for $m\ge1$ missing rows. Put $\lambda_2=a+s$, $s\ge2$, and $B=s-1+\sum_{i\ge2}(\lambda_i-a-1)_+$. At
$$
                      a+s\ge20B+(70s+80)(m+2)
$$
one extra site suffices for even $a$ and two suffice for odd $a$. This gives the ordinary multiplicity inequality for all $b-a\ge2$ and also $b-a=1$ for even $a$ under the displayed condition. The proof has no extra first-row hypothesis.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in profiles repeated directions
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[Profiles](profiles.py) builds the two finite matchings, including examples with old secondary sizes and overlapping ranges, and checks size inequalities. [Repeated sizes](repeated.py) enumerates possible changes of the core and satellite assignments in small local examples. [Directions](directions.py) tests anchor selection, ranks modulo a prime and exterior complement signs. See the [profile counts](profiles.txt), [assignment counts](repeated.txt) and [direction counts](directions.txt).

The checks test individual steps. They do not verify the cohomology arguments or the infinite comparison.
