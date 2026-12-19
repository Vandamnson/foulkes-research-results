# A trace bound for the ordinary Foulkes comparison

[Seven-page paper](output/pdf/Pair-trace.pdf) · [Proof](Comparison.md) · [Internal review](REVIEW.md)

19 December 2026. Research draft developed with OpenAI Codex. Byline left blank for review. Independent mathematical review and Lean verification are pending. The unrestricted characteristic-zero Foulkes conjecture remains open in this work.

## Proposed result

For $b\ge a\ge2$ let $\lambda=(ab-|\mu|,\mu)$ be a partition of $ab$, and put $h=\ell(\lambda)$. Each condition below is proposed to imply $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$.

$$
           100\sum_j\mu_j^2\le h^3
       \qquad\text{or}\qquad
           256\sum_j\mu_j(\mu_j-h/8)_+\le h^3 .
$$

The second condition ignores rows of length at most $h/8$. The [finite test](Comparison.md#2-the-finite-criterion) implies both conclusions and covers further shapes. For example, with $n\ge1$ take

$$
     a=640n,\qquad b=768n,\qquad \mu=((768n)^{2n},(80n)^{510n-1}).
$$

Here $h=512n$ and the tail area is $42336n^2-80n$. The manuscript proves strict comparison with positive source using an explicit polynomial on $a$ vector arguments. Both $a-h$ and $b-a$ grow linearly.

## Method

[Moving equal degrees together](../degree-shift/Comparison.md) splits a symmetric power into two factors and transfers additional letters to one of them. The new observation is that the second row in the representation on those two factors is bounded by the number of letters received. A positive operator measures this restriction. Summing its trace over all possible pairs controls the multiplicities even when one output can arise from many original site counts.

To accommodate a large gap between $a$ and $b$, retain one distinguished factor and introduce intermediate states. A step reduces the largest remaining degree and increases the occupied site count. The intermediate terms can all be bounded by a fraction of the same total sum. The final terms are compared with the actual gain in multiplicity from an extra site. The proof uses [the preceding translation-kernel calculation](../degree-shift/Comparison.md#3-what-the-increments-count). No rank assertion about the canonical Foulkes–Howe map is needed.

[Section 7](Comparison.md#7-a-strict-family-and-a-limitation) also shows why the quantitative factor $6/5$ in the increment comparison cannot extend to all shapes. The ordinary conjecture allows equality.

## Reproduction

Keep the sibling folders in place. Run here with Bash or Zsh and Python 3.10 or newer, with assertions enabled. All five checks use the Python standard library.

~~~sh
set -e
set -o pipefail
for script in criterion edges images traces example
do
    python3 -B "$script.py" | diff -u "$script.txt" -
done
shasum -a 256 -c SHA256SUMS
~~~

| Check | What it tests |
| --- | --- |
| [Conditions](criterion.py) · [record](criterion.txt) | Rounding, parameter bounds and the strict family. For a nonempty tail the function *data(mu)* returns the quantities of (3), with a *passes()* method testing (4). |
| [Transfers](edges.py) · [record](edges.txt) | The two kinds of edges, the state constraint, inverse labels and support ambiguity. |
| [Images](images.py) · [record](images.txt) | Injectivity and the allowed pair types by exact two-letter matrices. |
| [Traces](traces.py) · [record](traces.txt) | Direct Lie algebra matrices on highest vectors and independent character computations by Pieri's rule. |
| [Example](example.py) · [record](example.txt) | A shared output of multiplicity 449 and an equality family of two-row shapes. |

To rerun the computational check of the earlier lifting formula, run the following commands after the tests above.

~~~sh
cd ../degree-shift
python3 -B lifting.py | diff -u lifting.txt -
shasum -a 256 -c SHA256SUMS
~~~

To rebuild the PDF, run *python3 -B reading_copy.py* in the present directory with ReportLab and TeX Live. This uses the [shared typesetting header](../sparse-increments/reading_copy.py).
