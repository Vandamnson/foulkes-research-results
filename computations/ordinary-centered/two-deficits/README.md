# Two missing rows and additional deficits at odd width

[Theorem and proof](Proof.md) · [Projection lemma](Projection.md) · [A letter from an occupied site](Proof.md#5-the-target-construction) · [Positive examples](Proof.md#8-positive-examples-with-no-auxiliary-letter) · [Internal review](REVIEW.md)

Research draft of 25 December 2026, developed with OpenAI Codex. Self-reviewed, with independent mathematical review and formal verification pending. The unrestricted ordinary conjecture remains open in this work.

## Proposed comparison

For $\lambda\vdash ab$ with at most $a$ rows, pad to length $a$ and set
$$
              L=\#\{i:\lambda_i>b\},\qquad
              E=\sum_{i=1}^{a-2}(b-\lambda_i)_+ .
$$
Thus $E$ counts boxes missing from the first $a-2$ rows measured at width $b$. The last two rows can both be empty.

At **even $a$, $b=a+1$**, the proposed sufficient condition for the ordinary multiplicity comparison is
$$
            b\ge147L+96E+171
          \quad\Longrightarrow\quad
            [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
At $E=0$ the bound reduces to $b\ge126L+171$. The [full statement](Proof.md#1-statement) also covers $b$ odd with any positive gap $g=b-a$, subject to an explicit size bound. For each fixed gap it covers $L+E=o(a)$ for sufficiently large $a$.

The construction separates the occupied sites of degrees one and two. For the difficult case of two empty sites at gap one it moves a letter out of an occupied site. The [signed average](Proof.md#6-recovering-a-letter-after-the-signed-average) can have a kernel. A substitution recovers a multiple of the original input from the average. Additional deficits require preserving the operations that define highest vectors. The [change of variables](Projection.md#4-removing-the-added-letters-by-a-change-of-variables) handles them by using a power of a discriminant reserved before projection.

The result is about the ordinary inequality. In the proof an auxiliary map on products of linear forms uses [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex#L77-L98). No canonical rank result at the parameters in the displayed comparison is claimed.

## Reproduction

Keep the sibling directory [cubic-projection](../cubic-projection/README.md) in place. The seven checks use Python 3.10 or later with the standard library. Run here with assertions enabled.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in ideals recovery projection change examples bounds counts
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Recorded evidence |
|---|---|
| [Truncated ideals](ideals.py) · [output](ideals.txt) | Relation ranks and restriction ranks on eight spaces, plus a failure below the size requirement. |
| [Signed recovery](recovery.py) · [output](recovery.txt) | Five rational rank tests. In the largest case adjoining recovery to a matrix of rank 956 on 998 columns keeps the same rank. |
| [Projection](projection.py) · [output](projection.txt) | Exact projection up to a nonzero scalar for five powers of a symmetric matrix entry. |
| [Change of variables](change.py) · [output](change.txt) | 96 translation tests on general ternary cubics and four restrictions to binary quadratics times a new letter. |
| [Examples](examples.py) · [output](examples.txt) | Nonzero evaluations after imposing the equations. Two tests remove columns from the equations while keeping their quadratic coefficients. |
| [Bounds](bounds.py) · [output](bounds.txt) | 635,850 parameter choices at the sufficient threshold, including 16,434 with zero surplus at $E=0$. |
| [Multiplicities](counts.py) · [output](counts.txt) | Eleven pairs of integer coefficients with both final rows empty, including additional deficits. |

The numerical tests address parts of the proof. The proposed general comparison does not rely on a finite search.
