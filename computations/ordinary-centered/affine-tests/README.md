# Permutation primes in a fixed number of rows and their containments

The [draft](Proof.md) proposes a classification of prime ideals for the action of finite permutations on the columns of a complex polynomial ring of any fixed height. It uses one single-column quotient and a finite list of shared values over a common field. A finite incidence criterion tests containment, including the behavior of nilpotent elements and collisions of shared values. There are also exact intersection and derivative statements for arbitrary invariant ideals, and a construction of equations up to permutation radical.

The classification uses the [multihomogeneous intersection theorem](../bounded-changes/Proof.md). For one row see [Nagpal and Snowden](https://arxiv.org/abs/2107.13027). This is a result about ideals arising in the investigation. The transfer problem in the ordinary multiplicity comparison remains separate.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in limits centers
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [limits.py](limits.py) checks the three separating polynomials from Section 9 by reducing at a moving pair of points, at its limit with a nilpotent element, and at three incompatible targets. It checks specialization of every two-column monomial with each of the four exponents at most six, for each of three center placements. See [limits.txt](limits.txt).
* [centers.py](centers.py) compares the predicted containment relation on 18 fixed two-row data to direct linear algebra on three columns. The single-column test space is spanned by $1,x,x^2,y,y^2$. Ordinary ideals are $(x^d,y)$ for $1\le d\le3$, with up to two centers from $(0,1),(0,2)$ including repeats. The script also tests the sublist reduction of Section 8 using degree-two evaluation on a line. See [centers.txt](centers.txt).

These checks illustrate particular finite calculations. They do not establish the general results.
