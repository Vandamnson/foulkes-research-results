# Moving equal degrees together in the ordinary Foulkes comparison

[Seven-page paper](output/pdf/Degree-shift.pdf) · [Proof](Comparison.md) · [Internal review](REVIEW.md)

19 December 2026. Research draft developed with OpenAI Codex. Byline left blank for review. Independent mathematical review and Lean verification are pending. The unrestricted conjecture remains open in this work.

## Proposed result

Let $b>a\ge2$, let $\lambda$ be a partition of $ab$ of height $h\le a$, and put $d=ab-\lambda_1$ and $Z=\max\{a-h+1,\min(b,\lambda_2)-a\}$. In characteristic zero the proposed implication is

$$
         16Zd\le h^2 \quad\Longrightarrow\quad
             [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$

At $h=a$ and $b=a+1$ this gives $d\le a^2/16$. The number of large site degrees can grow linearly in $a$. For every $n\ge1$ take $a=64n+1$, $b=a+1$ and prescribe the rows below the first as $((a+1)^{2n},(2n)^{62n})$. A determinant gives a positive source with $2n$ sites attaining the cap together, and the comparison is strict.

[Section 2](Comparison.md#2-a-finite-criterion) gives a stronger numerical criterion depending on the row sums. For instance, at $a=160$, $b=161$ it applies to the tail $(161^6,10^{153})$ of area $2496$.

## How the argument works

The [earlier adding sites proof](../polarized-quotient/Comparison.md) transfers powers to new linear sites. The [second-site paper](../second-site/Comparison.md) treats a second large factor by recording paths of horizontal strips. Here an empty interval in the occupied degrees lets an entire group move together. Two new degrees record the result. The proof counts how many inputs can lead to each output. The inverse count improves at full height because the original number of occupied sites is forced.

The proof includes its own lifting and counting arguments. It uses ordinary multiplicities throughout and makes no injectivity assertion about the canonical Foulkes–Howe map. The estimates still depend on the height, the gap between degrees and the size of the tail.

## Reproduction

Use Python 3.10 or newer with assertions enabled. The five checks use the standard library. Keep the sibling folders in place and run the following commands here in Bash or Zsh.

~~~sh
set -e
set -o pipefail
for script in lifting transfer profiles criterion witness
do
    python3 -B "$script.py" | diff -u "$script.txt" -
done
shasum -a 256 -c SHA256SUMS
~~~

| Check | What it tests |
| --- | --- |
| [Lifting](lifting.py) · [record](lifting.txt) | Compares the sum of actual derivative kernels with full Weyl characters, including tied degrees. |
| [Transfer](transfer.py) · [record](transfer.txt) | Computes exact ranks of the transfer into a common receiver, including an example outside the size hypothesis. |
| [Degree lists](profiles.py) · [record](profiles.txt) | Checks the number and reversibility of choices, including simultaneous transfers from equal factors. |
| [Parameters](criterion.py) · [record](criterion.txt) | Checks the estimates in the quadratic theorem, the strict family and examples testing the stronger criterion. |
| [Witness](witness.py) · [record](witness.txt) | Interpolates the simultaneous leading coefficient of the determinant polynomial at the first member of the family. |

For the test in Section 2, call the function *criterion* in [criterion.py](criterion.py) with the two degrees and a nonempty, decreasing tuple of tail parts, allowing ties. Optional arguments *c* and *t0* set the two cutoffs. If a data object is returned, its *passes()* method tests (4). Absence or failure of the criterion leaves the comparison undecided by that test.

Run the command below with ReportLab and TeX Live to regenerate the reading copy. It uses the [shared typesetting header](../sparse-increments/reading_copy.py).

~~~sh
python3 -B reading_copy.py
~~~
