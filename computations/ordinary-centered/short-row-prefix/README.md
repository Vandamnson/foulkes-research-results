# How far below the third row the ordinary Foulkes comparison can look

The [main note](Proof.md) gives a finite comparison in terms of two initial sums and the boxes to the right of a chosen column below row two. A [partial transfer](Receivers.md) lowers the cost of treating exceptional slots from quadratic to linear. An explicit positive-source family separates the resulting test from the two earlier criteria in the marked transfer draft.

Put $K=\lambda_2-a-1$ and $E=a-1-\lambda_3$. Using the earlier short-row estimates, the proposed consequence is the ordinary comparison at all heights and gaps for $E\ge(\sqrt2+\epsilon)\sqrt K$ with any fixed $\epsilon>0$ and sufficiently large $K$. This removes the leading logarithm from the [splitting bound](../split-labels/Proof.md) for ordinary multiplicities. The onset is ineffective. [Equation (10)](Proof.md#6-a-necessary-area-above-every-cutoff) gives a separate, fully numerical test under the size and bottom-row hypotheses (3).

For instance, at $(a,b)=(10001,10002)$ the partition $(3209046,20002,10000,9682^{9997})$ has $E=0$. The fourth row still gives an injectivity certificate with margins $1601,1$.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in prefix examples early contractions
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The tests check identities, strict boundaries and sufficient inequalities. They do not enumerate the high-degree plethysm coefficients or verify all the earlier asymptotic inputs.
