# Ordinary Foulkes coefficients near rectangles

Local proof drafts, 14 December 2026. Over characteristic zero. Independent review pending. The unrestricted conjecture remains open in this work. There is no claim of priority, Lean verification or injectivity of the canonical map.

Let $a<b$, $d=b-a$, and $\lambda\vdash ab$. We seek
\[
                  S=[s_\lambda]h_a[h_b]\ \le\
                  T=[s_\lambda]h_b[h_a].
\]
The case $a=b$ is equality. More than $a$ rows give zero source by Pieri. Otherwise pad to $a$ rows, including zeros. Set $c=\tfrac12\sum_{i=1}^a|\lambda_i-b|$, the number of boxes moved from $(b^a)$, and let $\rho,\delta$ be the sorted lists of nonzero deficits and excesses.

## Main results

* [Reserve.md](Reserve.md) gives a finite sufficient condition in Theorem A. Its corollary proves the comparison for **$2c\le a-d$**, with unrestricted deficit and excess shapes. At positive even $b$, a determinant construction on the spare sites enforces invariance under row operations. A polarization argument preserves independence after imposing the incidence equations. Section 5 supplies further copies using a transfer operator.
* [Full-height.md](Full-height.md) proves Theorem F at $a=2s$, $b=2s+2$, $\lambda=((2s+5)^s,(2s-1)^s)$ for every $s\ge1$. The source is one for even $s$ and zero for odd $s$. At even $s$ a polynomial in an odd exterior power constructs a target copy. The general construction is equation (35).
* [Three.md](Three.md) proves Theorem E for shapes with $|\lambda_i-b|\le3$. At odd $b$ and $a>20$ the source vanishes. At even $b$ a positive source forces the two deviation partitions to be equal. If they have $s$ rows each then $b\ge3s+3d+3$ suffices, with sharper bounds in the note. The proof uses an extra restriction lemma and algebraically independent polarizations of rectangular invariants.
* [Exceptional.md](Exceptional.md) gives a different range in Theorem C. For **all sufficiently large $b$** and **all gaps**, one may set aside up to $\log b/\log\log b$ arbitrary rows, provided the sum of $|\lambda_i-b|$ on all the other rows is at most $\sqrt b/(\log b)^2$. Zero rows count as deviations of size $b$. Even the set-aside rows may be missing. For $1\le d\le b^{1/4}$ and $c\ge b/3$ in this range the draft proves a gap of at least $\exp(b^{2/5})$ when $b$ is even, and zero source when $b$ is odd.
* [Compression.md](Compression.md) gives a second asymptotic criterion. For example, for fixed $0<\epsilon<1/2$, one may have up to $\gamma_\epsilon\log b$ rows on **each** side of $b$ when $\lambda_a\ge\epsilon b$ and $d\le (1/2-\epsilon)b$. Its proof replaces many small-degree factors by fewer distinct factors. The surplus copies from Reserve cover collisions in this count.
* [Profiles.md](Profiles.md) gives three finite lower bounds for the target, valid at both parities. [Restriction.md](Restriction.md) proves the three restriction lemmas, including a sharp uniform threshold with one linear constraint.

The asymptotic statements give no numerical cutoff. Theorem C uses Theorem A of the earlier [interpolation draft](../slot-interpolation/main.tex) for large gaps and the [quadratic stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) for $b\ge a(a-1)$. The mixed tensor calculation and rectangular invariant inputs are in Sections 1 and 2 of [Slices.md](../dual-count/Slices.md). The archive includes these local dependencies. For a focused internal audit and outstanding problems see [Review.md](Review.md).

## Reproduction

After extracting the whole archive, use Python 3.10 or later with assertions enabled. The checks only require the standard library.

~~~sh
cd ordinary-centered/reserve
python3 -B reproduce.py
~~~

This verifies the hash manifest and compares the seven outputs byte for byte. The separate package.py script rebuilds the manifest and archive.

| Program and output | What is checked |
| --- | --- |
| [restriction.py](restriction.py) · [record](restriction.txt) | Eight full-column-rank evaluations modulo 1000003, and one rank loss outside the hypotheses. |
| [recovery.py](recovery.py) · [record](recovery.txt) | Two independent copies on the incidence locus at $b=10$, and stabilizer sums for a two-row determinant factor. |
| [coefficients.py](coefficients.py) · [record](coefficients.txt) | The upper and lower bounds of Reserve on 309 labels allowing several rows and 118 one-row deficit/excess samples. Two independent extractions agree in 38 cases. |
| [padding.py](padding.py) · [record](padding.txt) | Shifted profile counts, the two parity choices, 8,032 choices of final degrees, and five finite replacement counts. |
| [profiles.py](profiles.py) · [record](profiles.txt) | Five more modular ranks and 114 exact comparisons of the three profile criteria, including three failures to reach the source by these bounds. |
| [three.py](three.py) · [record](three.txt) | Six-variable source calculations for 1,155 cases, four ranks for cubes of minors, and 1,470 tests of the two-colour construction. |
| [exterior.py](exterior.py) · [record](exterior.txt) | Eight explicit exterior products, twelve dense checks of the transformation law, and small ordinary coefficients. |

The grids overlap. The calculations test specific steps and source and target coefficients. They do not certify asymptotic estimates or establish the remaining inequalities.

