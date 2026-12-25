# Even half-height boundary with a variable gap

[Theorem 1](Proof.md#1-results) proposes a uniform version of the [fixed-gap bound](../paired-sites/Proof.md#1-statement) for ordinary Foulkes multiplicities in characteristic zero. For fixed $r\ge2$ take $c=b+r-1$ even. Count the deficit $E$ from $c$ and the number $h$ of rows strictly longer than $c$, through row $a-r$. The allowance $E+(a-2h)_+\le\eta_r a$ and the onset are independent of $g=b-a\ge1$. Both constants are nonexplicit. The draft does not resolve the unrestricted conjecture.

* [The lift](Lift.md) keeps a full residual space independent over the commuting variables, with a bound on the spread of the core types.
* [Interpolation](Forms.md) treats one or several forms of degree $d+1$ in $d$ variables, with the two scalar congruences.
* [Proposition 2](Proof.md#6-an-explicit-nonvanishing-result) gives an explicit positive lower bound for the source on a family with three zero parts and arbitrary even deficits subject to a size inequality.
* The [internal review](REVIEW.md) lists dependencies and limitations. Independent mathematical review and formal verification are pending.

## Reproduction

Use Python 3.10 or later with the standard library in this directory of the repository. The ordinary check uses [the multiset count](../marked-factors/comparison.py) and its import of [the recurrence functions](../cubic-projection/counts.py). The nonvanishing check imports the polynomial operations in this directory. Each program has a matching text transcript.

```sh
set -eo pipefail
for name in operators charts projection interpolation grading nonvanishing ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Program | What it checks |
|---|---|
| [operators](operators.py) | Exact supercommutative arithmetic for 281 pure pairs, 171 mixed pairs, two three-position corrections with a deficit wedge and one exterior support cutoff |
| [charts](charts.py) | Covariance under row transformations and separate column scalings on 150 sample charts over a prime field, including diagonal restriction |
| [projection](projection.py) | Rational squared norms on three-coordinate columns, column balancing and the Casimir trace via weak compositions |
| [interpolation](interpolation.py) | Residues with minor weights, determinant sign parity, directed path uniqueness and allocation estimates |
| [grading](grading.py) | 7,500 formal examples of the site, core and row degree equalities |
| [nonvanishing](nonvanishing.py) | Dual contraction entries and projection on every quartic at one invertible quadratic, explicit alternating tensors and 21,450 checks of the family parameters |
| [ordinary](ordinary.py) | Two computations of $S,T$ on 18 small shapes by multiset enumeration and the cycle index |

For example $(a,b,\lambda)=(6,12,(24,24,24))$ has $(S,T)=(14,99)$. The examples are checks on arithmetic and conventions. They give no estimate for the onset in Theorem 1.
