# Raising exterior powers by one determinant

[The insertion theorem](Proof.md) proposes a uniform injectivity bound for passing from $j$ factors of $\Lambda^{s-1}B$ and $p$ factors of $\Lambda^s B$ to $j-r$ and $p+r$ factors, using one determinant on a $q$-dimensional alphabet. The powers have opposite symmetric and exterior conventions. If $j+p\le q$, one can retain as few as $\min(j,\lfloor s(j+p)/(q+1)\rfloor)$ markers. The worst-case bound of $s-1$ is sharp at each $s\ge2$. For odd $s\ge3$ there are obstructions on leading pieces of genuine ordinary Foulkes sources, including examples with arbitrarily many successful insertions before failure.

[The criterion on individual partitions](Types.md) gives a second proof of the uniform range and bounds the multiplicities of the kernel on individual types. It includes a sharper result for alternating sites at threshold three. The residual exterior powers still have to be placed in the desired target, and different input profiles must still be accounted for together.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in insertion cochains cycles
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The three tests check different parts of the calculation.

* **insertion** builds every relevant dominant weight block in dimensions through 5, with $1\le j\le n=j+p\le q$, and in dimension 6 with $n\le3$. It uses both parities, all thresholds and every $1\le r\le j$. It computes ranks over $\mathbb Q$ by integer elimination, recovers Schur multiplicities by the Weyl alternant, and compares positive kernel multiplicities to the upper bound in Types for $s\ge2$. The map count includes empty domains.
* **cochains** uses commuting cochain letters and tests exactness of the higher complex on all dominant weights in dimensions through 5, under the cochain hypotheses and $t>0$. It also checks zero composition.
* **cycles** checks the signed cancellation within two distinguished blocks for odd $s$ through 9, nonzero specialized exterior coefficients, the corresponding even embedding parameters through $s=8$, and the ordinary labels and capacity inequalities on 1,980 triples of parameters. The lifting argument itself uses the cohomology calculation in the proof.

These are finite consistency checks. They do not verify the general statements formally.
