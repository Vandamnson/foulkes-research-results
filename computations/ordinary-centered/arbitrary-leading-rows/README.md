# An unrestricted leading block and a growing tail

Local research draft prepared with OpenAI Codex, 15 December 2026. Independent review is pending. No formal verification or priority claim is made. The ordinary characteristic-zero Foulkes conjecture remains open in this work.

## What the draft proves subject to review

[Main statement and proof](Theorem.md). For each fixed $r\ge2$ there are positive constants $\varepsilon_r,a_r$ such that for $b\ge a\ge a_r$ and $\lambda\vdash ab$,
\[
 \sum_{i>r}\lambda_i\le\varepsilon_r\min(a,\sqrt{\max(a,\lambda_2)})
 \quad\Longrightarrow\quad
 [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
\]
In particular the first $r$ parts are arbitrary when the tail has at most $\varepsilon_r\sqrt a$ boxes. A fixed positive fraction of $a^2$ in row two permits a tail linear in $a$. The constants are non-effective and may depend on $r$. For example at $b=a+1$, rows two and three of length $\lfloor a^{3/2}\rfloor$ can be followed by $\lfloor a^{2/3}\rfloor$ ones. The result does not provide an onset for that family.

[The sharper size bound](Scale.md) uses the lengths of rows two through $r$ after a horizontal strip removal. In particular if $\lambda_2=\lambda_3=\lfloor a^{3/2}\rfloor$, a tail of size up to a sufficiently small constant times $a$ below these three rows is allowed for arbitrary $b\ge a$.

## Guide for a mathematical audit

* [Theorem](Theorem.md) gives the subsequence argument and names the external inputs. These are the [quadratic stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex#L1292-L1299) and finite results in [Peng, Section 2](https://hexagonmath.org/pdf/2612.01518v1#page=3). Peng's treatment of horizontal strips and of the count transition informs the proof in the preceding directory.
* [Edge](Edge.md) recomputes the spatial scales after removing a strip when $\lambda_2=a+o(a)$ from above. Check the count crossing on the new scales and the use of the second price once the first capacity is exhausted.
* [Blocks](Blocks.md) treats unbounded $b/a$. It keeps the same smaller Schur normalization on both sides. Removing rectangles by changing differences of rows allows ties. In Section 3 only the target contour needs an interior tilt.
* [The dominant-first-row proof](../singleton-count/README.md) supplies the intermediate scales and the count transition. At bounded $N/R$, [the comparison of small increments](../singleton-count/Bounded.md) is needed even for a gap of one. The [large-product calculation](../large-leading-rows/Target.md) permits ties with the first row. Both use the [exact smaller-label calculation](../disjoint-cycles/Subsets.md).
* The earlier [binary comparison](../binary-asymptotics/Connected.md) and [short-row proof](../binary-asymptotics/Growing-tails.md) handle the case of only one main part below the first. The proof here uses the zero common length cases of the earlier results. The positive odd common length boundary in the archive is a separate extension.

## Reproduction

After extraction, keep the sibling directories together and run from this directory with assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command uses the standard library. The second also runs the earlier suites, some requiring NumPy, SciPy and mpmath. [Archive builder](package.py).

* [scales.py](scales.py) checks 44,330 greedy cuts and scale formulas, 33,605 with ties. It also solves five examples of the limiting count equation with one continuous and one discrete direction. [Record](scales.txt).
* [blocks.py](blocks.py) verifies 11,826 rectangle reductions in integer arithmetic, enumerates the binary quartic multiplicity in degrees two through 120, and checks 75 ordinary coefficient pairs and the source bound. [Record](blocks.txt).
* [The preceding finite checks](../singleton-count/README.md) include direct cycles, a singleton deletion, strip bounds, near-transition constants and rectangular distribution identities.

The finite checks test individual claims. They cannot certify the asymptotic estimates or the quantifiers in the theorem.

