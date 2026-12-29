# Recovering dual-number factors from symmetric tensors

The [proof](Proof.md) studies a graded algebra after adjoining any fixed number of commuting square-zero variables. It gives separation of the original tensor spaces, a way to put a prescribed determinant factor in squarefree coefficients up to controlled errors, and polynomial expressions that follow the possible ordered lines through any finite Taylor order. Other square-zero lines can exist. Only the lines of actual tensor factors enter the last construction.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in factors incidence
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Monomial algebras](factors.py) checks 30 examples. It enumerates the projective square-zero equations and their Jacobians modulo 3, then contracts monomial bases at every ordered selection of added or pre-existing split variables. It checks recovery of the remaining monomial bases through degree four.
* [Perturbed quadrics](incidence.py) solves common systems through order seven modulo 1009 using a fixed random seed, with one invertible Jacobian at each indicated point. The [table](incidence.txt) covers 300 systems in dimensions two through seven. It tests 1,480 lifted lines, including 560 whose squares must stay zero after undoing the moving frame.

The examples check local calculations. They do not prove the results about arbitrary ideals or the global construction of Proposition 2.
