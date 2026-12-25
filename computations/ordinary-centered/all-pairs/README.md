# Ordinary Foulkes multiplicities in a band of row lengths

Research draft, 25 December 2026. This is a proposed proof awaiting independent mathematical review and formal verification. The unrestricted conjecture remains open in this work.

## Comparison at either parity

Write $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$ for $\lambda\vdash ab$ padded to $a$ parts. Fix integers $r\ge2$, $K\ge3$ with
$$
                        \binom K2<\binom{2r+2}{r+2}.
$$
The [combined conclusion](Bottom.md#8-a-consequence-at-either-parity) proposes an $\epsilon>0$ such that for all sufficiently large $a$ and all $b>a$,
$$
      \sum_{i\le a-r}\operatorname{dist}(\lambda_i,[b+r-1,b+r-1+K])
           \le\epsilon a\quad\Longrightarrow\quad T\ge S .
$$
Examples include $[b+1,b+6]$ above the last two rows and $[b+2,b+13]$ above the last three. Both endpoints are included. The bottom rows can have any lengths compatible with the partition. The allowance and onset are nonexplicit. The [even-width argument](Proof.md#1-a-band-of-row-lengths) permits larger fixed $K$ for some gaps. The [odd-width input](../wide-sites/Proof.md#1-results) already requires only the lower deficit.

## Reading order

1. [Theorem 1](Proof.md) gives a multiplicity gain when the bottom rows also have small total size. It introduces the full exterior square in the interior of the row cone.
2. [Row types](Rows.md), [independent lifts](Lift.md) and [evaluation in fixed dimension](Orbit.md) supply the three ingredients.
3. [Theorem 2](Bottom.md) removes the bottom-row size restriction. It handles positive and vanishing limiting excess separately. The gain of Theorem 1 keeps its additional hypothesis.
4. [The six-site construction](Proof.md#6-a-positive-source-away-from-half-height) and [its extension](Bottom.md#7-positive-sources-with-arbitrarily-small-relative-height) give positive sources. For instance the number of rows above the lower endpoint can stay at 28 while $a$ increases.
5. [Internal review](REVIEW.md) records dependencies and the limits of the checks.

## Checks

From this directory in the repository run the following with Python 3.10 or newer, standard library only, with assertions enabled. The ordinary script imports [the two calculations](../paired-sites/ordinary.py), [multiset enumeration](../marked-factors/comparison.py) and [cycle functions](../cubic-projection/counts.py).

```sh
set -eo pipefail
for name in planes cone trace budgets example bottom ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Scope |
|---|---|
| [planes](planes.py) | 144,018 cut bounds, string estimates and exact tangent ranks at all three plane sizes in core dimension three |
| [cone](cone.py) | Direct vertical Pieri, 4,301 reachable partitions, 1,726 larger row and rounding tests |
| [trace](trace.py) | 210 exact row translations, basis changes and checks of the free mixed coordinates |
| [budgets](budgets.py) | 7,979 dimension comparisons and 37,800 formal degree tests, including the two simultaneous congruences |
| [example](example.py) | All 729 labelings for three choices of exchanges, 40,664 family counts and 24 extensions |
| [bottom](bottom.py) | 5,000 determinant complement tests, 12,628 cubic spectra, estimates for degree one below the dimension |
| [ordinary](ordinary.py) | Two exact computations of each of $S,T$ at 17 small shapes |

The examples check formulas and sign conventions. They do not establish an onset. Every script has a matching text transcript.
