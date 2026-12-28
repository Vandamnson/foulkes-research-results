# A parity and row restriction at adjacent powers

For $b=a+1$ the [draft](Proof.md) gives absolute thresholds on $a$ and $\lambda_{a-2}$ above which **an ordinary failure requires even $b$, $\lambda_{15}\le b+2$, and $\lambda_1>b+2+\epsilon a$** for a fixed $\epsilon>0$. There is no lower bound on the last two parts. The thresholds and allowance are nonexplicit.

The argument first fixes at most two triangles or pairing differences and at most three further factors. It eliminates every remaining graph vertex of degree at least three. This forces a receiver of degree four and gives the two transfer equations used in the character argument. The result is about ordinary multiplicities.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in activate choices four audit
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [rank test](activate.py) certifies the six-label coefficient map. The [six-triple test](choices.py) and [four-occurrence test](four.py) use rational elimination on polynomial coefficients. A [separate expansion](audit.py) checks the signs and marks directly with three-by-three determinants. The recorded outputs are in the files with the same names and extension `.txt`. These are finite checks of the identities in the argument.
