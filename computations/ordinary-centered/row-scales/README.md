# Different row scales in the ordinary Foulkes comparison

Local research drafts, 14 December 2026. Prepared with OpenAI Codex. The mathematical arguments await independent review. No formal verification or priority claim is made.

**Main estimate.** [Comparison](Comparison.md) proposes a positive target multiplicity and a factor $(V/b)^{(b-a)/2}$ over the source when
\[
   V=\prod_{i\ge2}(1+\lambda_i/b)\ge C_r b,\qquad
        \ell(\lambda)\le r,\qquad 1\le a<b,\quad\lambda\vdash ab .
\]
The constant depends on the height bound. [Three](Three.md) derives the ordinary inequality for $V\ge c_*a^{1+\epsilon}$ at all sufficiently large $b$ with fixed $c_*,\epsilon>0$, in particular if $\lambda_3\ge\delta ab$. The remaining rows may have very different sizes.

**Scope and related work.** Xuyang Peng's [fixed-dimension theorem and quantitative estimates](https://github.com/Galuisss/foulkes-fixed-dimension-lean/blob/main/Foulkes/FixedTheorem.lean) already state the asymptotic ordinary comparison in *all* shapes in every fixed dimension, and a quantitative gain in a large-volume region at comparable parameters. The external Lean development was not run here. These notes derive estimates directly from the multiset generating function, with the aim of extending them to growing height. They give no uniform threshold in height and do not resolve the unrestricted conjecture.

## Reading order and points to check

1. [Radii](Radii.md) removes the bounded rows by exact Schur extraction, groups the unbounded rows by scale and constructs a joint real saddle for the multiset count and the row weights. The gauge on the long rows removes one redundant equation.
2. [Integration](Integration.md) keeps all angles of sublinear rows in the inner integral. The normalized analytic remainder is divided by the same alternating factors as the main term. Check the constants when two rows coincide or one part tends to infinity extremely slowly.
3. [Comparison](Comparison.md) compares the minima of the two real functions and estimates the change in degree at the target radii. At large gaps it suffices to use a source weight bound.
4. [Three](Three.md) uses the largest consecutive difference to preserve integrality in a block subdivision. The external input at $b\ge a^2$ is [OpenAI's quadratic stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex).

## Reproduction

Keep all sibling folders. From this directory run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command checks SHA-256 hashes and replays the two exact tests. The second includes the numerical experiment and the preceding archive's tests, requiring NumPy and SciPy. Each program's output is compared with its record. [package.py](package.py) rebuilds the archive.

* [split.py](split.py) tests the signed extraction identity at 3,199 cuts of 1,099 labels, including 971 cuts through tied rows. It also tests 420 degree identities. See [split.txt](split.txt).
* [allocation.py](allocation.py) checks 21,378 allocated pieces of 1,800 labels, including 993 examples with a tiny or zero last part. See [allocation.txt](allocation.txt).
* [occupancy.py](occupancy.py) uses packed integer arithmetic for exact rank-three counts, computes the finite saddle numerically, and checks the convex upper bound on the source minimum whenever the target tilt is admissible. See [occupancy.txt](occupancy.txt). The 12 examples all have positive source and larger target. The approximations show sizeable small-parameter errors. These tests cannot verify the uniform asymptotics.

## Related files in this archive

[Tilted rows](../tilted-rows/README.md) discusses positive long-row proportions and a constant block with a bounded number of deficits. [Mixed center](../mixed-center/README.md), [random corners](../random-corners/Comparison.md) and [rectangular labels](../rectangular-labels/Rectangles.md) include certain growing heights. [Degree caps](../logarithmic-traces/Relative-window.md) and [the saddle correction](../logarithmic-traces/Saddle.md) concern the earlier limiting multiplicity question.

