# A single remaining site for threes followed by twos

The [draft](Proof.md#1-the-ordinary-comparison) concerns ordinary Foulkes multiplicities at $(A,B,3^v,2^w)$ with $v\ge1$, $w\ge2$ and $M=v+w+2$. At every odd gap it reduces the [two-site test](../end-twos/Proof.md#1-results) to the first site alone. In particular the proposed comparison holds for $a-M\le w-3$ except possibly at $b=a+1$ with $A=B$. The first site still needs a general comparison. The unrestricted conjecture remains open here.

The main ingredients are a shift of the degree of a syzygy, a comparison of [two hook characters](Proof.md#3-a-hook-comparison), and a [bound for shifts of a Gaussian](Proof.md#5-double-width-shifts) through twice its upper parameter. See [internal review](REVIEW.md). Independent mathematical review and formal verification are pending.

## Reproduction

Use Python 3.10 or later with assertions enabled and a C++17 compiler supporting 128-bit integers. Run in this repository directory.

```sh
set -eo pipefail
for name in strips check rays shifts exterior identities
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [strips.py](strips.py) verifies polynomial lower bounds for the unbounded strips in Section 4. It uses [the partial fraction routines](../hook-coefficients/narrow.py). See [counts](strips.txt).
* [check.py](check.py) builds [the finite calculation](check.cpp), checks the counts and independently recomputes sample products. See [output](check.txt).
* [rays.py](rays.py) uses exact residue polynomials for the three remaining families of Lemma 3. See [output](rays.txt).
* [shifts.py](shifts.py) checks the numerical estimates by fractions and the finite Gaussian range by integers. See [output](shifts.txt).
* [exterior.py](exterior.py) checks the small exterior dimensions using [ordinary Gaussian series](../odd-exterior/gaussian.py). See [output](exterior.txt).
* [identities.py](identities.py) tests the site shift, layer calculation and hook formula directly against the [two-site expressions](../end-twos/algebra.py) using [binary characters](../common-roots/cluster.py). See [output](identities.txt).

The first five computations are parts of the proof. The final one supplies additional examples. The earlier results used in the argument have their own checks.
