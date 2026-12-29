# Bounded changes of individual entries in determinant products

The [draft](Proof.md) proposes that every sufficiently large surviving product becomes a repeating template at the same order by changing boundedly many individual entries. Both the change bound and the number of shared labels depend only on the permutation-invariant ideal and the fixed rank. The argument uses a finite intersection theorem for ordinary multihomogeneous ideals, up to permutations of columns. The exact tests use the original ideal as well as a fixed power of separated column relations.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in edits overlaps
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

### Scope of the examples

* [edits.py](edits.py) works in rank two. Outside a set $A$ of $p$ possible shared labels take $J=(y^b)$ and take the $a$-th power of the sum of the external ideals. The ideal under study is the intersection over $A$. A monomial survives if for some $A$ its external $y$ exponents $v_i$ satisfy $\sum_{i\notin A}\lfloor v_i/b\rfloor<a$. It suffices to consider centers among the four initial labels because selecting an unused label gives no advantage. The script expands products of brackets with signs, chooses a nonzero coefficient and splits off at most $b(a-1)$ individual occurrences of $y$ to fresh singletons by the divided product rule. It checks the new coefficient and, at small orders, its square under repetition. The example uses a direct construction special to these ideals and does not estimate the general constant.
* [overlaps.py](overlaps.py) tests the combined-degree lift in Section 5 against power substitutions for a quadratic pivot. It also tests ordinary derivatives on a sum of the center ideal $(z)$ and three copies of $(x^2,y^3)$. The monomials have external exponents at most six.
* The recorded outputs are [edits.txt](edits.txt) and [overlaps.txt](overlaps.txt). These finite examples illustrate the proof and cannot establish either theorem.
