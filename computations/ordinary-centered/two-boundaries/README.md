# Two boundary diagrams in ordinary Foulkes multiplicities

[Paper](output/pdf/Boundaries.pdf) · [Text](Boundaries.md) · [Internal review](REVIEW.md)

Research draft of 22 December 2026 in characteristic zero. The arguments and earlier inputs await independent mathematical review. There is no numerical onset. The unrestricted conjecture remains open.

For $\lambda=(ab-B-p,B,\nu)$, $p=|\nu|$, let $M=\sqrt B$ and $h_i=\nu'_i$. Fix $d\ge0$ and $A>0$. Suppose for some $c\ge0$ that
$$
         \sum_{i\le c}(b-2-h_i)+\sum_{i>c+d}h_i
                      \le A\max\{M,a/\log a\}.
$$
Here $c$ can grow. The middle $d$ columns have no individual height restrictions. Taking $c=0$ permits an arbitrary diagram after the first $d$ columns within the stated allowance.

The [proposed result](Boundaries.md#1-a-necessary-condition-for-a-failure) gives a necessary condition for a failure of the ordinary Foulkes inequality along any such sequence with $b>a\to\infty$. The number of boxes in the symmetric difference of $\nu$ and the nearest odd-width rectangle of height $a-1$ must be $a+1+O_{A,d}(M)$. Equivalently, for a constant $K$ depending on $A,d$,
$$
   -KM\le \max_{j\ge1,\ j\ {\rm odd}}
     \left(a+1-\sum_{i\le j}(a-1-h_i)-\sum_{i>j}h_i\right)
                                     \le (\sqrt2+o(1))M.
$$

The paper gives a strict comparison in the interior and an example with a growing number of nearly full columns. It treats missing boxes in the first columns and extra boxes at the end together. The [three factors](Boundaries.md#8-three-positive-factors) include the interaction of the two diagrams.

## Reproduction

From this directory in the repository, run with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

The replay verifies local hashes and compares all four tests with their recorded outputs.

* [Inverse](inverse.py) checks the finite expansion for the alternating quotient against direct coefficients. See the [record](inverse.txt).
* [Extraction](extract.py) compares the two boundary groups of variables with the unsplit transposed formula. See the [record](extract.txt).
* [Pairs](pairs.py) tests the projection and paired Schur formula together. See the [record](pairs.txt).
* [Regrouping](regroup.py) checks the exact characters and the site adjustment. See the [record](regroup.txt).

The tests use the standard library and earlier routines in [Beyond two columns](../deficit-strips/levels.py), [Extra boxes](../extra-columns/restore.py) and [Pairing opposite symmetries](../paired-alphabets/paired.py), including its [strip functions](../paired-alphabets/strips.py). The optional [PDF builder](reading_copy.py) uses the [shared header](../sparse-increments/reading_copy.py), ReportLab and pdfLaTeX.
