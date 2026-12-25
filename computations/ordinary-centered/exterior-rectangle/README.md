# An exterior power near the long rows of a Foulkes partition

[Ten-page paper](output/pdf/Exterior-rectangle.pdf) · [Editable proof](Comparison.md) · [Internal review](REVIEW.md)

Research draft of 19 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification remain pending.

**Correction of 25 December 2026.** [Section 6](Comparison.md#6-balanced-planes-of-forms) now counts the strings of degree-$p$ monomials by the sum of the two varying exponents. The previous count was too small. The corrected lower bounds still exclude the finite symmetries required by Lemma 4. The statement is unchanged. The [bounds test](bounds.py) now also groups the actual monomials through degree nine.

## Proposed result

Fix $q\ge1$ and $j\ge2$. Write $b=a+q$, $c=b+j-1$ and let $\lambda$ be a partition of $ab$ with zeros appended as needed. For all sufficiently large $a$ depending on $q,j$, the [draft](Comparison.md#1-a-bound-from-below-on-the-long-rows) proposes
$$
 c\ \text{odd},\quad \lambda_{a-j}\ge c
 \qquad\Longrightarrow\qquad
 S=[s_\lambda]h_a[h_b]\le T=[s_\lambda]h_b[h_a].
$$
There is no effective threshold. For $j=2$ and $q=1$ the hypothesis is $b$ even with $\lambda_{a-2}\ge b+1$. Both final rows may disappear. This leaves the unrestricted ordinary Foulkes conjecture open.

Let $R$ count the rows of length at least $c+2$. For $R$ sufficiently large, [Section 9](Comparison.md#9-growth-and-the-bounded-case) proposes $T\ge C R^7 S$ when $q+j=3$. For $q+j\ge4$ it gives $T\ge C b^{D_{q+j}-D_j-(q+j)^2} S$ with $D_i=\binom{2i-1}{i}$. Here $C>0$ depends on the fixed data. The large-$R$ argument uses the [mixed identity](../mixed-center/Mixed.md) and [harmonic model](../harmonic-products/Algebra.md). The case of bounded $R$ also uses the earlier [reversed comparison](../reverse-growth/Theorem.md) for a bounded number of exceptional rows.

## How the argument works

The first section gives a positive-source family where the entire fiber in the [one-short-row approach](../one-deficit/README.md) is too large for injectivity. The new comparison uses an odd base. Transposing one alphabet turns the linear sites of an exterior power into a polynomial algebra. We keep every available site of degree zero and correct the contractions on the quadratic sites. A balanced plane of forms gives a vector of the required special linear type. Counting independent invariant functions on nested subspaces then gives the multiplicity gain.

For $b=6m$, $a=b-1$, $h=2m-2$ and $m\ge2$, the example
$$
                 ((b+4)^h,(b+2)^3,(b+1)^{b-6-h},6,0)
$$
has $S=1$. The proposed lower bound in this family is $T\ge C_2 b^{12}$ eventually. The [exact calculation](examples.txt) gives $T=1234$ at $b=12$ and $T=207333$ at $b=18$.

## Reproduction

Use Python 3.10 or later with the repository siblings in place. The four checks use only the standard library. The example calculation imports [mixed.py](../mixed-center/mixed.py) and its [cycle recursion](../rectangular-labels/cycle.py). It takes longer than the other checks.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in transpose corrections bounds examples
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Script | Scope |
|---|---|
| [Transposition](transpose.py) | [Record](transpose.txt) of independent kernel calculations on 53 labels in ten profiles |
| [Corrections](corrections.py) | [Record](corrections.txt) of five exact linear systems, including nonzero correction terms |
| [Bounds](bounds.py) | [Record](bounds.txt) for the capacity inequalities, cyclic monomials, flags and binary branching |
| [Examples](examples.py) | [Record](examples.txt) of twelve cross-checks in three models and two larger multiplicity pairs |

The [PDF builder](reading_copy.py) uses TeX Live with newpx, Python with ReportLab and the [earlier template](../sparse-increments/reading_copy.py). The computations test the indicated steps. None verifies the asymptotic onset.
