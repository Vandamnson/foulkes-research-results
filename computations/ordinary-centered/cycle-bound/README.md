# A uniform bound on cycles at one vertex

At $b=a+1$ consider a sequence of possible ordinary failures with $\lambda_{a-2}\to\infty$. In the [residual family](../common-receiver/Proof.md#6-a-residual-family-with-equal-pairings) one fixes at most two nonvanishing differences or triangles and requires survival with arbitrarily many fresh doubled edges.

[Theorem 1](Proof.md#1-statement) shows that at most six cycles can share a single vertex in this family. It follows that every subgraph has at most five more edges than vertices. The [previous restriction](../common-receiver/Proof.md#7-a-single-possible-vertex-of-degree-above-two) allowed arbitrarily many cycles there. The bound leaves disjoint cycles and the other surviving configurations open.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in choices slots
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The script [slots.py](slots.py) is a finite rank certificate for Lemma 2. The check [choices.py](choices.py) uses its transcript to test the receiver choices, including every term in the six-label certificate.
