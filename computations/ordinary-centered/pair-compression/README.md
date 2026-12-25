# One column lower in the ordinary Foulkes comparison

[Theorem and example](Proof.md) · [Pair products](Pairs.md) · [Site counts](Counts.md) · [Lifting and interpolation](Lift.md) · [Internal review](REVIEW.md)

Fix $r\ge2$ and $\kappa>0$. Suppose $b>a$, $d=r+b-a\ge5$ and $c=b+r-2$ is even. Pad $\lambda\vdash ab$ to $a$ rows when its length is at most $a$. Write $\Delta$ for the sum of the last $r$ rows. A proposed sufficient condition for all sufficiently large $a$ is
$$
    \Delta+\sum_{i\le a-r}(c-\lambda_i)_+\le\eta a,\qquad
                \sum_{i\le a-r}(\lambda_i-c-3)_+\ge\kappa a
         \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
The allowance and onset depend only on $r,\kappa$ and have no numerical value here. A [second criterion](Proof.md#1-two-criteria) includes some large bottom rows. At gap one the draft applies for $r\ge4$ under the stated parity. A [positive-source family](Proof.md#5-a-positive-source-at-gap-one) has a proposed multiplicity gain of at least $C a^{10}$ for large parameters.

The [previous comparison](../rotation-sites/Proof.md) allows every gap at the higher reference width $c+1$. The new argument at $c$ uses a filtration on polynomial functions of a tuple of two-forms. Taking pairwise wedge products permits a saving in the number of sites. The quotient has two possible kinds of support up to bounded errors. The [eight-color example](Pairs.md#why-the-bounded-error-is-present) shows why the argument must handle a nonreduced quotient.

Research draft developed with OpenAI Codex. The argument and earlier project inputs await independent mathematical review and formal verification. The unrestricted conjecture remains open.

## Reproduction

Run in this directory in the repository with standard-library Python 3.10 or later and assertions enabled. The signed calculations use [earlier polynomial operations](../uniform-pairs/operators.py). The plethysm test imports [the mixed recurrence and ordinary enumeration](../paired-sites/ordinary.py) and its dependencies.

```sh
set -eo pipefail
for name in moments filtration capacity forms operations ordinary_cases
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [moments](moments.py) checks the two geometric families, the Vandermonde tests, a rank-six example escaping two moments and a rank-eight matrix escaping all three.
* [filtration](filtration.py) expands the ideal generators and products in low degrees, computes exact ranks by weight, and checks the Schur multiplicity inequality (3) of the pair proof. The eight-color example shows one copy outside the two exact support conditions.
* [capacity](capacity.py) checks the fourth-power reserve, balanced plane counts, the two-letter string lower bound, auxiliary rounding, the saving across 78,125 profiles and the arithmetic of the positive-source family.
* [forms](forms.py) enumerates cubic eigenspaces for 98,256 lists of eigenvalues normalized by one scalar, using orders 2 through 24 with repetitions. It tests the center and interpolation degree identities.
* [operations](operations.py) checks signs and recovery for all core contractions in dimensions five through seven, and the source projection for one row letter in dimension four.
* [ordinary_cases](ordinary_cases.py) compares the two ordinary coefficients to separate mixed computations at nine small partitions. Some use lower dimensions to test the identity alone.

The reference transcripts are finite checks. They do not prove the asymptotic statements or certify an onset.
