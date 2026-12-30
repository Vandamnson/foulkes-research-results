# A polynomial bound from bounded matching in rank two

The [proof](Proof.md) studies the specific transfer $\mathcal M$ on ordinary Foulkes multiplicities at gap $g=b-a\ge3$. For a highest vector in the kernel, draw an edge for each pair omitted by a complementary $(a-2)$-minor differential. A graph is viable if the corresponding product acts nontrivially. If the viable graphs all have matching number at most $m\ge1$, the proposed bound is
$$
\lambda_{a-2}<K(g,m)+100(g+1)+3,\qquad K(g,m)=O(m^3g^3(g^2+m)).
$$
The parameters are given in Section 1.1. For instance, $g=m=3$ gives a threshold of $6{,}214{,}041$. An $O(g^8)$ consequence would require an $O(g)$ bound on the matching number. This note alone does not establish such a bound.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in budgets averages cofactors chain receivers cover
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The scripts check the numerical budgets, a subset averaging and elimination argument, signed cofactor substitutions, perturbations of the color assignments, restrictions on receiver placement, and ordered marking of support vertices. They test specific ingredients of the proof. None is a computation of the full transfer at the claimed threshold.
