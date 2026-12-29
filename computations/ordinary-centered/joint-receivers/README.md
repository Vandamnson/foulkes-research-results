# A subquadratic penultimate-row bound by testing the receivers together

The [draft](Proof.md) proposes the following sufficient condition for the transfer $\mathcal M$ to be injective on a partition of $ab$ with at most $a$ parts. Take $a\ge2$, $g=b-a\ge3$ and $G=g+1$. Then it suffices that
$$
 \lambda_{a-1}\ \ge\ \min\{225G^2,\ 38G\max(210,20\lceil\sqrt G\rceil)\}.
$$
In particular the ordinary comparison holds here even when the last part vanishes. The first entry of the minimum is from the [quadratic draft](../varying-penultimate/Proof.md). The second improves it starting at $g=35$ and grows as $O(g^{3/2})$. The proof constructs a tensor to test all the receivers together and arranges disjoint groups of auxiliary columns so one copy still works when the prescribed receiver set changes.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in determinants cuts paired allocate budgets
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The checks cover the following parts of the proof.

* [determinants.py](determinants.py) expands six determinant powers over the integers and compares their coefficients with the congruence used to produce vector outputs.
* [cuts.py](cuts.py) projects orbit vectors by column alternation and row symmetrization. It reaches full rank modulo a prime in four small instances, certifying full rank over the rationals in these instances.
* [paired.py](paired.py) compares direct expansion and the sum of squares for 38 lists of irregular degrees in rank two, including lists with zeros.
* [allocate.py](allocate.py) constructs the three types of column assignments for 140 example profiles. It includes values adjacent to both branch thresholds.
* [budgets.py](budgets.py) tests the arithmetic estimates of Sections 2, 4 and 6 for all $21\le g\le50000$.

The finite checks do not compute the rank of the transfer in the new range. The proof of injectivity there rests on the general argument.
