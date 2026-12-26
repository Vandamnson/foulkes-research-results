# The penultimate row at consecutive powers

The [main draft](Proof.md) proposes the ordinary comparison at $b=a+1$, $\lambda_{a-1}\ge a$ for every odd $b$, and for even $b\ge1318$. Both parities are included for $a\ge24$ when at least four of the first $a-1$ rows equal $a$. Independent mathematical review and formal verification are pending.

* [Three binary groups](Three.md) gives the small-dimensional projection test.
* [Odd widths](Odd.md) uses monotonicity and a finite character comparison. The [witness table](stable.txt) lists the 375 positive limiting labels and the target at the start of each family.
* [Internal review](REVIEW.md) covers the dependencies, finite steps and remaining gaps.

## Reproduction

Run in this directory with Python 3.10 or newer and assertions enabled. The recorded run used 3.13.5 and the standard library. The checks call neighboring project routines. The full comparison uses earlier draft results whose own tests are documented in the linked packages.

```sh
set -eo pipefail
for name in torus certificates variation application finite stable limits recheck
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

### Finite parts of the odd-width proof

1. [torus.py](torus.py) and [counts](torus.txt) check the exponent hypotheses at small even $a$ and use a direct binary projector on the exception $(a,N)=(14,5)$. The remaining projector evaluations are supplemental.
2. [finite.py](finite.py) and [results](finite.txt) give ordinary and mixed character checks at widths $3,5,7,9$.
3. [stable.py](stable.py) and [results](stable.txt) compute all stable source labels and the target witnesses. Each positive record is printed in order of starting width, then by the other parameters. The fields are the exact-row count, the number of rows of length $b$, last row, positive excesses at $b+1$ separated by commas, starting width, stable source value and target value.
4. [limits.py](limits.py) and [results](limits.txt) check every limiting value against an actual stable-range coefficient. [recheck.py](recheck.py) and [results](recheck.txt) use an alternative reference width and symmetry for all listed targets. The latter check reads the recorded witness table.

### Further checks

* [certificates.py](certificates.py) and [results](certificates.txt) construct binary coupling paths by exact integer arithmetic.
* [variation.py](variation.py) and [results](variation.txt) check independence of the two first-variation images by a direct projector.
* [application.py](application.py) and [results](application.txt) test the shifted diagrams at the new dimension and the numerical conditions on the earlier both-parity estimates. The reported odd minima here concern the prior sufficient estimate before removing the cutoff.
