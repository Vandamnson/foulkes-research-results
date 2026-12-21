# A first column criterion for ordinary Foulkes multiplicities

[20-page paper](output/pdf/Column.pdf) · [Editable proof](Column.md) · [Consecutive degrees](Column.md#12-consecutive-degrees-at-full-height) · [Effective thresholds](Column.md#11-effective-thresholds-for-fixed-data) · [Finite intervals](Column.md#3-a-finite-certificate) · [Review record](REVIEW.md)

Research draft of 21 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review of the proof, programs and earlier inputs is pending. There is no formal verification or claim of priority.

Work in characteristic zero. Write $\lambda=(ab-m-p,m,\nu)$, $h=\ell(\nu)$, $p=|\nu|$, $e=p-h$. The shape $\tau$ of size $e$ remains after deleting the first column of $\nu$. Put $Y=b-a$, $L=a-h-2$ and
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 J=m-1-\binom{h+2-e}{2}-\sum_i\binom{\tau_i}2 .
$$

## What has an explicit range

**[Theorem 5](Column.md#12-consecutive-degrees-at-full-height)** proposes $S\le T$ for every $a$ and every legal $m$ at
$$
                      b=a+1,\qquad h=a-2,\qquad e\le3.
$$
At $a\ge6$ and $e>0$ the difference is positive precisely when $J\ge1$, with one exception. For $e=1$, $a\equiv1\pmod4$ and equal first two rows there is equality. For $e=0$ there is equality throughout.

For example, take $\nu=(3,2,1^{a-4})$ at any $a\ge6$. The first strict row is $m=3+\binom{a-3}2$ and every row through $\lfloor(a^2-1)/2\rfloor$ is strict. At $a=100$ this gives $4659\le m\le4999$. The [integer certificate](cones.py) uses polynomiality on residue classes. Its [24,984 unbounded grids](cones.txt) cover arbitrarily large degrees. The proof of this assertion uses [Section 11, Steps 1 and 2](Column.md#11-effective-thresholds-for-fixed-data) and the elementary three-factor case. It is independent of the asymptotic estimates.

**[Corollary 3](Column.md#3-a-finite-certificate)** gives the following intervals for every $b>a$. Inside each interval there is strict inequality exactly for $J\ge L+1$.

| Height | Missing rows | Extra shape or size | Upper bound on $J$ |
| --- | --- | --- | --- |
| $h\ge80$ | $L\ge18$ | $1\le e\le3$ | $a+18$ |
| $h\ge80$ | $L\ge18$ | $\tau=(2,1)$ | $a+25$ |
| $h\ge10000$ | $L\ge\sqrt h$ | $1\le e\le h/20$ | $a-1+h/5$ |

For example at $\nu=(3,2,1^{78})$, every $a\ge100$ and every $b>a$, the difference vanishes for $3\le m\le a+3001$ and is positive for $a+3002\le m\le a+3108$. [Proposition 2](Column.md#3-a-finite-certificate) gives a more general test for an individual coefficient.

## What can be computed

**[Theorem 4](Column.md#11-effective-thresholds-for-fixed-data)** gives a terminating procedure for any fixed $L\ge0$, $Y\ge1$ and nonempty $\tau$ with $2(L+e)+Y\ge4$. It finds all exceptions to equality at $J\le L$ and positivity at $J>L$. The values returned distinguish failure of strictness from failure of the ordinary inequality. The work can grow very quickly with the input. The proof of termination uses [the bounded binary estimate](../binary-holes/Bulk.md).

For example, run the following from this directory for $L=0$, $Y=1$, $\tau=(2,1)$.

~~~sh
python3 -B fixed.py 0 1 2 1
~~~

The [output](fixed.txt) gives one exception $(a,m,T-S)=(4,3,0)$ in this family. For $2(L+e)+Y=3$ use the three-factor calculation in [Section 4](Column.md#4-reductions-for-the-asymptotic-assertion).

## What remains asymptotic

**[Theorem 1](Column.md#1-statement)** proposes absolute constants $\epsilon>0,a_0$ such that $a\ge a_0$, $b>a$ and $e\le\epsilon h$ imply $S\le T$. The gap may be one. At $a<b\le3a$ and $h\le a-2$ the proof gives the strictness rule for $e>0$, including the exception with $L=0$, $Y=e=1$ described above.

No numerical $\epsilon$ or $a_0$ for this theorem is supplied. In particular the $1/20$ in Corollary 3 is confined to its stated interval. The unrestricted ordinary conjecture remains open here. No injectivity statement about the canonical map is asserted.

## Reproduction

Use Python 3.10 or newer with assertions enabled, from this folder in the full repository. These eight checks use the standard library and neighboring sources.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for s in certificate uniform rows boundary transition cones fixed complement
do
    python3 -B "$s.py" | diff -u "$s.txt" -
done
~~~

To repeat the earlier checks used in the review, run these four suites and the [24 checks in the preceding draft](../relative-gap/README.md#reproduction).

~~~sh
set -eo pipefail
for f in growing-odd binary-holes finite-edge binary-asymptotics
do
    python3 -B "../$f/reproduce.py"
done
~~~

The [reading copy](reading_copy.py) uses pdfLaTeX and the [shared header](../sparse-increments/reading_copy.py). To rebuild, run the following separately. Other installations of TeX may produce different bytes.

~~~sh
python3 -B reading_copy.py
~~~
