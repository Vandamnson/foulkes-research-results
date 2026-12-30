# The cubic of a regular simplex and filtered Foulkes multiplicities

The [draft](Proof.md) expresses the order filtration on centered power sums using polynomial degree on an orthogonal orbit. It describes the cap as a condition at one vertex, proves an exact order shift for multiplication by polynomials in centered quadratics and gives a family of order bounds for maps between site spaces. It also gives a formula for all source orders and a filtered injection when $a=3$. The comparison accumulated through each order holds in this case, although individual layers can fail for infinitely many shapes.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in orbit shifts intertwiners generators coordinates counts filtered
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* `orbit.py` compares integer contractions with the power-sum expansion on 432 cubic networks and checks the cubic recursion on 2 through 7 sites.
* `shifts.py` tests shifts for quadratic products, including an input with a canceled Gaussian term, and the planar complement on vertex exponents and order.
* `intertwiners.py` checks 137 nonzero averaged maps on sample polynomials, using fixed vertex directions and traces. It records cases in which the cap increases.
* `generators.py` checks weights, orders, raising equations and raw moment bounds for all seven explicit target forms.
* `coordinates.py` expands (7) in centered cumulants and eliminates by decreasing cumulant count. It compares the complete order lists with (6) on 213 nonzero shapes through $b=10$.
* `counts.py` extracts ordinary ternary multiplicities by orbit counts and the Weyl formula for $3\le b\le15$, and checks ten members of the family in Section 6.
* `filtered.py` independently computes both order lists from the translation and raising equations. It compares them with (6) and Theorem 4 on all 370 dominant shapes of length at most three for $3\le b\le10$.

The finite checks test the arguments. None certifies the general statements by itself.
