# Moving letters from several donors into symmetric sites

[Theorem 1](Proof.md#1-one-symmetric-receiver-space) gives a simultaneous transfer on $t$ donors, each contributing $g$ letters, into $g$ new sites of degree $t$. The new sites are symmetrized with $r$ old ones. For every partition $\tau$ of $t$ it gives
$$
  \mathbf S_\tau(\operatorname{Sym}^{d+g}V)\otimes
            \operatorname{Sym}^r(\operatorname{Sym}^t V)
       \lhook\joinrel\longrightarrow
  \mathbf S_\tau(\operatorname{Sym}^dV)\otimes
            \operatorname{Sym}^{r+g}(\operatorname{Sym}^t V)
   \qquad(d\ge r+t-1).
$$
[Theorem 2](Proof.md#2-several-groups-acting-on-the-same-donors) treats overlapping groups.

[Section 3](Proof.md#3-subspaces-of-the-ordinary-mixed-quotients) applies the transfer to selected subspaces of the ordinary mixed quotients. [Section 4](Proof.md#4-one-example-and-an-obstruction-to-a-stronger-approach) exhibits two inputs that cannot be matched separately with two outputs. Their joint comparison holds in two letters, and the obstruction persists in an infinite family of actual subspaces. The argument leaves other parts of the ordinary multiplicities untreated.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in ranks quotient profiles
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Direct ranks](ranks.txt) use exact integer elimination on the operators of Sections 1 and 2, including four examples of rank loss outside the degree bounds.
* [Quotient counts](quotient.txt) compare the $p=t=2$ contributions for the displayed choices with the full mixed multiplicities by [ordinary character recursion](../minimum-difference/minimum.py). These tests can take a few minutes.
* [Profiles](profiles.txt) checks the character obstruction for $3\le j\le50$ and the enlarged products for $4\le j\le20$. The test uses Gaussian binomials in two letters.
