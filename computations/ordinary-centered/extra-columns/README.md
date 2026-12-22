# Extra boxes beyond fixed columns in ordinary Foulkes multiplicities

[Paper](output/pdf/Extra.pdf) · [Text](Extra.md) · [Internal review](REVIEW.md)

Research draft of 21 December 2026, in characteristic zero. The argument and earlier inputs await independent mathematical review. The unrestricted conjecture remains open.

For $\lambda\vdash ab$ let $t_d=\sum_{i\ge3}(\lambda_i-d)_+$. The proposed [Theorem 1](Extra.md#1-the-comparison) gives, for each fixed positive integer $d$, all sufficiently large $a$ and every $b\ge a$,
$$
     t_d\le\epsilon_d\max\{\sqrt{\lambda_2},a/\log a\}
     \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
with some $\epsilon_d>0$. The first $d$ columns can have any heights. Both the constant and the onset are implicit. [Theorem 2](Extra.md#1-the-comparison) identifies strict gain in a specified asymptotic range. The [proof](Extra.md#7-returning-the-extra-letters) handles the signs from separating the extra columns by removing boxes from one singleton and adding them to two other groups.

[Proposition 4](Extra.md#9-a-finite-test-using-the-two-largest-row-indices) gives a finite formula for the initial gains. For $a=17$, $b=18$ and $\nu'=(15,15,15,15,14,1)$, it proves that the first gain comes at $\lambda_2=70$ and the first three differences are $1,3,8$. Extrapolating the asymptotic maximum to these parameters would predict 93.

## Reproduction

Run the following from this directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

The replay verifies the [hashes](SHA256SUMS) and compares four calculations with the recorded results.

* [Splitting the character](separate.py) compares with the unsplit extraction. See the [record](separate.txt).
* [Restoring letters](restore.py) tests the dual and ordinary Pieri paths against characters. See the [record](restore.txt).
* [Pole cancellations](poles.py) checks both specializations at rational values of the scalar variable. See the [record](poles.txt).
* [First gains](edges.py) tests the finite formula and six endpoint comparisons. See the [record](edges.txt).

The checks use the Python standard library and the sibling [unsplit extraction](../deficit-strips/levels.py). The optional [paper builder](reading_copy.py) uses the [shared header](../sparse-increments/reading_copy.py), ReportLab and pdfLaTeX.
