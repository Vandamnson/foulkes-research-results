# A positive splitting in both degrees for two-column tails

The [draft](Proof.md) gives a positive character formula for every $(A,B,2^l,1^{m-l})$ at all site counts and degrees, $2\le l\le m$. For $b-a\ge3$ odd, $m\le a-2$, $m+l\ge a$, put $L_0=a+b-2m-4$. The proposed ordinary comparison holds at all top pairs if $L_0\le257$ or $m\ge L_0^2$, and at every $A-B\ge\lfloor L_0^2/4\rfloor-1$ regardless of those restrictions. See the [internal review](REVIEW.md). Independent review is pending. The unrestricted conjecture remains open.

## Reproduction

Use Python 3.10 or later with assertions enabled from this directory in the repository. No external packages are required.

```
set -eo pipefail
for name in splitting binomial comparison
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

Two calculations enter the proof.

- [binomial.py](binomial.py) performs the finite reductions in Section 6 with integer coefficient vectors. The [counts](binomial.txt) refer to binomial pairs or string multiples, independently of the two generally unbounded parameters $s,t$.
- [comparison.py](comparison.py) begins with the 18 trace evaluations required by polynomial interpolation in Lemma 4. It also tests the invariant inequalities, the product identity and individual common-root summands, and 280 ordinary differences. See [comparison.txt](comparison.txt).

As additional checks, [splitting.py](splitting.py) compares the positive expansion with 1,800 occupied-site characters, 1,190 characters from transverse involution and 1,998 full Weyl multiplicities. See [splitting.txt](splitting.txt).

The tests reuse [occupied-site inversion](../even-gap-transfer/decomposition.py), [collision characters](../collision-interpolation/clusters.py), [transverse involution](../root-contraction/involution.py), [full Weyl extraction](../polarized-quotient/mixed.py) and their existing dependencies. The [central concavity result](../binary-concavity/Proof.md) has separate [reproduction instructions](../binary-concavity/README.md).
