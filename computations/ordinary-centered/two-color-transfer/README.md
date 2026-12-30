# Injectivity with two new slots near the bottom rows

The [draft](Proof.md) proposes injectivity of the transfer with two new slots at $b=a+2$ whenever $\lambda_{a-1}\ge218$, even if $\lambda_a=0$. More generally, for every fixed $r\ge1$, it gives a constant threshold on $\lambda_{a-r}$. The latter conclusion uses the [earlier fixed-rank induction](../fixed-rank-polynomials/Proof.md). The explicit threshold has a separate proof.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in cubic perturb shears rectangular direct permanents blocks profiles
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The two cubic checks import the [sparse polynomial arithmetic](../simplex-cubic/generators.py) already present in the repository.

* `cubic.py` verifies both symbolic identities of Section 1.2, including the mixed coefficient in the derivative, and the counts in eight ranks.
* `perturb.py` inserts one pure hit per color into every pair of probe positions at rank one. For fixed auxiliary inputs the uncorrected expression leaves four unwanted terms. The two determinant corrections eliminate them.
* `shears.py` tests the disjoint Hessian equations on the trace hyperplane for $4\le m\le8$, $2\le p\le20$. The computations give lower bounds on rank by reduction modulo $1000000007$. The power sum supplies the matching kernel vector.
* `rectangular.py` expands the original determinant power at $D=4,6,8$ with $p=2$. Mixed pairs cancel, and the ratios between total and exterior values are $2,3,4$.
* `direct.py` expands the three-row determinant model without the binary reduction and verifies 55 mixed coefficients at widths $8,10,12,16,20$.
* `permanents.py` independently computes 240 coefficients through $p=32$ by an integer permanent recursion, separating the terms with one and two positive derivatives.
* `blocks.py` expands the fourth determinant power for the three required profiles, including all internal receiver patterns. It checks all $105$ ways of deleting two blocks, and the partial-sum ratios for 3 through 31 blocks.
* `profiles.py` verifies (6), the score estimates and the label and transfer bounds in Section 7 for $23{,}165$ sets of aggregate counts. At most $215$ old labels are occupied.

The checks address specific identities and finite estimates. None verifies the full induction cited in Section 6.
