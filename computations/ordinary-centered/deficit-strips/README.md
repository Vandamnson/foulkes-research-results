# Beyond two columns in ordinary Foulkes multiplicities

[Paper](output/pdf/Strips.pdf) · [Text](Strips.md) · [Internal review](REVIEW.md)

Research draft of 21 December 2026 in characteristic zero. The proof and earlier inputs await independent review. The unrestricted conjecture remains open.

For $\lambda\vdash ab$, let $t_c=\sum_{i\ge3}(\lambda_i-c)_+$. The proposed [Theorem 1](Strips.md#1-an-allowance-beyond-a-fixed-width) gives, for some absolute $\epsilon>0$, all sufficiently large $a$ and every $b\ge a$,
$$
              t_2\le \epsilon a/\log a
               \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
The first two columns can have arbitrary lengths. The paper also gives a version at any fixed even width with a separate allowance of $\epsilon_c a$ missing boxes up to that width. There is no numerical onset.

The argument uses [divided differences](Strips.md#3-interpolation-for-two-deleted-levels) to sum two alternating strips on a tall diagram. The [pair construction](Strips.md#5-comparing-coefficients-in-the-interior) handles the deficit letters after every group with a positive excess has been fixed. [Theorem 2](Strips.md#1-an-allowance-beyond-a-fixed-width) also identifies the first strict gain in a specified range.

[Proposition 6](Strips.md#9-a-finite-formula-at-the-first-gain) is a finite result with explicit conditions and no asymptotic inputs. At $a=14$, $b=15$ and tail $(4,2,1^{10})$ the first gain is at second row 50, and the first three differences are $1,3,8$.

## Reproduction

From this directory, run with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

The replay verifies the [hashes](SHA256SUMS) and compares three new calculations with their recorded outputs.

* [Interpolation](interpolation.py) checks the Gaussian moments and both divided differences with rational arithmetic. See the [record](interpolation.txt).
* [Pairs](pairs.py) counts the minimum singleton budget by vertical Pieri and checks a separate rounding construction. See the [record](pairs.txt).
* [Coefficients](levels.py) compares the exact extractions at three reference widths for each shape, the first positive index and the finite formula when applicable. See the [record](levels.txt).

The checks need only the Python standard library. The optional [paper builder](reading_copy.py) uses the [shared header](../sparse-increments/reading_copy.py), ReportLab and pdfLaTeX.
