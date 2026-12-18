# Ordinary Foulkes allowing finitely many intermediate rows

Local research notes prepared with OpenAI Codex, 14 December 2026. All new proofs await independent mathematical review. No formal verification, publication or priority claim is made.

## Main result for review

[Comparison](Comparison.md) proposes the following. Fix any $R\ge3$ and $C,\delta>0$. For sufficiently large $b$, $1\le a<b$ and $\lambda\vdash ab$,
\[
     \lambda_3\ge\delta ab,\qquad
     \sum_{i>R}\lambda_i^2\le C a^3
          \quad\Longrightarrow\quad
               [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
\]
Rows 4 through $R$ have no individual size condition. The total number of parts can grow to $a$ or beyond. Above $a$ the source is zero. At height through $a$ with $b/a$ bounded, the proposed result gives both multiplicities positive and a factor at least $a^{(b-a)/2}$ in the target/source ratio.

For instance take $b=a+1$, the first three parts as equal as possible after filling a fourth part $\lfloor a^{7/4}\rfloor$ and $a-4$ parts of size $\lfloor a/2\rfloor$. This meets the new criterion with $R=4$ and misses the earlier square-sum estimate at $r=3$. That earlier estimate has a logarithmic advantage when all parts it removes are macroscopic.

The constants can depend on $R,C,\delta$ and the onsets are implicit. For a fixed positive fraction in the third row, any sequence of counterexamples with $b\to\infty$ would have $\sum_{i>R}\lambda_i^2/a^3\to\infty$ for **every** fixed $R$. This is a necessary condition from the draft, with no requirement that such examples exist. An unbounded number of intermediate rows and a vanishing third-row fraction remain outside the general statement. The unrestricted conjecture is unresolved here.

## Proof guide

1. [Contour](Contour.md) keeps an exact real degree and a separate scale for each group of comparable intermediate parts. Secondary contour variation is exponentially small in the ratio of the two scales, which can tend to infinity arbitrarily slowly.
2. [Lower](Lower.md) evaluates the lower partition using signed alphabets of logarithms. Check the sign of the centering factor, the estimates on assignments to the subtracted letters and the uniform choice of the high-degree circle. The product calculation invokes [the earlier concentration estimate](../square-sum/Concentration.md), based on [the orbital integral formula](https://terrytao.wordpress.com/2013/02/08/the-harish-chandra-itzykson-zuber-integral-formula/) and [Meckes on Haar measure](https://case.edu/artsci/math/mwmeckes/elizabeth/Haar_book.pdf#page=159).
3. [Fourier](Fourier.md) handles the mixed angle scales and the relative remainder at ties. Retaining the finite contour integral in the exponential is important because its convergence has no uniform rate.
4. [Comparison](Comparison.md) compares the exact minima on a common gauge. In the larger-gap argument it reserves the first lower part in every upper row, then uses a gap at or below the third row to enforce integrality. The input for $b\ge a^2$ is [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex).

The [square-sum criterion](../square-sum/Comparison.md), [linear tails](../linear-tails/Comparison.md), [rectangles](../rectangular-labels/Rectangles.md), [random corners](../random-corners/Comparison.md), [several deleted rows](../logarithmic-traces/Several.md), [relative cap formula](../logarithmic-traces/Relative-window.md) and [saddle correction](../logarithmic-traces/Saddle.md) are included with their prerequisites. The [fixed-dimension theorem of Xuyang Peng](https://github.com/Galuisss/foulkes-fixed-dimension-lean/blob/main/Foulkes/FixedTheorem.lean) permits a dependence on the total height. Its external formalization was not run.

## Reproduction

Keep the extracted sibling directories together. From this directory with Python assertions enabled run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command checks the SHA-256 manifest and the exact allocation tests. The second includes diagnostics and inherited tests, requiring NumPy, SciPy and mpmath. Output is compared with the corresponding records. [package.py](package.py) recreates the archive.

* [allocation.py](allocation.py) checks 832 reserved subdivisions into 11,004 pieces, including 272 ties at the cut. Each divisibility index from 3 through 10 occurs. [Record](allocation.txt).
* [contour.py](contour.py) checks the contour rules at 65 decimal digits against complete homogeneous recurrence and the first degree where the cap extension differs from zero. Of 864 evaluations, 576 have repeated poles. It also tests two intermediate scales through degree $10^8$. [Record](contour.txt).
* [factor.py](factor.py) compares the ordinary identity-permutation term at three equal upper letters and one intermediate letter with the predicted corrected factor in Lower (10). The numerator uses two independent radius choices for numerical convolution and an exact rational recurrence at $n=12,24,48$. [Record](factor.txt).

The last diagnostic measures one part of the integrand. At $n=12$ the observed term is only about $0.073$ of the leading prediction. At $n=1536$ the ratio is about $0.9965$. Dropping the power $\prod X_i^\mu$ at that size gives $0.9575$. This calculation cannot certify the uniform analytic estimates or give a finite onset.

